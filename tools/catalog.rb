# encoding: utf-8
# catalog.rb — reads catalog.yaml, the form of ONTOLOGY.md, for the checkers in this folder.
#
# Every entry sits under a computed concept key: the key of its first field (produces, measured,
# predicted or chosen), computed the way tools/ul_keys.py concept_key computes it in ul_agent:
# NFKC, case-folded, whitespace runs collapsed, trailing . ; : dropped, SHA-256 of
# "concept\n" + that text, the first 16 hex digits written in the alphabet 256789CDJKLNPTVX.
# Old ids resolve through catalog_aliases.json, for link continuity only.

require 'yaml'
require 'json'
require 'digest'

module Catalog
  ALPHABET = '256789CDJKLNPTVX'.freeze
  FIRST    = %w[produces measured predicted chosen].freeze
  KEY      = /\A1\.0-[256789CDJKLNPTVX]{8}-[256789CDJKLNPTVX]{8}\z/
  # fields an entry names other entries in (by key)
  REFS     = %w[uses rebuilt_as rebuilds compare_with blocked_by bounded_by blocks
                holds_for_checked_against].freeze
  OLD      = %w[id tier status claim falsified_by superseded_by refutation_tier].freeze

  def self.entries(path = 'catalog.yaml')
    YAML.load_file(path).fetch('entries')
  end

  def self.aliases(path = 'catalog_aliases.json')
    File.exist?(path) ? JSON.parse(File.read(path, encoding: 'UTF-8')).fetch('aliases') : {}
  end

  def self.keys(path = 'catalog.yaml')
    entries(path).map { |e| e['key'] }
  end

  def self.canonical(text)
    t = text.to_s.unicode_normalize(:nfkc).downcase(:fold).gsub(/\s+/, ' ').strip
    t.sub(/[ .;:]+\z/, '')
  end

  def self.concept_key(text)
    h = Digest::SHA256.hexdigest("concept\n" + canonical(text))
    enc = lambda { |s| s.tr('0123456789abcdef', ALPHABET) }
    "1.0-#{enc.call(h[0, 8])}-#{enc.call(h[8, 8])}"
  end

  def self.first_field(e)
    FIRST.find { |f| e.key?(f) }
  end

  def self.text(e)
    f = first_field(e)
    f ? e[f].to_s : ''
  end

  # a key, from a key or an old id
  def self.resolve(ref, keys, aliases)
    return ref if keys.include?(ref)
    aliases[ref]
  end
end
