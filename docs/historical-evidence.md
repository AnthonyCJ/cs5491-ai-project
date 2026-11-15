# Reading historical evidence alongside current instructions

Use the [current README](../README.md), [installation guide](installation.md),
[report index](../reports/README.md), [version map](version-map.md) and
[verification summary dated 14 November 2026](verification-20261114.md) for
navigation. The original evidence below is intentionally preserved; a later
decision is recorded separately rather than changing what an old file said.

| Preserved object | Original meaning and current interpretation |
|---|---|
| [Candidate inventory](../candidate-manifest.json) and its checksum | Inventory of the fixed candidate-02 snapshot only. Its creation-time publication/acceptance wording is historical. Verify that tag against it; verify the grading tree with the Milestone inventory. The R3 integration inventory describes its older local object only. |
| [Installation revision](installation-revision-20261113.json) | Local correction and evidence at preparation time. Later anonymous acquisition, changed-instruction viewing and engineering acceptance are in the dated summary. Candidate 01's original failure remains a failure. |
| [R6/R7 validation history](validation-history.json), [original claim mapping](claim-evidence.json) and [candidate change map](candidate-changes.json) | Their named reader/candidate-preparation events only. They do not cover the later isolated reproduction or current D2 report merely because they are packaged here. |
| Versioned Proposal and Milestone creation records | An original `pending` state can predate a later dated acceptance. A later rebuild has its own checks; acceptance of an original is not acceptance of every newly generated PDF. |
| [D2 reproduction summary](../reports/milestone/versions/M-D2-ID-v1/reproduction-summary.json) | Its `new_report_user_accepted: false` predates the later [D2 review status](../reports/milestone/versions/M-D2-ID-v1/review-status.json). The source record remains unchanged. |
| [Early Milestone source](../reports/milestone/milestone.md) and related original checks | Earlier S3 content/format stage. Old identity, permission and hosting gaps are not current requirements to reopen; current report navigation points to D2. |
| [Method](s2-method.md), [metrics](rules-and-metrics.md), [S3 validation](s3-validation.md), version-specific and result READMEs | Several are hash-bound report inputs. Their exact bytes support reproduction and provenance; current navigation explains scope without editing these originals. |

## Which inventory applies?

Candidate 02 is the fixed public snapshot at
[ad6d8e47c4af9a05901369ca2dcf110c7b522b94](https://github.com/AnthonyCJ/cs5491-ai-project/tree/ad6d8e47c4af9a05901369ca2dcf110c7b522b94).
Its manifest and sidecar identify 574 files including themselves. The later local
integration adds the 21 accepted D2 files and explicit documentation changes.
[integration-manifest.json](../integration-manifest.json) lists the complete
selected payload and the differences from candidate 02; its
[sidecar](../integration-manifest.sha256) binds the manifest. Each inventory
excludes itself and its sidecar from its hashed payload to avoid circular hashes;
the declared total includes those two inventory files.

The current [Milestone inventory](../milestone-manifest.json) and
[checksum](../milestone-manifest.sha256) identify `milestone-grading-v1`, a
603-file grading delivery continuing candidate 02 and the accepted R3 object.
The R3 inventory remains historical and is not a check of the changed grading
files. See the [submission record](milestone-submission.md) for the exact report
identity and the meaning of its 13 November preparation-time statements.

Do not run old candidate or R3 payload checks against changed grading documentation.
Do not copy arbitrary untracked files into an integration or infer public scope
from a directory name. Local execution outputs and raw control logs are outside
the selected delivery, even when they sit under a `results/local-*` directory.

## Sources and dates are not interchangeable

The formal experiment supplies the 30-condition results and original solve/resource
measurements; its analysis supplies the derived figures and cost explanations.
Earlier S3 evidence supplies historical progress and original validation. The
isolated reproduction is a different run, and D2 is a later report. Equal costs
do not authorize swapping graph layouts, timings, memory records or source hashes.
Run-name dates, execution dates, document preparation, checking, acceptance and
publication have distinct meanings. Preserve the event associated with each date.

Current live navigation uses the explicit
[repository homepage](https://github.com/AnthonyCJ/cs5491-ai-project); scientific
and engineering evidence retains fixed versions. Neither the homepage nor the
earlier local integration automatically designates a grading commit/tag. The
explicit Milestone tag selects this delivery separately. Local file
existence, a past anonymous acquisition and a current HTTP observation are
different claims, with separately stated scope.
