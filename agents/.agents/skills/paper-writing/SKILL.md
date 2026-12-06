---
name: paper-writing
description: Write, rewrite, tighten, or review systems-paper prose (abstract, introduction, design, evaluation, captions, contribution lists, related work, limitations, rebuttals and shepherd responses) so it reads as a human expert's argument rather than LLM output. Use whenever drafting or editing LaTeX paper text, writing captions or headings, answering reviewers, or asked to "polish", "tighten", "humanize", "de-jargon", or "make it sound less like AI".
---

# Paper writing

Making a draft sound human here means making it more literal, with named
mechanisms, measured quantities, and plain declarative sentences. A casual
tone is a different goal. The aim is to remove theatrical phrasing, meaning
cleverness, drama, hedging ritual, and scaffolding. A draft free of the
standard LLM words can still fail every rule below. The common LLM words (Notably,
leverage, robust) are the easy part, and the word list covers them. The
harder problems are metaphor presented as insight, "X, not Y" appositives,
roadmap and self-commentary sentences, lab-internal vocabulary, intensifier
adverbs, slogan headings, and claims that go beyond the evidence.

These are the lab's editorial preferences for systems papers. They do not
detect AI authorship. Venue rules, the template, and the paper's established
conventions take precedence over them.

Read `references/wordlist.md` before a sentence-level pass and
`references/structure.md` before a structural one.
`references/transformations.md` holds worked before/after examples.
`references/structure.md` also records what reviewers objected to and how to
answer them. Read its sections on rebuttals and on what prose can and cannot
fix before writing a rebuttal or a revision response.
`scripts/prose-lint.sh` runs the word-level checks.

A rule marked "(one source)" rests on a single paper's or reviewer's
preference. A rule marked "(heuristic)" comes from general writing guidance
and not from the papers. Give both less weight when they conflict with what
the paper needs. An unmarked rule recurred across papers or was adopted by
the authors as a rule.

When an unmarked rule seems wrong for the case, read its reason in the
reference files. If the reason does not apply, the governing rule decides.

## Which rule wins

0. Venue rules and the template.
1. The hard constraints below, and the bans on new em dashes, middle-dot
   separators, and the section 8 words in `references/wordlist.md`. These
   always apply.
2. The governing rule.
3. The numbered rules.
4. The quotas inside the rules ("at most one per section").
5. Lint hits.

## The governing rule

The numbered rules are prompts to reread a sentence. They do not order a
rewrite of a sentence that already works. The hard constraints are different,
and they always apply.

Before cutting a word or clause, delete it in your head and ask whether a
fact, a condition, or a distinction disappears. If nothing disappears, cut it.
If something does, keep the information, and rewrite the sentence when that
states it more plainly. Keeping the information does not require keeping the
wording.

- A contrast stays when its negated half is the mistake a reader would
  otherwise make, or when it distinguishes correctness, purpose, or
  comparable cases. In "only guarantees that A gets the lock, not that pred
  is still in the list", the second half is the content. When the contrast
  is only a pose, state each fact plainly and keep the information. "because
  it is simpler, not because it is needed" becomes "for simplicity. The lock
  is not required for correctness."
- A technical term stays when it names a real distinction in this paper, even
  if a list below flags the word. Examples are "worker" in a thread-pool
  design, "significantly" after a statistical test, and "exactly" for an exact
  algorithm. Define the term for the intended reader.
- Emphasis comes from the end of the sentence (rule 12) or from a number. An
  intensifier adverb carries no emphasis of its own, so it does not survive
  this test.
- Let sentence length follow the content. A run of equal short sentences with
  every contrast removed is monotonous, and it hides which ideas depend on
  which. A sentence that states a cause and its effect may need two clauses.
  Split a sentence when it holds two claims. A word count alone is no reason
  to split.
- The quotas in the rules are defaults. Do not rewrite working sentences only
  to meet one.
- When you keep a flagged item, name the fact, condition, or distinction it
  carries in the change report.

## The rules

Each rule has one example here. The reference files hold many more.

