# Milestone grading version and Canvas submission

This delivery selects the accepted four-page
[Milestone M-D2-ID-v1 / R5](../reports/milestone/versions/M-D2-ID-v1/milestone.pdf)
and its unchanged [21-file companion](../reports/milestone/versions/M-D2-ID-v1/README.md).
The report, source and companion were accepted on 13 November 2026.

**Report status date:** the page-4 statements that a Milestone grading version
had not yet been designated and that the new source and supplements awaited
publication are **as of 13 November 2026**. They are preserved in the original
PDF. The later grading designation below applies to this delivery; the original
preparation statements are not assertions about its present availability.

## Exact grading object

| Item | Selected value |
|---|---|
| Public repository | [AnthonyCJ/cs5491-ai-project](https://github.com/AnthonyCJ/cs5491-ai-project) |
| Grading tag | [`milestone-grading-v1`](https://github.com/AnthonyCJ/cs5491-ai-project/tree/milestone-grading-v1) |
| Engineering ancestor | `ad6d8e47c4af9a05901369ca2dcf110c7b522b94`, tag `engineering-candidate-20261113-02` |
| Current complete inventory | [milestone-manifest.json](../milestone-manifest.json) and [checksum](../milestone-manifest.sha256), 603 files including both inventory files |
| Milestone PDF SHA-256 | `d5b683e66eefb5647f699befad52adb6b09a9eb83fe8256beb21e516b645084c` |
| Submitted Proposal | [P-TERMS-ID-v1](../reports/proposal/versions/P-TERMS-ID-v1/proposal.pdf), unchanged; SHA-256 `1c6d1af4a40b8f9585ef02a95e5764fff490730e5ef1115590a11f3ec9d93f2f` |

The annotated grading tag resolves to the actual commit containing this file.
After following [installation route B](installation.md), record its full hash:

```powershell
git rev-parse 'refs/tags/milestone-grading-v1^{commit}'
if ($LASTEXITCODE -ne 0) { throw 'Grading tag is unavailable' }
```

Use that resolved commit (or the exact grading tag) for Canvas. Do not substitute
the old candidate-02 commit or an unspecified future default-branch HEAD. The
commit is resolved from Git rather than embedded in its own payload, avoiding a
self-referential hash. The tag is not the later course Final version.

## Acquisition, scope and evidence

[Installation](installation.md) gives the exact tag acquisition and complete
payload check. [Reproduction](reproduction.md) retains the numerical, figure and
four distinct report routes, their prerequisites, expected outputs and timings.
The [version map](version-map.md) distinguishes report, experiment, reproduction,
R3 integration and grading identities.

The grading tree continues candidate 02's existing history. It incorporates the
accepted 600-file R3 local delivery, updates only publication-related documentation
and adds this submission record plus the two current inventory files. Its old
candidate and R3 inventories are preserved provenance for their original objects,
not validators of the modified grading tree.

Scientific code, instructor input, dependency locks, formal results, diagrams,
report PDFs and frozen generation inputs are unchanged. Their actual earlier
checks remain applicable only within their stated scope. New publication-object,
anonymous acquisition, entry-point and changed-document checks are separate from
those historical checks. No new optimization, full reproduction or PDF build is
claimed. The original candidate-01 failure remains recorded. Same-machine
reproduction does not establish cross-machine operation, the whole final
verification stage, complete encoding coverage or acceptance of the whole T3 package.

## Submission checklist

1. Obtain the unchanged Milestone PDF linked above and verify its stated hash.
2. Paste the public repository URL and the exact grading tag or its resolved
   full commit into the Milestone Canvas assignment.
3. Upload the selected Milestone report and check the assignment's actual
   confirmation. Retain the submitted object, time and receipt.

The project owner performs the actual Canvas submission. Preparing or publishing
these files, checking the release, and accepting the delivery do not prove that
Canvas submission occurred. No actual Milestone submission is asserted here.
