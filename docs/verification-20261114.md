> Publication navigation added 15 November 2026: the dated record below is
> preserved as evidence of its original checks and state. The accepted R3
> delivery is followed by grading tag `milestone-grading-v1`; see the
> [submission record](milestone-submission.md) and
> [current Milestone inventory](../milestone-manifest.json). This note does not
> turn old checks into new release, PDF or scientific checks.

# Verification summary: 14 November 2026

This dated summary separates scientific results, reproduction, report acceptance
and documentation work. It records earlier evidence without rerunning a solver,
scorer, report generator or installation. The integration containing this page is
local and awaits its own review and later unified publication.

## What has been established

| Object and event | Evidence and supported conclusion |
|---|---|
| Frozen formal experiment, 5 October 2026 | [T2 formal records](../results/T2-FORMAL-20261004-004/README.md): 30 conditions, their saved solutions/checks, strict same-input baseline improvements and original resources. The run identifier contains 4 October, but the recorded execution occurred on 5 October. |
| Saved-data analysis, 5 October 2026 | [T3 analysis](../results/T3-ANALYSIS-20261005-001/README.md): comparisons, cost explanations and seven figure groups, including four complete placements. It derives from T2; it is not another optimization run. Whole-package human acceptance is not inferred from report or reproduction acceptance. |
| Earlier reader validation, accepted 12 November 2026 | [Preserved R6/R7 summary](validation-history.json): R6 business evidence after a retained failed attempt and repair; R7 documentation correction with identity-based inheritance. This used an existing environment. |
| Same-machine isolated reproduction, 13 November 2026 | [Recorded scope and comparisons](../reports/milestone/versions/M-D2-ID-v1/reproduction-note.md): new interpreters/project environments, 30 formal conditions, 30 saved checks, 30 exact frozen-objective matches, earlier S3's 30 conditions/six tiny examples, and figure/report checks. Windows, hardware, viewing stack and fonts were shared. |
| Corrected engineering snapshot, 13 November 2026 | Candidate 02, commit `ad6d8e47c4af9a05901369ca2dcf110c7b522b94`, tag `engineering-candidate-20261113-02`: anonymous verification of 574 files and 11 commits, unchanged-evidence inheritance and actual viewing of changed instructions. The project owner accepted this engineering reproduction chain. |
| Current Milestone, accepted 13 November 2026 | [M-D2-ID-v1, R5 review status](../reports/milestone/versions/M-D2-ID-v1/review-status.json): four-page report, source and 21-file companion accepted separately. Its [page record](../reports/milestone/versions/M-D2-ID-v1/visual-review.json) belongs to the final R5 PDF. |

The [machine-readable reproduction summary](../reports/milestone/versions/M-D2-ID-v1/reproduction-summary.json)
and [30-condition comparison](../reports/milestone/versions/M-D2-ID-v1/reproduction-formal-comparison.csv)
are unchanged D2 supplements to this local integration. They were not in candidate
02. The summary's `new_report_user_accepted: false` is a creation-time field;
the later report-specific review status above records acceptance without rewriting
that original evidence. See the [historical evidence guide](historical-evidence.md).

## Submitted Proposal: separate rebuild evidence

The submitted Proposal is **P-TERMS-ID-v1**. The earlier R6/R7 report route rebuilt
P-D1-ID-v1 instead. During the later isolated reproduction, P-TERMS-ID-v1 was
independently rebuilt from its original source with its existing generator and
checker. Its one-page checks, normalized-text/approved-identity comparison and
actual page inspection passed. Thus the later three-report scope is six pages:
P-D1 (one), M-MAINLINE-ID-v2 (four) and P-TERMS (one). D2 was prepared afterward
and has its own four-page evidence; it is not one of those six pages.

The preserved technical audit identifies the independent P-TERMS rebuilt PDF by
Secure Hash Algorithm 256-bit (SHA-256):
`6fcd665519b4020d7e453f5727135c7285707de03797d78102f5bc80ddaad1e4`.
The accepted original remains
`1c6d1af4a40b8f9585ef02a95e5764fff490730e5ef1115590a11f3ec9d93f2f`.
Different PDF metadata can change bytes; normalized content, identity, formatting
and actual pages were checked separately. A newly generated report does not
inherit the original's human acceptance.

## Failures, inheritance and source identity

Candidate 01's original installation failed: uv 0.12.23 rejected the redundant
`--managed-python` option when `UV_PYTHON_PREFERENCE=only-managed` was already set.
The correction removed that option from the two environment-creation commands,
retaining managed-only selection and exact Python versions. The
[original revision record](installation-revision-20261113.json) preserves its
then-current state. A subsequent public-chain check and acceptance closed that
engineering task; they do not turn candidate 01's failed attempt into a pass.

Scientific code, configurations and outputs were inherited only where exact
identities supported it. This is not a claim that every computation was rerun
after the final engineering commit. Controlled failure/timeout diagnostics are
process checks, not successful scientific conditions. Short-path viewing passed
under its recorded configuration; path length as the unique failure cause was
not established.

The D2 reproduction summary preserves these fingerprints of private source
records: technical audit `b04cefbcd0e89d769c84d90d0cb419a981f770277a6b6e9218462eca62669691`,
public-chain closure `ccd0bb60e6e93613edae662cbae1834f82a1cd6d058e008edce7838ef1540319`
and engineering acceptance `cc97c4b9d3cf7c6799322d7542eb12f95e500783f08b55dd8e1de14f02fa2a1d`.
Raw process/machine records remain private; these identifiers are provenance,
not promises of public downloads. Public scientific inputs, saved results and
report companions have their own accessible paths and inventories.

## Access and limits

On 14 November 2026, anonymous HTTP requests returned status 200 for the
[repository homepage](https://github.com/AnthonyCJ/cs5491-ai-project),
[fixed candidate-02 tree](https://github.com/AnthonyCJ/cs5491-ai-project/tree/ad6d8e47c4af9a05901369ca2dcf110c7b522b94),
[fixed formal-results directory](https://github.com/AnthonyCJ/cs5491-ai-project/tree/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T2-FORMAL-20261004-004)
and [fixed analysis directory](https://github.com/AnthonyCJ/cs5491-ai-project/tree/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T3-ANALYSIS-20261005-001).
This is an access observation for those entries, not a new full anonymous clone
or publication of this local integration. The 574-file acquisition belongs to
the earlier engineering verification.

Later checks on the same date covered the official references in the
[installation guide](installation.md) and [font terms](public-scope.md), including
the actual `uv python install` section anchor and both Python release pages.
The Git Windows link now goes directly to the checked HTTPS destination instead
of the former HTML redirect page. The candidate-02 manifest and original
installation document were fetched as raw files; their byte counts and SHA-256
hashes matched the frozen originals. The annotated engineering tag was resolved
to the exact candidate-02 commit named above.

The portable PowerShell and uv archive endpoints were checked using HTTP HEAD
requests: their redirects, release paths and attachment filenames matched the
instructions. Archive bodies were not downloaded or rehashed. A bounded prefix
of the PyPI package index confirmed the index endpoint and content, without
downloading dependencies or repeating installation. These checks establish the
stated access and identity observations, not publication of the local integration
or a new complete reproduction.

Another machine, a new operating system, a newly installed viewing stack, real
encrypted execution and the entire final-verification stage (S6) remain outside
this evidence. A rerun alone does not prove encoding completeness. No Milestone
grading commit/tag is designated here; no Final report or actual course submission
is asserted. The accepted report's publication wording remains its dated state.
Future publication must align the report, companions, public files and grading
version, using the actual changes and affected checks.
