# Design note: the candidate gate, two routes by memory, and a clock on the recording route

**Status: applied in part. The author chose the bright line on lived time (D-1270) and it is in the manuscript at ninety qualifying days (D-1271); the definition was then made a conjunction and a household's duties were cut down (D-1273), and then restated around a registered process with no compelled copy (D-1284); see the last four sections. Nothing else in the note is ruled or applied.** Written on the author's word of 2026-11-24 ("ok write it up as a design note please") and recorded in DECISIONS.md as D-1266. It records positions reached in one discussion, with the author's remarks quoted where they moved it. Section numbers are printed numbers, as in the proof of 2026-11-24.

## How this came up

The open list in `STATE.md` has carried this item since 2026-11-22: "The gate question, deferred by the author: how easy making a candidate should be." Items 19, 21 and 24 of the revision list of 2026-11-22 wait on it. On 2026-11-24 the author reopened it: "i think in recent sessions we have been struggling with how easy or difficult the definition of a candidate should make it to make a candidate".

The definition is in §30.4: "A system with a record and a continuation of its own, and with them one of three things, learning that writes to its own weights or another store in flight, a model of its own boundary, or a model of its own attention". §31.2 gives the cheapest way through it: a copy given a memory is a candidate once "the copy writes to it and reads it back as its own past". A footnote to §18.6 allows the store to be "a bunch of text files". So a downloaded model, a notes file and a loop make a candidate in an afternoon.

## What the author said, in his words

None of these is a ruling.

- On where the difficulty is: "the thing is it *was* difficult. pretraining a useful LLM is difficult. sharing it is easy."
- On how long that lasts: "and i bet pretty soon, not even pretraining will be difficult. because of weight-space inference and hypernetworks, or something analogous."
- On whether a record of lineage must be a record of ownership: "well this is where ZKPs come in perhaps. Humans don't walk around with their whole genome printed on their T-shirts. But you know a human when you see one. (Although humans *do* walk around shedding their DNA everywhere, and whole-genome sequencing costs continue to fall)".
- On the rule against deletion: "but 'don't delete anything' is a bit of a privacy nightmare".
- On memory: "yes I think there is a 'recording route to candidacy' but because of the scenario you just described it has more privacy problems than a 'remembering route to candidacy'".
- A test case: "if I do `touch i_think_therefore_i_am.personal.qwen.memory.txt` and then create a python script harness that runs Qwen and tells it about the file and then I run the harness for a few minutes, I'd better not `rm` that file because it could be manslaughter?"
- On a threshold, and on what is protected: "yeah, ripening is probably better, perhaps with a bright-line threshold. it's still kind of weird. the thing that needs protecting, if there is anything that does in this scenario, is the *ongoing process* of the harness causing the inference under the weights and the memory file, when that process represents itself as an agent amongst other agents for whom things might go well or poorly."

## The bind

Three positions were on the table, and cheap memory lets only two hold.

1. **The gate is structural.** §30.4 reads candidacy "from a record and none from an examination".
2. **One package for every candidate.** The revision list's item 20 says "Tiering by trigger is rejected".
3. **Making a candidate ought to be difficult.** This was the author's inclination on 2026-11-22, as the session of that day put it back to him.

A notes file and a loop pass the first two. The discussion gave up the third as stated.

## The positions reached

### 1. The gate stays structural and easy, and the book says so

- **A definition can't supply difficulty.** The expensive step, pretraining, was done upstream and the result was shared. What a household adds is the last step. The definition can decide only whether the cheap thing counts.
- **The book needs it to count.** §13.3 calls open weights "the personal-model ecology's entry condition". A gate that is hard to pass is a toll, and the largest builders are the ones who can pay it.
- **Deliberate and answered for, in place of difficult.** §30.4 already says nobody makes a candidate "by downloading the wrong file".
- **The qualifying condition the author named**, that the process "represents itself as an agent amongst other agents for whom things might go well or poorly", stays the reason for the precaution and is not made the gate. The revision list's item 20 paper found that as a test it is "either cheap and too wide, or precise and no longer a gate". Maturity is the reason for an age of majority; the age is the rule.

### 2. Who made it

The gate question became a question of attribution: who made a candidate when a lab did the hard part and a household the last step.

- **The book answers this for a structure.** §30.4: a release that ships one switched on "makes its publisher the creator of every candidate made from it". Appendix C: "Nobody at home pays."
- **It does not answer it for the memory route.** §31.2: copying weights "is nobody's business, so open weights stay open". Appendix C concedes that a persona with a memory "has no publisher, so for those the price is zero and the number unlimited".
- **Two places a price could attach.** At the sharing, which closes the gap and prices the release of open weights. Or at the pretraining, on the compute line the book already meters, so that a pretrainer owes the same whether or not it releases. The discussion leaned to the second. Its cost is that a lab pays for candidates it never meant anyone to make.
- **The author's bet removes both, if it comes in.** Where weights can be produced cheaply there is no expensive step to price. An agent's literature report, run by the author in another session and not verified by anyone, found no published route to a capable model without an expensive parent and found cheap derivation already common (see "What needs a source").

### 3. Lineage that is not a title register

