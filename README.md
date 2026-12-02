# Automated bootstrapping placement

This project chooses where to refresh encrypted values in two instructor-supplied computation graphs, a multilayer perceptron (MLP) and an attention block. The team models placements with the OR-Tools Constraint Programming – Satisfiability (CP-SAT) solver, reconstructs the resulting graph, and checks it against the instructor's rules and scorer. The objective is **estimated inference latency in the course cost model**, in milliseconds. A solver's separately timed search runs on a CPU and is reported in seconds.

**Start with a result.** At Attention input level 5 the optimized placement uses 18 refreshes against the baseline's 17. Ordinary operations save 8,900.0554 ms and Bootstrap1 adds 1,040.1500 ms. The other two components have equal costs. The net saving is **7,859.9054 ms (14.6755%)**. Inspect the [named fee columns](results/final/report/tables/table-3.csv), the [two complete graphs](results/final/diagrams/index.html#attention-L05), or the [local path in Figure 2](results/final/report/figures/fig-2.svg).

The [30-condition comparison](results/final/report/comparison.csv), [Figure 1](results/final/report/figures/fig-1.svg), [Table 2](results/final/report/tables/table-2.csv) and [complete diagram index](results/final/diagrams/index.html) are included. After checkout, open the HTML index in a browser. In GitHub's file viewer you can navigate the [condition directories](results/final/diagrams) directly. The [report evidence guide](docs/report-results.md) connects the 84 result identifiers to the original data, figures, program and report locations.

## 1. Obtain the grading revision

