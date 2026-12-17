# Governance, risk, and lifecycle

## QA operating model

Treat QA as prevention, process control, and improvement across the SDLC. Testing evaluates products and supplies evidence. Include requirements and architecture reviews, supplier dependencies, configuration control, and corrective action where relevant.

Apply PDCA: Plan scope, risks, checkpoints, criteria; Do design and execute controls/tests; Check results and process effectiveness; Act on causes and measure improvement. Run the loop within sprints and releases; the lifecycle does not mandate waterfall delivery.

## Risk register

Record ID, failure scenario, affected journey/asset, cause, impact, likelihood, exposure, evidence confidence, controls, proposed treatment, residual risk, owner, due date, and test/gate links.

Use the organization's method. Otherwise propose a transparent likelihood × impact scale, define its values, and label it a prioritization aid. An ordinal product is neither a probability nor a financial loss. Consider privacy, privilege abuse, safety, telemetry loss, outages, customer commitments, and recovery difficulty. Escalate catastrophic or non-waivable outcomes even if estimated likelihood is low.

Select mitigation, avoidance, transfer, or acceptance according to context and authority. Cost pressure may change implementation order; it does not erase a binding requirement or authorize risk acceptance.

## Seven-stage lifecycle

| Stage | Work and artifacts | Completion evidence | Engineering, financial, strategic rationale |
|---|---|---|---|
| 1. Requirements and planning | Review testability, risks, scope, SQA plan, owners, criteria, initial RTM | Critical criteria measurable; unresolved decisions have owners | Prevent ambiguous commitments and expensive redesign; prioritize critical outcomes |
| 2. Test design | Model journeys/states; positive, negative, boundary, failure/recovery cases | Requirement/risk links and independent expected outcomes | Concentrate effort on consequential failure modes; retain defensible evidence |
| 3. Environment configuration | Production-relevant topology, access, data, observability, versioned configuration | Readiness record and explicit fidelity gaps | Balance environment cost with uncertainty about production behavior |
| 4. Execution | Authorized manual, automated, exploratory checks | Results bound to build, environment, workload, data, time | Reduce rework with timely feedback and diagnostic evidence |
| 5. Defects and root causes | Reproduce, classify, triage, assign, fix, analyze causes | Defects and corrective actions; justified severity/priority | Address costly or dangerous mechanisms, not merely ticket counts |
| 6. Retest and regression | Verify fixes; select regression by impact, dependencies, policy | Fix evidence, regression results, disclosed exclusions | Prevent recurrence and collateral damage while managing feedback time |
| 7. Reporting and closure | Evaluate gates, residual risk, retention, improvement | Recommendation, authorized decisions, closure/effectiveness review | Convert release evidence into learning and reliable commitments |

Run static reviews and analysis as early as useful. Use full regression when policy, scope, or risk warrants it. For affected-area regression, document selection rationale and coverage of critical shared paths.

## Responsibilities

Assign accountable owners: product accepts business behavior; engineering owns fixes and code quality; QA owns strategy, traceability, and evidence assessment; AppSec owns security verification/triage; SRE owns operational/recovery evidence; compliance interprets obligations; the designated authority accepts permitted residual risk and authorizes release. Adapt to team size and document material conflicts of interest.

Separate UAT approval from technical QA assessment. Neither replaces a contractual security gate. Define who can waive which requirements and which cannot be waived.

## Environments and test data

Document application/infrastructure versions, topology, databases, scaling, queues, identity, time synchronization, feature flags, dependencies, and telemetry. Compare to production and explain which conclusions fidelity gaps limit. “Production-like” without comparison is insufficient.

Use synthetic or authorized de-identified data with representative distributions, volume, edge cases, tenancy, retention, reset, and cleanup. Isolate credentials/roles and preserve reproducible seeds. Do not copy production secrets or personal data for convenience.

## Improvement and maturity

Use TMMi's progression as a reference: Initial → Managed → Defined → Measured → Optimization. Assess evidence of practices. Call an informal review a gap assessment; do not award an official maturity level without the applicable assessment process.

For each improvement state observed problem, causal evidence, change, owner, effort, success measure, and review date. Distinguish prevention/appraisal spending from internal failure costs and customer-facing failure costs. Prefer testable improvements to vague quality commitments.
