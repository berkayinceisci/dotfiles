# Structure: paragraphs, sections, floats, numbers, claims

Rules for paragraphs, sections, floats, numbers, and claims, with before and
after examples. Reviewers rarely object to word choice. They object to
density, missing definitions, narrated graphs, undefined data points, and
claims the evidence does not carry. A rule marked "(one source)" rests on a
single paper or a single reviewer. A rule marked "(heuristic)" is guidance
from outside the papers.

## Paragraphs

- **One claim per paragraph.** The paragraph's purpose sentence comes first,
  then mechanism, then numbers as support, then an explicit consequence if
  there is one.
- **Insight-first.** The run-in heading (one source) or first
  sentence states what the result reveals, not the condition under which it was
  measured. `\para{1:1 ratio.}` became `\para{Placement quality, not sampling
  rate, separates the systems.}`. Another became `\para{When promoting more
  hurts.}`. First sentence: "The one solo loss is diagnostic." Numbers follow in
  parentheses: "(80% vs. 83%)". Every loss gets a mechanism: "because hint faults
  and hotness counters promote frequently touched pages whether or not their
  misses stall the CPU". When no mechanism has been measured, say the cause
  is unresolved, or name the candidate and what would test it. An invented
  explanation is worse than an open one. Where the rival leads is stated
  plainly ("Baseline X leads the weighted-MLP policy on bc_kron (75% vs
  74%)").
