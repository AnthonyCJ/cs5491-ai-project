# Reports and their reproduction routes

Reports are supplied as Portable Document Format (PDF) files with versioned
sources. This index was updated on 15 November 2026; report acceptance, later
rebuild checks, publication and course submission are separate states.

| Report | Document status and source | Reproduction route |
|---|---|---|
| [Proposal P-TERMS-ID-v1](proposal/versions/P-TERMS-ID-v1/proposal.pdf) | Submitted Proposal; accepted terminology revision using frozen formal results and analysis. [Original acceptance](reviews/P-TERMS-ID-v1-review-20261015.md). | Its original standalone builder/checker were independently exercised in the 13 November same-machine isolated reproduction, including a separate one-page inspection. It was not rebuilt in R6/R7. |
| [Milestone M-D2-ID-v1, R5](milestone/versions/M-D2-ID-v1/milestone.pdf) | Current accepted four-page Milestone, source and 21-file companion; formal results and recorded reproduction. [Current acceptance state](milestone/versions/M-D2-ID-v1/review-status.json). | Use its [dedicated companion](milestone/versions/M-D2-ID-v1/README.md) after obtaining the complete Milestone grading version. Candidate 02 does not contain this directory. |
| [Proposal P-D1-ID-v1](proposal/versions/P-D1-ID-v1/proposal.pdf) | Earlier accepted one-page report; [original acceptance](reviews/P-D1-ID-v1-review-20261005.md). It is not the submitted terminology revision. | The unchanged reader task named `proposal` builds this historical report. It was rebuilt in R6 and in the later isolated reproduction. |
| [Milestone M-MAINLINE-ID-v2](milestone/versions/M-MAINLINE-ID-v2/milestone.pdf) | Earlier accepted four-page report based on preliminary S3 results; [original acceptance](reviews/M-MAINLINE-ID-v2-review-20261004.md). | The unchanged reader task named `milestone` builds this historical report, not D2. It was rebuilt in R6 and in the later isolated reproduction. |
| Final | No Final report is designated here. | A separate later deliverable. |

The accepted Milestone PDF is unchanged. Its page-4 statements about an
undesignated grading release and locally prepared companions are **as of
13 November 2026**. The [submission record](../docs/milestone-submission.md)
associates that report with grading tag `milestone-grading-v1` and its resolved commit.

## Obtain the right companion before building

The [installation guide](../docs/installation.md) distinguishes fixed candidate
02 from the Milestone grading version and gives their separate inventory
checks. Candidate 02 includes the Proposal versions and earlier Milestone; it
does not include M-D2-ID-v1. A D2 build needs candidate 02's engineering inputs
plus all 21 accepted companion files, as supplied in the integration. Do not
invoke a D2 path in a checkout containing only the fixed candidate.

The [reproduction guide](../docs/reproduction.md) keeps four routes explicit:
numerical/figure protocols, the two historical reader reports, the submitted
Proposal's standalone build, and the current Milestone's dedicated build. The
historical reader PDFs are written directly into their selected output directory
beside `receipt.json`; there is no extra report subdirectory. Each new output
needs its own checks and actual page inspection.

The later isolated reproduction checked three existing reports, six pages in
total. The D2 report was prepared afterward and passed its own four-page checks
and user acceptance. See the [dated verification summary](../docs/verification-20261114.md)
for this sequence; none of those checks is a new experiment from this document update.

## Preserved reports and current availability

Original PDFs, sources, approved identities, generators/checkers and hash-bound
inputs remain unchanged. Version-specific `pending` fields may predate acceptance;
use dated acceptance records and the [historical evidence guide](../docs/historical-evidence.md)
to interpret them. A new build does not inherit human acceptance of the original PDF.

M-D2-ID-v1 and its complete companion are included in the specified Milestone
grading tree. Original preparation-time status in its frozen companion remains
historical; current acquisition is described in the installation guide. This
delivery does not establish actual course submission. The
[repository homepage](https://github.com/AnthonyCJ/cs5491-ai-project) is dynamic
navigation; [fixed evidence](../docs/version-map.md) remains version-bound.
