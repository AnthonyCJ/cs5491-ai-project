# Evidence map for this report

The report is prepared locally and awaits later unified publication. Existing scientific evidence below is tied to engineering commit `ad6d8e47c4af9a05901369ca2dcf110c7b522b94`. Local relative links refer to byte-identical files in the repository; fixed online links identify existing files in that accepted engineering snapshot and do not depend on publishing this new report directory. Their targets were checked against the saved file manifest; live HTTP access was not refreshed in this task.

## Separate sources and uses

The two supplied graphs are a multilayer perceptron (MLP) block and an attention block. Source identifiers below identify different evidence packages, not interchangeable runs.

| Source | Role in the report | Boundary |
|---|---|---|
| T2-FORMAL-20261004-004 | Main evidence for all 30 conditions, configurations, solution states, timings and memory. | The package identifier contains 20261004; its 66 timestamped execution records are from 5 October 2026 (+08:00). The working directory then contained uncommitted changes, so saved input hashes identify the executed bytes. |
| T3-ANALYSIS-20261005-001 | Full comparison, cost decomposition and representative MLP 13/14 and Attention 5/6 placements. | Derived from T2 on 5 October, without new optimization. This report checks its adopted materials; whole-package human acceptance is not asserted. |
| S3-OPT-001 | Historical progress and original validation. | September run. Its timing, memory and figures do not substitute for T2 or T3, even where objectives coincide. |
| Accepted engineering candidate 02 and same-machine reproduction | Recorded retrieval, installation, execution and reproduction scope. | No cross-machine, complete project final-verification-stage (S6), or encoding-completeness conclusion. Original installation failure and file-specific inheritance remain recorded. |

The [source index](sources.json) pins 264 existing repository inputs and the report's generation inputs. The [new reproduction note](reproduction-note.md) is a local report supplement, not content already available at the engineering commit.

## Full comparisons and resource records

