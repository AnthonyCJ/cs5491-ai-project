# Automated Bootstrapping Placement

This project chooses where to refresh encrypted values in two supplied computation
graphs: a multilayer perceptron (MLP) block and an attention block. Ordinary
operations consume computation levels according to the course rules; refreshes
restore levels but add cost. We jointly choose levels, insertion chains and shared
refreshes using Constraint Programming - Satisfiability (CP-SAT), the integer
constraint solver in Google's OR-Tools toolkit. We then reconstruct the complete
directed acyclic graph (DAG) and check its legality and cost independently.

The objective is total **estimated inference latency** in the supplied course
model, including ordinary operations and distinct shared insertions. It is not
measured encrypted execution time or simply the number of refreshes. The
instructor supplies the graphs, cost functions, reference placements and scorer;
the project supplies the formulation, reconstruction, checks and analysis.
Read the [method](docs/s2-method.md) and [rules and metrics](docs/rules-and-metrics.md).

## Results and current reports

The frozen formal comparison covers **30 conditions on two fixed graphs**: input
levels 0-14 for each graph, with maximum level 14. Every saved solution passed its
checks, strictly improved its same-input instructor baseline and recorded an
optimal objective equal to the solver lower bound within the encoded model.
This does not establish optimality for a broader encryption system.

| Graph and input levels | Optimized estimated latency (milliseconds, ms) |
|---|---:|
| MLP, 0-13 | 26069.9524 |
| MLP, 14 | 21911.5924 |
| Attention, 0-5 | 45698.2664 |
| Attention, 6-14 | 41537.6664 |

The [complete formal table](results/T2-FORMAL-20261004-004/summary.csv) retains all
conditions, metrics and original resource measurements. The
[analysis](results/T3-ANALYSIS-20261005-001/README.md) provides full comparisons,
cost explanations and four complete placement diagrams. Its figures derive from
the frozen results, without a new optimization run.

| Report | Current document and reproduction relationship |
|---|---|
| [Submitted Proposal: P-TERMS-ID-v1](reports/proposal/versions/P-TERMS-ID-v1/proposal.pdf) | Accepted terminology revision. Independently rebuilt and its one page checked during the later same-machine isolated reproduction; it was not the Proposal rebuilt in the earlier R6/R7 reader evidence. |
| [Current Milestone: M-D2-ID-v1, R5](reports/milestone/versions/M-D2-ID-v1/milestone.pdf) | Accepted four-page report using the formal results and recorded reproduction. Its unchanged 21-file companion is included in the Milestone grading version, not in fixed candidate 02. |
| [Historical reports](reports/README.md) | Earlier versions and their generation inputs remain available with their original evidence and dates. |

The Milestone PDF remains the accepted 13 November 2026 report. Its page-4
statements that a grading version was not yet designated and that new companions
awaited publication are **as of 13 November 2026**. For this delivery, use grading
tag [`milestone-grading-v1`](https://github.com/AnthonyCJ/cs5491-ai-project/tree/milestone-grading-v1)
and the [submission record](docs/milestone-submission.md); it identifies the
unchanged report and complete companion.

## Read, acquire and reproduce

1. Select the correct object in the [installation guide](docs/installation.md):
   the Milestone grading version or the earlier fixed engineering snapshot.
   Each has its own inventory check; preserved older inventories apply only to their original objects.
2. Follow the [reproduction guide](docs/reproduction.md) for exact numerical,
   figure and report commands, prerequisites, expected outputs and timing scope.
3. Use the [scoring criteria](docs/grading.md),
   [viewing guide](docs/reader-visual.md) and
   [verification summary dated 14 November 2026](docs/verification-20261114.md)
   to assess the outputs and understand existing coverage.
4. Consult [source access and distribution scope](docs/public-scope.md) and the
   [version map](docs/version-map.md) before sharing or choosing a grading version.

The tested installation route uses Windows x64, PowerShell 7.6.9, numerical
CPython 3.13.9 and document CPython 3.12.14 with separate pinned dependencies.
Report builds require legally available Times New Roman. The recorded isolated
reproduction shared Windows, hardware, viewing tools and fonts; another machine,
a new operating system and a newly installed viewing stack remain untested.

## Version and availability

**Milestone grading version: `milestone-grading-v1`.** This delivery continues
the accepted candidate-02 history and the accepted 14 November R3 documentation
integration, retaining the accepted report and all its companions. The
[Milestone inventory](milestone-manifest.json) and
[checksum](milestone-manifest.sha256) identify this 603-file payload. Extra files
in a producer's working directory are not part of this object. The preserved
R3 integration inventory describes the earlier 600-file local object only.

The engineering basis is
[commit ad6d8e47c4af9a05901369ca2dcf110c7b522b94](https://github.com/AnthonyCJ/cs5491-ai-project/tree/ad6d8e47c4af9a05901369ca2dcf110c7b522b94),
tag `engineering-candidate-20261113-02`. Its 574-file anonymous acquisition and
same-machine reproduction chain were accepted on 13 November 2026. The preserved
[candidate inventory](candidate-manifest.json) describes **that fixed snapshot
only**, not this grading version. Candidate 02 contains neither the new
Milestone directory nor these updated instructions.

The [public repository homepage](https://github.com/AnthonyCJ/cs5491-ai-project)
is a dynamic navigation entry; its default branch is not assumed and its current
contents are not automatically accepted or designated for grading. Use the
explicit grading tag and its resolved commit in the [submission record](docs/milestone-submission.md),
rather than assuming that a later default-branch update is the submitted version.

The original candidate 01 installation failure remains recorded. A local command
correction, unchanged-input evidence inheritance, subsequent public acquisition
and user acceptance are distinct events, summarized in the
[dated verification record](docs/verification-20261114.md). Old `pending` or
`untested` fields retain their creation-time meaning; the
[historical evidence guide](docs/historical-evidence.md) explains them. This
grading preparation performs no new scientific experiment and makes no claim
of complete final-stage verification, a Final report or actual course submission.