- **Purpose first, declarative numbers, earned consequences.** The paragraph
  opens with what it establishes ("Merging's
  contribution is already in every measurement."), names the mechanism with a
  cross-reference to where it was introduced, states numbers flat ("accounts for
  70% of local bandwidth at 4 KB"), and announces consequences only when they
  follow in the same paragraph ("Two consequences follow. The deficits reported
  elsewhere ... And merging is a concurrency-era lever ...").
- **The mechanism-section template (one source).** Each mechanism section
  opens by naming the assumption, the property that breaks it, the state left
  behind, and who pays, in prose. The experimental configurations lead, and
  the controls follow. Each mechanism section ends by stating where the
  result applies and which nearby cases it excludes.
  Write the template's slots as verbs. The template nouns ("the
  state left behind is", "the payer is") became "The allocator call path then
  pays for the cache contents through ...".
- **No topic sentence that restates the paragraph following it.** Examples
  are "GAPBS shows the favorable case",
  "The direct intervention changes only the interval", and "cppcheck provides
  the allocator-side intervention". If the first sentence is a label for the
  paragraph, delete it and let the paragraph start on its first fact.
- **No paragraph-final restatement.** "cut two paragraph-final restatements".
  "shorten the caption, which restated the sentence above it". "cut the
  conclusion's redundant final sentence".
- **Transitions must carry a relationship.** "Adding 'therefore,' 'furthermore,'
  or 'we next' cannot repair a missing premise. Prefer reordering, combining, or
  removing disconnected material to adding repetitive bridge text." Roadmaps
  are cut when they restate nearby headings and kept when they orient across
  a long distance. An introduction roadmap that orients the whole paper stays,
  and gets completed.
- **Sentences: one claim each.** "overloaded multi-clause sentences split into
  clean ones, verbs restored". A sentence over 40 words is a prompt to
  reread. The usual fix is "Split setup, mechanism, and consequence into
  separate sentences."
  A period replaces ", where / , and / but the" chains. A semicolon can
  replace the chain only within rule 11's ration. Beware the
  opposite failure. Participle folds ("never releasing below", "validating",
  ", each paired") can make sentences long again, so revert them where they
  do. Length alone is a
  prompt to reread. A 45-word sentence that states one cause and its effect
  can stay. Splitting every sentence to the same short length makes the text
  monotonous.
- **Fix register phrase by phrase and keep the structure.** Informal phrases
  get replaced with the literal statement. Examples are asking whether one
  system "actually beats" another, calling a problem harder than it looks,
  saying a component "has to want" a resource back, calling a trade-off not a
  bargain, and praising a plot's shape as visually appealing. The claim-first
  paragraph structure stays. Economic metaphor, such as calling a trade-off
  a bargain, tends to recur through a whole paper once it starts (one
  source).
- **Avoid "arms" for the variants of an experiment.** It is not
  common vocabulary in systems venues.

## Headings, run-in leads, caption titles

- Section titles and subsection titles are **descriptive noun phrases** naming
  what is done or shown. "Request Timing: Benefit Above, Cost Below" became
  "Changing When a Request Is Issued". "Charge the Execution That Pays"
  (imperative) became "Accounting for the Whole Execution".
  "Three Ways a Write Path Fails" became "Occupancy, Delivery, and Dependency
  Limits". "The Access Path" became "From a CPU Load to an SSD Access".
  Parallel sections read in parallel: changing when a request is
  issued, changing what crosses the boundary, avoiding the device for selected
  accesses.
- Run-in bold leads are **topical nouns**, not verdicts (one source). "Yet
  ordinary Linux workloads lose anyway." became "Software limits on remote
  writes.". "Blind spots define the method." became "Scope.". "Real workloads
  remain the harder test." became "Workload validation.". Sentence case.
- Papers differ on run-in leads (one source each). One turns the lead into
  the result's claim as a full sentence, and another turns verdict-like leads
  into topical noun phrases. Keep one form per paper.
- Replace numbered labels such as "Challenge 1" and "Finding 2" with
  descriptive names (one source).
- Titles and heads reuse the paper's own vocabulary (one source). A title
  proposal built on "assumption" was rejected because "the paper never names
  an assumption; its own vocabulary is limits, boundaries, and paths".
- Caption titles are one-line noun phrases that name what the float shows,
  measured against the real column budget. "The Same Device Costs Different
  Programs Very Differently" became "Per-program cost of one device". "Size does
  not predict the penalty" became "Footprint against penalty". "Disabling late
  lookahead keeps the early gain" became "Effect of gating late lookahead".
  "One write, three paths" became "QD1 write
  latency by access path". "What merging was quietly contributing." became
  "Effect of request merging on write bandwidth.".

## Captions

- Two or three rendered lines. Detail moves to the sections.
- A caption says **what is plotted, units, and what the glyphs mean**: "The
  caption still carries what the glyphs mean, which is the part a reader cannot
  get from the body." Legend keys as colon pairs:
  "L1Lat/L2Lat/L3Lat: miss latencies; L3MLP: LLC-miss MLP".
- A caption says what the figure shows and leaves the results to the text.
  Results and r values move into the body or comments. "Each
  point is one colocation experiment. r = +0.91 (local) and r = +0.96 (remote)."
  became "Each point represents one colocation experiment, grouped by memory
  placement."
- Replication counts: one blanket sentence in Method ("repeated at least three
  times") replaces per-caption "Medians of three runs" (one source). State
  whether a number is a mean or a median where it matters.
- Schematics are labeled as such (one source): "Schematic. The shape of an
  occupancy-limited path."
- Define every plotted variant, baseline label, and data point in the caption
  or the text, and say why each configuration was evaluated. A reader who
  cannot tell what a point means cannot judge the result.
- A caption must match its float after every revision of either. A caption
  that describes a mark the table does not contain is an error a reviewer
  will find.
- Subplot references: `Figure~\ref{fig:x}a`, rendered "Figure 5a", never
  "Figure 5[a]".
- When a figure is enlarged or clarified, drop the prose that now only restates
  it ("drop prose the enlarged Figure 9 now states").

## Numbers

- **Keep every number. Add none.** Moving a table's numbers into prose must
  carry all of them over. When a table is cut down to its labels, every
  number it held goes into the prose, because a number lost in the move is
  evidence the reader no longer has. A round that drops numbers it should
  have moved has failed. Restore the numbers before any other edit. A
  drafting brief says "Keep every number that the brief does not tell you to
  remove; add none." A review lists "every number in the revision that is
  absent from the brief or the original section, quoted".
- **Every headline number is locatable.** Reviewers check headline numbers
  against the figures, so each one must be traceable to a figure or table by
  workload and configuration. Flag a headline number that cannot be traced
  for the authors to resolve, and do not delete it during polishing. The
  flag names the two fixes. Tie the sentence to the figure or table,
  workload, and configuration that produce the number, or drop the number
  from the headline. Reviewers discount a headline number they cannot trace.
- **Say what each number measures**: "je holds 98% on 644" became "je's
  coverage at peak anonymous memory on 644 is 98%". "the
  graph read is served 94.6% from the backend" became "the graph read's NAND-read
  bytes are 94.6% of its CXL-read bytes". Name numerator, denominator,
  and baseline.
- **One measurement layer per comparison.** A sentence that compared
  "application-meter OLTP against device-meter checkpoint numbers" was cut, and
  all checkpoint numbers moved to device bandwidth. Percent-of-all-DRAM was
  unified across subsections.
- **Plain digits.** No `$\sim$` before an exact figure ("matches local at 2.9
  GB/s"). Ranges as "4.3--340 ms" not "anywhere from 4.3 ms to
  340 ms". "holds fourteen times less at the device" became "holds
  one-fourteenth as much".
- **At most two significant digits for ratios and speedups (one source).**
  "4x" rather than "4.0x". Measured values keep the precision the evidence
  supports, and exact counts and identifiers are never rounded.
- **Human-scale over false precision**: "0.0000152" became "essentially zero".
  "0.012% of allocations" became "about one allocation in 8,000". Round or
  replace a value only with the authors' approval.
  Otherwise propose the change in the report and leave the number in place.
- **Counts replace vague quantifiers**: "Most application configurations have
  several competitive allocator choices" became "372 of 382 application points
  have at least two allocators within 5%". "half again as
  much" became "47.5--49.8% more". "(tens of microseconds per
  invocation)" became "(microseconds per invocation)" because that is what the
  data said.
- **Numbers are support, not subject.** "Gather lookahead removes 92.1% of
  PageRank's demand misses and leaves 95.9% of its link traffic." has a concrete
  subject and the numbers attached. "An intervention can remove 92.1% ..." had
  an abstract subject and a modal.
- **State the direction that was measured**: "merging costs bandwidth (-9%
  RDMA, -24% TCP)" became "disabling it raises bandwidth by 10% on RDMA and 31%
  on TCP".
- **Headline results are speedups against a named baseline**: "improve PageRank
  and SSSP performance by 1.50x and up to 1.15x" against "unmodified kernels".
  Convert a runtime reduction r with speedup = 1/(1-r), and never report it as
  a throughput increase. "speedups of 4.2x over host baselines
  and 1.6x over the strongest prior system, on average." replaced a
  three-statistic sentence. The short form fits an abstract or introduction.
  Keep the maximum, the geometric-mean qualifier, and the per-workload
  baseline in the evaluation section.
- **Each numerical result has one primary home.** The conclusion synthesizes
  and does not repeat.

## Claims and evidence

- Causal verbs only where the design is a controlled intervention. "shows",
  "establishes", and "demonstrates" need evidence that covers the claim's
  scope. The controls, the uncertainty, and the alternatives left open matter
  more than the run count. Flag these verbs when the evidence does not
  support the claim's scope. Repeated runs of an uncontrolled comparison do
  not fix that. A single-process comparison is never phrased as a general
  property.
- Epistemic verbs by evidence grade, upgraded when evidence lands: "tracing its
  assignments shows that this workload's data files are labeled warm" was first
  narrowed to "The observed behavior is consistent with ... We infer that
  placement from the device-side occupancy", then, after an eBPF trace was
  collected, became "An eBPF trace of F2FS's write-hint assignments confirms it".
  Match hedging to the evidence. Do not weaken a claim the evidence fully
  supports.
- "the measured 271 us consists of three fabric writes" became "is consistent
  with three fabric writes ... the raw trace behind this decomposition was not
  retained, so we treat it as an illustration". Say what was not
  run as a fact, not as an apology.
- Answer a suspected confound with an experiment that controls it, then state
  what the controlled run showed. When a solo-performance gap may come from a
  difference in sampling period, rerun at a matched period and report whether
  the gap remains.
- Caveat lives in the same sentence or the next one as the claim it qualifies.
  A caveat that appears three times in an introduction is reduced
  to one statement at the experiment and one in the limits.
- Search before submission for: undocumented, all, always, guarantee, exact,
  perfect, state-of-the-art, first, no existing framework. Prefer "protected"
  and "best-effort" over absolutes, and "to our knowledge" and "not well
  supported by prior systems" over priority claims. Also search for a claim
  that is asserted where it should be shown, and for caveats dropped when a
  section was compressed.
- Related work: argue from the paper's own counterexamples ("Each
  single-boundary account is individually correct and jointly misleading, which
  is the argument for measuring them together"), not from "we
  do not claim the first characterization". Do not enter novelty contests the
  paper does not need to win. A contribution list that advertises what the
  related-work section concedes "argued against itself".
  Concede a true overlap first and bound it: "same signal, different setting".
- Do not promote a heuristic to a validated predictor, a hand-selected setting
  to an automatic policy, an analysis prototype to an evaluated compiler, or a
  fixed-sweep timing to equal-accuracy completion. Do not
  imply full formal optimization if the system does not do it.
- Distinguish programs, workload configurations, paired runs, and repetitions.
  Never inflate a workload count.

## Abstract

The abstract follows this order: the problem and gap in one or two
sentences, the characterization and the insight it yields, "Guided by these
findings, we design ...", why each additional mechanism is needed (a reason
for each one), and one results sentence against a named
baseline. Under 200 words. No reversal counts or mechanism inventories. No
generic significance line after the results. Do not open on a review argument
("falsify three proxy inferences") or a broad technology preamble.

## Introduction

- Open on the concrete number or paradox, not the truism: "Returning freed pages
  ... is normally understood as a trade: give back memory, pay a little time."
  became an opening on the datacenter tax with a published fleet-wide number.
  The policy paragraph ends on the research question.
- The order that holds up in review is landscape and opportunity, downside
  and research question, the challenges, prior work and the exact gap
  (conceded, not dismissed), insight and method, findings and what they
  imply, designs and evaluation highlights, and contributions. An
  introduction that "reads partly like a feature list" gets reframed as
  "problem -> challenge -> insight -> mechanism -> evidence".
- State the core thesis once and do not re-derive it in every section. Text
  that re-derives it reads as a series of separate claims, and the reader
  loses the developing argument. Introduce one concrete example early, such as one
  foreground/background pair, and carry it through the paper.
- A taxonomy must not carry the argument. An intro that "spent a dense paragraph
  drawing definitional boundaries ... before reaching a single result" was "the
  shape of a taxonomy carrying the argument rather than the argument carrying
  the taxonomy". Introduce a technique with one clause saying
  what it does before using its name in results.
- Cut the rhetorical research question, the softened contribution bullets, and
  framings like "seven policies survive this procedure".
- Move the motivation figure into the intro if reviewers say the design's
  necessity should be established earlier.

## Background and motivation

These are organizing defaults (heuristic), and the venue and paper type take
precedence.

- Background supplies only the prerequisites the design and evaluation use.
  Each term or mechanism it introduces is used later, and one that is not
  gets cut. Define it once here and reuse the same name (the terms-table
  rule).
- Motivation establishes the unresolved problem with the paper's own
  evidence. One measurement or example shows the gap and carries forward as
  the running example. The section ends with the property
  the design must have. A preview of the design belongs in the design
  section.
- Keep the two apart when both exist. Background that argues, or motivation
  that teaches, makes the reader wait for the point.

## Related work

- Organize by the dimensions that matter to the contribution, such as what is
  measured, at which layer, and under which assumption. Each group ends with
  the specific difference from this paper (heuristic).
- Argue from the paper's own counterexamples and concede true overlap first,
  then bound it. "Claims and evidence" above has the examples. Do not enter
  novelty contests the paper does not need to win.
- Describe what prior work does in its own terms before saying what it lacks.
  "X does not handle Y" needs a reason the reader can check (heuristic).

## Tense, person, and typography

The table records the forms the papers use in their submitted text, with
comments excluded. Follow the template and the paper's established forms
where they differ.

| convention | common practice | example |
|-|-|-|
| tense for method and results | present, by a wide margin | "we run each experiment at least three times" |
| tense for one completed observation | past, in one method or result sentence (one source) | "we measured 7.7M promotions under Baseline X" |
| tense for design and figures | present | "The \sys{} prototype uses Intel PEBS/LDLAT". "Figure~\ref{fig:cat-sens} shows three representative results" |
| person | "we" for the authors' actions, the system by name or macro | `\newcommand{\sys}{Name\xspace}`. `\def \sys {{\textsc{Name}}\xspace}` |
| unit spacing | a thin space is most common. A normal space also appears, and some text mixes normal spaces and no space | `4\,KiB`. `4 KiB base pages`. `writes 4\,KB`. `32GB DRAM` |
| KB vs. KiB | both appear, KB more often in numeric literals | the frequency does not say which unit was meant, so check before changing |
| citation spacing | `~\cite` in most direct citations. Some text mixes forms | `CPU2017~\cite{speccpu2017.web}` |
| references | `Figure~\ref{...}`. Standalone `\autoref` needs no tie | `Figure~\ref{fig:instruments}` |
| e.g. | followed by a comma in prose. The literal form and the `\eg` macro are about equally common | `(\eg, matrix multiplication, 2D convolution)` |
| compound modifiers | hyphenated before a noun | `dual-socket`, `single-threaded` |
| heading case | title case for headings. Run-in leads in one paper use sentence case | `\subsubsection{SSA-Level Optimization}` |

One form per paper is the rule that survives the inconsistency. A polish pass
that finds `4 KiB` and `4\,KiB` in the same paper picks the dominant form and
reports the change. It does not import another paper's convention.

## Information order

These reader-expectation principles are tendencies (heuristic). Apply them where a sentence is hard to follow. The example
sentences in this section are constructed for illustration.

- Old before new. The start of a sentence links back to what the reader
  already has, and the end carries the new information and the emphasis. In
  "Promotions stall the CPU for 340 ms. That stall comes from page-table
  updates under the mmap lock.", the second sentence opens with "That stall",
  which the reader already has. Written as "Page-table updates under the mmap
  lock cause that stall", it opens with new material and leaves the link for
  the end.
- Subject near verb. "The policy, which samples PEBS records every 10 ms and
  ranks pages by their stall time over a sliding window, promotes" makes the
  reader hold "the policy" for 18 words. Move the clause after the verb or
  into its own sentence.
- The subject is whose story the paragraph follows. In a paragraph about what
  the kernel does, start with the kernel. In a paragraph that follows a page
  through migration, "The page is then copied to the fast tier" is the better
  sentence even though it is passive.
- Name a referent when two are plausible. "This" after a sentence with two
  candidate nouns becomes "This delay". After a sentence with one candidate,
  it stays.

## Contributions

- "We make three contributions:" attaches to the end of the preceding
  paragraph. It is not a paragraph on its own. Adjust the count to the truth.
  Exactly three is the common case.
- Each bullet opens with "We" plus a precise verb ("systematically
  characterize", "design", "develop"), carries its numbers inline, has no bold
  label phrase, no section reference, no slogan. "A phenomenon. Disaggregation
  exposes ..." became "We show that disaggregation exposes". "A
  systematic characterization of CXL-SSD performance" became "We systematically
  characterize CXL-SSD performance".
- Each contribution names a claim and the evidence class that supports it. A
  contribution bullet states a supported claim instead of repeating an
  inventory of findings, such as a single bullet cataloguing eight findings.
- No defensive paragraph after the list.

## Design and implementation sections

- Problem, observation, design choice, implementation, evaluation, in that
  order. Define data structures, symbols, terms, and acronyms before using
  them, and expand every acronym at first use. A dense characterization or
  design section gets a terms table. Show what happens to an actual access or
  graph before generalizing.
- Separate design reasoning from Linux/Intel engineering detail. Formal
  design-section terms, such as the names the design gives its state
  objects, do not appear in abstract, intro, background, or conclusion (one
  source).
- Explain why, not only what. One end-to-end worked example on one
  foreground/background pair or one program carries the design.
- An implementation paragraph lists components as a parallel noun list (one
  source): "a Name.accel("xpu", params) call in the DSL, a code emitter in
  the compiler, and a dispatcher in the runtime."

## Evaluation

- Pose the questions in prose, not an itemize (one source): "Our evaluation
  asks four questions: whether ..."
- Platform paragraph says what runs where, not why that fidelity was needed
  (one source): "The complete host, NVMe, FTL, flash, and firmware path runs
  in FEMU" replaced a paragraph beginning "Evaluating a full-stack ISC system
  requires both end-to-end system fidelity and component-level cycle
  accuracy."
- **Explain graphs instead of narrating them.** A narrated subsection recites
  scores in figure order, for example eight sentences with about fifteen
  normalized numbers and a single explanatory clause. Restructure such a
  recital into a few claims, each with its mechanism.
  Discuss every variant of the system that a figure shows.
- When a configuration wins on one workload and loses on another, explain the
  trade-off with a model the reader can check. A roofline-model paragraph
  explained why one configuration beat host execution on one workload and
  lost on another.
- Check each verb against the numbers it describes. Explaining a result
  exposes contradictions that narration hides. Text that said a baseline
  "degrades" while quoting the same value at both ends was describing a flat
  line, and the rewrite read it as a failure to use the larger budget.
- Comparison figures carry error bars. Without them a reader cannot tell a
  small win or loss from noise.
- Every case where the system ties or loses gets a stated reason, noise or
  mechanism, with error bars. When neither has been
  measured, the text says the cause is unresolved. Baseline omissions are
  justified architecturally ("Baseline Y omitted, same global-MLP family as
  Baseline X").
- Define every policy, configuration, and rule the text uses, including a
  policy that appears only as a table column header. Define table symbols and
  the labels in a table's rows in the text, so that no two can be confused.
- Use one name per metric. Three names for one metric read as three metrics.
- Do not spend several figures on a relationship the reader already expects
  (one source). Cut to the figures that carry the argument and give the space
  to the evaluation narrative.
- Unify the normalization convention across subsections.
- A result sentence has one statistic phrasing. Name the statistic once in
  Method and say "on average" thereafter.

## Limitations and conclusion

- Each limitation is one sentence, ending in what is planned when the authors
  have a plan. A long write-intensive discussion became "Write-intensive
  workloads would benefit from write buffering and coalescing, both planned
  extensions." Do not invent a planned extension to close the
  sentence. "We have not evaluated X" is a complete limitation.
  A long bulleted limitations section becomes one paragraph.
- The conclusion argues rather than recaps, as in "costs land
  outside allocator code, the method replaces guessing, and the properties that
  decide a policy's sign are ones the application knows and has no way to
  express". Make the point once. End on the open problem.
- Finding boxes, if used, hold the rule alone in about 40 words, without
  restating the evidence (one source). The alternative is to fold them into
  prose entirely.

## Page-budget cuts

- Delete redundant subsections and floats before shrinking figures or fonts.
  Preserve figure legibility when cutting to the page limit. Do not
  "compress explanations or shrink fonts, margins, or template spacing".
- When an extra page is granted for a stated purpose, such as figure
  legibility, spend it on that purpose and not on more prose.
- Merge tables with identical columns. Drop a float whose numbers the prose
  already carries. Fold a one-result subsection into the section its result
  supports.
- Archive deleted detail as a LaTeX comment with the commit that held it
  ("% Original caption detail", "git show <commit>:<file>").

## Rebuttals and revision responses

- Concede true points in the first sentence, refute misreadings firmly and
  politely, use one hedge per claim, and avoid defensive phrases such as "we
  do not hide". When a paper calls a documented feature undocumented, the
  response concedes that first and then bounds the real contribution, such as
  recovering an encoding the documentation does not give.
- Every "we will add X" is a hard deliverable. Reviewers check the revision
  against each promise.
- Tag revised sentences to the reviewer question they answer
  (`\reviewer{Q}{B7,C2}`) and strip the markup before
  submission (one source).
- Explain a marked-up PDF honestly: "Blue marks new sections and individual
  sentences whose claims changed. It does not mark the extensive editorial
  rewriting, which would make the document unreadable as a diff."
- The acknowledgement reads "We used Claude Code and ChatGPT to assist with
  code and writing. The work is otherwise the authors' own."

## What prose can and cannot fix

When asked to polish, say which weaknesses a rewrite can address and which
need an experiment or a reframing.

- Scope and framing objections are often writing fixes. A request to frame a
  system as an observability substrate instead of a complete enforcement
  system, to state its virtualization assumptions, and to say what reliance
  on vendor-specific features means for generality can be answered in the
  text. Add a scope paragraph, keep the terminology consistent, and state the
  fallback path.
- Polish does not fix positioning. When a paper is rejected for limited
  novelty, more rounds of polish do not address it. Identify whether the
  weakness needs new evidence, a different contribution, or reframing.
- A low writing score usually means missing explanation. When a review calls
  the writing poor, check first for a missing mechanism, such as how the
  system decides what to offload and how its simulators connect. An
  end-to-end worked example and a platform paragraph that says what runs
  where fill those gaps.

## Revision workflow

- Proposals live in the LaTeX as colored text with their justification (one
  source). For example, blue marks an edit, orange a proposal, and red a
  removal flag.
  Accepted ones become plain text. All color is stripped before submission.
- A whole-paper read after every round, so every paragraph is reviewed after
  it is written.
- A model-produced rewrite is adopted paragraph by paragraph, never wholesale.
  Take the new version only for the paragraphs it improves. A wholesale
  splice can silently drop whole paragraphs, such as the controls.
- Track the prose lint until every hit is fixed or kept with a named reason
  in the report, before calling a round done.
