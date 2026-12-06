# Transformation bank

Before/after pairs adapted from real revisions, with names and distinctive
numbers changed, grouped by the rule they illustrate. LaTeX is left as
written. An after-form shows the change for its rule and can still break
another rule, so check an after-form against all the rules before copying it.
Examples preserve technical meaning unless a note says otherwise. When you
are unsure whether a sentence needs work, find the nearest row and compare.

## Metaphor to literal

| before | after |
|-|-|
| \noindent\textbf{Merging is a lever the system has already pulled.} Every deficit in this paper is measured net of a subsidy. | \noindent\textbf{Merging's contribution is already in every measurement.} Block-layer merging is enabled by default, so every bandwidth number in this paper already includes its effect. |
| mq-deadline silently converts waiting depth into request size. | mq-deadline coalesces them, so queued depth that cannot become device occupancy becomes request size instead. |
| Fig. prices the subsidy by turning it off. | Fig. measures the contribution directly by disabling merging (\ts{nomerges=2}) |
| it is not uniformly a gift: | the effect is not uniformly positive: |
| a single temperature class buys a single destination---one | hint---one |
| The device is not slower on the fabric. It is emptier. | deleted |
| the wall | the throughput limit / the delivery limit |
| The extra contexts are not free. | Additional contexts incur overhead. |
| The remedy therefore has a crossover, not a universally positive return. | The benefit therefore depends on request size. |
| genuinely occupancy-starved | occupancy-limited |
| Device truth is read at the target | Device-side measurements are read at the target |
| An allocator's defaults are bets about the program it will serve, and what a bet leaves behind is memory state | Allocator defaults encode workload assumptions that persist as memory state |
| the accounts by meter: a failed bet charges a rate of events times a price per event on one of three meters | Each of the three costs is a count of events, calls, pages, or accesses, times what one event costs |
| different currencies that optimizations move independently | distinct quantities that a host optimization moves independently |
| One load thus participates in three different currencies: | One load thus incurs three separable costs: |
| Read each row as a purchase: / halves the BG's bill / is not a bargain; | trade: / cost / is not a saving; |
| The BG has to want the ways back. | The BG must benefit from returned ways. |
| produces the visually appealing sawtooth | reallocates constantly |
| \textbf{The probing policy} trusts no passive signal: it periodically takes one way away and keeps the release only if the FG's throughput tolerated it. | \textbf{The probing policy} periodically removes one way and retains the release only when FG throughput remains stable. |
| The redistribution itself turns out to be immaterial: | In practice even that shift does not matter: |
| The \mycc compiler bridges high-level \mydsl functions and efficient execution on | The \mycc compiler lowers \mydsl functions into efficient, multi-target binaries for |
| per-gap, per-component patchwork | per-gap, single-layer solutions |
| beyond the reach of prior ISC frameworks | that prior ISC frameworks cannot express |
| CXL-SSDs expose flash capacity through ordinary loads and stores | CXL-SSDs expand memory capacity with flash that the host reaches through ordinary loads and stores |
| an approach that is tedious and error-prone. | The barrier limits not only development productivity but also achievable performance. |

## Slogans, headings, caption titles, run-in leads

| before | after |
|-|-|
| \section{Request Timing: Benefit Above, Cost Below} | \section{Changing When a Request Is Issued} |
| \section{Charge the Execution That Pays} | \section{Accounting for the Whole Execution} |
| \subsection{The Access Path} | \subsection{From a CPU Load to an SSD Access} |
| \section{Three Ways a Write Path Fails} | \section{Occupancy, Delivery, and Dependency Limits} |
| One load, three costs. (conclusion opener) | the claim itself with its numbers |
| Same policy, same direction, opposite signs. | deleted |
| \noindent\textbf{Yet ordinary Linux workloads lose anyway.} | \noindent\textbf{Software limits on remote writes.} |
| \noindent\textbf{Blind spots define the method.} | \noindent\textbf{Scope.} |
| \noindent\textbf{Real workloads remain the harder test.} | \noindent\textbf{Workload validation.} |
| The Same Device Costs Different Programs Very Differently | Per-program cost of one device |
| Size does not predict the penalty | Footprint against penalty |
| Disabling late lookahead keeps the early gain | Effect of gating late lookahead |
| \mycaption{fig-qd1-lat}{One write, three paths} | {QD1 write latency by access path} |
| {What merging was quietly contributing.} | {Effect of request merging on write bandwidth.} |
| {Three failures, three remedies.} | {Write-path limits and corresponding interventions.} |
| Where the crowd thins}{The shape of every diagnosis here. | {Schematic. The shape of an occupancy-limited path. |
| \para{1:1 ratio.} | \para{Placement quality, not sampling rate, separates the systems.} |
| Does the dynamic CAT policy beat a well-chosen static CAT split on top of live \sys? | deleted |
| The key question is: \emph{which microarchitectural signals predict FG slowdown under multi-tenant tiering, and which of them can support an online OS policy?} | We ask which microarchitectural signals predict this slowdown under multi-tenant tiering and which can drive an online OS policy. |
| One objection is worth answering here, because the rest of the paper depends on the answer: no operator recovers performance by turning up an application's queue depth. True, and on a zoned drive nobody needs to. | Application writers can already supply enough work while zone placement restricts device occupancy. |
| Takeaway: ... brings huge performance benefits (box) | deleted |
| L1Lat/L2Lat/L3Lat are miss latencies; L3MLP is LLC-miss MLP (caption) | L1Lat/L2Lat/L3Lat: miss latencies; L3MLP: LLC-miss MLP |

Caption legends may use "key: meaning" pairs, as in the L1Lat row (rule 11).

## Scaffolding, roadmaps, restating topic sentences, meta-commentary

| before | after |
|-|-|
| Two responses follow. | deleted |
| The model is the set index. | deleted |
| The one-change arm is the interval. | deleted |
| cppcheck carries the allocator-side arm. | deleted |
| GAPBS is the control where the bet holds: every allocator | Every allocator |
| Three terms recur in the survey statistics. An item is | An item is |
| Section~\ref{sec:des} develops these four components. | deleted |
| However, the sweep yields two critical insights. | Two results from the sweep guide the policy. |
| without changing the skeleton, making it flexible to support different LLC allocation policies. | without changing the skeleton. |
| Crucially, Figure~\ref{fig-ldlat-cdf} shows that remote-memory accesses separate cleanly | Remote-memory accesses separate cleanly |
| The exception is informative. | deleted |
| It can. | deleted |
| They establish the result that matters here without either attribution. | deleted |
| That is why the rest of this section measures where a request is actually served. | deleted |
| The contrast completes the intervention argument. | deleted |
| These controls answer different design questions. | deleted |
| The important result does not require that attribution: | Regardless of that attribution, |
| A separate activation control explains an earlier negative result of this kind: | An activation control isolates eligibility as a precondition for that movement. |
| Size is the first thing a practitioner reaches for, and it is a weak predictor. | Graph size is a weak predictor. |
| This is Little's law, and we claim no novelty for it. Our observation is about the other quantity | deleted |
| One result forced us to sharpen what ``survives'' means, and it is the paper's most transferable finding. | deleted |
| Its pipeline consists of three stages: ... Each stage progressively reduces the semantic gap | deleted |
| Together, these techniques allow \mycc to generate efficient multi-binary implementations that fully exploit the diverse capabilities of modern CSDs. | deleted |
| Together, these results demonstrate that heterogeneous mapping and compiler-driven kernel fusion are essential to unlocking the full performance | deleted |
| After compilation, \sys performs a series of coordinated steps to set up and launch offloading, as illustrated in \autoref{fig:rt}. The compiler produces | As illustrated in \autoref{fig:rt}, the compiler produces |
| The trade-offs above can be understood through a simple throughput model. | A roofline model explains these trade-offs. |
| But the substrate differs fundamentally: those compilers | But those compilers |
| Evaluating a full-stack ISC system requires both end-to-end system fidelity and component-level cycle accuracy. Pure emulation cannot ... | The complete host, NVMe, FTL, flash, and firmware path runs in FEMU |
| Our evaluation aims to answer the following questions: \item | Our evaluation asks four questions: whether |
| \sys reconstructs the per-workload metric from workload-isolated observations and bounded LLC residency control. (caption) | Pipeline differences beneath the per-workload metric. |

## Negative parallelism and defensive negation

| before | after |
|-|-|
| We claim observed mechanisms on these hosts, not a predictor: no held-out prediction test was run. | We claim observed mechanisms on these hosts. No held-out prediction test was run, so nothing here is a predictor. |
| This is measured attenuation, not immunity: | This is measured attenuation when ... itself. It does not establish immunity, because |
| a second outcome, not a trade | a second outcome, and no automatic trade |
| What removing walks is worth is a fit, not a prediction. Over 140 Redis cells | What removing walks is worth is a fit over 140 Redis cells ..., and we make no prediction from it |
| The cliffs come from longer allocator paths rather than from misses | ... paths, not from misses |
| tcmalloc refers to this allocator rather than gperftools | tcmalloc means this allocator, not gperftools |
| A policy can also shift cost between channels rather than changing only one of them. | A policy can also move cost between channels. |
| the gap is a witness, not an oracle, and it does not say which policy or why | the gap witnesses that fact without naming the policy behind it |
| What is new is the combination | Our contribution is the combination |
| so its lower BG cost comes from sacrificing FG protection, not from a better allocation. | so its lower BG cost comes from sacrificing FG protection. |
| use established host-side techniques as \emph{probes} of different boundaries rather than propose a new prefetcher | use established host-side techniques to perturb different boundaries. We propose no new prefetcher |
| The gate is a follow-up probe, not a derived policy | The gate is a follow-up experiment, not a derived policy |
| What none of this prior work does is measure one host change at all three boundaries at once | None of the work above reports one host change at the CPU, link, and controller boundaries together |
| Nor is it simply insufficient queue depth. | The limit is not insufficient queue depth. |
| 644 is the trigger-absent control. | 644 separates alignment from page return. |

## Intensifiers, hedges, filler

| before | after |
|-|-|
| The central challenge is therefore | The challenge is therefore |
| is explicitly tier-dependent. At a 15/5 way split | is tier-dependent: at a 15/5 split |
| compared to just 5.8\% on local DRAM. Preventing an eviction is vastly more valuable when | but 5.8\% on local DRAM, because preventing an eviction matters more when |
| allowing its criticality signals to accurately price the misses | so its criticality signals price the misses |
| Way allocation is especially important under tiered memory, because | Way allocation matters under tiered memory because |
| sufficiently cache-elastic to exploit released ways | able to exploit released ways |
| That number is misleading, though. | That number is misleading. |
| It is especially effective for fs\_mark | It suits fs\_mark |
| averages about seventeen and, more importantly, reaches zero | averages about seventeen and reaches zero |
| More application threads do not simply turn | do not turn |
| can nevertheless lose throughput | can lose throughput |
| essentially the same recovery obtained by | comparable to the |
| a mechanism that never reverses anywhere in the suite | a mechanism that never reverses in our suite |
| More strikingly, across three independent blocks, | deleted |
| can also be easily extended to alternative scheduling policies | can be extended to priority-based or QoS-aware policies. |
| To connect the host and device seamlessly, | To unify I/O handling with computation scheduling, |
| \sys therefore avoids ... synchronization by design. | \sys needs no ... synchronization. |
| We can observe that Host has stable saturated PCIe bandwidth and frequently stalled computation. | Host has stable, saturated PCIe bandwidth and frequent compute stalls. |

In the tier-dependent row, rule 11 would replace the colon with a sentence
break after "tier-dependent".

## Connectives and sentence joins

| before | after |
|-|-|
| Page placement helps only when a workload has tiering headroom. On \ts{sssp-kron}, every evaluated tiering policy trails | Page placement needs tiering headroom: \ts{sssp-kron} trails |
| Since \ts{cc-urand} runs fastest without LLC partitioning, our ... | \ts{cc-urand} is fastest unpartitioned, so our ... |
| Because each covers only one stage of the request lifetime, tiered-memory systems must | Each covers only one stage of the request lifetime, so tiered-memory systems must |
| While CAT is a standard partitioning actuator, its necessity | CAT is a standard actuator, but its necessity |
| ($r=-0.68$ to $-0.89$). Thus, pooled MLP reflects | ($r=-0.68$ to $-0.89$), so pooled MLP reflects |
| Consequently, page migration alone cannot distinguish whether | Migration alone therefore cannot tell whether |
| Under colocation, however, these observations become interleaved across workloads (...), making the per-workload metric no longer directly observable. | Under colocation those observations interleave across workloads (...), and the per-workload metric is no longer directly observable. |
| L2Lat interprets average L2-miss latency, which is ambiguous because low latency can indicate either | L2Lat reads average L2-miss latency, which is ambiguous: low latency can mean |
| matches the full policy (\sec...)---the mechanism's gain comes from | matches the full policy (\sec...), so the gain comes from |
| \ts{fsync} can block---this page wait and the jbd2 commit wait---together account | can block, this page wait and the jbd2 commit wait, together account |
| Here, ``memory-bound'' means | ``memory-bound'' means |
| requires programming filters on every CHA slice, while two counters are needed to derive its MLP. Since the available uncore counters cannot simultaneously cover all managed core--tier pairs, | requires filters on every CHA slice, and two counters to derive its MLP, so the available counters cannot cover all managed pairs at once. |
| Depending on input residency, the same computation may require different storage accesses and data transfers. Explicit location types make these requirements available for ahead-of-time compilation. | Since input residency affects storage accesses and data transfers, explicit location types let \sys plan these operations ahead of time. |
| Host outperforms CSD-A and CSD-B due to the higher core speed and sufficient PCIe bandwidth. As core count increases, CSD-A and CSD-B surpass Host, while CSD-C achieves the highest speed in most cases. | Host leads at low core counts but is overtaken by CSD-A and CSD-B as cores increase, while CSD-C is fastest in most configurations. |
| In the repeated arms (n=3) both gain the same 0.02 s per trial while removing different system calls | The repeated arms (n=3) gain the same 0.02 s per trial even though they remove different |
| A mechanism that is present is not always worth fixing: on pr-kron | Presence alone does not make a mechanism worth changing. On pr-kron |

In the L2Lat and tiering-headroom rows, rule 11 would end the sentence after
the colon or keep "because". The rows show the connective change, and their
punctuation is not a model.

## Verbs, agents, nominalizations, passive

| before | after |
|-|-|
| The state left behind is the cache's contents, and the payer is the allocator's own call path: | The allocator call path then pays for the cache contents through |
| the allocation call that happens to fire the walk, together with every request queued behind it | the allocation call that fires the walk pays it, along with every request queued behind that call |
| The walk is most of that loss | The heap walk accounts for most of the loss |
| sys takes 16.3 M minor faults | sys incurs 16.3 M minor faults |
| disabling jemalloc's decay takes elapsed time from 14.8 to 2.55 s | disabling jemalloc's decay cuts elapsed time from |
| the pool has no per-class reservation: | The shared pool reserves no bytes per class: |
| This affine model allows an operator to size | An operator can therefore size |
| Low L2 latency is misread as permission to release | It misreads low L2 latency as permission to release |
| Intel CAT controls LLC residency by partitioning cache capacity | Intel CAT partitions cache capacity |
| Repeated use must repay these preparation costs. | Reordering should save more runtime than it takes. |
| How much progress the CPU can sustain depends on | How quickly the CPU can retire instructions depends on |
| can help the CPU make progress | can reduce the time the CPU spends waiting for data |
| and both must be measured | and each has to be measured |
| \item A systematic characterization of CXL-SSD performance | \item We systematically characterize CXL-SSD performance |
| This paper makes three contributions: | We make three contributions: |
| remain allocated until explicit host release. | until the host explicitly releases them. |
| the LoC value is measured from a rewrite of the same workload | we rewrite the same workload ... and count its application-side lines of code. |
| \myrt is integrated directly into FEMU firmware execution threads. | \myrt runs in FEMU firmware execution threads |
| \sys enables end-to-end optimization of in-storage workflows | \sys optimizes in-storage workflows end to end |
| developers invoke it via \sys.accel(...), provide a code emitter in \mycc to lower the call, and register a dispatcher in \myrt. | a \sys.accel("dev", params) call in \mydsl, a code emitter in \mycc, and a dispatcher in \myrt. |
| The count-selected configuration finishes 14.7--15.9\% sooner in every block using | Count selection takes 14.7--15.9\% less time in every block with |
| so policy activation and between-run device state are not fully separated | leaving policy activation and between-run device state confounded |
| the counter a practitioner would reach for first | the event a practitioner reaches for first |

## Lab vocabulary to reader vocabulary

| before | after |
|-|-|
| one process per arm | one process per configuration |
| the hints-off arm | the hints-off control |
| hints-off and hints-on arms | hints-off and hints-on builds |
| Separate matched campaign: | Separate matched experiment: |
| three-arm | three-way |
| Lookahead reads the identifier some edges ahead and requests the value early. | The lookahead reads the identifier of a neighbor several edges further along the list and requests that neighbor's value before the loop reaches it. |
| so elapsed time alone does not fully describe a policy's cost. | so traversal time alone does not show what a policy costs. |
| The policy must create enough lead time to hide waiting | The policy must issue each request early enough that the data arrive before the program needs them |
| The lead time a hardware prefetcher can create is bounded by what it sees in the address stream; the backend latency is not. | A hardware prefetcher ... runs only a few accesses ahead of the program, so its request goes out a few hundred nanoseconds before the data are needed. That head start hides much of a cached line's 790 ns but almost none of a 15 to 30 us flash fill |
| eight workers | eight threads |
| intervention | optimization |
| Channel A / Channel B / Channel C | allocator execution / kernel memory management / application memory access |
| cell | allocator--workload combination |
| matches local at $\sim$2.7\,GB/s | matches local at 2.7\,GB/s |
| holds full-rate-class hot-set residency | reaches nearly the same hot-set residency |
| every measured second contains churn. | the cell measures only the convergence transient. |
| Top-down accounting assigns pipeline slots to retirement, speculation, frontend, and backend categories. | Top-down analysis classifies pipeline slots, or opportunities to process instructions, by useful retirement, speculation, and frontend or backend limits. |
| A hit returns the requested 64\,B line. A miss fetches a 4\,KiB block from the backend, installs it in DRAM | A hit supplies the requested 64\,B cache line. A miss reads a 4\,KiB block from the SSD, installs it in the device cache |
| does not guarantee identical numerical progress. | does not guarantee that PageRank produces equally accurate scores. |
| sequential consistency guarantees provided by the runtime | invocation-order consistency enforced by the runtime |
| "(e.g.," | "(\eg," |

In the hardware-prefetcher row, the range rule would write "15--30 us" in
place of "15 to 30 us". The consistency row is a factual correction. The
after-form names the ordering guarantee the runtime enforces, so do not
copy it as a wording change.

## Numbers

| before | after |
|-|-|
| 0.0000171 under tc | essentially zero under tc |
| together 0.011\% of allocations | about one allocation in 9,000 |
| Most application configurations have several competitive allocator choices, but some suffer large losses. | Allocator choice often leaves several competitive options: 361 of 374 application points have at least two allocators within 5\%. Some configurations still suffer large losses. |
| je holds 98\% on 644 | je's coverage at peak anonymous memory on 644 is 98\% |
| reading half again as much from flash | reading 46.1--48.9\% more from flash |
| An intervention can remove 91.4\% of demand misses and leave 95.2\% of link traffic | Gather lookahead removes 91.4\% of PageRank's demand misses and leaves 95.2\% of its link traffic. |
| the graph read is served 93.8\% from the backend | the graph read's NAND-read bytes are 93.8\% of its CXL-read bytes |
| A quarter run within 8\% of DRAM time | A quarter of the runs take at most 8\% longer than on local DRAM |
| merging \emph{costs} bandwidth ($-$8\% RDMA, $-$22\% TCP) | disabling it \emph{raises} bandwidth by 9\% on RDMA and 28\% on TCP |
| holds fourteen times less at the device | holds one-fourteenth as much |
| lands anywhere from 4.1\,ms to 310\,ms p99 across trials, while | spans 4.1--310\,ms p99 across trials; |
| Medians of three runs. / three-run means (per caption) | Medians. / means, with one Method sentence on repetition |
| Each point is one colocation experiment. $r = +0.89$ (local) and $r = +0.94$ (remote). | Each point represents one colocation experiment, grouped by memory placement. |
| all systems degrade, but the weighted-MLP policy degrades gracefully. On bc\_urand, the weighted-MLP policy drops from 0.86 to 0.83 while Baseline Z drops from 0.65 to 0.60 and Baseline X from 0.68 to 0.68. | On \texttt{bc\_urand}, the weighted-MLP policy drops from 0.86 to 0.83 and Baseline Z from 0.65 to 0.60. Baseline X has the opposite problem. It stays at 0.68 at \emph{both} ratios, so it never converted the larger 1:1 budget into performance in the first place. |
| delivering 3.8x geometric-mean speedup and up to 14.6x; it is 1.7x faster in geometric mean than the strongest restricted prior-derived configuration per workload | a 3.8x geometric-mean speedup over the host baseline and 1.7x over the evaluated restricted baseline. |
| (tens of microseconds per invocation) | (microseconds per invocation) |
| 4\,GB | 4\,GiB |

In the "tens of microseconds" row, the after-form is a factual correction. The measured cost was microseconds, and the text now says so.

In the 3.8x row, the after-form is the headline shape for an abstract. It
keeps the statistic and names each baseline as evaluated. The evaluation
section also gives "up to 14.6x" and defines the restricted baseline per
workload. In the 0.0000171 row, the after-form is acceptable only when the
text states the scale or criterion against which the value is negligible.
Otherwise keep the number (rule 9).

## Claims bounded to evidence

| before | after |
|-|-|
| the measured 248\,\us consists of three fabric writes | is consistent with three fabric writes ... the raw trace behind this decomposition was not retained, so we treat it as an illustration |
| tracing its assignments shows that this workload's data files are labeled warm | The observed behavior is consistent with ... We infer that placement from the device-side occupancy |
| (the above, once the trace existed) | An eBPF trace of F2FS's write-hint assignments confirms it |
| the latency-bound workloads are explained without them | can be explained without them |
| fs\_mark creates a file, writes 4\,KB, and \ts{fsync}s it, repeatedly | fs\_mark repeatedly creates a new file, writes 4\,KB, \ts{fsync}s it, and closes it---every iteration touches a fresh file |
| the first ISC system to unify | an ISC system that unifies |
| Host runtime increases with cores because aggregate PCIe demand grows | deleted (unverified causal claim) |
| 12-line write-intensive limitation ("These are well understood: small updates can be buffered...") | Write-intensive workloads would benefit from write buffering and coalescing, both planned extensions. |
| Our key insight is that a workload property determines whether a policy's cost ... outweighs its benefit. | A policy's cost is charged in one of three domains: per call, per page, or per access. |
| In this paper, we present a differential cross-layer approach to causal diagnosis | We present a cross-layer method for causal diagnosis: |
| Returning freed pages ... is normally understood as a trade: give back memory, pay a little time. | Memory allocation is part of the datacenter tax ... 20--25\% of fleet cycles |
| The writeback probes expose that residual dependency. | Page turnover explains the dependence on value size. Appends share a 4\,KB page until it fills; |
| \item \textbf{A phenomenon.} Disaggregation exposes latent serialization | \item We show that disaggregation exposes ... (later: a characterization of occupancy, delivery, and dependency limits) |