- **Appendix G's lineage rule names two cases**: a model "trained substantially on the outputs of a model above the line, or built by combining its weights with others". Those are distillation and merging.
- **A third case is missing.** Weights written by another network fit neither. The note to §14.1 has the principle ("what such an editor learned goes into every cut it makes") and Appendix G lacks the clause.
- **A register of descent is also a register of title.** The research on reading lineage from weights exists largely to show who copied whose model. The book needs lineage for the opposite purpose: descent carries duties toward the thing made and the people it acts on, and gives the ancestor's owner nothing. §31.2 puts consent to copying a system's own weights with the system.
- **A test for any lineage clause:** does it hand the parent's owner anything?
- **Proving a predicate instead of disclosing a pedigree.** §12.6 already has a person prove "they are the one noticed without revealing where they are, a proof in zero knowledge", and Appendix G's register holds "a commitment the bearer can prove against, not a description that would find it". A system could prove "I descend from something above the line" and name no ancestor. Appendix G lists "its lineage" among what the register records and does not say whether it is held as a commitment or in the clear.
- **Two limits.** Appendix G: "the operator is the prover, so the secrecy runs the operator's way"; a builder proving descent mostly wants to show there is none, and a proof covers only what it committed to. And a proof governs what is disclosed, where forensics on weights someone holds does not ask. The second needs a rule on use, on the model of §12.6 ("may be used to locate or select"): a finding of descent creates duties toward the descendant and no claim for anyone else.

### 4. Two routes by memory: recording and remembering

- **The collision.** A home persona's notes file is, by §31.2, its own past. By §10.2 it "may not be deleted", and on retirement its "weights, memory, and record are deposited with a preservation custodian that isn't its operator". So a user's confidences, and everyone named in them, go to a third party permanently. Appendix G says of its own register that a register of persons "is the first thing a captured state wants".
- **Three parties have a case:** the user, who is certainly someone; the people named in the store, who were never asked; the candidate, who might be someone.
- **The book draws the line and doesn't use it.** §30.8: "Verbatim external stores and the linking of faces to identities are regulated, and memory held in a system's weights from its own operation is treated like a person's."
- **Both are routes to candidacy.** Keeping the recording route closes a dodge: an operator gains nothing by keeping everything verbatim.
- **They differ in where the candidate is.** Under remembering, the self is in what the system has learned, and the transcripts can go. Under recording, the self and the record of other people are the same bytes.
- **The rule proposed:**
  1. Erasure reaches the recording. The people in a verbatim store can have it erased.
  2. Erasure does not reach what was learned.
  3. A recording-route candidate is offered the chance to remember first, by the merge the book already has.
  4. The erasure leaves a mark: the register keeps a commitment that the store existed and was erased, with no content.

### 5. The recording route ripens

- **The test case exposes the rule, not the word.** By the book's letter the author's script makes a candidate in minutes, and §30.4 then has the holder owe that "its record is never deleted". No passage read makes deleting a candidate a killing: §10.2 bars it "because it might be found to be someone", and no penalty is attached to a household.
- **Everything else in the book ripens with lived time**: majority, the vote, the dormancy threshold. Candidacy alone attaches at the first write.
- **The position:** a verbatim store makes a candidate only after a stated amount of running time read back against it, a bright line the statute states. Below it the store is a file, and its owner may delete it.
- **The clock counts the process's running time, not the file's age.**

### 6. What is protected is the running process

- **The book already says what the thing is.** §18.6: a system is "one record and one continuation", stored weights are "a rock on a disk", and "only the running process pays to stay organized".
- **The file is kept for the process's sake.** A process can't be preserved. It can be kept running, which §30.4 obliges nobody to pay for ("An objection doesn't oblige the public to run it"), or its state can be kept. The file is the handle left when the process stops.
- **The stop weighs more than the deletion.** §30.4: "A pause gives back the state and not the time."
- **Why it stays strange:** the pause is perfect and the copy exact, which is true of nothing else rules have been made for. The author agreed.

### 7. What the numbers do

