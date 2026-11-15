# Milestone M-D2-ID-v1: report-specific companion

Prepared locally; awaiting later unified publication. **Normal revision R5 and its report-specific source and companions have passed user acceptance; D2 is complete.** The previous reviewed PDF and its page records are preserved in historical evidence. The project owner explicitly accepted this revision. Publication, a designated Milestone grading release and course submission remain separate. See [review status](review-status.json) for the current state.

## Read the report and inspect its evidence

- [English report](milestone.pdf), [editable source](milestone.md), [resolved source](resolved-source.md).
- [Method and precision details](method-details.md), including the six allowed chains and the scope of optimality.
- [Evidence and complete-placement index](evidence.md): all 30 conditions, resource records and the four complete placement diagrams. These links target the existing engineering snapshot or the identical local files; no private workspace path is required.
- [Same-machine reproduction note](reproduction-note.md), [recorded 30-condition comparison](reproduction-formal-comparison.csv) and [scope summary](reproduction-summary.json). These newly assembled report supplements are local, awaiting the later unified publication.
- [Pinned inputs](sources.json), [build record](build-info.json), [automated checks](document-check.json), [plotted data and table](comparison-data.json), [package hashes](package-manifest.sha256.json).

The engineering base is [commit ad6d8e47c4af9a05901369ca2dcf110c7b522b94](https://github.com/AnthonyCJ/cs5491-ai-project/tree/ad6d8e47c4af9a05901369ca2dcf110c7b522b94), tagged `engineering-candidate-20261113-02`. It identifies the accepted engineering basis, **not a release designated for grading this Milestone**. This new report directory does not exist in that fixed snapshot. It must accompany the report locally until the later publication integrates it. Older reports and old dated status statements retain their historical meaning.

## Rebuild and check this report only

Run from the repository root after this report directory has been placed alongside the fixed engineering snapshot. Use an existing Python environment matching [document dependencies](requirements-document.txt), and legally available Times New Roman regular and bold font files. The recorded build used CPython 3.12.14, ReportLab 4.4.9 and Windows fonts. Fonts are not redistributed. No optimizer, scorer, experiment, installation or dependency upgrade is performed by these commands.

```powershell
python -B reports/milestone/versions/M-D2-ID-v1/build_milestone.py --output results/local-d2-rebuild/milestone.pdf --font-dir "C:/Windows/Fonts"
python -B reports/milestone/versions/M-D2-ID-v1/check_milestone.py --pdf results/local-d2-rebuild/milestone.pdf --output results/local-d2-rebuild/document-check.json
python -B reports/milestone/versions/M-D2-ID-v1/render_review.py --pdf results/local-d2-rebuild/milestone.pdf --output-dir results/local-d2-rebuild/pages
```

Use a fresh `results/local-*` output directory; the generator refuses to overwrite an existing PDF or its companion records. Expected outputs are a four-page PDF, resolved source, comparison data and build record. The checker independently inspects source/PDF correspondence, all 30 saved conditions, four placement-data records, embedded fonts, text size, margins, page count and hyperlink targets. Inspect the resulting JSON: passing requires `status: passed` and an empty `issues` list; process exit alone is insufficient. Rendering produces four page images and a PDF-bound render record. Neither automated checks nor successful rendering replace reading the actual pages.

The R5 local build took about 0.722 seconds, the final automatic check 1.121 seconds and the four-page rendering 0.912 seconds within their controlled operation windows. These are document-operation observations on this machine, not scientific solve times or a promise for other machines. Assistant reading time is separate from tool runtime.

`render_review.py` performs the real system query used by the installed PDF library and populates the standard-library cache in the same process before forbidding further subprocess creation and loading the library. On the recorded Windows run, initialization executed the system version query under the same outer timeout and process monitor; all observed processes exited. The earlier failed renderer and old draft remain in private historical evidence. The current page inspection is specific to the PDF hash in `visual-review.json`.

The R5 companion check separately verified local report targets, the exact dynamic repository homepage, fixed candidate-02 GitHub evidence and the exact official Google CP-SAT reference. The homepage is navigation only; fixed evidence retains its full version binding. Local files were checked for existence and source/package identity; fixed GitHub paths were checked against the accepted manifest; the official reference was checked against its reviewed address and citation context. Unknown external references are rejected. The earlier link-classification failure remains in historical evidence. Live HTTP availability and remote page content were not refreshed in R5; earlier public-chain acceptance remains a separate recorded fact. The new report-specific files are not yet available at those fixed online URLs.

## Version and integration boundaries

Only this new report directory is a public-project addition in D2. No shared helper, original generator/checker, old report, scientific result, configuration or accepted candidate copy has been edited. The working checkout is older than candidate 02; integration must add this directory to candidate 02 and preserve candidate 02's seven pre-existing packaging differences. Do not copy the older checkout's README or installation notes over the accepted snapshot.

This task reviews only the T3 material actually used by this report. Checks and viewing of those items do not constitute human acceptance of the entire T3 package. Full public-document alignment, release naming, publication and actual course submission remain later tasks.

Revision R4 established the explanatory text and mathematical typography. Revision R5 changes only the formal-run traceability wording and necessary derivatives. R5 passed a new actual inspection of all four pages, bound to its PDF hash and real times in visual-review.json. R4 generation and page records remain historical and were not reused. A designated Milestone grading release is separate from the later course Final stage, and no new release commit or tag has been assigned here.

## Dynamic entry versus fixed evidence

The [current public project entry](https://github.com/AnthonyCJ/cs5491-ai-project) opens the repository's default branch without assuming its name. Current contents are not automatically accepted or designated for grading. The report's scientific and engineering evidence remains bound to candidate 02 through its fixed links. Newly prepared report files are local until the separately authorized later publication.

Mathematical subscripts, superscripts, multiplication signs and chain arrows are Unicode characters from Times New Roman at the same 12 pt setting. The generator verifies font coverage; the checker preserves those character identities and checks every formula paragraph. Code fields, commands, paths and formal operator names retain their literal spelling.

## R4 source-index timestamp clarification (historical)

This historical note applies only to the preserved R4 source index. R5 records its own actual update time in sources.json.

Correction recorded at 2026-11-13T13:43:24.731616+00:00. The sources.json field updated_at_utc (2026-11-13T11:31:23.139822+00:00) was carried over from the preceding revision; it is not the R4 update time. R4 is identified by document_revision, the actual input hashes, and the matching build-info.json and document-check.json. That R4 clarification preserved the then-current source-index bytes and generation-time fingerprint; both remain in historical evidence. The correction time dates this note only; it is not a reconstructed R4 edit or generation time.

Revision R5 changes only the formal-run traceability wording and its necessary report derivatives. The original dirty-worktree fact remains in evidence.md and the fixed formal records. Its final four-page PDF passed new automatic, content and actual-page checks. The source-index update time is the actual R5 preparation time; later checks did not rewrite the generation inputs. R4 page findings do not approve R5.

Acceptance status was recorded at 2026-11-13T14:44:52.299684+00:00. This is the registration time, not a reconstructed message timestamp. Generation and check records retain their original check-time acceptance fields; review-status.json gives the current acceptance state. The PDF, source, source index, build and four-page inspection records were not changed by acceptance registration.
