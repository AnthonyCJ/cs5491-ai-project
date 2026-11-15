# Reproduce the selected engineering and report inputs

The outputs include directed acyclic graphs (DAGs), Portable Network Graphics (PNG)
images, Scalable Vector Graphics (SVG) sources and Portable Document Format (PDF) reports.

Publication navigation updated 15 November 2026; execution commands retained from
14 November. First obtain and verify the object defined
in the [installation guide](installation.md). Fixed candidate 02 supports the
engineering protocols and three existing reports. The Milestone grading version adds the
accepted D2 report's 21-file companion and current instructions; it performs no
new scientific run merely by combining those files.

| Route below | Fixed candidate 02 | Milestone grading version |
|---|---|---|
| Numerical protocols and saved-data figures | Inputs included | Same unchanged inputs |
| Historical reader Proposal/Milestone | P-D1-ID-v1 and M-MAINLINE-ID-v2 | Same historical tasks |
| Submitted Proposal standalone route | P-TERMS-ID-v1 included | Same source/builder/checker |
| Current Milestone dedicated route | D2 directory absent; do not invoke it | M-D2-ID-v1 / R5 companion included |

The [dated verification summary](verification-20261114.md) records the later
accepted isolated reproduction, the independent P-TERMS one-page check and D2's
separate four-page checks. These instructions describe what a new reader would
execute; they do not claim it was executed again for this document update.

## 1. Select explicit inputs

From the repository root in the same PowerShell terminal used for setup:
keep the font directory selected and checked during installation. The
initialization below preserves that selection; it uses the Windows default only
if the variable has not been set. All four report routes below use the same
`$ReaderFontDir` value. If starting a new terminal, repeat the font selection and
file checks in [the installation guide](installation.md) before building reports.

```powershell
$ErrorActionPreference = 'Stop'
$readerRoot = (Get-Location).Path
$ReaderPwsh = Join-Path $readerRoot '.tools/powershell/pwsh.exe'
$NumericalPython = Join-Path $readerRoot '.venv-s2/Scripts/python.exe'
$DocumentPython = Join-Path $readerRoot '.venv-docs/Scripts/python.exe'
if (-not (Get-Variable -Name ReaderFontDir -ErrorAction SilentlyContinue) -or
    [string]::IsNullOrWhiteSpace([string]$ReaderFontDir)) {
    $ReaderFontDir = Join-Path $env:WINDIR 'Fonts'
}
$readerRunPrefix = 'r01'
if ((Get-FileHash -LiteralPath 'vendor/dag_builder.py').Hash.ToLowerInvariant() -ne '47a63fd1698da64731f8b9e77067f3ef7e0889534c4e7659bb7fc113ce97acee') { throw 'Instructor input differs' }
$readerEvidenceDir = Join-Path $readerRoot ('results/local-' + $readerRunPrefix + '-record')
if (Test-Path -LiteralPath $readerEvidenceDir) { throw 'Choose a new prefix' }
New-Item -ItemType Directory -Path $readerEvidenceDir | Out-Null
Start-Transcript -Path (Join-Path $readerEvidenceDir 'commands.txt')
```

Use explicitly checked existing tool paths instead if reusing an environment;
record that choice and do not call it a fresh installation. A machine-locator file
is unnecessary. Keep execution logs local because they contain machine paths.
Each task refuses an existing output directory. After a failure preserve that
attempt and use a new prefix only for a justified new attempt.

The controlled launcher requires an ordinary non-administrator, non-AppContainer
Windows context. It selects process-local temporary/cache directories, checks
creation/identity/exit evidence and refuses unobserved Python child creation.
A refusal or incomplete receipt is a failed or blocked step; do not remove checks
or elevate privileges to obtain a successful label.

## 2. Check entry and reproduce both numerical protocols

```powershell
& $ReaderPwsh -NoProfile -File scripts/reader-run.ps1 -Python $NumericalPython -Task preflight -Output "results/local-$readerRunPrefix-preflight" -LimitSeconds 60
if ($LASTEXITCODE -ne 0) { throw 'Preflight failed' }
& $ReaderPwsh -NoProfile -File scripts/reader-run.ps1 -Python $NumericalPython -Task formal -Output "results/local-$readerRunPrefix-formal" -LimitSeconds 1200
if ($LASTEXITCODE -ne 0) { throw 'Formal reproduction incomplete' }
& $ReaderPwsh -NoProfile -File scripts/reader-run.ps1 -Python $NumericalPython -Task s3 -Output "results/local-$readerRunPrefix-s3" -LimitSeconds 1200
if ($LASTEXITCODE -ne 0) { throw 'S3 reproduction incomplete' }
```

