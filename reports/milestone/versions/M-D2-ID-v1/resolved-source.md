# Automated Bootstrapping Placement for Encrypted Inference

CS5491 Artificial Intelligence Project Milestone | 13 November 2026

Xing Chunjie | 72655910
Yang Mianji | 72655251
Zhang Qi | 72655380
Contact: 72655910@cityu-dg.edu.cn

## 1. Problem, motivation and contribution

Fully homomorphic encryption (FHE) permits computation on encrypted values, called ciphertexts. In the course model, an integer level represents remaining computational capacity. Some operations consume levels; bootstrapping restores them at substantial cost. We optimize where to refresh in the supplied multilayer perceptron (MLP) and attention blocks while preserving their computations, including layer normalization (LayerNorm), which normalizes features, and Softmax, which produces normalized attention weights.

The goal is minimum total estimated inference latency, including ordinary operators and distinct inserted operations. Refresh placement changes the levels, and hence costs, of ordinary operators; one refresh may also serve several consumers. Minimizing refresh count alone can therefore miss a cheaper valid placement.

We implemented a shared-refresh model, graph reconstruction and checks around Google's OR-Tools CP-SAT solver. Constraint programming (CP) searches assignments satisfying stated rules; Boolean satisfiability (SAT) techniques handle logical choices. The solver suits finite integer levels and discrete insertions. The instructor supplies the graphs, latency functions and scorer; OR-Tools supplies the search engine. Our contribution is the formulation and its checked conversion into a legal, fully costed placement.

## 2. Joint level and refresh decisions

For each original operator v, integer input and output levels aᵥ and bᵥ lie in 0-14. Its fixed consumption dᵥ gives bᵥ = aᵥ − dᵥ, subject to its minimum input requirement; dᵥ may be zero. The block input is fixed to the tested level; no final output level is required. On each original edge (u,v), we choose a refresh mode rᵤᵥ and delivery level tᵤᵥ. The receiver uses the minimum delivery over its predecessors, matching the course scorer's merge rule.

Mode 0 uses the producer's output; modes 1 and 2 use Bootstrap1 (B1) and Bootstrap2 (B2). B1 restores level 14 at 1040.15 ms per ciphertext. B2 restores level 13 at 1293.13 ms per pair and is eligible only for tensors of 8 or 16 ciphertexts. Delivery cannot exceed the selected available level. A strict decrease inserts a modulus switch (Modswitch, M), with zero modeled cost.

A Boolean activation for each producer and refresh type equals the logical OR of its consumers' choices: a used refresh is charged once. Both types may serve different consumers. The objective sums ordinary-node and shared refresh costs. The checked instructor baseline supplies feasible variable values as search hints, not fixed decisions. Its cost is an upper limit on accepted solutions; any cheaper solution remains allowed.

<!-- pagebreak -->

## 3. From assignments to checked computations

Each edge decision reconstructs one of six allowed chains: empty, M, B1, B2, B1 → M or B2 → M. Conversely, each chain identifies a mode and delivered level. A switch appears only for a strict level decrease. Refreshes share a (producer, type) key; switches share a (producer, incoming mode, target level) key. For example, successors using B1 and B1 → M share one B1, charged once. Removing inserted chains recovers all original operators, edges and ciphertext counts.

This correspondence explains coverage of the specified chain problem. A separate audit checks the reconstructed directed acyclic graph (DAG), levels, operator ranges, merges, counts and B2 eligibility. It recomputes costs with decimal arithmetic and compares them with the unchanged instructor scorer. Reconstructed feasibility, optimality inside the encoding and coverage of allowed chains are distinct checks; rerunning the program cannot establish all three.

Multiplying each cost coefficient by 10000 must yield an integer, retaining four-decimal precision. A conservative numerical range upper bound is checked below 2⁵³ so integer objectives remain exactly representable in reported double precision. This is a representation check, not an optimality test. Independently recomputed decimal cost × 10000 must equal the integer objective exactly. Scorer agreement permits absolute error ≤ 10⁻⁷ ms.

For minimization, a feasible cost is an upper bound on the optimum; the solver's lower bound excludes cheaper encoded solutions. If these meet, that feasible solution is optimal within the encoding. Both solver stopping-gap limits are zero. The saved objective/lower-bound check requires a difference < 10⁻⁵ scaled unit (10⁻⁹ ms); all 30 saved values actually coincide before display rounding.

Earlier validation passed 44 tests and six tiny exhaustive examples, cross-checking hand arithmetic, enumeration, optimization, reconstruction and scoring. Enumeration bypasses the solver/reconstructor but shares rules and original-graph checks, so it is implementation evidence within shared assumptions. The September preliminary run is historical; its timings and figures do not supply the formal results below.

## 4. Formal comparison protocol

The frozen run on 5 October 2026 covers two fixed graphs at input levels 0-14: 30 conditions, not 30 networks. Each optimized placement is compared with the instructor's fixed same-graph, same-input baseline, including all ordinary and distinct inserted costs. One optimization per condition used one search worker, seed 5491, a 60-second limit, CPython 3.13.9 and OR-Tools 9.15.6755. Each saved placement was independently audited and scored by the instructor scorer; its matched baseline was also rechecked and scored for comparison [1].

Recorded file hashes and manifests identify the source files and configurations used in the formal run and link them to the saved solutions and checks [1]. The 5 October analysis derives tables and diagrams from these records without a new search [2].

<!-- pagebreak -->

