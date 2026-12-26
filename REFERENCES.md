# References

The outside works this repository builds on, one entry each: the authors, the title, the year, the
venue, a link, and one line on where the work meets the work here. An outside result is given in its
authors' words or as they state it. Each entry was written after the work was read; the works named
in the documents that have no entry yet are listed at the end, as the next entries to write.
`CITATION.cff` carries the same works in its `references` block.

## Keys and content addressing

- **National Institute of Standards and Technology** (2015). *Secure Hash Standard (SHS)*, FIPS PUB
  180-4. Federal Information Processing Standards. <https://doi.org/10.6028/NIST.FIPS.180-4>. The
  standard specifies the SHA-2 family, SHA-256 among them. Every block of every key, every concept key
  and every checksum here is SHA-256 (`fluency/KEYS.md`).
- **Heller, Stephen R., Alan McNaught, Igor Pletnev, Stephen Stein and Dmitrii Tchekhovskoi** (2015).
  InChI, the IUPAC International Chemical Identifier. *Journal of Cheminformatics* 7, article 23.
  <https://doi.org/10.1186/s13321-015-0068-4> (CC BY 4.0). In the authors' words, "a goal of InChIKey
  is to partially preserve the hierarchical layered structure of the parent InChI", and "the first
  InChIKey block is always the same for the same molecular skeleton". `ONTOLOGY.md` sets the key's
  blocks, layered by grain so that a prefix is a category path, beside this.
- **The IPFS project**. Content addressing and CIDs (IPFS Docs), and Kubo v0.43.2 (2026).
  <https://docs.ipfs.tech/concepts/content-addressing/> (Kubo under MIT or Apache-2.0). "A content
  identifier, or CID, is a label used to point to material in IPFS", based on the content's
  cryptographic hash. Each release's content address is computed offline with Kubo and recorded
  (`RELEASING.md`).
- **Software Heritage**. Save Code Now, and SoftWare Hash IDentifiers (SWHID), read 23 December 2026.
  <https://archive.softwareheritage.org/save/>. "SWHIDs are intrinsic identifiers that are intimately
  bound to the designated object." The repository is archived there on each release day
  (`RELEASING.md`).

## Geometry and topology the definitions meet

- **Klein, Felix** (1872). *Vergleichende Betrachtungen über neuere geometrische Forschungen* (the
  Erlangen programme). Erlangen: A. Deichert. English translation by M. W. Haskell (1893); LaTeX
  transcription arXiv:0807.3161, <https://arxiv.org/abs/0807.3161>. Geometry as the study of what a
  chosen group of transformations leaves unchanged. The grains of sameness (the same up to turning, up
  to mirroring, up to scale) are read the same way, and the ontology's primitive table names what a
  turn and a mirror leave unchanged in each primitive.
- **Jordan, Camille** (1887). *Cours d'analyse de l'École polytechnique*; and **Veblen, Oswald**
  (1905). Theory on plane curves in non-metrical analysis situs. *Transactions of the American
  Mathematical Society* 6(1). The Jordan curve theorem: a closed run separates the plane into an inside
  and an outside. The ontology's first meaning row (a closed run produces inside and outside) and
  corpus entry `005-containment` meet it.
- **Tammes, Pieter Merkus Lambertus** (1930). The problem of placing N points on the sphere so that the
  smallest distance between two of them is as large as possible, posed in his dissertation on the
  places of exit on pollen grains; N = 6 (the octahedron) and N = 12 (the icosahedron) settled by László
  Fejes Tóth (1943). Read through <https://en.wikipedia.org/wiki/Tammes_problem>.
  `verify/octonions-tammes-icosians/` computes the six-point and twelve-point configurations.

## Interaction nets, the model the engine runs

- **Lafont, Yves** (1990). Interaction Nets. *Proceedings of the 17th ACM Symposium on Principles of
  Programming Languages* (POPL), pp. 95–108. <https://doi.org/10.1145/96709.96718>. Agents with one
  principal port, rewriting only on active pairs, and strong confluence. `ul-forge/crates/ul-core/src/engine.rs`
  and `spec/engine-core.md` run this model.