- [Fixed formal package](https://github.com/AnthonyCJ/cs5491-ai-project/tree/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T2-FORMAL-20261004-004) / [local protocol](../../../../results/T2-FORMAL-20261004-004/protocol.json).
- [Fixed 30-condition comparison](https://github.com/AnthonyCJ/cs5491-ai-project/blob/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T3-ANALYSIS-20261005-001/comparison.md) / [local decimal data](../../../../results/T3-ANALYSIS-20261005-001/comparison.json).
- [Fixed resource record and scope](https://github.com/AnthonyCJ/cs5491-ai-project/blob/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T3-ANALYSIS-20261005-001/resource-observations.md) / [local full resource data](../../../../results/T3-ANALYSIS-20261005-001/resource-observations.json).
- [MLP full comparison](https://github.com/AnthonyCJ/cs5491-ai-project/blob/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T3-ANALYSIS-20261005-001/figures/comparison-mlp.png), [Attention full comparison](https://github.com/AnthonyCJ/cs5491-ai-project/blob/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T3-ANALYSIS-20261005-001/figures/comparison-attention.png), [cost-component figure](https://github.com/AnthonyCJ/cs5491-ai-project/blob/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T3-ANALYSIS-20261005-001/figures/cost-components.png).

Report Figure 1 is a new vector presentation of the two T3 comparison data files, with every point checked against the T2 summary. It is not an S3 figure or a new experiment. The table preserves four-decimal costs and four-decimal displayed reductions.

The saved resource field names below retain their original spelling. They describe execution measurements, not the estimated inference latency in the report's table, the later reproduction's measurements, or the project's engineering-time budget. A wall interval is elapsed clock time; processor time is central processing unit (CPU) time accumulated by the specified processes and can exceed elapsed time when processes overlap.

| Resource | Exact saved value and scope |
|---|---|
| Solver-call wall intervals | 10.656288700047298 s summed across the 30 optimization calls. These intervals are inside the wider execution windows. |
| Optimizer-process memory | `max_core_sampled_rss_bytes` = 123621376 bytes = 117.89453125 MiB. RSS means resident set size, sampled process memory; MiB means mebibyte (1048576 bytes). Here `core` labels the optimizer computation process, not a hardware processor core. |
| Complete controlled-execution windows | `attempt_wall_seconds_sum` = 201.9114114 s over 66 windows: six execution-supervision checks, 30 solves and 30 saved-result checks. A window includes launch/supervision and final record collection, not only the solver. |
| Summed process processor time | 220.515625 s over 265 controlled observer, launcher, worker and explicitly created child processes. Of this, 156.671875 s belongs to the observer; the total is not optimization-algorithm CPU time. |
| Sampling limitation | Target interval 0.02 s; largest observed interval 0.19523389999999996 s. Samples may miss short peaks. The separate held-process simultaneous-RSS observation excludes the observer, app and tool host; individual lifetime peaks cannot be summed as simultaneous memory. |

The solver, computation-body and saved-check-body intervals are nested within complete execution windows; do not add inner and outer measurements. App/tool-host process lifetimes are outside the controlled-process totals. Exact fields and per-condition scopes are available in the fixed resource links above.

The optimizer's `ResourceSample` observes its current process during model construction, solving, reconstruction and validation. It excludes reference import, baseline preparation and result writing from that measurement interval; resident memory still includes already imported packages. The 117.895 MiB figure is the rounded largest sampled RSS in that scope, not a measurement of the solver alone or of all controlled processes together.

The six execution-supervision checks are recorded in [the original attempt-resource list](../../../../results/T2-FORMAL-20261004-004/attempt-resources.json). They are neither the six tiny exhaustive mathematical examples nor six extra formal experimental conditions:

| Saved ID | Supervision behavior checked |
|---|---|
| G201 | Capture a real child process that exits quickly, retaining final evidence. |
| G202 | Handle a controlled failure of an optional executable-image/path query while retaining real process data; this is not a failure to draw a scientific figure. |
| G203 | Track two real child calls with interleaved creation and explicit synchronization. |
| Q201 | Normal preflight under the execution supervisor. |
| Q202 | Controlled early JSON failure and its nonzero process exit. |
| Q203 | Controlled timeout, termination and final process evidence. |

Their supervision outcomes passed even where failure or timeout was deliberately induced. The protocol also mentions G204, a rejection of historical missing evidence without new processes; it is not one of the six timed execution windows. No check is rerun by this report revision.

## Four complete placements

| Condition | Nodes / edges | Fixed vector diagram | Identical local image and data |
|---|---:|---|---|
| MLP input 13 | 27 / 29 | [SVG](https://github.com/AnthonyCJ/cs5491-ai-project/blob/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T3-ANALYSIS-20261005-001/figures/placement-mlp-L13.svg) | [PNG](../../../../results/T3-ANALYSIS-20261005-001/figures/placement-mlp-L13.png), [data](../../../../results/T3-ANALYSIS-20261005-001/figures/placement-mlp-L13.data.json) |
| MLP input 14 | 25 / 27 | [SVG](https://github.com/AnthonyCJ/cs5491-ai-project/blob/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T3-ANALYSIS-20261005-001/figures/placement-mlp-L14.svg) | [PNG](../../../../results/T3-ANALYSIS-20261005-001/figures/placement-mlp-L14.png), [data](../../../../results/T3-ANALYSIS-20261005-001/figures/placement-mlp-L14.data.json) |
| Attention input 5 | 72 / 79 | [SVG](https://github.com/AnthonyCJ/cs5491-ai-project/blob/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T3-ANALYSIS-20261005-001/figures/placement-attention-L05.svg) | [PNG](../../../../results/T3-ANALYSIS-20261005-001/figures/placement-attention-L05.png), [data](../../../../results/T3-ANALYSIS-20261005-001/figures/placement-attention-L05.data.json) |
| Attention input 6 | 70 / 77 | [SVG](https://github.com/AnthonyCJ/cs5491-ai-project/blob/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T3-ANALYSIS-20261005-001/figures/placement-attention-L06.svg) | [PNG](../../../../results/T3-ANALYSIS-20261005-001/figures/placement-attention-L06.png), [data](../../../../results/T3-ANALYSIS-20261005-001/figures/placement-attention-L06.data.json) |

Boxes show operations and their input/output levels. Edge labels give producer level L and ciphertext count ct; merges use the minimum incoming level. Long colored routes retain residual and other long connections. Each shared refresh is drawn once. B1 counts ciphertexts and B2 counts pairs, rather than boxes. Exact node identities and all saved edges remain in the data files; display coordinates have no performance meaning.

The D2 checks compare all nodes, edges, levels and drawn labels for these four data files with their saved T2 cases. The two comparison PNGs, cost-component PNG and four complete-placement PNGs were actually inspected; the long Attention images were read in overlapping strips covering their full height. SVG/data/source hashes were checked. This is neither a new browser-render test of the SVG variants nor human acceptance of the whole T3 package.

Frozen T2/T3 files contain historical pending statements. The later same-machine reproduction and its acceptance are separate dated facts described in the local reproduction supplement; original evidence was not rewritten.
