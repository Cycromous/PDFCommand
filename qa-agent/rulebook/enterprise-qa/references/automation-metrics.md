# Automation, economics, and metrics

## Automation strategy

Prioritize frequent, stable, deterministic, risk-relevant checks: unit, API/contract, build smoke, regression, integrity, structural analysis, repeatable workloads. Prefer the lowest level that faithfully tests the failure mode, while retaining focused end-to-end coverage of real cross-system journeys.

Preserve human judgment for exploration, usability, contextual accessibility, acceptance, and volatile one-off behavior. Automation can support these activities without replacing judgment or approval.

Evaluate frequency, impact, determinism, environment control, maintenance burden, execution expense, and feedback value. Do not optimize test-count percentages at the expense of critical coverage. The source's 60–80% automation figure is contextual; its 20–40% manual effort figure has a different denominator. When using these as initial planning targets, define automation as the percentage of maintained cases in the identified automation-eligible suite, and manual allocation as the percentage of total testing effort budget reserved for human-led evaluation over a stated period. Report these independently; they need not sum to 100%. Validate feasibility and value before adoption. Preserve capacity for manual security investigation, recovery checks, and other justified work as well as exploration, UX, and UAT.

| Trigger | Typical scope | Purpose |
|---|---|---|
| Pull request/commit | Fast unit/contract, targeted regression, static/secret/dependency checks | Actionable feedback before merge |
| Main/nightly | Broader integration, configurations, security, selected end-to-end checks | Cross-change interactions within feedback budgets |
| Release candidate | Required regression, critical journeys, representative performance/recovery, UAT | Candidate-specific gate evidence |
| Post-deployment, when authorized | Smoke, synthetic critical journeys, health/rollback signals | Deployment validation and operational feedback |

Adapt cadence to duration, risk, change frequency, and infrastructure. Pin dependencies/environments; use independent data; avoid ordering dependencies; retain diagnostics. Treat flaky checks as defects in the evidence system. Quarantine needs an owner, expiry, disclosed failures, and replacement evidence for critical gates.

## Financial decisions

State currency, horizon, rates, assumptions, sources, and confidence. Use ranges/sensitivity analysis when uncertain; avoided incidents are not guaranteed savings.

- Manual baseline over N runs = N × manual hours per run × applicable hourly cost.
- Automation cost = build cost + maintenance over the horizon + N × execution/infrastructure cost + expected triage cost.
- Net direct benefit = comparable manual baseline − automation cost.
- ROI = net direct benefit ÷ automation cost, only for a positive denominator and comparable scope.
- With constant per-run costs, break-even runs = fixed build cost ÷ (manual cost per run − automated operating/maintenance cost per run), only for a positive denominator.

Include remaining human review. Released time is capacity, not automatically lower payroll. Separate direct savings, risk-reduction scenarios, and time-to-market assumptions. Technical debt requires remediation estimates and calibrated rates; scanner estimates are not verified financial liabilities.

## Metric dictionary

Fix cohort, time window, units, exclusions, source, owner, and interpretation before calculating. Missing inputs mean not available; zero denominators mean undefined, not zero or 100%. These are proposed operational definitions, not universal standard formulas.

| Metric | Definition | Guardrail |
|---|---|---|
| Defect escape rate | Confirmed post-release product defects ÷ all confirmed defects attributed to the same release cohort, through a declared cutoff | Show severity/detection lag; audit findings are not automatically escaped defects |
| Defect density | Confirmed defects ÷ defined size unit, such as KLOC/function points | Keep scope, language, tools, and window comparable; scanner alerts are not confirmed defects |
| MTTD | Mean detection time minus defined onset/introduction time for the cohort | Declare proxies/uncertainty when onset is unknown |
| MTTR | Mean restore/resolve time minus a defined start event | Spell out repair, recovery, restoration, or resolution; do not mix meanings |
| Reopen rate | Defects reopened after claimed resolution ÷ defects with a resolution attempt in the eligible cohort | Define repeated reopenings and observation window |
| MTBF | Observed operating time ÷ qualifying failures for a repairable system | Zero failures: report exposure and zero observed failures, not infinite reliability |
| Critical workflow coverage | Workflows with valid evidence satisfying all required acceptance checks ÷ in-scope critical workflows | Separate design coverage; partial checks do not prove a workflow |
| Automation rate | Maintained automated test cases ÷ all maintained in-scope cases | Show critical-risk coverage; define parameterized case counting |
| Pass/fail rates | Pass ÷ (pass + fail), and fail ÷ (pass + fail), for valid completed outcomes | Show blocked, skipped, error, inconclusive, not-run counts separately |
| Execution rate | Cases with valid completed pass/fail outcomes ÷ all planned in-scope cases | Declare this convention; attempts/blocked runs are not completed verification |
| Test maintenance effort | Hours repairing/updating tests; optionally ÷ total test-engineering hours | Separate intended updates from flakiness |
| Test cycle time | Elapsed time between defined testing start/completion events | Distinguish waiting, active work, and total elapsed time |
| Deployment frequency | Production deployments per interval | Distinguish attempts/successes; frequency does not prove quality |
| Release velocity | Locally defined accepted releases or business capabilities per interval | Do not compare story points across teams or undefined release sizes |

Example: 90 pass, 5 fail, 3 blocked, 2 not run out of 100 planned gives 94.7% pass rate among 95 completed and 95% execution rate. Neither proves all critical workflows passed. Zero tests must never produce a green gate.

Pair velocity/automation with escaped severity, critical coverage, flakiness, and maintenance. Pair static findings with triage/runtime evidence. Track audit nonconformities separately unless confirmed product-defect links justify combining datasets.
