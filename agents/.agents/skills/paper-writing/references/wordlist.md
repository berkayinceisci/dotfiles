# Word and phrase list

Sections 1 through 7 list words and phrases to remove or replace, each with
a replacement that worked in context. Section 8 lists the standard LLM tells,
which are banned outright.

Replace **by sense**. The same banned word takes different replacements in
different sentences, so no entry has one fixed substitute.

Entries differ in strength. In the polished papers, starve, currencies,
novel, actually, exactly, genuinely, "Together," and "That is" were removed
every time. Thus, However, Consequently, wall, lever, price, significantly,
and "rather than" were thinned. For most of these, between a tenth and a half
of the uses survived, and for "rather than" most uses survived. Cut the
reflexive uses and keep the ones that carry a logical step or name the
literal quantity.

## 1. Metaphor nouns and verbs (replace with the literal quantity or mechanism)

| banned | replacement |
|-|-|
| wall | throughput limit, delivery limit |
| price, prices, priced | measures, cost |
| tax | cost. Keep it only in the cited term "datacenter tax" |
| lever | mechanism, setting, knob when literal |
| subsidy, gift, emptier, pulled, buys | contribution, effect, positive, enabled, supplies |
| starve, starved | occupancy-limited |
| crowd, funnel, grip, loom, all along | the named quantity |
| currencies | costs, quantities |
| bet, bets, meter, meters, payer | assumptions, count of events times cost per event |
| purchase, bill, bargain, want (the BG has to want) | trade, cost, saving, must benefit from |
| trusts no passive signal | periodically removes one way and retains the release only when |
| visually appealing sawtooth | reallocates constantly |
| bridges (compiler bridges X and Y) | lowers X into Y |
| patchwork | single-layer solutions |
| beyond the reach of | that prior systems cannot express |
| expose (capacity) | serve, expand |
| half again as much | the exact percent |
| finishes sooner | runs faster |
| quietly, silently (converts, contributing) | drop the adverb |

## 2. Intensifiers and hedge adverbs (delete; occasionally replace with a count)

actually, exactly, genuinely, merely, essentially,
precisely, quietly, simply, nevertheless, more importantly, vastly, just,
explicitly, especially, accurately, completely, massively, fundamentally, easily,
seamlessly, by design, crucially, significantly, clearly,
obviously, central (the central challenge), critical (critical insights),
dimensionless, additional (when it adds nothing), huge, tiny, remarkably,
surprisingly, interestingly, substantially, relatively, extremely, quite, very,
fairly, mostly, largely, many, various, several, few, vast, excellent.

The last fourteen are a standard weasel-word list, which the lint script
checks. "many", "several", and "most" become counts, as in "372 of 382
application points have at least two allocators within 5%".

Examples: "It is especially effective for fs_mark" became "It suits fs_mark".
"a mechanism that never reverses anywhere in the suite" became "never reverses
in our suite". "can also be easily extended" became "can be extended to
priority-based or QoS-aware policies".

## 3. Connectives and sentence openers

| pattern | replacement |
|-|-|
| Thus, | ", so" joining the previous sentence |
| Consequently, | "therefore" after the verb, or ", so" |
| However, | drop, or ", but" |
| Since X, Y / Because X, Y | X, so Y |
| While X, Y (contrast) | X, but Y |
| In particular, | drop |
| Together, / Overall, / In sum / Moreover / Conversely / Note that | drop |
| That is / which is why / In other words | drop or colon |
| Here, "memory-bound" means | "memory-bound" means |
| That number is misleading, though. | That number is misleading. |
| Nor is it simply X. (dangling after a cut) | The limit is not X. |
| In this paper, we present | We present |
| This paper makes three contributions: | We make three contributions: |
| Our key insight is that | state the insight as a declarative sentence |
| The key question is: *italic question?* | We ask which ... and which ... |
| Crucially, Figure N shows that X | X (Figure N). |
| We can observe that X | X |
| Table N shows that these dimensions are fragmented | shows these dimensions fragmented |
| More strikingly, across three independent blocks, | drop |
| The exception is informative. / It can. / They establish the result that matters here | delete |
| Two terms recur in the survey statistics. An item is | An item is |
| Two responses follow. (transition stub) | delete |
| Our evaluation aims to answer the following questions: itemize | Our evaluation asks four questions: whether ... |
| After compilation, the system performs a series of coordinated steps to set up and launch offloading, as illustrated in Fig. | As illustrated in Fig., the compiler produces |

