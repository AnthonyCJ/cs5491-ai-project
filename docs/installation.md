# Acquire the Milestone grading version or earlier snapshot

Publication instructions updated 15 November 2026. The corrected installation and
same-machine reproduction chain were accepted on 13 November. Windows, hardware,
licensed fonts and existing viewing tools were shared. Another machine, a new
operating system and a newly installed viewing stack remain untested. The
[dated verification summary](verification-20261114.md) preserves the original
candidate-01 failure, local correction and later public-chain evidence.

## 1. Select and verify the object you actually obtained

Use Windows x64 and Git from its [official Windows distribution](https://git-scm.com/install/windows).
Run exactly one acquisition route from a parent directory where `cs5491-reader`
does not exist. Do not reuse an existing checkout or an environment directory.

### A. Earlier fixed engineering candidate 02

```powershell
git -c core.autocrlf=false clone --single-branch --branch engineering-candidate-20261113-02 https://github.com/AnthonyCJ/cs5491-ai-project.git cs5491-reader
if ($LASTEXITCODE -ne 0) { throw 'Candidate acquisition failed' }
Set-Location -LiteralPath cs5491-reader
$actualCommit = git rev-parse HEAD
if ($LASTEXITCODE -ne 0 -or $actualCommit -ne 'ad6d8e47c4af9a05901369ca2dcf110c7b522b94') { throw 'Unexpected engineering revision' }
$inventoryFile = 'candidate-manifest.json'
$inventoryHashFile = 'candidate-manifest.sha256'
```

This historical snapshot has 574 files and includes the Proposal versions and
earlier Milestone. It lacks M-D2-ID-v1 and these updated instructions. Its
candidate inventory verifies that original snapshot only. For the current
Milestone and its complete companion, use route B.

### B. Milestone grading version, including D2

```powershell
git -c core.autocrlf=false clone --single-branch --branch milestone-grading-v1 https://github.com/AnthonyCJ/cs5491-ai-project.git cs5491-reader
if ($LASTEXITCODE -ne 0) { throw 'Milestone acquisition failed' }
Set-Location -LiteralPath cs5491-reader
$actualCommit = git rev-parse HEAD
if ($LASTEXITCODE -ne 0) { throw 'Cannot read grading commit' }
$tagCommit = git rev-parse 'refs/tags/milestone-grading-v1^{commit}'
if ($LASTEXITCODE -ne 0 -or $actualCommit -ne $tagCommit) { throw 'Unexpected grading revision' }
$inventoryFile = 'milestone-manifest.json'
$inventoryHashFile = 'milestone-manifest.sha256'
```

This tag selects 603 files: the accepted candidate-02 engineering basis, all 21
unchanged accepted D2 companions, the R3 documentation with publication updates,
the submission record and the applicable inventory. Record the resolved full
commit from `$actualCommit` and compare it with the final submission checklist.
The [submission record](milestone-submission.md) binds the tag to the unchanged
report and explains the report's 13 November page-4 status.

A separately supplied `MILESTONE-GRADING-v1.zip` contains the same selected files
without Git history. Check its separately supplied SHA-256 before extracting into
a fresh directory, then set `$inventoryFile` and `$inventoryHashFile` to the two
Milestone filenames above. The original `DOCUMENT-INTEGRATION-20261114-01-R3.zip`
is the older 600-file local delivery; its preserved integration inventory verifies
only that original archive, not the later grading checkout.

### Verify the selected inventory before installing or generating outputs

SHA-256 means Secure Hash Algorithm 256-bit. Run the following in the selected
root, before setup creates tools, environments or local results:

```powershell
$ErrorActionPreference = 'Stop'
$readerRoot = (Get-Location).Path
$expected = (Get-Content -LiteralPath $inventoryHashFile -Raw).Trim().Split(' ')[0]
if ((Get-FileHash -LiteralPath $inventoryFile -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected) { throw 'Inventory checksum differs' }
$manifest = Get-Content -LiteralPath $inventoryFile -Raw | ConvertFrom-Json
if ($manifest.file_count -ne @($manifest.files).Count) { throw 'Inventory count differs' }
foreach ($item in $manifest.files) {
    $path = [IO.Path]::GetFullPath((Join-Path $readerRoot $item.path))
    if (-not $path.StartsWith($readerRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Path escaped selected object' }
    if ((Get-Item -LiteralPath $path).Length -ne $item.bytes -or (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() -ne $item.sha256) { throw ('Changed input: ' + $item.path) }
}
if ($inventoryFile -eq 'milestone-manifest.json') {
    if ($manifest.artifact_id -ne 'MILESTONE-GRADING-v1' -or $manifest.grading_tag -ne 'milestone-grading-v1') { throw 'Unexpected Milestone inventory' }
    $expectedPaths = @($manifest.files.path) + @($inventoryFile, $inventoryHashFile)
    if (Test-Path -LiteralPath (Join-Path $readerRoot '.git')) {
        $actualPaths = @(git -c core.quotepath=false ls-files)
        if ($LASTEXITCODE -ne 0) { throw 'Cannot enumerate tracked files' }
        $extraPaths = @(git -c core.quotepath=false ls-files --others)
        if ($LASTEXITCODE -ne 0 -or $extraPaths.Count -ne 0) { throw 'Unexpected local files before setup' }
    } else {
        $actualPaths = @(Get-ChildItem -LiteralPath $readerRoot -File -Recurse -Force | ForEach-Object { $_.FullName.Substring($readerRoot.Length + 1).Replace('\','/') })
    }
    if (@(Compare-Object ($expectedPaths | Sort-Object) ($actualPaths | Sort-Object)).Count -ne 0) { throw 'Missing or extra Milestone files' }
    if ($manifest.total_file_count -ne $expectedPaths.Count -or $expectedPaths.Count -ne 603) { throw 'Total Milestone count differs' }
}
```

Each inventory excludes itself and its checksum from the hashed payload to avoid
circular hashes; its declared total includes both. The Milestone inventory also
preserves the older candidate/R3 inventories as historical files. Do not run
those older payload checks against this changed grading tree. Later checks may
recheck payload hashes without treating legitimate new local outputs as delivery
files. No scientific input, frozen report or generation source is reformatted.
The supplied graphs and instructor input require no training-data download.

## 2. Obtain an explicit PowerShell and Python tool

An existing PowerShell 7.2+ can run the launcher. For the specified 7.6.9 target,
use its official portable archive. These bootstrap commands can run in ordinary
Windows PowerShell; they install no system-wide executable or shell profile.
Use a fresh `.tools` directory and a legally licensed Windows environment.

```powershell
$readerTools = Join-Path $readerRoot '.tools'
if (Test-Path -LiteralPath $readerTools) { throw 'Use a fresh reader directory' }
New-Item -ItemType Directory -Path $readerTools | Out-Null
Invoke-WebRequest 'https://github.com/PowerShell/PowerShell/releases/download/v7.6.9/PowerShell-7.6.9-win-x64.zip' -OutFile (Join-Path $readerTools 'powershell.zip')
if ((Get-FileHash -LiteralPath (Join-Path $readerTools 'powershell.zip')).Hash.ToLowerInvariant() -ne 'ce7484804c0f0ad4dda10c958e71acdaf7eebfb22505c1b480f89e0e9f1da94d') { throw 'PowerShell archive differs' }
Expand-Archive -LiteralPath (Join-Path $readerTools 'powershell.zip') -DestinationPath (Join-Path $readerTools 'powershell')
$ReaderPwsh = Join-Path $readerTools 'powershell/pwsh.exe'
& $ReaderPwsh --version
if ($LASTEXITCODE -ne 0) { throw 'PowerShell failed' }
Invoke-WebRequest 'https://github.com/astral-sh/uv/releases/download/0.12.23/uv-x86_64-pc-windows-msvc.zip' -OutFile (Join-Path $readerTools 'uv.zip')
if ((Get-FileHash -LiteralPath (Join-Path $readerTools 'uv.zip')).Hash.ToLowerInvariant() -ne '75d05de6762778c31ee183398de7dd15093fad0ed90b1f236d8205ea5ec00c90') { throw 'uv archive differs' }
Expand-Archive -LiteralPath (Join-Path $readerTools 'uv.zip') -DestinationPath (Join-Path $readerTools 'uv')
$uvPaths = @(Get-ChildItem -LiteralPath (Join-Path $readerTools 'uv') -Recurse -File -Filter uv.exe)
if ($uvPaths.Count -ne 1) { throw 'Expected exactly one uv executable' }
$ReaderUv = $uvPaths[0].FullName
& $ReaderUv --version
if ($LASTEXITCODE -ne 0) { throw 'uv failed' }
```

The [uv command reference](https://docs.astral.sh/uv/reference/cli/#uv-python-install)
documents the local installation controls. The exact release assets, hashes and interpreter catalogue entries are in
[dependency-sources.json](dependency-sources.json). CPython 3.13.9 also has an
[official Windows installer](https://www.python.org/downloads/release/python-3139/),
but [CPython 3.12.14 is source-only at python.org](https://www.python.org/downloads/release/python-31214/).
This route uses uv 0.12.23's fixed catalogue of
[python-build-standalone](https://github.com/astral-sh/python-build-standalone)
Windows builds for both versions. The recorded isolated reproduction tested this
route on the same machine; it does not certify another machine. These builds need
not be byte-identical to the earlier reused local interpreters.

## 3. Create separate new dependency environments

Keep the same terminal and repository root. The following variables affect that
terminal and child processes only. No existing virtual environment is copied.
The cache is local to this new reader directory; do not prefill it from old runs.

Before running this block, select the directory containing your legally held
Times New Roman fonts. If it is not the Windows Fonts directory, set
`$ReaderFontDir` first, for example with
`$ReaderFontDir = Join-Path $readerRoot 'licensed-fonts'`.
The block preserves a non-empty selection and uses the Windows default only
when no directory has been set. It checks all four font files in that selected
directory. Keep the same selection in this terminal for the report commands in
[the reproduction guide](reproduction.md). Record the font hashes and inspect
rebuilt layouts; see [font terms](public-scope.md).

```powershell
$env:UV_PYTHON_INSTALL_DIR = Join-Path $readerTools 'python'
$env:UV_CACHE_DIR = Join-Path $readerTools 'uv-cache'
$env:UV_NO_CONFIG = '1'
$env:UV_PYTHON_PREFERENCE = 'only-managed'
$env:UV_PYTHON_INSTALL_BIN = '0'
$env:UV_PYTHON_INSTALL_REGISTRY = '0'
& $ReaderUv python install --no-bin --no-registry 3.13.9 3.12.14
if ($LASTEXITCODE -ne 0) { throw 'Exact interpreter acquisition failed' }
& $ReaderUv venv --python 3.13.9 .venv-s2
if ($LASTEXITCODE -ne 0) { throw 'Numerical environment creation failed' }
& $ReaderUv venv --python 3.12.14 .venv-docs
if ($LASTEXITCODE -ne 0) { throw 'Document environment creation failed' }
$NumericalPython = Join-Path $readerRoot '.venv-s2/Scripts/python.exe'
$DocumentPython = Join-Path $readerRoot '.venv-docs/Scripts/python.exe'
& $ReaderUv pip install --python $NumericalPython --index-url https://pypi.org/simple --only-binary :all: --no-deps -r requirements-s2.txt
if ($LASTEXITCODE -ne 0) { throw 'Numerical package installation failed' }
& $ReaderUv pip install --python $DocumentPython --index-url https://pypi.org/simple --only-binary :all: --no-deps -r requirements-docs-lock.txt
if ($LASTEXITCODE -ne 0) { throw 'Document package installation failed' }
& $ReaderUv pip check --python $NumericalPython
if ($LASTEXITCODE -ne 0) { throw 'Numerical dependency check failed' }
& $ReaderUv pip check --python $DocumentPython
if ($LASTEXITCODE -ne 0) { throw 'Document dependency check failed' }
& $NumericalPython --version
& $DocumentPython --version
if (-not (Get-Variable -Name ReaderFontDir -ErrorAction SilentlyContinue) -or
    [string]::IsNullOrWhiteSpace([string]$ReaderFontDir)) {
    $ReaderFontDir = Join-Path $env:WINDIR 'Fonts'
}
foreach ($name in @('times.ttf','timesbd.ttf','timesi.ttf','timesbi.ttf')) {
    if (-not (Test-Path -LiteralPath (Join-Path $ReaderFontDir $name) -PathType Leaf)) { throw ('Missing licensed font: ' + $name) }
}
```

The locks contain 19 numerical and 10 document pins. Their 29 active non-extra
supplier dependency constraints are satisfied by those pins for the declared
Windows/Python versions; compatible wheel files are listed. This is a metadata
check from the preserved source catalogue; the later installation/run evidence is
separately summarized in [verification-20261114.md](verification-20261114.md).
`--no-deps` deliberately prevents an
unrecorded package from silently supplementing the complete declared closure.
A failure must be investigated, not bypassed by upgrading packages.

Numerical work needs neither these fonts nor document packages.

## 4. Viewing and optional rendering tools

The numeric/figure/report commands use Python and PowerShell. Their outputs can
be inspected in suitable local image, Scalable Vector Graphics (SVG), Portable Document Format (PDF) and Markdown viewers. The optional
controlled rendering utilities preserve the earlier reader inspection route; they
use Node.js 24.22.1, sharp 0.35.5, marked 17.0.5 and Playwright 1.62.1.

Official source records are in [dependency-sources.json](dependency-sources.json),
including the Node Windows ZIP checksum and a Chrome for Testing 158.0.8127.18
Windows download. These components are not redistributed. A legally installed
Chrome was used historically; Chrome for Testing is a public acquisition option,
not a tested substitute. The optional Node packages' transitive closure has not
been installed or frozen for this candidate. Record the actual package lock and
browser identity if provisioning a new viewing stack in a separately scoped run.
Existing-tool viewing passed in the recorded reproduction; it does not validate
that optional fresh-installation route.

For existing explicit tool paths, the complete rendering and inspection commands
are in [reader-visual.md](reader-visual.md). Otherwise use appropriate viewers and
record which sources were actually viewed; an unavailable display is a coverage gap.

## 5. Continue and record limitations

Proceed to [reproduction](reproduction.md) only after prerequisites succeed.
Retain installation logs, versions, source hashes, commands, elapsed time and
failures locally. Do not publish logs containing usernames or machine paths.
No portable installation-time estimate is asserted; package download time depends
on network access. Existing-machine historical timings in the reproduction guide
are not an installation estimate. This guide does not certify a new machine or the entire
course-delivery workflow.
