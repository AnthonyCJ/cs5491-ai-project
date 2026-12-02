# Find the evidence behind a report result

The [English README](../README.md) contains the commands for a new checkout. The
[report map](report-map.json) associates 84 stable identifiers with the location
in the English review report. The scientific tables and diagrams use the frozen
placements underlying that report. The audit also checks the freshly solved
placements and preserves any differences in node choice or delivery level.

| Report result | Read the data or implementation | Recreate it |
|---|---|---|
| Six allowed chains, integer objective, sharing and optimality within the encoded problem (section 2, Table 1) | [Method and two-way mapping](s2-method.md), [operator rules and metrics](rules-and-metrics.md), [small examples](../results/S3-OPT-001/tiny-examples.json) | `report-data` writes Table 1 and the two routes from one shared B1 in `observations.json`. `audit` checks reconstruction, bounds and both scores. |
| Comparison at every input level (section 3, Figure 1 and Table 2) | [All 30 rows](../results/final/report/comparison.csv), [Figure 1](../results/final/report/figures/fig-1.svg), [four ranges in Table 2](../results/final/report/tables/table-2.csv) | `report-data` regenerates the figure with the 60 plotted values, tables and source data. Two modules each contribute 15 conditions. |
| MLP L13 to L14 and Attention L5 to L6 (section 3) | [Complete paired diagrams](../results/final/diagrams/index.html), [source changes by node](../results/T3-ANALYSIS-20261005-001/case-explanations.json) | Read `THRESH-MLP` and `THRESH-ATTN` in generated `observations.json`. The MLP optimized cost drops 4,158.3600 ms across those levels. At L14 the saving against the baseline is 6,220.3373 ms. |
| Attention L5 component costs and local path (section 3, Table 3 and section 4, Figure 2) | [Table 3](../results/final/report/tables/table-3.csv), [Figure 2](../results/final/report/figures/fig-2.svg), [labelled edges](../results/final/report/figures/fig-2.data.json) | `check-report` compares the labelled cost cells with the independent audit. `report-data` checks the mask and other incoming levels and node fees. |
| One whole graph or one pair | [Read the full index](../results/final/diagrams/index.html) or open a condition directory in the [paired files](../results/final/diagrams) | `diagrams --case attention-L05 --source frozen` uses the same renderer as the all-condition command. Each JSON contains original node IDs, edge directions, levels, counts and node costs. |
| Timing, process memory and historical reproduction | [Formal observations](../results/T3-ANALYSIS-20261005-001/resource-observations.csv), [earlier same-machine numerical comparison](../reports/milestone/versions/M-D2-ID-v1/reproduction-formal-comparison.csv) | `observations.json` separates historical and fresh solver time and peak sampled memory. Run installation and command timing apply to the reader's environment. |
| Sources, scope and final grading identification | [Attribution](../THIRD_PARTY_NOTICES.md), [instructor material](../vendor/README.md), [formal protocol](../results/T2-FORMAL-20261004-004/protocol.json) | Resolve the grading identifier supplied with the report to a commit. Layout, section order, references and the clickable submission link are checked in the submitted PDF. |

## Follow one result back to the code

The instructor supplies the two original graphs, reference placement and fitted
operator costs in [the course module](../vendor/dag_builder.py). Its `evaluate_dag`
scores either side. OR-Tools supplies the general-purpose constraint solver. The
team chose the integer model, reconstructed placements, implemented independent
checks and produced the analysis and illustrations.

[The formulation](../src/bootplacement/s2_model.py) chooses a refresh mode and a
delivered level for each successor. A producer's refresh activation is shared
across successors choosing that type. [Reconstruction](../src/bootplacement/s2_placement.py)
uses the producer and type as the refresh key and the delivered level for a
subsequent switch. [Validation](../src/bootplacement/s2_validation.py) reconstructs
the graph, invokes the independent audit and compares node and edge levels with
the instructor's score. [The one-case checker](../experiments/t2_formal_check.py)
exposes `check(output, check_output)` and `breakdown(nodes, audit)`. Missing costs,
duplicate node IDs, a nonzero final gap or a failed improvement comparison are errors.

[The historical curve generator](../analysis/generate_t3.py) checks the ordered
15-level input to `draw_curve` and writes point data alongside the image. The
[Final report generator](../analysis/final_report_data.py) joins audited conditions
by module and level. Its named Table 3 check identifies the row and column of a
mismatch. The [complete graph renderer](../analysis/final_diagrams.py) uses each
side's own nodes and audit. Reopened SVG labels are checked against those inputs.

The Final case checker has expanded function documentation. The exact original
[T2 checker](../archive/t2/t2_formal_check.py) and [T3 generator](../archive/t3/generate_t3.py)
are preserved for historical fingerprint checks. A fresh formal run uses the
active checker and records its hash. The original input and output manifests
identify the original experiments. Numerical optimality refers to the encoded
placements on the two supplied graphs. Physics-level encrypted execution time,
variation across repeated searches and generalization to other graphs were not measured.