Do not add em dashes. When editing, convert existing ones to commas, ", so",
or a sentence break. Some papers removed all of them and others about half.
The middle dot as a separator is banned outright, as in "Workload · Config ·
Period", "Fig. 3 · Latency vs. load", or `$\cdot$` between words. The ban
applies in captions, legends, headings, author lines, and tables. The dot
stands in for a relationship the writer did not name, so the replacement is
the punctuation that names it.

| what the dot separates | replacement | example |
|-|-|-|
| facets of a caption or heading | rewrite as a phrase, or put the configuration in trailing parentheses | "Latency against load (4 KiB, random reads)" |
| key-value pairs | "=" with commas. For a long list of pairs, a small table or a sentence in the caption | "period = 1 ms, threads = 8" |
| two alternatives or two sides of a comparison | "vs.", "and", or a slash when space is tight | "FineList vs. LazyList", "read/write" |
| two words in a diagram or TikZ node | a line break (`\\`), a slash, or a compound when one word qualifies the other | a "queue $\cdot$ tier budget" node becomes "queue\\tier budget" or "queue / tier budget" |
| author lines and footers | commas between names, superscripts for affiliations, a new line for the venue | |
| items inside a table cell | split into two columns when the items are separate data fields. A single compound value such as read/write can stay | |
| running text | no glyph; write the sentence | |

`\cdot` as multiplication in math stays. The bullet that `itemize` draws
marks list structure and stays. The slash is the fallback for labels with no
room for words, and the lint does not flag it.

## 4. Negative parallelism

Patterns: ", not X" appositive, "X, not Y", "not X but Y", "rather than"
used as a tic, "X instead of Y" used as a reflex, and "is not a Y, it is a Z".

| before | after |
|-|-|
| We claim observed mechanisms on these hosts, not a predictor: no held-out prediction test was run. | We claim observed mechanisms on these hosts; no held-out prediction test was run, so nothing here is a predictor. |
| This is measured attenuation, not immunity: | This is measured attenuation when ...; it does not establish immunity, because |
| What removing walks is worth is a fit, not a prediction. Over 140 Redis cells | What removing walks is worth is a fit over 140 Redis cells |
| the gap is a witness, not an oracle, and it does not say which policy or why | the gap witnesses that fact without naming the policy behind it |
| so its lower BG cost comes from sacrificing FG protection, not from a better allocation. | so its lower BG cost comes from sacrificing FG protection. |
| use established techniques as probes rather than propose a new prefetcher | use established techniques to perturb different boundaries; we propose no new prefetcher |
| tcmalloc refers to this allocator rather than gperftools | tcmalloc means this allocator, not gperftools |
| This is Little's law, and we claim no novelty for it. | deleted |
| We claim no new technique (three times in the intro) | once, at the experiment and in the limits |

Allowed once per paper as a signature line ("a witness, not an oracle").

### 4a. Cleft reveals and matched openers (heuristic)

A cleft such as "What fails is the validation", "The reason is that", or "It
is the lock that" delays the point to set up a reveal. It belongs to the same
family as the ", not X" contrast. A pair of adjacent bullets or sentences
that open with the same words repeats a shape without adding information.
Both pass the deletion test only when the contrast is itself the fact.
Holding a lock versus holding the invariant is content. "because it is
simpler, not because it is needed" adds nothing.