Use **Windows x64, Git, PowerShell and 64-bit CPython 3.13.9** with its Windows `py` launcher. The numerical path uses OR-Tools 9.15.6755, one CPU worker, seed 5491 and a 60-second limit per condition. The two graphs, costs, baseline placements and scorer are included. No training dataset, GPU, account, API key or document fonts are required for the numerical commands. Obtain prerequisites from [Python](https://www.python.org/downloads/release/python-3139/), [Git for Windows](https://git-scm.com/install/windows) and [PowerShell](https://github.com/PowerShell/PowerShell).

Start PowerShell in an empty parent directory. Enter the repository URL and the **grading commit or tag supplied with the submission**. A reviewer of a local candidate can enter the supplied Git bundle path and its full commit in the same prompts. These two values can also be supplied through the process environment variables shown below. Run the remaining blocks in the same shell, from the new repository root.

<!-- run: acquire -->
```powershell
$ErrorActionPreference = 'Stop'
$Source = $env:CS5491_REPOSITORY
if (-not $Source) { $Source = Read-Host 'Submitted repository URL or candidate bundle path' }
$GradingRef = $env:CS5491_GRADING_REF
if (-not $GradingRef) { $GradingRef = Read-Host 'Grading commit or tag' }
git -c core.autocrlf=false clone --no-checkout -- $Source final-reader
if ($LASTEXITCODE -ne 0) { throw 'Could not acquire the grading repository' }
Set-Location -LiteralPath final-reader
$Graded = git rev-parse --verify --end-of-options ($GradingRef + '^{commit}')
if ($LASTEXITCODE -ne 0) { throw 'Cannot resolve the supplied grading identifier' }
git checkout --detach $Graded
if ($LASTEXITCODE -ne 0 -or (git rev-parse HEAD) -ne $Graded) { throw 'Wrong grading checkout' }
git rev-parse HEAD 'HEAD^{tree}'
```

## 2. Install into an empty environment and verify inputs

Create a separate virtual environment. The wheel lock binds the 19 numerical packages to their published Windows wheel digests. The download block obtains those files from PyPI into this checkout's own directory, and the install block uses only those verified files. Allow several minutes for a first download and install. Actual time depends on network and disk.

<!-- run: environment -->
```powershell
py -3.13 -B -c "import platform, struct, sys; print(sys.version); assert platform.python_version() == '3.13.9' and struct.calcsize('P') == 8"
if ($LASTEXITCODE -ne 0) { throw 'Install 64-bit CPython 3.13.9' }
if (Test-Path -LiteralPath '.venv-s2') { throw 'Start from a new checkout' }
py -3.13 -m venv .venv-s2
if ($LASTEXITCODE -ne 0) { throw 'Could not create the numerical environment' }
$Num = (Resolve-Path -LiteralPath '.venv-s2/Scripts/python.exe').Path
```

<!-- run: download -->
```powershell
& $Num -m pip --isolated download --disable-pip-version-check --no-cache-dir --only-binary=:all: --no-deps --require-hashes --index-url https://pypi.org/simple -r requirements-final-win-x64.txt -d .tools/wheels
if ($LASTEXITCODE -ne 0) { throw 'Public wheel download or hash check failed' }
```

<!-- run: install -->
```powershell
& $Num -m pip --isolated install --disable-pip-version-check --no-cache-dir --no-index --find-links .tools/wheels --only-binary=:all: --no-deps --require-hashes -r requirements-final-win-x64.txt
if ($LASTEXITCODE -ne 0) { throw 'Pinned installation failed' }
& $Num -m pip --isolated check
if ($LASTEXITCODE -ne 0) { throw 'Dependency check failed' }
```

<!-- run: preflight -->
```powershell
& $Num -B scripts/final_results.py preflight --out results/local-final-preflight
if ($LASTEXITCODE -ne 0) { throw 'Environment or frozen inputs differ' }
```

The preflight receipt records the interpreter, package versions, teacher input SHA-256, 57 frozen inputs and 160 frozen experimental artifacts. Generated outputs use fresh `results/local-*` directories. Preserve a failed attempt and use a new checkout or new output names for a retry.

To measure imports and input verification separately, run this probe at the repository root. It starts a new Python process, times the import of the grading entry point (including the CP-SAT bindings), then times its `preflight()` checks. The two intervals exclude interpreter startup and writing the command receipt.

<!-- run: importcheck -->
```powershell
@'
from time import perf_counter
start = perf_counter()
from scripts.final_results import preflight
loaded = perf_counter()
evidence = preflight()
verified = perf_counter()
import json
print(json.dumps({"import_seconds": loaded - start, "verification_seconds": verified - loaded,
                  "frozen_inputs": evidence["frozen_inputs_checked"],
                  "frozen_artifacts": evidence["frozen_files_checked"], "versions": evidence["versions_checked"]}))
'@ | & $Num -B -
if ($LASTEXITCODE -ne 0) { throw 'Import or independent input verification failed' }
```

## 3. Generate both sides, then compare them

First create 30 baseline graphs from the instructor's definitions and verify calibration. Then solve the same two graphs at levels 0–14 and maximum level 14. Each fresh solution receives an independent structure/level audit and an instructor score.

<!-- run: baseline -->
```powershell
& $Num -B run_baselines.py run --output results/local-final-baseline
if ($LASTEXITCODE -ne 0) { throw 'Baseline generation failed' }
& $Num -B run_baselines.py verify --output results/local-final-baseline
if ($LASTEXITCODE -ne 0) { throw 'Baseline verification failed' }
```

<!-- run: solve -->
```powershell
& $Num -B scripts/reproduce.py --output results/local-final-formal
if ($LASTEXITCODE -ne 0) { throw 'Read the active condition and first error in reproduction.json' }
```

<!-- run: audit -->
```powershell
& $Num -B scripts/final_results.py audit --all --fresh-root results/local-final-formal --baseline-root results/local-final-baseline --out results/local-final-audit
if ($LASTEXITCODE -ne 0) { throw 'Condition audit failed' }
```

Expect 30 calibrated baselines, 30 completed formal conditions in `results/local-final-formal/reproduction.json`, and 30 entries in `results/local-final-audit/audit.json`. For each condition the latter file contains both fresh and frozen inputs and fingerprints, legality, unrounded scores, the four fee components, counts, depth, budget, utilisation, objective, bound, solver time and placement differences.

A lower unrounded optimized cost is required at every level. Independent decimal costs sum exactly. The instructor's floating-point latency must be within **0.0000001 ms** of each independent total. The integer objective equals the decimal cost multiplied by 10,000 and equals the saved lower bound with zero gap. This establishes optimality for the encoded model. Two solutions can have the same objective and different free switches. The report figures use the saved placement and the audit identifies changed nodes or edges in any equal-cost fresh solution.

## 4. Recreate the report tables, figures and all 30 pairs

<!-- run: report -->
```powershell
& $Num -B scripts/final_results.py report-data --audit results/local-final-audit/audit.json --out results/local-final-report
if ($LASTEXITCODE -ne 0) { throw 'Report data generation failed' }
& $Num -B scripts/final_results.py check-report --audit results/local-final-audit/audit.json --report results/local-final-report
if ($LASTEXITCODE -ne 0) { throw 'Named Table 3 comparison failed' }
```

<!-- run: diagrams -->
```powershell
& $Num -B scripts/final_results.py diagrams --all --source frozen --out results/local-final-diagrams
if ($LASTEXITCODE -ne 0) { throw 'Complete diagram reproduction failed' }
```

Open `results/local-final-report/index.json` to locate an individual claim. The report directory contains `comparison.csv`, `tables/`, and `figures/` with the source data for both figures. For Table 3, `check-report` checks the case, unit, subtraction order and each named CSV cell. It compares each side's B1 ciphertext count, B2 pair count and refresh total with the frozen comparison row. The generated `observations.json` records baseline 9 + 8 = 17 and optimized 10 + 8 = 18. The checker reads these results back and prints `TABLE-3 | attention-L05 | saving 7859.9054 ms | 14.6755% | Baseline minus optimized`. Open `results/local-final-diagrams/index.html` for the 30 graph pairs. Every side has its own zoomable SVG and label data. An edge has matching OUT and IN identifiers and an arrow at the receiving port. Both refresh types can serve multiple successors from one paid node.

To reproduce the earlier seven figure sets and their point tables, run the two commands below. The output contains the original per-block curves and four selected optimized placements. On the recorded analysis machine these steps took about six seconds to generate and less than a second to verify. The Final index above adds the other graph sides.

<!-- run: analysis -->
```powershell
& $Num -B analysis/generate_t3.py --output results/local-final-t3
if ($LASTEXITCODE -ne 0) { throw 'Frozen analysis regeneration failed' }
& $Num -B analysis/check_t3.py --package results/local-final-t3
if ($LASTEXITCODE -ne 0) { throw 'Regenerated analysis check failed' }
```

To inspect just one condition after the fresh solves, run these blocks. The audit checks one key and the diagram directory contains two sides. Substitute `mlp-L14` for `attention-L05` and use new output directories to examine the other module.

<!-- run: single -->
```powershell
& $Num -B scripts/final_results.py audit --case attention-L05 --fresh-root results/local-final-formal --baseline-root results/local-final-baseline --out results/local-final-audit-L05
if ($LASTEXITCODE -ne 0) { throw 'Attention L5 audit failed' }
& $Num -B scripts/final_results.py diagrams --case attention-L05 --source frozen --out results/local-final-diagrams-L05
if ($LASTEXITCODE -ne 0) { throw 'Attention L5 diagram generation failed' }
```

## Interpreting values and time

| Block and input level | Frozen optimized cost (model ms) | Same-level reduction |
|---|---:|---:|
| MLP 0–13 | 26,069.9524 | 7.3223–7.3291% |
| MLP 14 | 21,911.5924 | 22.1113% |
| Attention 0–5 | 45,698.2664 | 14.6755% |
| Attention 6–14 | 41,537.6664 | 22.4438% |

The MLP baseline is `28129.6897 + 0.16 × input level` ms. The Attention baseline is 53,558.1718 ms. The percentage denominator is the baseline at the same level. **Original report observation.** The 30 frozen T2 solver calls totalled **10.6562887 s**, with a sampled optimizer peak of **117.895 MiB**. The report estimates inference latency in model milliseconds. All times below measure work on the reader's computer in seconds.

### Measured reproduction times

All three measurements below used separate CPython 3.13.9 environments on the same Windows 11 x64 host (build 26300, Intel Family 6 Model 183), PowerShell 7.6.9 and OR-Tools 9.15.6755. Each solve used one CPU worker, seed 5491 and a 60 s limit.

The **first candidate** was `fe37c9bf76b28c7762abbfe9908abcfb686708f9`. **R2 code** was `f5b23ca28320184f74de267d86a4e1644cb5142c`. **R3 code** was `9ed65be92efa66fd3ccb6513eeccbff69a6abdaa`. The R3 grading commit adds the updated README and timing record to that measured code. Its own run is available below.

| Timed work | First candidate (s) | R2 code (s) | R3 code (s) |
|---|---:|---:|---:|
| Download 19 wheels from PyPI and verify their hashes | 23.841 | Used the verified wheels on disk | Used the verified wheels on disk |
| Install into a new venv from those wheels and run `pip check` | 26.614 | 28.813 | 29.347 |
| Complete preflight command, including startup, imports, verification and receipt | 4.113 | 4.135 | 4.512 |
| Import the grading entry point in a separate, fresh process | 0.805 | 0.779 | 0.789 |
| Verify versions, teacher input and frozen files after those imports | 0.263 | 0.247 | 0.239 |
| Generate and verify all 30 instructor baselines | 2.885 | 2.838 | 3.255 |
| Sum of the 30 solver calls only | 11.1073369 | 12.3035550 | 13.8388900 |
| Complete formal driver, including solving, checking, scoring and writes | 22.201 | 22.853 | 28.400 |
| Audit both sides for all 30 block-and-level conditions | 1.810 | 1.865 | 2.243 |
| Generate report data and run the named Table 3 check | 2.527 | 2.497 | 3.071 |

The import and verification rows come from the separate probe in §2. The solver sum is included in the complete driver time. The [timing record](docs/grading-timings.json) gives the unrounded values, versions, receipt fingerprints and timing boundaries. For a new run, consult `results/local-final-report/observations.json` for solver time and sampled memory. The R3 block times include starting a fresh PowerShell process. The Final result commands write a `receipt.json` with the shorter command-body time. The solve driver records its own interval in `reproduction.json`.

For the measured run of the current grading commit, use `git cat-file -p grading-r4-measurements` in the supplied bundle. Its first line identifies the commit and must match `git rev-parse HEAD`. Its JSON records acquisition and installation, separately timed imports and input verification, the complete driver, the 30 solver calls and sampled peak memory. Earlier runs remain attached to their measured commits. The `grading-r3-measurements` tag identifies `98a42abd37295414f22e72237ec797b5e5c1ef27` and `grading-r2-measurements` identifies `2b3d51c0b7014edf6acc222f01a38475922f213c`.

**Planning a reader run.** On a comparable Windows system, allow a few minutes for the first network download and installation, then about a minute for the numerical and plotting commands. Network, disk and CPU speed affect these estimates. Allow additional time for reading the diagrams.

[Method and implementation](docs/s2-method.md) · [Instructor rules and metrics](docs/rules-and-metrics.md) · [Source attribution and dependency licences](THIRD_PARTY_NOTICES.md) · [Earlier Proposal and Milestone](reports/README.md)
