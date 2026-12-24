# RESEARCH-PROTOCOL.md — How To Research This Correctly

> **This file is how not to get fooled.**
>
> `ONTOLOGY.md` is the frame. `AGENTS.md` tells you where things are. `PRIMER.md` tells you what is
> built. **This file is method**: the technique for doing research in a domain where the obvious
> reading of the literature is reliably the wrong one.
>
> Read it before searching. It is short, and it will keep you from closing a line of work that was
> never closed.

---

## 0. The one-paragraph version

**Results that appear to close this question usually leave it open**, and the reason is mechanical
rather than mysterious: impossibility results have scope conditions, and the scope is what gets
dropped in transmission. A theorem about microscopic compositionality gets read as a verdict on
emergence. A theorem requiring convexity gets read as a verdict on repair. A theorem about
Turing-expressive systems gets applied to a total language. **In every documented case here, the
counter-evidence was one search away and the line of work was still open.** The rules below make
that check automatic instead of leaving it to judgment, because the judgment call is the part that
slips, and it slips while producing confident, rigorous-sounding output.

---

## 1. The record behind it

The project owner has worked on this since 2015 and reports the same pattern for over a decade,
across human and machine collaborators alike: **research turns up that appears to close the
question, and it takes sustained pushback to discover that it left the question open.**

Seven cases from a single session, with what each one supported:

| Finding | Read as | What it supports |
|---|---|---|
| Zadrozny: bare compositionality is vacuous | "UL can only be a bootstrapping protocol" | A microscopic-level result; silent on coarse-grained emergence |
| Chomsky's UG is nativist | "Cede the term" | Christiansen & Chater's non-nativist account was already mainstream |
| Evans & Levinson: few universals | "Counter-evidence" | **A prediction of the framework** |
| Metric projection needs convexity | "Set the repair operator aside" | An artifact of choosing metric projection; AGM needs no metric |
| ISO pictograms need training to reach the comprehension criterion | "Resemblance does not bootstrap" | Generalized from referential to structural meaning |
| Music-notation reform did not spread | "Design insufficient for adoption" | A near-maximal incumbent case |
| Central questions open | "Need experiments" | **The objects were mathematical; proof was available** |

**In every case the counter-evidence was findable with one search.** Christiansen & Chater is in
*Behavioral and Brain Sciences*. AGM is textbook belief revision. Landau theory is undergraduate
physics.

**The point is not these seven cases. Two of them were corrected mid-session (F-012a, F-013a) and
five more followed.** Patching instances leaves the generator running. That is why this file
specifies rules rather than lessons.

---

## 2. Trap signatures: recognize it while it is happening

**This is the most useful section. Learn these.**

| # | You are about to… | Stop and… |
|---|---|---|
| **T1** | write *"however, this is limited by…"* or *"unfortunately, X shows…"* | **run one search against X.** "Criticisms of X." "Scope of X." "X superseded." |
| **T2** | cite a result that settles the question | **state its scope conditions.** If you can't, you have read a summary of it, not it |
| **T3** | report a domain as blocked | **check what actually stopped.** Was it the domain, or the specific formalization you chose? |
| **T4** | conclude, and the conclusion closes the investigation | **notice the pull.** Closing conclusions are terminal and feel like finished deliverables. Open ones make more work. That asymmetry is not about truth |
| **T5** | file something as needing an experiment | **check whether the objects are mathematical.** If they are, find the theorem instead |
| **T6** | accept a finding that closes project work | **ask what scrutiny you gave the last finding that advanced it.** Symmetry, or it's bias |
| **T7** | stop searching because you have a coherent story | **notice that a coherent story arrives early** and is usually your first framing |
| **T8** | apply an impossibility result | **check that the target is inside its scope.** Rice needs Turing-expressiveness. Convexity is metric-only |
| **T9** | cite a theorem for a conclusion | **check that the theorem reaches the conclusion.** A sound theorem can carry an unsound reading: Zadrozny shows an encoding exists, *not* that compositionality is substantively empty. The gap was a condition his construction quietly drops |
| **T12** | introduce a classification and sort things by it | **a classification is a statement to check.** State what would show an object does *not* fit, *before* sorting. A framework introduced and applied in one motion has never been checked, and a framing determines what every later statement means |
| **T11** | contrast two results as though they were arms of one experiment | **check whether any study actually compared them.** Different papers, tasks, scales and setups do not form a controlled comparison. "X succeeds where Y does not" needs one study varying X and Y; otherwise it is your inference, not a finding |
| **T10** | accept a finding of absence | **ask what was measured.** A theorem states its scope; an absence finding does not: its scope *is* its operationalization |

