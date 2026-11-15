# Reports, experiments and delivery identities

This map was updated on 15 November 2026 for Milestone publication. Report acceptance, scientific inputs,
reproduction evidence and publication identify different objects; use the
appropriate row rather than treating the newest file date as a new experiment.

| Object | Fixed identity and role |
|---|---|
| Submitted Proposal | [P-TERMS-ID-v1](../reports/proposal/versions/P-TERMS-ID-v1/README.md): accepted terminology revision using formal evidence; later independently rebuilt and its one page inspected in the isolated reproduction. It was not the R6/R7 Proposal rebuild. |
| Current Milestone | [M-D2-ID-v1, R5-provenance-wording](../reports/milestone/versions/M-D2-ID-v1/README.md): accepted four-page report, source and 21-file companion, based on formal results and recorded reproduction; unchanged in grading tag `milestone-grading-v1`. |
| Historical reader Proposal | [P-D1-ID-v1](../reports/proposal/versions/P-D1-ID-v1/README.md): the one-page report built by the unchanged reader `proposal` task. |
| Historical reader Milestone | [M-MAINLINE-ID-v2](../reports/milestone/versions/M-MAINLINE-ID-v2/README.md): earlier S3-based report built by the unchanged reader `milestone` task; four pages. |
| Formal experiment | [T2-FORMAL-20261004-004](../results/T2-FORMAL-20261004-004/README.md): 30 saved conditions, configuration, solver status, exact scores and original resources. Actual execution was on 5 October 2026. |
| Formal analysis | [T3-ANALYSIS-20261005-001](../results/T3-ANALYSIS-20261005-001/README.md): saved-data comparisons, cost explanations and representative placements derived from T2; not a new solve. |
| Earlier preliminary evidence | [S3-OPT-001](../results/S3-OPT-001/README.md): historical 30-condition comparison and original validation, including six tiny examples. |
| Reader R6/R7 | [Preserved history](validation-history.json): existing-environment business evidence plus later documentation correction and explicit inheritance; accepted on 12 November 2026. |
| Same-machine isolated reproduction | [Dated verification summary](verification-20261114.md): corrected fresh interpreter/dependency route, recorded numerical/figure/report checks and candidate-02 public-chain closure; accepted on 13 November 2026. |
| Original engineering candidate | Tag `engineering-candidate-20261113-01`, commit `4c338cee72d1accb19231aae4e17d0aa3561dba1`: original environment-creation failure retained. |
| Accepted engineering candidate | Tag `engineering-candidate-20261113-02`, commit `ad6d8e47c4af9a05901369ca2dcf110c7b522b94`: 574 files and 11 commits, anonymously checked. Its [original inventory](../candidate-manifest.json) applies only to that fixed snapshot. |
| Accepted earlier local integration | `DOCUMENT-INTEGRATION-20261114-01-R3`: 600-file local delivery accepted before publication. Its [preserved inventory](../integration-manifest.json) and [checksum](../integration-manifest.sha256) identify that original R3 object, not the later grading tree. It is not a Git tag. |
| Milestone grading version | Tag [`milestone-grading-v1`](https://github.com/AnthonyCJ/cs5491-ai-project/tree/milestone-grading-v1), continuing candidate 02; 603 files with publication updates, [submission record](milestone-submission.md) and [current inventory](../milestone-manifest.json). Record the tag's resolved full commit for Canvas. |
| Final and submission | No Final report or actual Canvas submission is established by this Milestone release. |

## Report fingerprints and generation routes

Secure Hash Algorithm 256-bit (SHA-256) identifies the exact original Portable
Document Format (PDF) bytes:

- P-TERMS-ID-v1: `1c6d1af4a40b8f9585ef02a95e5764fff490730e5ef1115590a11f3ec9d93f2f`.
- M-D2-ID-v1 / R5: `d5b683e66eefb5647f699befad52adb6b09a9eb83fe8256beb21e516b645084c`.
- Historical P-D1-ID-v1: `d5931a879e8f5b0e0aa07ae034a90e73c676fb58c8aecc253e2d459c0c9735d0`.
- Historical M-MAINLINE-ID-v2: `655f255521ae87a0340bf1b6c1fb67d3cfb0c85628cf9d273daf7cf49a1bb34c`.

The [reproduction guide](reproduction.md) separates the historical reader tasks,
P-TERMS standalone route and D2 dedicated route. Fixed candidate 02 does not
contain D2. Obtain and verify the Milestone grading version before using D2
commands; do not combine an old generator with a new report label. Each newly
generated PDF needs its own inspection and does not inherit human acceptance.

## Scientific provenance and current navigation

The formal run recorded HEAD `aa89f7bb870b1f11d305946f007b1cbb76073b2f` with local
changes. That commit alone does not reconstruct the executed inputs; recorded
source/configuration fingerprints and manifests identify them. Candidate 02
retains those scientific inputs and the earlier project history. Equal numerical
results do not make a later run's graphs, timings or memory interchangeable with
the formal experiment's records.

Use fixed links for the
[formal evidence](https://github.com/AnthonyCJ/cs5491-ai-project/tree/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T2-FORMAL-20261004-004),
[analysis](https://github.com/AnthonyCJ/cs5491-ai-project/tree/ad6d8e47c4af9a05901369ca2dcf110c7b522b94/results/T3-ANALYSIS-20261005-001)
and [engineering snapshot](https://github.com/AnthonyCJ/cs5491-ai-project/tree/ad6d8e47c4af9a05901369ca2dcf110c7b522b94).
Use the explicit [repository homepage](https://github.com/AnthonyCJ/cs5491-ai-project)
for dynamic navigation without assuming a branch name or grading status.

The report's page-4 local-publication and undesignated-grading statements are
**as of 13 November 2026**. They describe report preparation, not the later
grading tag. The [submission record](milestone-submission.md) associates that
unchanged report with the actual grading version and its complete companion. The [historical evidence guide](historical-evidence.md) explains
old states and protected inputs without rewriting them.