## 5. Results and recorded resources

All 30 formal placements passed saved checks, improved their matched baseline and recorded OPTIMAL with feasible objective equal to the solver lower bound. No formal condition timed out, failed or fell back to the baseline. Table 1 groups equal optimized costs; Figure 1 retains all conditions. Reduction is 100 × (baseline − optimized) / baseline, using unrounded costs.

Graph | Input | Baseline (ms) | Optimized (ms) | Reduction (%)
MLP | 0-13 | 28129.6897-28131.7697 | 26069.9524 | 7.3223-7.3291
MLP | 14 | 28131.9297 | 21911.5924 | 22.1113
Attention | 0-5 | 53558.1718 | 45698.2664 | 14.6755
Attention | 6-14 | 53558.1718 | 41537.6664 | 22.4438

Table 1. Estimated inference latency and reduction against the same-input instructor baseline. Costs retain four decimals; percentages are rounded for display.

[Figure 1: all 30 T3 points, numerically checked against T2; vector drawing in PDF.]

Figure 1. All 30 conditions from the frozen analysis. Lines connect discrete input levels; transitions occur at MLP 14 and attention 6. Single runs provide no repeated-run uncertainty estimate.

Refresh count is n₁ + n₂: n₁ counts ciphertexts handled by distinct B1 operations, n₂ counts pairs handled by distinct B2 operations, not graph boxes. Depth is maximum original-operation level consumption along a path: 26 for MLP, 62 for attention. Level budget = input level + 14n₁ + 13n₂; utilization = depth / budget is dimensionless. Full metrics accompany [2].

Solver call intervals total 10.6563 s. The largest sampled optimizer-process resident set size (RSS, process memory) is 117.895 mebibytes (MiB; 1 MiB = 1048576 bytes), not memory per processor core. Complete controlled-execution windows total 201.9114 s: six execution-supervision checks, 30 solves and 30 saved-result checks. The six supervision checks include controlled failure/timeout cases, not the six tiny examples or formal conditions. Recorded processor time totals 220.5156 s, including 156.6719 s for the observer. Solver intervals lie inside execution windows; do not add them. These are execution measurements, not project engineering time or estimated inference latency. RSS excludes the observer/app/tool host; sampling can miss peaks [2].

<!-- pagebreak -->

## 6. Why the saved placements cost less

The MLP level-13 and level-14 solutions straddle the first transition. At level 14, the early B1 after conjugation is absent, saving 4160.60 ms on four ciphertexts; conjugation costs 2.24 ms more and other ordinary costs match. The net decrease between these saved optima is therefore 4158.36 ms. Relative to its own level-14 baseline, the optimized total is 22.1113% lower.

For attention, moving from input 5 to 6 removes the four-ciphertext B1 after the block input. Other shared refresh costs and ordinary-node costs match, so the total drops by 4160.60 ms. Some zero-cost switches differ. Complete placements for both MLP inputs and both attention inputs, with node identities, levels, edges and counts, are available in the analysis [2]. They describe particular saved solutions; equal optima need not have identical zero-cost switch arrangements.

Attention at input 5 also explains why full cost matters. Against its matching baseline, ordinary operators save 8900.0554 ms while B1 costs increase by 1040.15 ms; B2 is unchanged. The net saving is 7859.9054 ms (14.6755%) even though the course refresh count rises from 17 to 18. These component reconciliations explain observed placements; they are not causal ablations or comparisons with a refresh-count optimizer.

## 7. Reproduction, limits and next steps

Since the submitted proposal, we have completed an isolated-environment reproduction on the same Windows machine. An installation-command conflict was corrected, retaining the original failure. A new interpreter and environments supported installation, all 30 formal conditions, 30 saved-result checks and exact objective comparisons with the frozen results. The earlier preliminary run, six tiny examples, figures and existing reports were also reproduced. The accepted engineering snapshot was then anonymously retrieved and its 574 files checked; verification was inherited only for unchanged files. The operating system, hardware, viewing tools and fonts were shared. This supports the tested acquisition, installation and execution path, not cross-machine behavior or encoding completeness.

The report uses the accepted engineering snapshot [3]. A release for grading this Milestone has not yet been designated; that release is distinct from the later course Final stage. New report-specific source and supplements are prepared locally, awaiting publication. This Milestone adds no optimization experiment. Evidence covers two supplied graphs and fitted latency functions; real FHE runtime, larger or unseen graphs, the optional combined block and rankings against other optimizers remain untested.

## Project entry and fixed evidence

Current public project and documentation: [https://github.com/AnthonyCJ/cs5491-ai-project](https://github.com/AnthonyCJ/cs5491-ai-project). This opens the default branch; its current contents are not automatically an accepted or designated grading version.

[1] [Formal protocol, all saved conditions and checks](https://github.com/AnthonyCJ/cs5491-ai-project/tree/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T2-FORMAL-20261004-004).

[2] [Full comparisons, cost decomposition, four complete placements and resource records](https://github.com/AnthonyCJ/cs5491-ai-project/tree/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T3-ANALYSIS-20261005-001). Historical pending statements in these frozen records retain their original dates; the reproduction above occurred on 13 November.

[3] [Fixed engineering snapshot used by this report](https://github.com/AnthonyCJ/cs5491-ai-project/tree/ad6d8e47c4af9a05901369ca2dcf110c7b522b94), tag engineering-candidate-20261113-02; commit ad6d8e47c4af9a05901369ca2dcf110c7b522b94.
