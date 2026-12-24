#!/usr/bin/env ruby
# encoding: utf-8
# check-catalog.rb — checks catalog.yaml against its own form (ONTOLOGY.md).
#
# CHECKS
#   1. keys unique, and every key recomputes from its entry's first field
#   2. exactly one first field: produces, measured, predicted or chosen
#   3. no field of the old grading scheme survives (id, tier, status, ...)
#   4. checked_by / worked_in / rebuilt_as paths resolve; `repo:path` is reported as external
#   5. a `predicted` entry carries its `test` (open) or its `result` (run)
#   6. a `chosen` entry carries `settings` with `why` or `alternatives`; alternatives that are
#      bare values or version history record no decision (F-018)
#   7. every key named in uses / rebuilt_as / rebuilds / compare_with / blocked_by / bounded_by /
#      blocks / holds_for_checked_against is an entry
#   8. every alias in catalog_aliases.json points at an entry
#   9. WARN: a priority-0 entry whose own notes admit single-source reading (S1)
#
# USAGE
#   ruby tools/check-catalog.rb            # report
#   ruby tools/check-catalog.rb --strict   # exit 1 on any error

require_relative 'catalog'

ROOT = File.expand_path('..', __dir__)
Dir.chdir(ROOT)

HOLLOW = /\A[\s\d.,()\-]*\z|\A\d+\s*\((?:pre-)?\d{4}|current\)\z/

errors   = []
warnings = []
external = []

entries = Catalog.entries
aliases = Catalog.aliases
keys    = entries.map { |e| e['key'] }

keys.group_by { |k| k }.select { |_, v| v.size > 1 }.each_key { |k| errors << "duplicate key: #{k}" }

# Duplicate fields inside one entry are dropped silently by the YAML parser (F-028); read the text.
File.read('catalog.yaml', encoding: 'UTF-8').split(/^  - key: /).drop(1).each do |block|
  key = block.lines.first.strip
  seen = Hash.new(0)
  block.scan(/^    ([a-z_]+):/) { |k| seen[k.first] += 1 }
  seen.select { |_, n| n > 1 }.each_key do |f|
    errors << "#{key}: duplicate field `#{f}` — YAML keeps only the last"
  end
end

entries.each do |e|
  key = e['key'].to_s
  errors << "#{key}: not a concept key" unless key.match?(Catalog::KEY)
  firsts = Catalog::FIRST.select { |f| e.key?(f) }
  if firsts.size != 1
    errors << "#{key}: #{firsts.size} first fields (#{firsts.join(', ')}); exactly one of " \
              "#{Catalog::FIRST.join(', ')}"
    next
  end
  first = firsts.first
  if Catalog.concept_key(e[first]) != key
    errors << "#{key}: the key does not recompute from its `#{first}`"
  end
  (Catalog::OLD & e.keys).each { |f| errors << "#{key}: holds the old field `#{f}`" }

  %w[checked_by worked_in rebuilt_as].each do |field|
    Array(e[field]).each do |v|
      next unless v.is_a?(String)
      raw = v.split('#').first.strip
      next if raw.match?(Catalog::KEY)
      looks_pathy = raw.match?(%r{\A[\w.]+[\w./-]*\.(md|rs|json|ya?ml|py|rb|lean)\z}) ||
                    raw.match?(%r{\A[\w][\w./-]*/\z}) ||
                    raw.match?(%r{\A[a-z_]+:[\w][\w./-]*})
      next unless looks_pathy
      if (m = raw.match(/\A([a-z_]+):(.+)\z/))
        external << "#{key}: `#{field}` is external (#{m[1]}): #{m[2]}"
        next
      end
      errors << "#{key}: `#{field}` path does not exist: #{raw}" unless File.exist?(raw)
    end
  end

  if first == 'predicted' && !e.key?('test') && !e.key?('result')
    errors << "#{key}: a prediction with neither its `test` nor its `result`"
  end

  if first == 'chosen'
    s = e['settings'] || {}
    if s['why'].to_s.strip.empty? && Array(s['alternatives']).empty?
      errors << "#{key}: a chosen setting with no `settings.why` and no `settings.alternatives`"
    end
    alts = Array(s['alternatives']).map(&:to_s)
    if alts.any? && alts.all? { |a| a.match?(HOLLOW) }
      errors << "#{key}: settings.alternatives is hollow #{alts.inspect} — bare values or " \
                'version history are not alternatives (F-018)'
    end
  end

  Catalog::REFS.each do |field|
    Array(e[field]).each do |ref|
      next unless ref.is_a?(String) && ref.match?(Catalog::KEY)
      errors << "#{key}: `#{field}` names #{ref}, which is not an entry" unless keys.include?(ref)
    end
  end

  if e.key?('priority') && e['priority'].to_i.zero?
    notes = e['notes'].to_s
    if notes.match?(/single (paper|source|citation)|read via summary|S1-5/i)
      warnings << "#{key}: priority-0 and read from a single source — read the primary (S1)"
    end
  end
end

aliases.each do |old, k|
  errors << "catalog_aliases.json: #{old} -> #{k}, which is not an entry" unless keys.include?(k)
end

by_first = Hash.new(0)
entries.each { |e| by_first[Catalog.first_field(e)] += 1 }
puts "catalog: #{entries.size} entries  |  " +
     Catalog::FIRST.map { |f| "#{f}=#{by_first[f]}" }.join('  ') +
     "  |  #{aliases.size} aliases"
unless external.empty?
  puts "\nEXTERNAL (#{external.size}): checked in the repository that holds them"
  external.each { |x| puts "  - #{x}" }
end
unless warnings.empty?
  puts "\nWARNINGS (#{warnings.size})"
  warnings.each { |w| puts "  ! #{w}" }
end
if errors.empty?
  puts "\nOK — every key recomputes and every reference resolves."
  exit 0
end
puts "\nERRORS (#{errors.size})"
errors.each { |x| puts "  x #{x}" }
exit(ARGV.include?('--strict') ? 1 : 0)