1. **Literal over metaphor.** Name the mechanism and the quantity. A metaphor
   makes the reader work out what it means instead of reading the claim.
   "Merging is a lever the system has already pulled" became "Merging's
   contribution is already in every measurement". "Three different
   currencies" became "three separable costs". "The BG has to want the ways
   back" became "The BG must benefit from returned ways". Banned metaphor
   families are wall, price, tax, lever, subsidy, gift, currency, bill,
   bargain, purchase, bet, meter, crowd, funnel, and starve. A literal use or
   an established term stays. Price, bill, bridge, wall, tax, and meter can be
   literal in a cost, networking, PCIe, or memory paper, and "wall-clock" is
   literal.

2. **No slogans, no aphorisms, no staged dialogue.** Headings, caption titles,
   and run-in bold leads name the topic, as noun phrases that say what is
   shown or done. Some papers instead make a run-in lead the paragraph's
   claim as a full sentence. Pick one form per paper, and never use a slogan
   or a fragment. A paragraph usually opens with a complete sentence that
   states its claim. "One Load, Three Costs"
   became a descriptive title, and "Charge the Execution That Pays" became
   "Accounting for the Whole Execution". "Three Ways a Write Path Fails"
   became "Occupancy, Service, and Dependency Limits". Delete fragments like
   "Same policy, same direction, opposite signs." and two-sentence reversals
   like "The device is not slower on the fabric. It is emptier." Delete
   rhetorical questions, one-word answers ("It can."), and staged objections
   ("True, and on a zoned drive nobody needs to").