| before | after |
|-|-|
| Fairness of the locks doesn't help because A is never stuck waiting. What fails is the validation. | Fairness of the locks does not help because A is never stuck waiting; the validation fails. |
| The reason is that pred may be unlinked between the read and the lock. | pred may be unlinked between the read and the lock. |
| because it's simpler, not because it's needed | for simplicity; the lock is not required for correctness |
| contains() would not be wait-free anymore. / contains() would not be read-only anymore. | contains() would lose both wait-freedom and its read-only property. (or keep both bullets and vary the opener) |

Keep: "only guarantees that A gets the lock, not that pred is still in the
list" (the negated half is the mistake the reader would make).

## 5. Lab-internal vocabulary (replace by sense; define what stays)

Rows that name one paper's domain terms show a pattern. Each concept gets one
name, and the reader's term replaces the lab's. Do not copy the literal
substitution into an unrelated paper.

| internal word | replacements by sense |
|-|-|
| arm, arms | control (baseline), build (binary), configuration (setting), run (one execution). The word is uncommon in systems papers |
| campaign, campaigns | experiment; runs when a set of executions |
| cell, cells | allocator-workload combination; the point |
| probe, probes | experiment, test; keep only for a microbenchmark |
| intervention(s) | optimization, change, experiment |
| worker(s) | thread(s), to match the figures |
| retained record, surviving record, retained cells, proxy falsification | drop the report-like framing |
| census | count. Keep it only as a defined term ("occupancy census") |
| Channel A / B / C | allocator execution / kernel memory management / application memory access |
| three-arm | three-way |
| pooling | global MLP, everywhere |
| churn | convergence transient |
| reconstructs (a signal) | estimates |
| latency-selective | latency-filtered |
| undocumented | under-documented (the filter is documented, its encoding is not) |
| Device truth | device-side measurements |
| progress (CPU makes progress) | retire instructions, execution time, accuracy of the computed scores |
| gmean / geometric-mean in prose | "on average", with the statistic named once in Method |
| filter ratio / reduction ratio / filtering rate (three names) | filter selectivity, one name |
| process block, block-to-block variation, three blocks | run each configuration three times, each in a fresh process and in rotated order; run-to-run variation; three rounds of fresh processes |
| bear on, bears on (evidence that bears on a claim) | supports, qualifies, tests; name what the evidence does |
| fix, fixed (a parameter, a setup, a choice) | choose, chosen, set, held constant; "fixed the programs" reads as repairing a defect |
| gate, gated, gating (a policy that turns something off) | switch off, turn off after, disable in the phases where. Established hardware terms such as clock gating and power gating stay |
| gated, gating, phase-gated (prefetch policy) | turned off in the phases where it does not help; switched off after phase N |
| hints, hints-off build, hints-on build | prefetch instructions; the changed loop without the prefetch instructions; with them |
| stock (kernel, build) | the original program, the unmodified program |
| always-on policy | lookahead left on for the whole run |
| graph kernel (in a paper that also discusses the OS kernel) | graph program, graph workload |
| scan-suppressed control, scanning suppressed | a run that starts from the same initial placement with migration turned off |
| stall-based ranking, criticality | ranks pages by how long the CPU waits on them |
| elapsed time / runtime / traversal time (three names for the primary metric) | traversal time, defined once in Method as the wall-clock time of one kernel invocation |
| 15 to 30 us, regions of 8 to 64 GiB, one to sixteen threads (a range written with "to") | 15--30 us, 8--64 GiB, 1--16 threads; "from 5.6 to 13.2" only for a change along an axis |
| placement of "only" | Prefer before the main verb, and move it there during editing unless that changes the intended meaning or introduces ambiguity. |
| lead time (prefetching-literature term, undefined) | "issue the request early enough that the data arrive before the program needs them"; "requests issued too late" |
| on/off/on triples (protocol name in a caption, undefined) | Drop it from the caption. If the drift bound matters, say "runs with the prefetchers on, off and on again in one session" in the body. |
| annotation (for the primitive) | primitive |
| node07, lab-gpu2 (hostnames) | the target host, the initiator host, pair B |
| Finding #N, Challenge N | descriptive names (one source); fold finding boxes into prose |
| 4 GB when GiB is meant | 4 GiB |