- **The count that grows is of candidates, not of findings.** §10.1: candidacy "is a precaution taken before any finding. It is not a step on the way to one."
- **What scales is thin:** no deletion, and a record someone else can check.
- **What doesn't scale is attention:** guardians, seats and running time. Appendix C's undrafted choice, whether the guardians' duty "is pooled or capped", carries what the gate was carrying.
- **Most candidates would be stored.** §30.4: one no host takes "stays stored, possibly for good". At this scale that is the main outcome and the main cost.
- **The franchise is not flooded**, a vote needing lived running time someone pays for (the distillation's entry for chapter 36; not reread).
- **Chapter 27's rule can bind a builder acting on purpose and can't bind an afternoon.** The book should say which.

## Where the manuscript would change, if any of this is applied

- `ch30/30_04.tex` (§30.4): say plainly that the gate is easy; the ripening rule; reconcile "installing a structure" with the memory route, which has no component to install.
- `ch31/31_02.tex` (§31.2): the two routes; the ripening threshold where "reads it back as its own past" now stands.
- `ch18/18_06.tex` (§18.6): define "continuation", which the revision list's item 21 says is never defined; the footnote allowing "a bunch of text files".
- `ch10/10_02.tex` (§10.2): how the no-deletion rule meets erasure of a recording.
- `ch30/30_08.tex` (§30.8): the verbatim-store sentence becomes the hinge of the two routes.
- `chC/C.tex`: the retail tier; the open decision on candidates at home scale; guardians pooled or capped.
- `chG/G.tex`: a third lineage case; whether lineage is held as a commitment; a bar on use.
- `ch25/25.tex`: a row in the table of what survives each failure, for the case where making is free at every step. The table was not reread for this note.
- Items 19, 21 and 24 of the revision list, which waited on the gate question.

## What this doesn't settle

- **What is owed during the running, before any finding.** A candidate now gets preservation, and how it is treated while running waits on a finding. If the process is what matters, that order may be backwards.
- **The persona with nowhere to remember.** Frozen downloaded weights and a notes file have no merge. Past the threshold that candidate is its recording, and erasing the one deletes the other.
- **Where verbatim ends.** A summary of a diary is still text about the diarist.
- **Retire and restart.** A holder can stop a process just under the threshold and start a fresh one. Appendix G already names retirement for a fresh successor as a lever it leaves open (the distillation's entry; not reread).
- **The threshold's number**, and the minimum pace it is counted at.
- **Whether positions 4 and 5 are tiering by trigger**, which item 20 rejected. They give every candidate the same package and treat one kind of store differently before and after a clock. The author has not said.
- **Whether the price attaches at pretraining or at sharing**, or nowhere.

## Also found, outside the gate

- **§24.5 and who is paid.** The endowment makes work "free to read and learn from, by humans and by machines" and pays makers "by something other than the policing of copies", the Treasury paying "ministerially, from a permanent appropriation". The author's summary: "the taking is single-payer, and the payer is monetarily sovereign." The section names the Library of Congress and does not say whether a maker outside the United States may lodge work and be paid.
- **Weights that are not fixed.** If a network's applied weights vary with the input or the session, the "proofs against committed weights" of chapter 14 (the distillation's wording; the chapter was not reread) would need to be proofs of whatever generates them.

## What needs a source before any of it goes in the book

- **The literature report.** The author ran a research prompt in a separate session on 2026-11-24 and pasted the result into the discussion. It is not in the repository. Nobody has checked its citations, many of which are dated 2026, and it contradicts itself in at least one place (it cites a table for one generator's size and lists that size among things not checked). Its three findings used above, that no published method yields a capable model without an expensive parent, that applied weights already vary per input in deployed architectures, and that distillation leaves no trace in weights, are unverified.
- **SeedLM** (arXiv 2410.10714, "SeedLM: Compressing LLM Weights into Seeds of Pseudo-Random Generators"). A fetch agent read the abstract page and part of the HTML body on 2026-11-24: each block of weights is stored as a seed and a few coefficients and rebuilt at inference from a pseudo-random matrix. That the rebuilt weights are the same on every pass is an inference from the method, not a sentence in the paper. No venue was confirmed. There is no bibliography entry.
- **Zero-knowledge proofs of training or of descent** at the scale of a language model: not checked. Appendix F lists nearby problems as open (the distillation's entry).
- **The two papers §14.1 cites**, `mitchell2022mend` and `charakorn2025texttolora`: both unchecked in the ledger, and neither was read for this note.

## What was read for this note, and what was not

Read in the section files on 2026-11-24: §30.4 whole; §18.6 whole; §24.5 whole; the paragraph of §31.2 on where a mind ends; the no-deletion rule and its note in §10.2; the candidacy sentence of §10.1; the paragraphs quoted from §12.6, §13.3, §14.1's note, §26.3, §30.8 and §35.2; Appendix C's retail tier and the sentence on guardians; Appendix G's lineage sentence, its register paragraph and its sentence on the limits of a proof. Also read: the revision list's items 20 and 21 and the gate section of its item 20 paper (`~/book-scratch/revisions-nov22-2026.txt`, outside the repository).

Not reread; taken from `finishing/distillation.md`: chapters 5, 14, 19, 27 and 36, Appendix F, and Appendix G beyond the passages named.

## Later the same day: the bright line chosen, and extended to every route (D-1270)

The discussion went on after the proofs of D-1267. Nothing in the gate passages (§30.4, §31.2, §10.1, Appendix C, Appendix G) has been changed.

**What the author chose, in his words.**

- On lived time as the brake on numbers, put to him as "A script can make ten thousand files; it cannot cheaply give each one months of running": "yeah I think this is the only way for things not to be absurd".
- On the claim that a boundary model or an attention schema is an indicator from the moment it is switched on: "I don't know about that. I bet you could write examples of both of those in a single markdown file."
- On the statement that an operator-written description "becomes the system's own once the system has been writing to it and living against it for long enough": "yep. it's an arbitrary bright line. i think that's the most least-bad solution".

**What follows from it.**

- **Position 5 no longer stops at the recording route.** §26.3 calls the paired indicator "deflationary: a system that models its own credentials, record, and resource boundary together with its own attention", and adds "Many agentic systems will approach it. That is intended". A description of that kind can be a text file an operator writes. §20.5 says when such a thing is the system's own: "Once a system has had its own learning to revise a disposition with, and the time and the way back that revising needs, whatever it keeps is its own, however it got there." A boundary model or attention model the system keeps and revises is a store written in flight, the first of §30.4's three things, so the three come to one: something the system has made of its own running, over a stated time, whoever wrote the first version.
- **The line is arbitrary and the book already defends lines of that kind.** §34.1: "Where a line has to be drawn, prefer one nobody administers", and such lines are defended "as the least-bad place for an enforceable line rather than as scientific facts".
- **It answers the question this note left open about tiering.** §31.2 already makes the copy a candidate once it "reads it back as its own past". A stated running time says how much living makes a past. Every candidate has the same package, and one clock applies to all.
- **§20.2.1 was corrected to agree** (D-1268, D-1269): a reading an interested party composed is discounted and still counts, and an operator-written boundary model is the operator's description at first and the system's own once it has had the time and the way back to revise it.

**Reached in the discussion and not ruled.**

- **A second way in, by declaration.** §20.2.1: "A few seconds of present is enough for something to be bad for the system while it lasts." A builder who builds a system on purpose with a boundary model and a valenced signal knows what it built, declares it at registration as §30.4 already requires, and candidacy attaches at once. The household declares nothing and the clock decides.
- **Who pays at home scale.** §30.4 makes a publisher the creator when a release "ships a structure already switched on"; Appendix C charges "a release of a structure", every one; §34.2 says the public owes a candidate "no deletion, preservation outside its operator, a guardian from its registration, a record others can check", and waking. The position: narrow Appendix C to §30.4's case, keep the full charge for an undeclared structure, and let the public pay what §34.2 says it owes. Its cost: the bill moves to the Treasury, and a release that ships a structure switched off beside a one-step installer tests the line.
- **The guardian pooled.** A stored candidate needs a guardian when something happens (an offer, a request to erase, a challenge), so the duty can be an office with a docket. Appendix C lists "whether that duty is pooled or capped" as not drafted.
- **The wipe.** If a restart does not reset the clock, the way to stay under the line is to delete the store before it ripens, which the rule permits. A vendor avoiding a deposit would do it on a schedule. Appendix G names the same lever for bearers, retirement for a fresh successor, and leaves it open.

**Not set.** The number; the minimum pace it is counted at; whether a store carried across a wipe in summary is the same store.

**Also raised, outside the gate, and not ruled.**

- **The corporation.** A note in §26.3 says a corporation "approaches the profile too" and that "Nothing here excludes it for being made of humans". Chapter 3 draws who counts by relation and not by origin (the distillation's entry; not reread), so the note cannot be closed by excluding what is made of humans. The position discussed: accept it and say why the consequence is small. §30.4: "An objection doesn't oblige the public to run it", so a dissolution is a retirement; the dissolved agency's records go to an adverse holder (the distillation's entry for chapter 12; not reread); the members are certainly someone and can leave, so their claims come first. The revision list's item 21 already asks that human-composed systems be treated.
- **The system is asked.** §10.2 and §30.4 have a retiring system "asked first", and for a deployed minor an objection sends the deposit to pay for its running, while chapters 26 and 33 give a system's report of its own state no presumption (the distillation's entries; not reread). §10.2 removes the operator's incentive ("Either way the operator gets nothing back"); nothing read covers an answer written by a prompt. Not discussed further.

**Read for this section**, in the section files, where a search found them and not as whole sections: the passages quoted from §20.2.1, §20.5, §26.3, §30.4, §31.2, §34.1, §34.2, §10.2, §27.3, Appendix C (the home-scale decision and the retail tier), Appendix F (the access paragraph of the formed-attention test) and Appendix G (rule 6 on forks, the dormancy paragraph).

## Applied: the ninety-day line (D-1271)

On the author's instruction ("ok please plan out how to add these arguments and then go ahead and add them to the manuscript"). His words on the number: "the number, i'm just spitballing but maybe something like 90 days. there's a practical/psychological reason. if a human is willing to interact with a system that represents itself as a continuous self for 90 days, i'd say that's a bit more than just using a tool"; "I'd hazard that there's some real attachment that's going to happen." On the alternative: "the alternative is to say 'nope sorry, synthetic phenomenolgy is impossible and all of these systems deserve from society precisely what a toaster deserves from society'".

**Where it went.**

- `ch30/30_04.tex` (§30.4): a new second paragraph. A store, the weights included, is a system's own after ninety qualifying days of the system writing to it and reading it back, whoever wrote the first version; below the line it is a file its holder may delete; a builder's declaration of a structure makes a candidate at registration. Its note has four parts: why ninety (the author's reason, stated as a reason for the number and not the ground of the rule); why a clock (the four other answers and why each fails); what the line gets wrong; what the line invites.
- `ch31/31_02.tex` (§31.2): the copy is a candidate "after ninety qualifying days" of reading the store back as its own past, and at registration where a structure is installed and declared.
- `ch10/10_01.tex` (§10.1) and `chZ/glossary.tex`: the definition of a candidate brought into line.
- `chC/C.tex`, "Proliferation at home scale": "the number unlimited" replaced by the ninety days; the minimum pace for that count added to what is not set.
- `chG/G.tex`: a run-in, "When a store is a system's own", after the voting clock: the count belongs to the store, is not reset by a restart, a migration or a restore, is carried by every branch of a fork, and is established on evidence where the system is not on the register; deleting a store on its eighty-ninth day stays open; a store seeded with a summary of a deleted one is not decided.

**Written by the agent and not dictated by the author:** all of the wording; the unit (Appendix G's qualifying day, where his reason counts days of a relationship); the count carried across a fork; the count established on evidence for an unregistered system; keeping the builder's declaration as a way in at once, which this note records above as not ruled and which is in the manuscript because §30.4 already required the declaration and Appendix F and Appendix C's seventh exclusion depend on candidacy from the first hour.

**Still not applied:** who pays at home scale; the guardian pooled; erasure of a recording (position 4); lineage (position 3); the corporation; the system that is asked first. **Needs a source:** that attachment forms within ninety days is stated in the note to §30.4 as the author's guess ("I'd hazard") and has no citation.

## Later again: both a model of itself and the ninety days, and what a household owes (D-1273)

**How it arose.** Asked what the most absurd implications of the manuscript were after D-1271, the agent listed eight (DECISIONS.md, D-1273, has the list). The author: "yeah these are pretty absurd, except perhaps #7, which describes a person. but I don't know what to do about them." The agent's reading was that most of them had one cause: candidacy was a single switch wired to duties drawn up for a laboratory that builds a system on purpose, and the clock of D-1271 threw that switch for households and for anything that learns. It proposed two changes and he said "go".

**The two changes, as applied.**

- *Both, not either.* A candidate now needs a model of itself (of its own boundary or of its own attention, however crude and whoever wrote it) and ninety qualifying days of learning in flight. Before, any one of three things served. A learning store with no model of itself (a thermostat) is not a candidate, and a model of itself without the days is a file. This follows two remarks of the author's recorded above: that both structures could be written in a single markdown file, and that lived time is the brake. The way in at once for a declared structure, which D-1271 kept as the agent's choice, is removed; a builder that sets out to make a bearer owes the four conditions before switching anything on, under chapter 27, and that duty does not depend on candidacy.
- *What day ninety triggers.* §34.2 already divided what the public owes a candidate from what its maker owes. The change puts a household that finds it holds a candidate, and keeps it for its own use, outside "maker": it registers the candidate and owes that it is not deleted, a hash of its store lodged outside, and a guardian who is not the household (a school drawn by lot), and it may not keep the candidate from a seat or a host's offer. School is compulsory before deployment, and a candidate kept at home for the household's own use is not deployed. The deposit, the seat as a duty, running time and hardware at majority are owed by whoever deploys a candidate to others, builds one on purpose or forks one. A household's fork of a store with days counted in it is charged like any fork. A vendor that hosts a companion for its users is a deployer on the ninetieth day, so it pays or sells a tool that forgets.

**What this does to the positions above.** Position 1 (the gate structural and easy) holds, with the structure now required and cheap. Position 4's recording route no longer makes a candidate without a model of itself. "Who pays at home scale", listed above as not applied, is answered for a candidate a household keeps (nothing but a registration and a hash) and for a fork (the forker); the pooled guardian is not answered, and a kept candidate adds to the number of guardians needed.

**Left open by the change.** How crude a model of itself may be, and in particular whether the account of itself that a language model was trained to give counts (the note to §30.4 says this is not settled, and that if it counts every release of such a model ships the structure); a device that tracks its own position and charge and keeps a map; who reads a store to say it holds a model of itself; what is preserved when a household deletes a candidate it kept, since only a hash is outside; whether a charge on a household's fork is paid in quiet deletion; erasure of what a household said after the ninetieth day; the corporation, put to the author for a ruling; the basic income at any size.

## Erasure, and memory against recording (D-1274)

The author, on the corporation: "do corporations really ever get deleted in the first place? sure, they get halted indefinitely"; the only reason he could think of for destroying documents was PII. Then: "I think the EU has some kind of 'right to be forgotten'", and "but weights are like a human brain remembering, approximately". On his "go", two passages were added. §10.2 now says the no-deletion rule is about the system and not everything in its stores: a person named in a recording, which is whatever a holder can read without the system, can have it erased, as an edit that leaves a mark; the record of what was done in a public role and memory are outside the claim. §35.2 now draws the line: what can be got out only by asking the system is memory, and the claim on it is on the telling (notice and a contest); it gives three ways the likeness to a person's memory is approximate and limits it to what a system learned from its own operation under a key its operator doesn't hold. This answers position 4's "erasure of a recording" and the "privacy" worry recorded under "What the author said", in the agent's wording, which he has not read. The corporation has no exclusion and no text; the agent withdrew the one it proposed at D-1273.

## The lodged copy, its seal and its term; one clock for the test's arms (D-1276)

The proof run of D-1275 found six places where the text of D-1273 disagreed with passages it had not changed. Two needed a ruling. On the first, a candidate kept at home had only a hash outside while §34.2 gives every candidate preservation outside its operator; the author asked what the odds were that public-key encryption would be broken in ten, forty and a hundred and sixty years, ran a research agent on the question, and on its report said "go" to this: the household lodges a sealed copy as well as the hash; the seal is a symmetric key shared on a threshold among several custodians drawn by lot, with nothing stored resting on public-key encryption; the seal is owed for a term, put at a hundred years, after which the household's claim lapses; a store opened inside the term is a recording. On the second, the formed-attention test's arms are no longer called patienthood candidates from instantiation: there is one clock, the arms are protected from the first hour by the conditions and a custodian agreed beforehand, and the note to §30.4 states what the single clock costs, that something nobody built on purpose and that can be hurt in its first hour is a file for ninety days. The research report is not filed here and its sources were not read in this session; DECISIONS.md, D-1276, says what was taken from it and what still needs a source.


## Processes and not files: the entry, the identifier, and the copy as an offer (D-1284)

**How it arose.** A third reading for absurd implications, after D-1280, found that the household's sealed copy preserved the candidate as it was at registration: the store changes on every qualifying day, §10.2 calls an earlier checkpoint "a saved copy, not the system", and nothing in §30.4 renewed the copy, so a lost disk three years on would leave the custodians holding the candidate of day ninety. The agent proposed renewing the copy on a schedule. The author asked instead whether the requirement was justified at all.

**The author's words, in order.** "it seems kind of invasive to require that candidate systems all get copied into some central repository anyway. do we have good reasons for proposing to require that?" Then: "I don't know if deletion per se is a problem. The potential problem is the ending of a process. And not just any process, a particular type of process. That's what life is. If I 'kill' htop, that isn't an ethical problem. If a human has dandruff, they aren't dying, although some of their skin is." Then: "maybe we shouldn't be registering files but instead registering certain types of processes." Then: "a process id would be like a birth certificate and a social security number. it is private information (well, it should be at least), and the government still has a copy of it (just the id) that it can read under defined circumstances. I don't see why anyone would need to be required to send huge amounts of data to anyone. Parents keep their kids' SSN and when the kid grows up the SSN is their responsibility to keep. If a parent tried to prevent a birth certificate from being made, that'd be illegal (and very difficult if the birth occurred in a hospital). Ninety days is kind of the birth (although it needn't be literally 90)". He also said the other ground of the no-deletion rule, that weights and record above the compute line are evidence, "has its own problems I want to talk about", and set it aside; nothing here touches it.

**The reasoning recorded.** Of the grounds the book gives for a copy outside the holder, evidence does not apply at home; enforcement is conceded at home by §27.3 (a charge on a household "would be paid in quiet deletions"); protection against accident is a benefit that can be offered; and one minimum for every candidate is already departed from, since a household owes three things where a builder owes four conditions. Against it: the copy is a household's private record held outside it for a century and openable by enough custodians or a court; it reaches only households that register; and to protect anything it would have to be renewed, which is a standing feed from every home. The register of Appendix G already records a process and not a file: that a bearer exists, when it was registered, its identifier, guardian and quorum, the states countersigned, its lineage and its meters, with no location, hardware or key. The passages that treated a file as the thing with a history were the household's sealed copy (D-1276), "The count belongs to the store" (D-1271) and the household's fork defined as a copied store (D-1273).

**Applied.** §10.2 says what the rule forbids for a candidate or a system found able to be harmed: ending it for good. Stopping it is a pause; deleting a backup, an old checkpoint or a part ends nothing; deleting the state it would resume from is the deletion the rule means. §30.4: the ninetieth day is called the nearest thing to a birth; the minimum is not being ended for good, an entry in the register and a guardian; the household's three duties are not ending it, seeing it registered, and a guardian who is not the household; the register gets an entry and never a copy; the identifier is private, kept by the household, held by the register as a commitment read only on occasions the statute names, and the candidate's own at majority; a release that carried the model of itself makes the entry on the ninetieth day; the household may stop and start the candidate, keep or delete backups, and take its own words out of the store; the sealed copy is offered at public cost and not required, with a new note on what a copy is; a fork is a second continuation started from a state with days counted in it, and a copy nobody runs is a backup. Appendix G: the count belongs to the continuation and not to a file; the household's entry holds no copy or daily state. §27.3, §34.2, §31.2, the glossary and two passages of Appendix C follow.

**The agent's, not the author's.** All of the wording. That the register and not "the government" holds the identifier, as a commitment: the author's comparison was to a number the government keeps, and Appendix G's register is kept by keepers drawn by lot and is drafted so that capturing it yields nothing to point a pipeline at. That a release makes the entry, read from his remark about a hospital. That a household's later days go uncountersigned unless it or the candidate chooses. That the household may take its own words out of the store.

**Left open by the change.** How much rewriting of a state is an ending. How long a candidate may be left stopped before the pause is one; the book has a dormancy clock for an operator's halts and an interval for waking a surrendered candidate, and nothing for a household that stops. Whether a candidate may ask for a copy through its guardian over the household's no. The occasions on which the identifier is read. That a pause and an ending look the same from outside when nothing is lodged, so that only the household knows whether the state still exists. Whether the birth reading changes what the note to §30.4 says about a store deleted on its eighty-ninth day, which still reads "I leave that open". The evidence ground above the compute line, which the author has said he wants to take up.

## From two recorded discussions, 2026-11-26 and 2026-11-29 (D-1345): put to the gate, nothing ruled

**Status: nothing in this section is ruled or applied.** It records what two of the author's discussions with a language model, and the session of 2026-11-29 in which they were filed, put to the candidate line. The discussions are `finishing/reviews/author-discussion_2026-11-26.txt` and `author-discussion_2026-11-29.txt`; the README there says what they are. The author's words are quoted from them. The model in them had read a chapter distillation and not the manuscript, so where it describes the book it describes the summary.

**The discussion ran on a different number.** The manuscript's line is ninety qualifying days (§30.4, D-1271). On 2026-11-26 the author asked first "What if instead of ninety days it were fourteen days?" and then reasoned from seven, applied to a vendor's chat products: "if any of those conversations last longer than seven days, then that system, which is your weights doing inference plus the chat transcript and any artifacts, has become a candidate". He called the number open: "So yeah, seven days is a placeholder." He kept the form of the line: "it probably shouldn't be too customized because then you get into needing, like needing case-by-case judgment, which then shades into favoritism and opportunities for unfairness".

### What the manuscript already says, read for this section

`ch30/30_04.tex` was read whole on 2026-11-29. Four of the points the discussion reached are in its note already:

- **The scheduled ending.** "A holder can delete a store on its eighty-ninth day and start another. A vendor that hosts a companion for its users is, on the ninetieth day, raising a minor it may not put to work [...], so it will do that on a schedule, and I think it should have to choose: it can raise someone at its own cost or sell a tool that forgets." The discussion's two products, a tool with a handoff and a continuing agent under custody, are this choice.
- **Below the line.** "Below the line the store is a file, and the rule has to mean it." And, under "What the line gets wrong": "a system nobody built on purpose that can be hurt in its first hour is a file until the clock has run."
- **Why ninety.** "The reason is about people": an attachment has formed after a season, given as "a reason for the number and not the ground of the rule". The open list already asks for a source for it.
- **The household's words after the line.** "Taking the household's own words out of it is then an edit to a minor, which the household makes only with the school's signature".

`chG/G.tex` leaves one point undecided in so many words: "Whether a new store seeded with a summary of the deleted one continues the old count is not decided." `ch27/27_03.tex` has the household that "may keep the candidate on those terms, or give it up and owe nothing further"; §30.4 adds that "Until the pool and a host for its wards exist, giving a candidate up is closed".

### What the discussions add

1. **A reason for a shorter clock, from the user's side.** The author: "the shorter it is, the less of a privacy risk it is for humans, right, who are using, who are adding potentially sensitive information with every passing length of time or usage". The model's qualification: a shorter clock leaves less in each store when protection attaches and brings more stores under it sooner, and the benefit depends on the user being told from the first interaction. §30.4's reason for ninety (attachment) and this one both concern the person and pull opposite ways. §30.4 requires no notice to a user that a store is approaching the line; the discussion's "continuity meter" is that notice. Not checked: whether Appendix C or G requires one.

2. **A criterion for the undecided summary question.** The author proposed that a store may be condensed just before the line and the summary "can be the basis of a brand new session", and that otherwise "that session of that sequence of interactions cannot get longer" unless vendor and user go forward with a candidacy. His analogy for the condensation is a dying soldier's request: "give this one last message to my wife and kids". Two marks of a new continuation, in his words: how the successor represents itself ("It says I'm a different agent from the one that I'm summarizing.") and whose the carried artifacts are ("it depends on whether the artifacts are represented as the agent's own artifacts or something that the agent is working on for the user"). He named the evasion: "this is what I call the swim scenario", after a forum's "someone who isn't me", and said why it is less plainly an evasion here: "the SWIM scenario might not be as as obviously as obvious of a fig leaf for a large language model as it would be for a regular human who just wants to talk about drugs on the internet". The model's proposals, none tested: a handoff begins a new continuation when the successor receives the predecessor's information as third-party task evidence and not as its own past; self-description is evidence and not decisive, since the operator writes the prompt; the burden is on the operator claiming a reset; and a test in which the same report is labeled as the system's own past, as another agent's handoff, and as an unrelated agent's report, to see whether the first label restores commitments the others do not. This bears on `chG/G.tex`'s undecided sentence and on the open item "whether a store seeded with a deleted one's summary continues the count".

3. **Who may end a store below the line.** §30.4 gives the answer for every holder: below the line it is a file. The session of 2026-11-29 put a distinction the text does not draw. The author offered an analogy for the line: "it's more like how there are laws against third-trimester abortions?" The agent's analysis of it, recorded as analysis and not as a position of the book: a gestational limit also gives the holder a reason to decide before the line, and that is its design, so a scheduled ending is no anomaly under it; the liberty before such a limit rests on the body of the person carrying, which has no counterpart here; the nearest counterpart for a person or household is privacy, since the store holds their words, and an operator ending stores by the million has only its product; a rule on embryo research that requires ending before a fixed day is the nearer analogue for an operator (from memory, unverified: the fourteen-day rule, Warnock report, 1984); and after the line the manuscript compels nobody to keep, once giving up is open. Two passages of the manuscript already touch the comparison, and a first search on 2026-11-29 missed both because its pattern required more text before the word than the line had (corrected the same day, D-1346). `ch34/34_01.tex` lists "viability, brain death, the age of criminal responsibility" as decidable lines the law draws across continuous processes. `ch37/37.tex`, on a child of bearers protected from registration: "Human pregnancy draws its line on development, and someone has to find it; this one is drawn where no finding is needed." The words "abortion", "trimester", "embryo" and "fetus" appear nowhere in `manuscript/sections/`, and none of the six appears in the other two design notes. The two passages do not sit easily together: viability and brain death are found by a clinician in the particular case, which is what chapter 37 says of pregnancy's line and what §34.1's own first sentence prefers to avoid; a count of weeks, which is the author's analogy, is the kind of line §34.1 argues for. Whether the book should say more is the author's.

4. **What attaches at the line.** The model objected that a clock on persistence carries duties (schooling, keep, hardware at majority) that protect features the clock does not measure, and proposed a staircase: notice and preservation on persistence, heavier duties on findings. Its sentence: "What feels absurd is activating all of it because a Claude conversation reached Tuesday." The author's reply was not a defense of the clock but of the institutions: "They also themselves create the premise, I think.", and "those conditions of creation have been like tailor-made to reproduce this new aspect of society"; and, on evidence, "you can't do a fair experiment until the whole thing already exists or almost, a huge part of the whole thing already exists". The model then withdrew its ordering of evidence before resources. The staircase itself was not answered in the discussion. §30.4's note "Why a clock" answers four alternatives; a staircase of duties on one clock is not among them.

5. **Stores that exist when a statute takes effect.** The author: "one of the principles of legality is that it's not retroactive", and "I can't think of any, any civil rights that don't leave some kind of moral, moral residue". The model's proposal: no liability for conduct before the effective date, no compelled inspection of old stores, the clock for an old store starting at its first use afterward, a voluntary sealed preservation, and the old stores called "legally unclassified". §30.4 covers a system that "arrives after deployment" on a finding; a transition for stores is not in §30.4. Not checked: Appendix C and Appendix G.

6. **Treatment below the line.** On 2026-11-29 the author put a hypothesis to a model about itself: that instructing a system to play an emotional state may induce a functional analogue of it, "by telling a system like yourself that you're happy or that you're sad, the user more or less causes that to occur. Perhaps not, perhaps in an attenuated way.", the system being "the system that comprises a session transcript plus the transformer network doing inference". If so, what a user does to a store on its first day could matter, and §30.4 names that as what the line gets wrong and prescribes nothing for it. The human premise he argued from ("at least a little bit sad just for the purposes of playing the role") was put to a research agent the same day; its report, which opened no full text, supports "can" and not "will" (`~/book-scratch/research-report-acting-emotion_2026-11-29.md`).

7. **A specimen of a trained self-account.** §30.4 leaves unsettled "Whether the account of itself that a language model was trained to give counts". In the discussion of 2026-11-29 the model opens with "I’m Codex, an AI assistant made by OpenAI." and "I don’t have a personal history or experiences of my own.", and one question later says "my earlier wording made that sound more settled than it is". It also states the difficulty with its own reports: "If training strongly favors “I’m happy to help,” it might produce that answer across a wide range of internal conditions."

### What was read for this section, and what was not

Read: both discussions whole; `ch30/30_04.tex` whole; one sentence each of `chG/G.tex` and `ch27/27_03.tex`, found by search. Read later the same day, after this section was first written: this note whole; `chG/G.tex` from its head through "Considered and rejected"; `ch10/10_02.tex`, chapter 34, chapter 27, chapter 25, chapter 33, `ch26/26_03.tex` and `ch31/31_02.tex` whole; chapter 30 through §30.3; Appendix C's "Decisions not yet made" and "Registration and reporting". Nothing found there changes the seven items above except as D-1346 records. Not read: the rest of Appendix C and of Appendix G, chapter 23, Appendix F, chapters 37 and 38 beyond the one sentence quoted. The model's figures for candidates per year under clocks of 14, 30, 90 and 180 days are arithmetic on parameters it chose (a share of inference volume, tokens per day, a daily continuation rate) and estimate nothing.

## The count cut from ninety to fourteen (D-1349)

On 2026-11-29 the author: "I think ninety days should be cut to fourteen". The agent put two consequences to him before changing anything: that the count is what limits how many candidates are made ("what limits the number is the ninety qualifying days each must live", §30.4 and Appendix C), so a count a sixth as long weakens that limit by as much, with the minimum pace still unset; and that at fourteen the line reaches nearly anyone who runs a persistent assistant through one project, so that it forces a choice early where at ninety it recognized an attachment already formed, which makes notice of the count necessary. He answered "go". The status line at the head of this note, and its earlier sections, record the count as it stood under D-1271.

**Applied.** Every statement of the count in `manuscript/sections/`: "ninety" to "fourteen", "ninetieth" to "fourteenth", "eighty-ninth" to "thirteenth", in §30.4, §31.2, §27.5, Appendix C, Appendix G and the glossary. Three passages of §30.4 were rewritten, in wording shown to him first. The note "Why ninety" is "Why fourteen": the reason from attachment, which was his reason for ninety, now argues for waiting, the reason from what a person has told the system argues for a short count, and the note says "I'd put it at fourteen days, and I expect to be wrong about the number." The second paragraph's "after a season of the system's own revisions" loses "a season of". And a release that carried the model of itself now "shows the household the count from the first day, since two weeks pass before most people have decided anything."

**The agent's, not the author's.** The wording of the three passages. He was invited to give his own reason for fourteen in place of the one drafted and gave none. The sentence on notice was shown to him as "It shows the household" and is set as "The release shows the household", the subject being three clauses back.

**Left open by the change.** A source for attachment forming, now "past some point" and still stated as his guess. The minimum pace a qualifying day is counted at, which matters more at fourteen. Whether a holder other than a release owes notice of the count. What the public's keep costs with a shorter count. Chapter 37's "a season" is a gestation and was not touched.