3. **Delete scaffolding.** This covers roadmap sentences that restate nearby
   headings ("Section 4 develops these four components."), announcements that
   only promise what follows ("These controls answer different design
   questions.", "The contrast completes the intervention argument."), and
   closing sentences that only repeat the paragraph. Keep a topic sentence
   when the sentences after it support it. Cut a first sentence that only
   labels the paragraph ("GAPBS shows the favorable case"). It also covers
   insight scaffolding. "However, the
   sweep yields two critical insights." became "Two results from the sweep
   guide the policy." An announcement survives only when its items follow
   immediately in the same paragraph ("Two consequences follow." then the two
   consequences).

4. **Cut the negative-parallelism habit.** This covers ", not X" appositives,
   "X rather than Y", "not X but Y", and defensive negations ("a fit, not a
   prediction", "we claim no novelty for this"). It is the most frequent
   pattern in these drafts, so check for it first. State what the thing is,
   and state separately what was not run. Use "rather than" at most once per
   section. Cleft reveals ("What fails is", "The reason is that", "It is the
   X that") and matched openers in adjacent bullets or sentences belong to
   the same family (heuristic). Keep a contrast or a parallel form when it
   distinguishes correctness, purpose, or comparable cases, or when the
   negated half is the mistake a reader would otherwise make. Remove
   ornamental repetition wherever it occurs. Wordlist section 4a has
   examples.

5. **Strip intensifiers and hedge adverbs.** Examples are actually,
   genuinely, merely, and seamlessly. "sufficiently cache-elastic to exploit"
   became "able to exploit". Critical, central, just, and explicitly count
   only in their filler senses ("critical insights", "the central
   challenge"), so critical path, just-in-time, and explicit synchronization
   stay. The full list is in section 2 of `references/wordlist.md`, and the
   lint script also carries a standard weasel-word list.

6. **Connectives.** First identify the relationship the connective states.
   Change or drop it only when that relationship stays explicit. "Since X,
   Y" and "Because X, Y" can become "X, so Y", and "While X, Y" can become
   "X, but Y". "Since" and "while" stay when they mean time or simultaneity.
   Sentence-initial "Thus,", "Consequently,", "However,", "Together,",
   "Overall,", and "In sum" can be dropped or moved mid-sentence ("therefore"
   after the verb) when the relationship stays clear. Rule 11 covers
   punctuation that does the same joining work.

7. **Verbs carry the sentence.** Restore verbs from nominalizations.
   "Repeated use must repay these preparation costs" became "Reordering should
   save more runtime than it takes". Replace light verbs and "allows/enables X
   to" with the agent as subject. "This affine model allows an operator to
   size" became "An operator can therefore size". Use the active voice where
   the actor matters. "Low L2 latency is misread as permission" became "It
   misreads low L2 latency as permission". Verbs that worked well include
   incurs, cuts, reserves, accounts for, partitions, reads, holds, matters,
   lowers, runs in, plans, coalesces, and settles.
   A sentence that describes a mechanism names what is acted on and the
   reference point of every relative position. "reads the identifier some
   edges ahead" leaves "ahead of what" open, and it makes the bare term
   "lookahead reads" parse as a plural noun. "the lookahead reads the
   identifier of a neighbor several edges further along the list and requests
   that neighbor's value before the loop reaches it" leaves nothing open.

8. **Replace lab vocabulary by sense.** arm becomes
   control, build, configuration, or run. campaign becomes experiment or runs.
   cell becomes the allocator-workload combination, probe becomes experiment
   or test, intervention becomes optimization or change, worker becomes
   thread, census becomes count, and wall becomes throughput limit. Channel
   A/B/C becomes the named things, and a machine hostname becomes the target
   host or the initiator. A reader cannot tell whether a campaign is one run or
   six months. Replacement is by sense, so a listed word that carries a
   technical meaning in this paper stays and gets defined. Terms tables,
   metric names, literature terms, and terms in proposals are covered in the
   "Terms" section of `references/structure.md`.

9. **Keep every number, and make each say what it measures.** Fidelity
   outranks tightening. During polishing, keep every number and caveat, and
   flag a number that does not trace to a source. When drafting, add a number
   only when it traces to a named source, and mark any other with
   `[[TODO: need source]]`.
   - When space is short, cut a redundant example or float first and move its
     numbers into the text. Remove evidence only when the brief authorizes
     cuts or the authors approve the specific removal.
   - Write plain digits, with no "~" and no "about" before an exact figure.
   - Drop a trailing zero the variance does not support ("4.0x" becomes
     "4x"). Propose any other rounding in the report (one source). Measured
     values keep the precision the evidence supports, and exact counts and
     identifiers are never rounded.
   - Use one metric per comparison and name the denominator ("in 37 of 41
     calibration cells", "NAND-read bytes are 93.8% of its CXL-read bytes").
   - Counts replace "mostly" and "some" ("361 of 374 application points").
   - A human-scale phrase can replace false precision ("one in 9,000").
     "Essentially zero" or "negligible" for a value such as 0.0000171 needs a
     stated criterion or scale. Round a measured value, or replace it with
     such a phrase, only when the authors have approved it. Otherwise propose
     the change in the report and leave the number in place.
   - Numbers support the claim and are not its subject. Put them inline or in
     parentheses, whichever reads better. Headline results report the paper's
     primary metric (speedup, latency, tail latency, energy) against a named
     baseline.
   - Numeric ranges take an en dash ("16--45 ms", "8--64 GiB"), never "16 to
     45 ms". "from 5.6 to 13.2" stays only for a change along an axis.

10. **Claims and evidence.** Match a causal claim to experimental controls,
    formal reasoning, or verified mechanism evidence. Choose "shows", "establishes", "demonstrates",
    "is consistent with", or "we infer" by the claim's scope, the controls,
    the uncertainty, and the alternative explanations left open. Run count
    alone does not decide it. Repeated runs of an uncontrolled comparison
    still only suggest, and one careful measurement can show a narrow fact.
    A wording pass never strengthens a claim. When new evidence supports the
    claim, a stronger verb is a separate revision, reported as such.
    Put the caveat in the same sentence as the claim or the next one. Never
    move it to a separate disclaimer paragraph, and never repeat it three
    times. Use one hedge per claim. Search for unsupported absolutes such as
    all, always, never, guarantee, exact, perfect, undocumented, the first, no
    existing, beyond the reach, and state-of-the-art. Prefer "to our
    knowledge" and bounded comparisons ("over the best prior ISC system per
    workload"). Related work argues from the paper's own counterexamples.
    Saying "we do not claim" is no argument. Do not enter novelty contests the
    paper does not need to win.

11. **Colons, semicolons, dashes, and dots.** A recurring mid-sentence colon
    that introduces an explanation ("The cache itself works: the device
    reports") hides how the two halves relate. Keep a colon before a list or a
    definition, at most one per paragraph, and none in the abstract. Caption
    legends may use "key: meaning" pairs. Otherwise
    end the sentence, or join the halves with ", so" or "because". A semicolon
    between two clauses does the same work and is rationed the same way. Two
    short sentences are clearer than one spliced sentence. Do not add em
    dashes, and turn existing ones into commas, ", so", or a new sentence.
    An aside is a parenthetical clause that comments on its sentence, such as
    "(which we revisit later)". Asides become commas or their own sentence.
    Parenthetical numbers after a claim, and a configuration in parentheses at
    the end of a caption, are not asides and stay.
    The middle dot as a separator (" · ", `\textperiodcentered`, or `$\cdot$`
    between words) is banned, and the table next to the em-dash note in
    `references/wordlist.md` gives its replacements.

12. **Order information for the reader (heuristic).** These are tendencies of
    reader expectation and admit exceptions. Use them when a sentence is hard
    to follow.
    - Start a sentence with what the reader already has from the previous
      sentence. End it with the new point, because readers stress the end of
      a sentence.
    - Make the subject the thing whose story the paragraph follows. Usually
      that is the component or person that acts, as in rule 7. When the
      paragraph follows the object, a passive sentence keeps the story
      continuous and is the better choice.
    - Put the verb right after its subject. A long clause between them reads
      as an interruption.
    - When a sentence opens with "This" or "These" and the previous sentence
      offers two plausible referents, name the referent ("This delay", "This
      policy"). When only one reading is possible, the bare pronoun is fine.

13. **Tense, person, and typography follow the paper.** Use the present tense
    for the design, the method, the results, and what a figure shows ("we run
    each experiment at least three times"). The past tense fits one completed
    observation, as in "we measured 6.9M promotions under Baseline X"
    (one source). "We" is the authors, and the system is "it" or its name.
    Papers differ on unit spacing and on KB versus KiB. Follow the template
    and the forms the paper already uses, and make them consistent within the
    paper. Check what a unit means before changing its notation. The
    checklist is in `references/structure.md`, in the section "Tense, person,
    and typography".

## Structural rules in brief

- **Contributions.** "We make three contributions:" ends the preceding
  paragraph. Each bullet is "We" plus a precise verb, with numbers inline, no
  bold slogan labels, and no section references.
- **Abstract.** Problem, insight, motivated design, complementary mechanisms,
  and one results sentence against a named baseline, under 200 words, with no
  generic significance line.
- **The conclusion argues and does not recap.** Each limitation states its
  scope and consequence, usually in one sentence. End with a planned
  extension only when the authors have one. Do not invent future work to
  close the sentence.
- **Double-blind submissions.** Cite the authors' own prior work in the third
  person, and leave out acknowledgements, grant numbers, and repository URLs.

`references/structure.md` has the rules for paragraphs, captions, numbers,
claims, evaluation, and the other section types, with templates and
blueprints.

## Drafting procedure

For a section or paper with no text yet.

1. **Name the reader and the questions.** Say who the section is for, such
   as a storage reviewer or a non-specialist on the program committee. State
   the questions it answers. If they do not share one argument, consider
   separate sections. A combined background and related-work section that
   serves one argument can stay combined.
2. **Map claims to evidence.** List each claim with the figure, table,
   measurement, or citation that supports it. Rule 10 requires narrowing a
   claim to the scope its evidence supports. Hiding a gap is different. A
   claim that needs support you do not have gets `[[TODO: need source]]` in
   the draft and a line in the report.
3. **Outline the argument** as one sentence per paragraph. Each sentence is
   the claim its paragraph makes, in the order a reader needs. Check the
   outline against `references/structure.md` for that section type.
4. **Write the prose** from the outline under the governing rule and the
   numbered rules. Then run the polish procedure below on the result.
5. **Report** the claims left unsupported, the terms the draft introduced,
   and every number it needed that the sources did not give.

## Polish procedure

1. **Read the whole section with its neighbors** before editing anything.
   Identify the question each paragraph answers and what the next paragraph
   needs from it. Fix structural problems first (a missing premise, an
   unexplained topic change, a claim without a mechanism, a repeated caveat), then the
   wording. Adding "therefore" cannot repair a missing premise. Reorder,
   merge, or cut instead.
2. **Sentence pass** against `references/wordlist.md`. Check metaphor,
   slogans, scaffolding, negative parallelism, intensifiers, connectives,
   nominalizations, lab jargon, and openers.
3. **Run the lint** with `scripts/prose-lint.sh -v path/to/*.tex`. Script
   paths here are relative to the skill directory. Each hit is a prompt to
   reread, and the rules decide whether the text changes.
4. **Preservation check.** Diff before and after. Every number, citation,
   label, ref, and figure and table environment survives unless the brief says
   otherwise. Every caveat survives. If a cut fact moves, name where it now
   lives.
5. **Build and confirm the text reached the PDF.** Run
   `scripts/check-render.py <doc-dir>` (relative to the skill directory)
   after every edit. It reports runs of section text missing from the PDF,
   such as text commented out, swallowed by a macro, or lost in a wrap. Fix
   a hit before anything else. Page count and the other layout checks come
   after this check and never replace it, because a page count alone misses
   a sentence lost into a LaTeX comment. The script's docstring lists what
   the check covers and skips. Zero runs checked means the check was
   inconclusive. Read captions and short sentences against the PDF by hand.
6. **Report** substantive changes separately from wording changes, and say what
   a prose edit cannot fix, such as a missing experiment or a positioning
   problem.

## Hard constraints

- Never drop a number, citation, or caveat to make text shorter. If space
  forces a cut, cut a redundant example or float first and move its numbers
  into the text. Remove evidence only when the brief authorizes cuts or the
  authors approve the specific removal.
- Never strengthen a claim by rewriting it. "determine" is not "predict", and
  "rules determine" became "choices shape". New evidence can justify a
  stronger claim in a separately reported revision.
- Never use a term before it is defined.
- Never delete LaTeX comments. Archive cut detail as a comment that points to
  the commit that held it. Never add a comment inside a paragraph, because a
  comment line between two sentences is one rewrap away from swallowing the
  next sentence. Provenance notes and open questions go in the project's todo
  file or docs. Archived cuts go at the end of the file or above the
  paragraph, each on its own line ending in a newline.
- Do not trim for a page limit while the text is still being worked on.
  Fitting the page limit is a separate, final step the author asks for.
  Trimming during drafting is where the risky edits come from.
- Do not use em dashes in new prose. Do not use the middle dot (" · ") as a
  separator anywhere in the paper. Do not use a colon as the default joiner
  between a claim and its explanation (rule 11). Write `Figure~\ref{fig:x}a`,
  never `Figure 5[a]`.
- Name machines by role, never by hostname, anywhere that reaches the PDF.
- When the venue allows and AI tools were used, disclose them, naming only
  the tools actually used. Leave acknowledgements out of a double-blind
  submission. The authors' usual wording, adjusted to the tools used, is "We
  used Claude Code and ChatGPT to assist with code and writing. The work is
  otherwise the authors' own."

## Commit messages for polish commits

Say what was cut and why, and name the pattern ("repeated ', not X'
appositives", "topic sentences that restate the paragraph following them",
"lab-notebook vocabulary"). State the verification ("nothing dropped against
the pre-round source", "all 29 numbers trace to the body verbatim", "body
stays at 11 pages"). Record rejected proposals too, so the next pass does not
reintroduce them.

## Revising this skill

Every file in the skill states rules, reasons, and examples with no source
attribution. The repo is public, so paper names, venues, commit hashes,
reviewer quotes, and labels standing in for them stay out. Use the "(one
source)" and "(heuristic)" markers to say how strong a rule is. Examples are
adapted from real revisions, with names and distinctive numbers changed.

Agents imitate the prose of their instructions, so this file follows its own
rules outside quoted examples. After a revision, run the two commands below.
Check instructional prose separately from quoted examples and code. Report
retained exceptions that matter, and group recurring false positives by
category.

```
scripts/prose-lint.sh -c negpar,colon,semicolon,weasel,emdash SKILL.md references/*.md
scripts/tests/run.sh
```
