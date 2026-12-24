#!/usr/bin/env ruby
# encoding: utf-8
# check-index.rb — seed/INDEX.yaml is the machine-readable root map, and this makes it
# unable to lie (notes/054, F-031: prose does not execute).
#
# WHAT IT CHECKS
#   - every path named anywhere in the index exists in the tree
#   - every claim ID it cites exists in claims.yaml
#   - every stack-layer status is from the allowed set
#   - every phase carries a non-empty acceptance criterion
#
# USAGE
#   ruby tools/check-index.rb            # report
#   ruby tools/check-index.rb --strict   # exit 1 (CI mode)

require 'yaml'

ROOT = File.expand_path('..', __dir__)
Dir.chdir(ROOT)

ALLOWED_STATUS = %w[strong partial defined in-progress not-started].freeze

errors = []
index  = YAML.load_file('seed/INDEX.yaml')

# F-028's failure mode, textually: YAML keeps the last duplicate key and discards the rest
# silently — a parsed check cannot see what the parser already threw away. Recurred in this very
# file (notes/055): a phase block was inserted while the original remained. Scan raw text.
raw = File.read('seed/INDEX.yaml', encoding: 'UTF-8')
seen = Hash.new { |h, k| h[k] = Hash.new(0) }
parent = ['(top)']
raw.each_line do |line|
  next if line =~ /^\s*(#|$)/
  next unless (m = line.match(/^(\s*)([\w-]+):/))
  depth = m[1].length / 2
  parent = parent[0, depth] + [m[2]]
  seen[parent[0..-2].join('.')][m[2]] += 1
end
seen.each do |scope, keys|
  keys.select { |_, n| n > 1 }.each do |k, n|
    errors << "duplicate key `#{k}` (x#{n}) under #{scope} — YAML silently discards all but the last"
  end
end

claim_ids = File.read('catalog.yaml', encoding: 'UTF-8')
                .scan(/^\s+- key:\s*(1\.0-[256789CDJKLNPTVX-]+)\s*$/).flatten

check_path = lambda do |p, ctx|
  errors << "#{ctx}: path does not exist: #{p}" unless File.exist?(p)
end
check_claims = lambda do |ids, ctx|
  Array(ids).each do |cid|
    errors << "#{ctx}: entry not in catalog.yaml: #{cid}" unless claim_ids.include?(cid)
  end
end

# entry points + roots
(index['entry_points'] || {}).each { |k, p| check_path.call(p, "entry_points.#{k}") }
%w[catalog_root results_root].each { |k| check_path.call(index[k], k) if index[k] }
check_claims.call(index['program_entries'], 'program_entries')
check_claims.call(index['contract'], 'contract')

# the stack
(index['stack'] || {}).each do |layer, spec|
  (spec['paths'] || []).each { |p| check_path.call(p, "stack.#{layer}") }
  st = spec['stage']
  unless ALLOWED_STATUS.include?(st)
    errors << "stack.#{layer}: stage #{st.inspect} not in #{ALLOWED_STATUS.join('|')}"
  end
  check_claims.call(spec['entries'], "stack.#{layer}")
end

# the phases
(index['phases'] || {}).each do |phase, spec|
  st = spec['stage']
  unless ALLOWED_STATUS.include?(st)
    errors << "phases.#{phase}: stage #{st.inspect} not in #{ALLOWED_STATUS.join('|')}"
  end
  if spec['acceptance'].to_s.strip.empty?
    errors << "phases.#{phase}: no acceptance criterion — a phase without one cannot close"
  end
end

layers = (index['stack'] || {}).size
phases = (index['phases'] || {}).size
if errors.empty?
  puts "index: #{layers} layers, #{phases} phases, #{claim_ids.size} catalog entries visible"
  puts 'OK — the index matches the tree and the registry.'
  exit 0
else
  errors.each { |e| puts "  x #{e}" }
  puts "\nFIX: the index is the machine-readable truth; make it match the tree, or the tree match it."
  exit(ARGV.include?('--strict') ? 1 : 0)
end
