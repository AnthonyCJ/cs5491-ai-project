# Recorded same-machine reproduction

This is a report-specific summary of completed checks on 13 November 2026. It introduces no new execution. It is prepared locally and awaits the later unified publication with this report; it was not part of the fixed engineering snapshot.

## What was verified

The accepted engineering basis is commit `ad6d8e47c4af9a05901369ca2dcf110c7b522b94`, tag `engineering-candidate-20261113-02`. Anonymous retrieval checked 574 files and 11 commits. The recorded manifest fingerprint is `3f1ff0e54e39a8a786db73de97a81bf2ffcdf61c0c07d6a39b5cd65e6599f5d2`.

An earlier candidate's original environment-creation command failed because a managed-only configuration conflicted with a redundant managed-Python option. That failure remains a failure. A local correction was checked before the corrected engineering snapshot was published. Scientific code, inputs and previously checked computational outputs were unchanged; their file identities supported explicit inheritance of those checks. This is not a claim that every earlier scientific operation was rerun after the final commit was created.

| Recorded coverage | Result and scope |
|---|---|
| Fresh interpreter and isolated project environments | Installation passed after the documented local correction. |
| Formal numerical reproduction | 30 conditions, 30 saved-result checks, 30 exact matches to frozen objectives and strict same-input improvements. |
| Earlier preliminary comparison | 30 conditions and six tiny exhaustive examples reproduced. |
| Figures | 13 PNG and 13 SVG groups across the formal and preliminary scopes checked. |
| Existing reports | Historical Proposal P-D1-ID-v1, accepted Milestone M-MAINLINE-ID-v2 and submitted Proposal P-TERMS-ID-v1: six pages in total. The historical Proposal is not the submitted Proposal. |
| Corrected public snapshot | Anonymous file verification, evidence inheritance and viewing of changed explanations completed. |

The [per-condition reproduction comparison](reproduction-formal-comparison.csv) is an unchanged copy of the recorded comparison, including reconstructed-case and saved-check fingerprints. Code-field spellings are retained: `objective_ms` and `frozen_objective_ms` are decimal modeled costs in milliseconds; `best_bound_scaled` is the solver lower bound in 10000 units per millisecond. `gap` is the dimensionless solver gap; `teacher_error_ms` is the absolute discrepancy from the instructor scorer. Let n₁ count ciphertexts handled by Bootstrap1 (B1) and n₂ count pairs handled by Bootstrap2 (B2), the two course refresh operations. Depth is original path consumption, level budget = input level + 14n₁ + 13n₂, and utilization = depth / budget. All 30 rows record an exact frozen-objective match and a passed saved check. These records are distinct from the original T2 cases even when objectives agree.

## Limits and interpretation

The Windows installation, hardware, viewing stack and licensed fonts were shared. A new operating system, another machine and installation of an entirely new viewing stack were not checked. The result supports the tested acquisition, installation and execution path, not completion of the project's entire final-verification stage (S6) or proof of model coverage. Short-path viewing succeeded under its recorded configuration; that does not establish path length as the unique cause of earlier viewing failures.

The project owner accepted this engineering reproduction. That acceptance does not imply acceptance of the revised Milestone, the entire T3 analysis package, a release designated for Milestone grading or an actual course submission. Milestone grading-version preparation is distinct from the later course Final stage. The preserved R4 report passed its content, automatic and four-page checks. The current R5 report passed new PDF-bound automatic/content checks and a new actual inspection of all four pages; [review status](review-status.json) tracks these assistant checks separately from user acceptance. Earlier page inspections and failures remain historical records. The project owner has separately accepted the R5 Milestone, its source and report-specific companions. This does not designate a grading release or complete publication or course submission.

The [machine-readable summary](reproduction-summary.json) retains counts, scope and source-record fingerprints without private machine paths, internal prompts or personal control records. It is a derived summary, not a replacement for the original runtime receipts. The new report's content and method are independently understandable, and the formal scientific evidence and complete diagrams have fixed public links in the [evidence map](evidence.md).