Expand each acronym at first use ("flash translation layer (FTL)"). Do not
expand it again later (one source). A second "A computational storage device
(CSD)" is deleted. Use `(\eg,` macros where the template provides them. `\cite` takes a
`~` before it.

## 6. Novelty and over-claim words (soften or bound)

| pattern | replacement |
|-|-|
| the first ISC system to | an ISC system that; or "To our knowledge, X is the first" |
| no existing framework, beyond the reach of prior systems | not well supported by prior systems; that prior systems cannot express |
| state-of-the-art (as a baseline name) | the best prior system per workload, named |
| guarantee, exact, perfect, all, always | the bounded statement |
| novel, key insight, what is new is | Our contribution is |
| differential approach | method |
| demonstrates, establishes, shows (evidence narrower than the claim, such as one run of an uncontrolled comparison) | is consistent with, suggests, or narrow the claim to what was measured |
| predict (from a fit) | determine; "choices shape" |
| Host runtime increases with cores because aggregate PCIe demand grows (unverified) | deleted |
| 14x estimate nobody can locate in a figure | deleted |
| Together, these results demonstrate that X and Y are essential to unlocking the full performance | deleted |
| Takeaway: X brings huge performance benefits (box) | deleted |
| the substrate differs fundamentally: those compilers | But those compilers |
| is a concurrent effort | Recently, X also targets |
| tedious and error-prone | the measured consequence ("limits development productivity and achievable performance") |

## 7. Self-commentary and praise (delete)

Delete sentences that comment on the paper and phrases that praise or defend
the work. Examples are "One result forced us to sharpen what 'survives'
means, and it is the paper's most transferable finding.", "The important
result does not require that attribution", "The contrast completes the
intervention argument.", "the paper's own line", the defensive "we do not
hide", and the vague praise "smart prefetching". "Size is the first thing a
practitioner reaches for, and it is a weak predictor." became "Graph size is a
weak predictor." Write no praise of the work.

## 8. Standard LLM tells (banned outright)

These are the standard LLM tells. Do not use them in new prose. Where an
entry names a use, such as "as a reflex" or "as filler", only that use is
banned, and a technical term such as a test harness or a robust estimator
stays.

Words: delve, leverage, utilize, facilitate, enable and allows (as a reflex),
robust, novel, seamless, seamlessly,
paradigm, unlock, harness, landscape, crucial, pivotal, holistic, showcase,
underscore, highlight (as a verb for "show"), testament, game-changer,
cutting-edge, comprehensive, multifaceted, myriad, tapestry, realm, foster,
navigate, streamline, revolutionize, transformative, groundbreaking, intricate,
nuanced, meticulous, elevate, empower, embark, journey, ensure (as filler).

Phrases: it is worth noting, it is important to note, in today's, plays a
crucial role, serves as, stands as, sheds light on, offers a glimpse, at its
core, to this end, in light of, taken together, ultimately, this is
particularly true, not only ... but also, a wide range of, in the realm of,
paves the way, opens the door, a double-edged sword, the elephant in the room,
in summary / in conclusion as section-final openers.

Shapes: triplets by reflex (three adjectives, three clauses, three bullets when
the content has two or four); a colon-headline sentence ("X: the Y that Z");
an explanatory colon as the default joiner ("The cache works: the device
reports 99.6% hits") more than once a paragraph;
a bold label followed by a colon at the start of every bullet; a paragraph that
ends by restating its first sentence; a question in the heading answered in the
first sentence; a "Not X. Y." two-beat reversal; em dashes as the default
punctuation; "Let's" and other reader address; hedging stacks ("may potentially
help to somewhat").

Replace each with the plain statement, and if there is no plain statement
underneath, delete the sentence.