**The master signature: your output sounds rigorous and it ends the conversation.** That
combination is the alarm.

---

## 3. Discipline for findings that close a line of work (R1–R9)

Full text: `research/method/negative-results.md`. **Normative.**

- **R1: Adversarial search on every closing finding.** Before recording any finding that closes a
  line of work, run **at least one** search in the opposite direction. Not "when warranted": that
  judgment is the compromised one. Cost: seconds. Would have caught **4 of the 8**.
  - **The opposite of a graveyard is a survivor.** `045` surveyed why ontology projects stop and
    derived a design rule from the causes of stopping alone. The opposite-direction query, *which
    ones kept going?*, was not run. Two volleys later a primary read found the **Gene Ontology**:
    sixty monthly releases, monotonous growth, no decay, **manually curated throughout.** The
    survivor overturned the rule. **A graveyard holds only the projects that stopped: its record
    shows what ends them, and only the survivors show what sustains them.**
  - **The opposite of an obstruction is a workaround.** `047` recorded that universality needs a
    tuning parameter and we have none. One query returns **self-organized criticality**: criticality
    reached *without* tuning, a 1987 result. **The conclusion was published before the search.**
  - **This clause was briefly written as a separate rule, S13.** R1 already required it, so it was
    folded back deliberately: **a thirty-fourth rule makes the checklist longer and less likely to
    be run, which is how seventeen rules went unrun at once.** See `048`.
- **R2: A closing finding is cited with its scope.** Record the conditions under which it holds;
  citing it requires showing the target is inside them. **No scope, no citation.**
- **R3: Set aside formalizations, never the question.** `metric-projection-repair` is set aside,
  not `repair-determinism`. A question closes only when *every known* formalization of it has been
  worked through, stated explicitly.
- **R4: Every closing records a revival condition.** What would have to be true for it to come
  back? **Written at the time of closing.** The worked example: the repair operator's revival
  condition ("any non-metric formalization of minimal change") was met by a 1991 theorem, but
  because nobody wrote it down, the question sat closed and was recovered by accident.
- **R5: Symmetric burden.** A finding that closes work meets the same evidentiary bar as one that
  advances it, and goes into the register the same way.
- **R6: State the steelman before closing.** What would have to be true for the positive to stand?
  If you can't articulate it, you don't understand the statement well enough to close it.
- **R9: A framing is a statement. Write it into the register as an entry.** Load-bearing statements
  left in a `notes:` field are never checked against evidence or tested, and a *framing* silently determines
  what every entry under it means. **"UWS is kind A" sat in a notes field and contradicted eleven
  notes of derivation.** See F-027.
- **R8: Check your own proposals adversarially, not only inherited ones.** A test you designed is a
  statement about what that test would show, and carries the same hazards. **The Euclid/Aristotle
  dependency test was promoted for a dozen turns as "cheap and decisive" and was ill-posed; one
  query showed it.** R1 governed findings from the literature; nothing governed the project's own.
  See F-020.
- **R7: Apply every new rule retroactively before applying it forward.** A rule that governs only
  new work grandfathers in the foundational decisions, which predate the discipline and carry the
  most downstream leverage. **Zadrozny was the most load-bearing closing finding in this project and
  never received the adversarial search R1 asks for, because R1 was written after it.** One query
  reopened it. See F-019.

---

## 4. Source-independence protocol (S1–S12)

Full text: `research/method/source-independence.md`. **Normative.**

**Premise-free framing:** literature corruption is documented at scales nobody disputes: industry
funding effects, trial suppression, publication bias, citation cartels, the replication crisis.
**These rules are good practice under a sound literature and load-bearing under a corrupted one**,
so you never have to settle how bad it is to act on them.

