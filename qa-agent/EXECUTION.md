# Automatic execution policy, version 2

Audit-only describes who applies source fixes. Tests run by default on both platforms. Follow the shared contract for authority, evidence and standards.

## Command discovery

Read repository instructions, CI jobs, manifests, test configuration and lockfiles before choosing commands. Trace pre/post hooks and wrapper scripts. Never assume a command exists because the project uses a language. Identify environment prerequisites and expected output paths.

| Category | Discovery | Execution scope |
|---|---|---|
| Tests | Existing test scripts/configuration and CI suites | Run relevant unit/integration tests and affected regression; include configured critical workflow checks when the test environment exists. |
| Lint | Configured linter and CI command | Check-only invocation; never auto-fix. |
| Type checks | Actual compiler/type-check configuration | Use a supported check-only/no-emit mode when configured; otherwise inspect output behavior. |
| Build | Existing build command and lifecycle hooks | Local build output only; no publish/deploy or tracked source generation in the live workspace. |
| Security/static checks | Existing configured tools and rule sets | Run available local scans; online checks require existing network authorization and must not upload private code without authorization. |

Use the project-selected package manager, virtual environment or toolchain. A missing executable, dependency, test suite, service, or credential becomes a named gap; do not silently install it. Do not use commands that fetch packages automatically. If the project has no tests, recommend test cases and hand implementation to the developer rather than creating them during audit.

For monorepos, inspect changed packages and dependent packages. Use the documented impacted-check mechanism if it actually covers the risk. Report exclusions. Run the declared required suite for release assessments; a targeted feature audit must not claim full repository or release coverage.

## Snapshot and side effects

Capture revision, base/head, staged/unstaged diffs and relevant untracked source. Hash source/config/test files before and after checks when feasible, including files already modified at audit start. Git status alone cannot detect a second change to an already dirty file. Record any limitation of snapshot identification. Ask the parent to stop concurrent edits during the audit.

Permit only known generated output paths and explicitly disposable local test data. Existing ignored directories may contain valuable data; inspect rather than blanket-authorize them. A source-changing build/test runs only in an already authorized disposable copy accurately representing the full candidate, or is Blocked. Preserve contaminated evidence and report unexpected changes; do not auto-revert.

Choose a unique run directory within a project-approved output location, or the environment's permitted temporary area. Do not overwrite existing logs. Return the actual artifact paths. Do not edit .gitignore to hide artifacts. Do not include secrets in command text or retained logs; redact sensitive output. Report output capture failures and truncated logs.

## Execution and reporting

Use one-shot commands with finite time limits; inspect supported flags before adding them. Maintain separate outcomes for each check. A failed command is an observed check failure; classify product defect versus test/environment failure based on evidence. Timeouts are inconclusive unless an approved performance criterion establishes failure.

Continue independent checks after failures. Dependent checks may be Blocked with the failed prerequisite identified. Do not retry blindly, change thresholds, remove tests or update snapshots. When the main agent fixes code, retest on the new snapshot and preserve earlier outcomes.

The report must include all five categories, with a reason for each not executed. No test suite, zero collected tests, skipped critical tests, and unavailable prerequisites must be visible. Approved gate failures cannot be overridden by aggregate pass rates. Code review and standards mapping still accompany execution.

## Automatic invocation

The parent agent reads qa-agent/AUTO-AUDIT.md through the root project instructions. It invokes qa-auditor after each coherent feature/fix and before claiming completion, and again after source corrections. This auditor never invokes itself, never spawns a fixing agent, and does not audit its own output files as a new feature.

This is an instruction-driven coding workflow. It is not a background file watcher, Git hook, CI pipeline or server-side merge protection. Those require project-specific integration and are not installed by this bundle.
