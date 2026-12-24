#!/usr/bin/env ruby
# check-links.rb — verifies that internal file references resolve.
#
# WHY THIS EXISTS
#   Two prunes and a restructure moved or deleted ~180 files. Every pass left dangling references
#   behind, and each was found by a different ad-hoc grep. This makes the check repeatable.
#
# WHAT IT CHECKS
#   - markdown links:   [text](path/to/file.md)
#   - backtick paths:   `research/framework/foo.md`
#   - catalog.yaml checked_by / worked_in / settings.why / rebuilt_as paths
#
# DELIBERATE EXCEPTIONS
#   - FAILURES.md is append-only and immutable. Its references record what existed when each failure
#     was logged; they are accurate history, not rot.
#   - A path explicitly marked as gone — "since removed", "removed —", "(retired" — is intentional
#     historical reference in a note. Notes are the trajectory record and legitimately name deleted
#     files.
#
# USAGE
#   ruby tools/check-links.rb            # report
#   ruby tools/check-links.rb --strict   # exit 1 on failures (CI mode)

require 'yaml'

ROOT = File.expand_path('..', __dir__)
Dir.chdir(ROOT)

SKIP_DIRS  = %w[.git/ ul-forge/target/ ul-forge/web/node_modules/ node_modules/].freeze
SKIP_FILES = %w[FAILURES.md].freeze
GONE = /since removed|removed —|removed --|\(retired|no longer exists|git history|former|was renamed|there is none|no such/i

def skip?(path)
  SKIP_DIRS.any? { |d| path.start_with?(d) } || SKIP_FILES.include?(path)
end

# Returns true if the reference is annotated as deliberately-gone in its surrounding context.
def annotated_gone?(line)
  line =~ GONE
end

failures = []
checked  = 0

Dir.glob('**/*.md').sort.each do |path|
  next if skip?(path)
  File.readlines(path, encoding: 'UTF-8').each_with_index do |line, i|
    refs = line.scan(/\]\(([^)#][^)]*\.md)[^)]*\)/).flatten
    refs += line.scan(/`((?:research|uws|ul-forge|tools|spec)\/[\w.\/-]+\.(?:md|rs|json|rb))`/).flatten
    # DIRECTORY references. Added 2026-10-14 (note 066): this checker required a file extension,
    # so backticked directories were never validated — `whitepaper/` and `design/` both pointed at
    # nothing for months, and note 060 fixed README's copy of the second while missing PRIMER's.
    # A trailing slash is the author explicitly saying "this is a directory", so it is checked as one.
    dirs = line.scan(/`([\w][\w.\/-]*\/)`/).flatten
    refs.each do |ref|
      next if ref.start_with?('http', 'mailto')
      checked += 1
      target = ref.split('#').first
      resolved = File.exist?(File.join(File.dirname(path), target)) || File.exist?(target)
      next if resolved
      next if annotated_gone?(line)
      failures << "#{path}:#{i + 1}  ->  #{ref}"
    end

    # Two directory-reference exemptions, both for files whose paths are not meant to resolve HERE:
    #   research/notes/** is immutable by convention — a directory named in a closed note records
    #   what existed when it was written, exactly as FAILURES.md does.
    #   tools/exam/** are TEMPLATES. make-exam.rb copies them into a generated exam directory, and
    #   their `entries/` resolves there, not beside the template. Checking them here would demand a
    #   decoy directory in tools/, which is worse than the exemption (notes/073).
    skip_dirs = (path.start_with?('research/notes/') && path != 'research/notes/README.md') ||
                path.start_with?('tools/exam/') ||
                # uws/register/codex/** is VENDORED third-party content, hash-verified against the
                # upstream SHA256SUMS. Its internal paths (e.g. `build/codex/`) refer to ITS build
                # tree, not ours, and editing it to satisfy our checker would break the hash that
                # makes the import auditable. Not ours to fix; not a broken link here (notes 074).
                path.start_with?('uws/register/codex/')
    unless skip_dirs
      dirs.each do |ref|
        next if ref.start_with?('http', 'mailto')
        checked += 1
        bare = ref.chomp('/')
        here   = File.dirname(path)
        parent = File.dirname(here)          # `framework/` inside research/notes/ means research/framework/
        resolved = [bare, File.join(here, bare), File.join(parent, bare)].any? { |c| File.directory?(c) } ||
                   !Dir.glob("#{bare}*").select { |g| File.directory?(g) }.empty? ||
                   !Dir.glob("#{File.join(parent, bare)}*").select { |g| File.directory?(g) }.empty?
        next if resolved
        next if annotated_gone?(line)
        failures << "#{path}:#{i + 1}  ->  #{ref}  (directory does not exist)"
      end
    end
  end
end

# catalog.yaml paths must resolve unconditionally — no historical exemption.
if File.exist?('catalog.yaml')
  YAML.load_file('catalog.yaml')['entries'].each do |c|
    c = c.merge('why' => (c['settings'] || {})['why'])
    %w[checked_by worked_in why rebuilt_as].each do |field|
      v = c[field]
      next unless v.is_a?(String) && v.include?('.md')
      path = v.split('#').first.strip
      # A `repo:path` reference is declared external (e.g. `ul_agent:docs/...`). It cannot resolve
      # here by construction, so it is not a broken link; check-claims.rb reports these explicitly
      # and counts how many sit on VERIFIED claims. Calling them broken here would be wrong, and
      # silently skipping them is what hid them in the first place (notes 074).
      next if path.match?(%r{\A[a-z_]+:})
      checked += 1
      failures << "catalog.yaml##{c['key']}  ->  #{v}  (#{field})" unless File.exist?(path)
    end
  end
end

if failures.empty?
  puts "OK — #{checked} internal references resolve."
  exit 0
end

puts "BROKEN REFERENCES: #{failures.size} of #{checked} checked\n\n"
failures.each { |f| puts "  #{f}" }
puts
puts 'FIX: repoint it, or — if the file is deliberately gone and the reference is historical —'
puts '     annotate the line ("since removed", "git history") so the intent is explicit.'

exit(ARGV.include?('--strict') ? 1 : 0)