- **S1: Rank evidence by verifiability, not citation weight.**
  **(1)** proof you can check yourself → **(2)** primary source read directly → **(3)** convergence
  across non-contacting traditions → **(4)** reproduction you ran → **(5)** single citation via
  summary. **Nothing foundational rests on (5).** **And quotation marks are rank-(2) punctuation:**
  reserve them for text read in a rendered primary. A search summary's "quote" is a model's
  paraphrase wearing quotation marks: paraphrase it and tag the rank instead. *(Added with F-033's
  process review: the register stayed more exact than the prose, because prose invents precision.)*
- **S2: Preregister expectations before searching.** Write what you expect and what would change
  the plan. **Literature-pull is only visible against a recorded prior.**
- **S3: Independently rederive load-bearing closing findings.** A planted or misread impossibility
  result closes a field cheaply; it is also the cheapest thing to check, since impossibility results
  carry inspectable proofs.
- **S4: Foundational statements look for corroboration across traditions that never met.** Euclid,
  Aristotle, Vaiśeṣika, Pāṇini, the Mohist canon. No common editor, no shared incentive.
- **S5: Log conspicuous absences as a work queue, never as evidence.** Unrun experiments are
  overwhelmingly explained by "nobody cared." **Log it, then run it yourself.**
- **S6: Build over cite.** A working artifact is evidence that stands whatever the literature later
  says.
- **S8: Read one primary before registering a priority-0 entry.** Four primary reads in ~40
  searches, and **all four materially changed an entry.** A summary finds a source; it never carries
  one.
- **S9: Synonym sweep before concluding novelty or absence.** One object, many vocabularies:
  *rotation system · combinatorial map · ribbon graph · fat graph · dessin d'enfant · **DCEL***. We
  found the second-to-last by accident thirty notes late, and the last only by running the sweep
  deliberately. **Search three vocabularies before stating that something is absent or ours.**
- **S12: Every technical term you have already written is a search term you owe.** *"half-edge"*
  sat in our own module doc comment for sixteen notes while the DCEL literature, which had already
  solved our disconnected-components problem **two different ways**, went unread. **S9 fires when you
  make a novelty statement; S12 fires the moment a term enters the repo.** Grep your own source for
  vocabulary before searching the world for it: the cheapest query you will ever run is the one
  whose keyword you typed yourself.
- **S10: Prior-attempts survey, at the start.** Find who tried and why they stopped, *before*
  building. The Leibniz/Wilkins/Solresol/Blissymbolics survey was the most informative crawl about
  UWS's prospects and it ran at note 37 of 43. **A field's graveyard is better documented than its
  frontier.** **Then run R1's survivor clause on it**: that survey has not had one yet, and `037`
  already half-records a survivor it did not pursue.
- **S11: Scope before cite.** One query on a source's own reach *before* using it as evidence. AMR
  was cited as universality evidence twice, the second time after the repo had recorded it as
  English-only.
- **S7: Keep the corruption hypothesis testable and instrumented.** Log, per closing finding,
  whether counter-evidence was easy or hard to find. **A hypothesis that explains away every
  disconfirmation is structurally identical to the pattern this project already documented** (a
  score driven 32%→100% by patching theory after each disconfirmation).

---

## 5. Empirical evidence: the asymmetry, and the guard on it

**A theorem carries its scope in its statement. An absence finding does not.** *"We looked and did
not find it"* is only as strong as the match between the measurement and the phenomenon's level,
and the choice of measurement encodes a theory. Measured at the wrong level, the absence is an
artifact of the instrument, reported as a fact about the world.

**Three of the seven documented cases in §1 are exactly this**, which is why it earns a rule:

| Absence finding | What it measured | What was needed |
|---|---|---|
| Evans & Levinson: few universals | **surface** features across languages | coarse-grained invariants |
| ISO pictogram comprehension | **referential** resemblance | structural resemblance |
| Music-notation reform | displacing an **entrenched incumbent** | creation in an unserved niche |

So: **for existence statements about structure, proof is decisive and empirical absences are
weak.** For **membership** questions (does this real system instantiate the structure?), empirical
evidence is *necessary* and proof does not decide them.

### The guard: read this before using the rule

**This rule never discounts inconvenient data, and stated one-sidedly it would be used that way.**
The pattern on the other side is this project's older and better-documented one: a completeness
score driven 32% → 100% by explaining away each disconfirmation.