| Task | Expected outputs and checks |
|---|---|
| Preflight | Task `receipt.json` and worker results confirm imports, actual entry conditions and temporary/cache cleanup |
| Formal comparison | `results/local-<prefix>-formal/local-formal/reproduction.json`, 30 condition directories and 30 adjacent `*-check.json` files; all conditions and saved-result checks pass |
| Earlier S3 protocol | `results/local-<prefix>-s3/local-s3/run.json`, `cases/`, `summary.csv`, `tiny-examples.json`, `s2-comparison.json`, `artifacts.sha256.json`; 30 conditions, six small exhaustive examples and saved-DAG verification |

The formal protocol fixes one search worker, seed 5491, a 60-second solver ceiling
per condition and zero objective gap. Its existing run/check watchdogs remain
90/30 seconds. These are two report protocols on the same 30 course conditions,
not 60 different benchmark problems. The [scoring criteria](grading.md) require
legality, complete costs, strict same-input improvement, exact objective/bound
agreement and instructor-score error at most 1e-7 milliseconds.

Read task receipts as well as exit codes. Require confirmed worker/job exits,
complete process records and cleanup. Compare all 30 exact formal objectives with
the frozen table; timing, memory and equally optimal graph arrangements may differ.
Historical S1/S2 checks remain preserved evidence, not additional mandatory reruns.
The older driver's `independent_environment_reproduction=false` field is a
creation-time statement; a new reproduction needs its own result record.

## 3. Generate figures from the correct sources

```powershell
& $ReaderPwsh -NoProfile -File scripts/reader-run.ps1 -Python $NumericalPython -Task formal-figures -Output "results/local-$readerRunPrefix-formal-figures" -LimitSeconds 300
if ($LASTEXITCODE -ne 0) { throw 'Formal figures failed' }
& $ReaderPwsh -NoProfile -File scripts/reader-run.ps1 -Python $NumericalPython -Task s3-saved-figures -Output "results/local-$readerRunPrefix-s3-saved-figures" -LimitSeconds 300
if ($LASTEXITCODE -ne 0) { throw 'Saved S3 figures failed' }
& $ReaderPwsh -NoProfile -File scripts/reader-run.ps1 -Python $NumericalPython -Task s3-fresh-figures -InputRun "results/local-$readerRunPrefix-s3/local-s3" -Output "results/local-$readerRunPrefix-s3-fresh-figures" -LimitSeconds 300
if ($LASTEXITCODE -ne 0) { throw 'Fresh S3 figures failed' }
```

The formal output has `local-figures/` with 32 files, including seven PNG images,
seven Scalable Vector Graphics (SVG) files and seven drawing-data files. It derives
from **frozen T2**, not the new numerical output; its original checker covers all
30 table rows and four complete placements. Compare the new costs with the frozen
costs before treating these report curves as reproduced.

Each S3 output has three PNG/SVG/data groups and separate provenance. One set
reconstructs saved report figures; the other depicts newly generated S3 graphs.
Inspect all 13 PNG and 13 SVG sources, including full long-graph extents, according
to [the viewing guide](reader-visual.md). Generation and image decoding alone do
not establish visual correctness.

## 4. Rebuild the two historical reader reports

```powershell
& $ReaderPwsh -NoProfile -File scripts/reader-run.ps1 -Python $DocumentPython -Task proposal -Output "results/local-$readerRunPrefix-proposal" -FontDir $ReaderFontDir -LimitSeconds 120
if ($LASTEXITCODE -ne 0) { throw 'Historical Proposal build failed' }
& $ReaderPwsh -NoProfile -File scripts/reader-run.ps1 -Python $DocumentPython -Task milestone -Output "results/local-$readerRunPrefix-milestone" -FontDir $ReaderFontDir -LimitSeconds 120
if ($LASTEXITCODE -ne 0) { throw 'Milestone build failed' }
```

These unchanged tasks build **P-D1-ID-v1** and **M-MAINLINE-ID-v2**. Each PDF is
written **directly into its selected task output directory**, alongside
`receipt.json`, `build-info.json`, `format-check.json`, `render.json` and rendered
page images. There is no extra `document/` directory:

- `results/local-<prefix>-proposal/proposal.pdf`: one page;
- `results/local-<prefix>-milestone/milestone.pdf`: four pages.

The existing document stack renders the five pages at 150 dots per inch (dpi).
Inspect all pages for complete content/identities, clipping, overlap, A4 page size,
Times New Roman 12-point text and 2.5 cm margins. A successful automated checker
or a historically accepted original does not accept a newly generated PDF.

## 5. Current Proposal terminology revision

The submitted Proposal is **P-TERMS-ID-v1**, which was not rebuilt in R6/R7.
During the later isolated reproduction on 13 November, its original source,
generator and checker were used in a separate build; automated checks, normalized
text/identity comparison and actual inspection of its one page passed. That
evidence does not substitute for a new reader's checks or become an R6/R7 result.
The [dated summary](verification-20261114.md) identifies the original and rebuilt
PDFs and their distinct scope.

