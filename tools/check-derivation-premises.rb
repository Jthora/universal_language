#!/usr/bin/env ruby
# encoding: utf-8
# check-derivation-premises.rb — reads the imported register (uws/register/derivation-register.json)
# against itself, in the form of ONTOLOGY.md.
#
# Each entry lists the entries it builds on in `uses` (keys), carries its own chosen setting in
# `settings`, and lists in `settings_inherited_from` every entry in its uses-chain that carries a
# chosen setting or a next construction. That list is written by the export; this check recomputes
# it from `uses` and refuses a register where the two differ, so what an entry rests on is always
# read off the entry itself. The entries it names without building on them (a different
# construction set beside it, a later entry that takes up its work) stand in `names`; two entries
# may name each other, so `names` is not followed.
#
# CHECKS
#   1. every key in `uses`, `settings_inherited_from` and `names` is an entry
#   2. `settings_inherited_from` equals the recomputed set
#   3. the uses graph has no cycle
#   4. coverage: entries whose prose names another entry's key that neither `uses` nor `names`
#      lists. Only an entry's key can stand in either (check 1), so a key named in prose that is
#      not an entry (a primitive's definition key, an ontology concept key) is not counted.
#
#   ruby tools/check-derivation-premises.rb            # report
#   ruby tools/check-derivation-premises.rb --strict   # exit 1 on violations

require 'json'
require 'set'

ROOT = File.expand_path('..', __dir__)
Dir.chdir(ROOT)

REGISTER = 'uws/register/derivation-register.json'
unless File.exist?(REGISTER)
  puts "SKIP — #{REGISTER} not present."
  exit 0
end

doc     = JSON.parse(File.read(REGISTER, encoding: 'UTF-8'))
entries = doc['entries'] or abort "#{REGISTER}: no `entries` key"
keys    = entries.keys
KEY     = /1\.0-[256789CDJKLNPTVX]{8}-[256789CDJKLNPTVX]{8}/

carries = keys.select do |k|
  e = entries[k]
  !(e['settings'] || {}).empty? || (e.key?('next_construction') && !e.key?('construction'))
end.to_set

def reach(k, entries, seen)
  out = Set.new
  Array(entries.dig(k, 'uses')).each do |u|
    next if seen.include?(u) || !entries.key?(u)
    out << u
    out.merge(reach(u, entries, seen | [u]))
  end
  out
end

problems = []
keys.each do |k|
  e = entries[k]
  (Array(e['uses']) + Array(e['settings_inherited_from']) + Array(e['names'])).each do |u|
    problems << "#{k}: names #{u}, which is not an entry" unless entries.key?(u)
  end
  want = reach(k, entries, Set[k]).select { |u| carries.include?(u) }.sort
  have = Array(e['settings_inherited_from']).sort
  problems << "#{k}: settings_inherited_from is #{have.inspect}, the uses-chain gives #{want.inspect}" if want != have
end

cycles = keys.select { |k| reach(k, entries, Set.new).include?(k) }

unlisted = 0
keys.each do |k|
  e = entries[k]
  prose = e.reject { |f, _| %w[uses settings_inherited_from names].include?(f) }.values.map(&:to_s).join(' ')
  named = prose.scan(KEY).uniq.select { |x| entries.key?(x) } - [k]
  unlisted += 1 unless (named - Array(e['uses']) - Array(e['settings_inherited_from']) - Array(e['names'])).empty?
end

linked = keys.count { |k| !Array(entries[k]['uses']).empty? }
edges  = keys.sum { |k| Array(entries[k]['uses']).size }
naming = keys.count { |k| !Array(entries[k]['names']).empty? }
puts "register: #{keys.size} entries; uses graph: #{linked} entries with uses, #{edges} edges; " \
     "#{naming} entries name others they do not build on; " \
     "#{carries.size} carry a chosen setting or a next construction"
if problems.empty? && cycles.empty?
  puts 'OK — every inherited setting is read off the uses-chain; no cycles.'
else
  problems.each { |p| puts "  x #{p}" }
  cycles.each { |c| puts "  x cycle through #{c}" }
end
puts "COVERAGE: #{unlisted} of #{keys.size} entries name, in prose, another entry's key that neither their " \
     "`uses` nor their `names` lists."

exit 1 if (!problems.empty? || !cycles.empty?) && ARGV.include?('--strict')
