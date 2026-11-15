# Method details accompanying the milestone

This note explains the existing shared-refresh model. It adds no algorithm, search run or scientific result. The milestone itself contains the core method; this companion provides exact domains, reconstruction and precision details for inspection.

## Problem and attribution

The instructor supplies two original computation graphs, operator rules, latency functions and a scorer. An encrypted value is a ciphertext; its integer level represents remaining computational capacity in this course model. A refresh restores levels at a cost. Modulus switching (Modswitch) can reduce a level at zero modeled cost. The objective is the sum of all ordinary-node costs and distinct shared inserted costs, in milliseconds.

We use Google's OR-Tools CP-SAT: constraint programming (CP) handles finite-domain decisions, while Boolean satisfiability (SAT) techniques support logical choices. The project implements the model, canonical reconstruction and audits; it does not claim to have developed the general solver. The official [CP-SAT documentation](https://developers.google.com/optimization/cp/cp_solver) describes its integer model and returned statuses. The frozen run used OR-Tools 9.15.6755.

## Domains, constraints and cost

Let the original directed acyclic graph (DAG) have nodes v and edges (u,v). Each edge retains its supplied ciphertext count. Original outgoing edges of a producer represent the same output tensor and must agree on its count. Let L be the fixed block input level, from 0 through 14.

| Quantity | Domain and interpretation |
|---|---|
| aᵥ | Integer input level between the operator's minimum valid input and 14. |
| bᵥ | Integer output level in 0-14, with bᵥ = aᵥ − dᵥ; dᵥ is fixed ordinary-operation level consumption and may be zero. |
| rᵤᵥ | One of 0, 1, 2: use the original producer output, Bootstrap1 (B1), or Bootstrap2 (B2). The implementation uses exactly one of three Boolean mode variables. |
| tᵤᵥ | Integer delivered level in 0-14; tᵤᵥ ≤ bᵤ in mode 0, ≤ 14 in mode 1, ≤ 13 in mode 2. |
| yᵤₖ | Boolean activation for producer u and refresh type k; it is the logical OR of all outgoing choices of k. |

The source's input level is L. Every other operator receives the minimum tᵤᵥ over its predecessors, as required by the course scorer's free merge alignment. There is no required block output level. B2 is disabled unless the outgoing tensor has 8 or 16 ciphertexts. Both refresh types may be active after the same producer for different successors; there is no mutual-exclusion constraint between them.

If cᵤ is the producer's ciphertext count and fᵥ(aᵥ) is the supplied ordinary-node latency function, minimize the following cost in milliseconds (each sum ranges over the indicated original nodes):

∑ᵥ fᵥ(aᵥ) + ∑ᵤ 1040.15 × cᵤ × yᵤ₁ + ∑ over B2-eligible u of 1293.13 × (cᵤ / 2) × yᵤ₂.

B1 restores level 14 and is charged per ciphertext. B2 restores level 13 and is charged per pair. Ordinary-node functions are charged once per operator, without another multiplication by ciphertext count. Modswitch has zero cost in these inputs. The checked instructor baseline supplies feasible levels, edge modes/deliveries and activation values as search hints: suggested values that the solver may change. Its independently checked cost also constrains the objective from above. This feasible-cost upper bound excludes worse solutions while retaining every cheaper solution.

## Correspondence with the permitted chains

Let A be the available level after choosing the mode: bᵤ, 14 or 13. Reconstruction inserts a switch only when tᵤᵥ < A.

| Mode | tᵤᵥ = A | tᵤᵥ < A |
|---|---|---|
| 0 | Empty chain | M |
| 1 | B1 | B1 → M |
| 2 | B2 | B2 → M |

Here M denotes Modswitch. Each model assignment produces a permitted chain; each permitted chain supplies a mode and a delivered level satisfying these domains. Refresh nodes are keyed by (producer, refresh type). Switches are keyed by (producer, incoming mode, target level). For example, one successor can read B1 and another B1 → M: both read the same producer's B1 output, so only one B1 is created and charged. Different downstream level drops remain distinct. Removing insertions restores every original operator, edge and ciphertext count. Shared activation costs equal the costs of distinct reconstructed refreshes.

This argument concerns coverage of the specified six-chain problem. The graph audit separately checks the actual reconstruction. For minimization, the cost of a feasible solution bounds the optimum from above, while the solver's reported lower bound excludes lower costs inside the encoding. Equality leaves no possible cheaper encoded solution. This is the role of matching objective/lower-bound values with OPTIMAL status; neither numeric range safety nor successful execution in another environment proves encoding completeness.

## Exact arithmetic and distinct tolerances

All supplied cost coefficients have at most four decimal places. Multiplication by 10000 must produce an integer, otherwise model construction rejects the coefficient. A conservative upper bound on absolute expression magnitudes is checked strictly below 2⁵³ so reported integer objectives are exactly representable in double precision. This representation-safety bound is distinct from both the feasible baseline cost ceiling and the solver's optimization lower bound. Independent decimal cost × 10000 must equal the saved integer objective exactly.

| Check | Rule |
|---|---|
| Solver stopping | Absolute gap limit 0; relative gap limit 0. |
| Decimal cost versus saved model objective | Exact equality before rounding. |
| Independent cost versus instructor scorer | Absolute difference ≤ 10⁻⁷ ms. |
| OPTIMAL feasible objective versus solver lower bound | Absolute difference < 10⁻⁵ scaled unit, equivalent to 10⁻⁹ ms. |
| Stored versus recomputed relative gap | Absolute difference < 10⁻¹², dimensionless. |

The 30 frozen records contain equal feasible objective and solver lower-bound values and zero gaps; equality is checked on saved numbers, not inferred from rounded table cells. Stopping-gap settings, the post-run comparison tolerance and representation safety are different checks. Scorer floating-point agreement uses its stated tolerance. Percentages use decimal division, rounded only for display. Scoring an optimized placement with the instructor's scorer and comparing it with a separately checked/scored same-condition instructor baseline are distinct operations.

## Implementation and validation anchors

The fixed engineering snapshot exposes the [model](https://github.com/AnthonyCJ/cs5491-ai-project/blob/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/src/bootplacement/s2_model.py), [reconstructor](https://github.com/AnthonyCJ/cs5491-ai-project/blob/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/src/bootplacement/s2_placement.py) and [validation](https://github.com/AnthonyCJ/cs5491-ai-project/blob/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/src/bootplacement/s2_validation.py). Earlier tests and six exhaustively enumerated tiny cases cross-check hand calculations, assignments, reconstruction and scoring. The enumerator avoids the solver/reconstructor but shares the rule table and original-graph checks, so it is not a fully independent specification oracle.

See the [evidence index](evidence.md) for the formal results and complete diagrams. Ordinary operator labels such as PCMM1 and CCMM1 are the course's named matrix-operation variants; their prescribed costs and input ranges are defined in the fixed [rules table](https://github.com/AnthonyCJ/cs5491-ai-project/blob/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/docs/rules-and-metrics.md). No new meaning is inferred from their numeric suffixes. Positions in a placement diagram encode layout, not execution time.