The earlier terminology build recorded CPython 3.12.14 and pypdf 6.10.0; the
later isolated document environment used the recorded newer lock, including
pypdf 6.21.4. Both historical facts remain. Use the supplied document environment
and this unchanged standalone entry:

```powershell
$termsDir = "results/local-$readerRunPrefix-proposal-terms"
& $DocumentPython -B -s reports/proposal/versions/P-TERMS-ID-v1/build_proposal.py --output "$termsDir/proposal.pdf" --font-dir $ReaderFontDir
if ($LASTEXITCODE -ne 0) { throw 'Current Proposal build failed' }
& $DocumentPython -B -s reports/proposal/versions/P-TERMS-ID-v1/check_proposal.py --directory $termsDir
if ($LASTEXITCODE -ne 0) { throw 'Current Proposal check failed' }
```

Expected output is a one-page PDF and its source/evidence/format records. Inspect
that new page independently using a suitable PDF viewer or the optional PDF
renderer. Do not substitute it for the historical reader Proposal or infer its
compatibility from the older report's pass. No report substance is changed here.

## 6. Current Milestone: dedicated D2 companion

**This section requires route B of the installation guide.** Fixed candidate 02
does not contain this report directory. The Milestone grading version supplies
all 21 accepted M-D2-ID-v1 / R5 files alongside candidate 02's engineering inputs.
Its [companion](../reports/milestone/versions/M-D2-ID-v1/README.md) and
[document requirements](../reports/milestone/versions/M-D2-ID-v1/requirements-document.txt)
describe the existing document stack and legally available Times New Roman fonts.
The unchanged reader task named `milestone` above still builds M-MAINLINE-ID-v2,
not this report.

Using the verified Milestone grading version and the setup variables from section 1:

```powershell
$d2Report = 'reports/milestone/versions/M-D2-ID-v1'
if (-not (Test-Path -LiteralPath "$d2Report/package-manifest.sha256.json" -PathType Leaf)) { throw 'Obtain the complete verified D2 integration first' }
$d2Output = "results/local-$readerRunPrefix-d2"
if (Test-Path -LiteralPath $d2Output) { throw 'Choose a new D2 output directory' }
& $DocumentPython -B -s "$d2Report/build_milestone.py" --output "$d2Output/milestone.pdf" --font-dir $ReaderFontDir
if ($LASTEXITCODE -ne 0) { throw 'D2 build failed' }
& $DocumentPython -B -s "$d2Report/check_milestone.py" --pdf "$d2Output/milestone.pdf" --output "$d2Output/document-check.json"
if ($LASTEXITCODE -ne 0) { throw 'D2 checker failed' }
$d2Check = Get-Content -LiteralPath "$d2Output/document-check.json" -Raw | ConvertFrom-Json
if ($d2Check.status -ne 'passed' -or @($d2Check.issues).Count -ne 0) { throw 'D2 document issues remain' }
& $DocumentPython -B -s "$d2Report/render_review.py" --pdf "$d2Output/milestone.pdf" --output-dir "$d2Output/pages"
if ($LASTEXITCODE -ne 0) { throw 'D2 page rendering failed' }
```

Expected outputs are a four-page PDF, resolved source, comparison data and build
record, followed by the document-check record and four page images. The checker
reads the frozen evidence; these commands do not launch optimization or create a
new scientific experiment. Inspect all four actual pages independently for
complete text/identities, formulas, clipping, tables, figures and format. Read the
check result as well as the exit code. A successful render is not a page inspection.
The accepted R5 original and its existing page checks remain unchanged.

The recorded R5 build/check/render operation windows were approximately
0.722 / 1.121 / 0.912 seconds respectively. They are observations of document
operations on that machine, excluding assistant reading time; they are not solve
times, fresh-environment benchmarks or a promise for another computer.

## 7. Timings and completion record

Historical observations provide scale only: an earlier local formal reproduction
driver took 39.9841531 seconds; the earlier S3 solver calls totalled
10.64452149963472 seconds. These are different scopes and must not be added.
The frozen formal experiment's 201.9114114-second supervised total includes
validation launches as well as runs/checks; it is not a setup or reproduction
estimate. Sources are in [claim-evidence.json](claim-evidence.json).

The command limits above are ceilings, not measured durations or permission for
unbounded retries. No portable installation or new-host runtime estimate is supplied. Record each
actual start/end, output, version and failure. Finish with `Stop-Transcript` after
all work or a safely stopped attempt. Recheck selected payload hashes against the
applicable inventory (candidate inventory only for the fixed snapshot;
Milestone inventory for the grading version), and preserve/hash new outputs separately.
Do not repeat a fresh-extraction extra-file check after creating local outputs. Record each numerical,
figure, report and visual requirement as passed, failed, blocked or not run.
Do not replace missing evidence with saved outputs from an older run.
