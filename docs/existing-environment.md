# Select explicit local prerequisites

The [installation guide](installation.md) distinguishes fixed candidate 02 from
the complete Milestone grading version and selects explicit PowerShell, Python, font and
optional rendering-tool paths. No private machine-locator file or producer-specific
absolute path is needed for the documented project tasks.

The earlier R6/R7 reader validation reused installed environments. The later
13 November isolated reproduction acquired interpreters and installed separate
project dependencies, while sharing Windows, hardware, viewing tools and licensed
fonts. See the [dated verification summary](verification-20261114.md). These are
different scopes; neither establishes a new operating system or another machine.

Use an ordinary non-administrator Windows account and PowerShell 7.2 or newer
(the recorded acquisition target is 7.6.9). The controlled reader launcher verifies
its required user context before execution. Preserve a refusal and resolve the
actual prerequisite; do not elevate or remove controls to obtain a passing label.

Record the actual executable, dependency and font versions/identities used by a
new run. Matching version numbers alone does not prove matching builds or layout.
An existing environment can be used explicitly, but must not be called a fresh
installation. The [reproduction guide](reproduction.md) identifies which commands
use the numerical stack, document stack and optional viewers.

Current D2 report generation also requires the complete 21-file companion directory,
which candidate 02 alone lacks. Its [requirements](../reports/milestone/versions/M-D2-ID-v1/requirements-document.txt)
and existing licensed font conditions are listed in the companion. Do not infer
the availability of a newer report from the fact that the historical reader
launcher is present.

Keep new logs, machine locations, personal identifiers, caches and local outputs
outside the selected delivery. The Milestone inventory identifies grading files;
a directory containing extra local material is not automatically a publishable package.