| Kind of evidence | Weight |
|---|---|
| Empirical **absence** offered against an existence statement | Check the operationalization first (T10) |
| Empirical **positive** finding | **Full weight.** No operationalization escape |
| Data that came out against **our own** stated prediction | **Full weight, no exceptions.** `FAILURES.md` keeps it as data with its numbers |

**Test for even-handed use:** if the operationalization objection is one you would *not* have
raised had the result gone your way, you are rationalizing rather than applying T10. Every use of
T10 names the specific level mismatch, in advance of knowing the result's direction where possible.

---

## 6. The anchor principle: why proof is the centre of gravity

Two problems in this project turn out to be one problem:

- **Semantic drift** can't be measured against a maintained baseline, because the baseline drifts
  too. *(The kilogram's defining artifact lost ~50 µg over a century; the SI fixed Planck's constant
  by definition instead.)*
- **Truth** can't be measured against literature consensus, because consensus can drift or be
  pushed.

> **Anchor to what you can check yourself.**

**A theorem does not care who funded it.** Gentzen's consistency proof checks line by line without
trusting Gentzen, the journal, the institution or the century. Mathematics is the evidence whose
*source* drops out, because *checking* it is available to anyone who does the work.

**Consequence for how you work here: when a question's objects are mathematical, the burden is to
find the theorem, not to design a study.** This is both the more rigorous route and the
corruption-immune one.

---

## 7. Two-minute checklist

Before recording any finding that closes a line of work:

- [ ] **R1** Ran ≥1 adversarial search against it
- [ ] **R2** Wrote its scope conditions
- [ ] **R3** Named what stopped: the question, or one formalization of it?
- [ ] **R4** Wrote a revival condition
- [ ] **R6** Stated the steelman
- [ ] **R8** If this is my own proposal: searched against it too
- [ ] **T11** If contrasting two results: did one study actually compare them?
- [ ] **T12** If classifying: stated what would show the object doesn't fit?
- [ ] **R9** If this is a framing: written into the register as an entry, not left in a notes field?
- [ ] **S8** If priority-0: read one primary, not a summary
- [ ] **S9** If stating absence or novelty: searched three vocabularies
- [ ] **S11** If citing a source: checked its stated scope first
- [ ] Ran `ruby tools/check.rb --strict`
- [ ] **T5** Checked whether the objects are mathematical
- [ ] **T6** Gave it the same scrutiny as the last positive finding
- [ ] **T9** Checked the theorem reaches the conclusion, not just something adjacent
- [ ] **T10** If it is an absence finding: named the operationalization, and would have raised the
      objection regardless of direction
- [ ] **S7** Logged whether counter-evidence was easy or hard to find

Eighteen boxes. If you can't tick them, the finding is not finished.

---

## 8. What the protocol leaves to people

**The protocol's own reach:**

- **R1 and R6 are not machine-checkable.** They are process, and the compromised faculty is the one
  that would audit them. **The human collaborator spot-checks**: pick any closing finding in the
  repo, ask what adversarial search ran against it and what its revival condition is. Two
  unanswerable questions means the rule was not followed.
- **The research TCB never reaches zero.** You cannot rederive everything. Make what you trust
  small, explicit and mathematical.
- **Evidence of ranks 1 and 2 (S1) is slow.** Apply the full protocol to *load-bearing* statements,
  or it consumes the project.
- **Proof does not answer empirical questions.** Whether any real system instantiates a structure is
  contingent. S6 is the route there.
- **The protocol corrects asymmetric scrutiny, not scrutiny.** Statements that advance the project
  still need evidence and still go into `catalog.yaml`, and `FAILURES.md` keeps every result as it
  came out precisely because the *opposite* bias, patching results into successes, is this
  project's older and better-documented pattern. **Both directions are motivated reasoning. The
  protocol restores symmetry; it does not pick a side.**

---

## 9. Enforcement

- `catalog.yaml` asks every entry kept as a result of an earlier form for `holds_for`, `earlier_form`,
  `returns_if` and `result` (R3/R4/R5); `tools/check-catalog.rb` reads them.
- `FAILURES.md` is appended to and never rescored. F-012a, F-013a, F-014, F-015, F-016 and F-017 are
  the record behind this file. Read them; they are the primary source for §1.
- **The meta-rule:** when a correction is written twice for the same pattern, stop patching
  instances and fix the generator. **Two of one shape is the signal.**