- **Lafont, Yves** (1997). Interaction Combinators. *Information and Computation* 137(1), pp. 69–101.
  <https://doi.org/10.1006/inco.1997.2643>. Three kinds of agent and six rules, into which any
  interaction system translates. The engine's tests register the combinators and reduce nets of them.
- **Gay, Simon J.** (1991). *Interaction Nets*. Diploma in Computer Science dissertation, University of
  Cambridge. The unary arithmetic (`Z`, `S`, `Add`) the engine's tests run, and "two agents can only
  interact if they are connected by their principal ports".
- **van Oostrom, Vincent and Yoshihito Toyama** (2016). Normalisation by Random Descent. *1st
  International Conference on Formal Structures for Computation and Deduction* (FSCD), LIPIcs 52.
  <https://doi.org/10.4230/LIPIcs.FSCD.2016.32>. With the one-step diamond every maximal reduction has
  the same length, which the engine's test of reduction length under any order reads.

## A comparison study beside the work

- **Huh, Minyoung, Brian Cheung, Tongzhou Wang and Phillip Isola** (2024). Position: The Platonic
  Representation Hypothesis. *Proceedings of the 41st International Conference on Machine Learning*
  (ICML), PMLR 235. <https://proceedings.mlr.press/v235/huh24a.html>; arXiv:2405.07987. The authors
  argue that representations in deep networks are converging across architectures, objectives, data
  and modalities toward a shared statistical model of reality. `WHAT-UL-ENABLES.md` names it, and the
  ontology places what learned models share as a reading, checked against the construction.

## Citing and releasing

- **Druskat, Stephan, Jurriaan H. Spaaks, Neil Chue Hong, Robert Haines, James Baker, Spencer Bliven,
  Egon Willighagen, David Pérez-Suárez and Olexandr Konovalov** (2021). Citation File Format 1.2.0.
  <https://citation-file-format.github.io/> (CC BY 4.0). The format of `CITATION.cff`.
- **The OpenSSH developers** (2026). ssh-keygen(1), with its `-Y sign` and `-Y verify` signatures and the
  allowed signers file. <https://man.openbsd.org/ssh-keygen>. The release's signature over
  `SHA256SUMS` (`SECURITY.md`).
- **Josefsson, Simon and Ilari Liusvaara** (2017). *Edwards-Curve Digital Signature Algorithm (EdDSA)*,
  RFC 8032. <https://www.rfc-editor.org/rfc/rfc8032>. Ed25519, the scheme of that signature.
- **Denis, Frank** (2026). Minisign 2.0.1. <https://jedisct1.github.io/minisign/> (ISC). Version 2
  signs with SLH-DSA by default, which its page says is "expected to remain secure even if large
  quantum computers are built". The second signature `tools/ul_release_verify.py` checks; 2.0.0
  carries the Ed25519 signature alone, and a later version carries this one.
- **National Institute of Standards and Technology** (2024). *Stateless Hash-Based Digital Signature
  Standard*, FIPS 205. <https://doi.org/10.6028/NIST.FIPS.205>. SLH-DSA, built on SPHINCS+ (Bernstein,
  Hülsing, Kölbl, Niederhagen, Rijneveld and Schwabe, ACM CCS 2019). It rests on SHA-256 alone, the hash
  every key here already uses.

## Next entries

The documents also name these works, and each gets its entry once it is read: Edmonds (rotation
systems), the doubly connected edge list (Muller and Preparata), Plump (confluence of graph
rewriting), Knuth and Bendix, Chentsov and the Fisher–Rao metric, the icosians, Sowa (Conceptual
Graphs), Peirce (existential graphs), Shin (whose diagrams reach monadic predicate logic, with no
polyadic relations: research register F2-c), Montague, Zadrozny, Leibniz, Wilkins, Blissymbolics,
Solresol, Dutil and Dumas (Cosmic Call), and the MCP and Agent Skills specifications. Works that may
be read and added: Freudenthal's Lincos (1960), Minsky on communication with other minds (1985),
DeVito and Oehrle's language from shared science (1990), and Vakoch's work on messages to other minds.
