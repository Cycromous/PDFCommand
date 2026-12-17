# Reusable deliverable schemas

Use only requested artifacts. Fill from evidence; label unknowns and proposals. These practical schemas are informed by the module, not reproduced ISO templates or conformance claims.

## SQA plan: eleven adaptable sections

1. **Purpose and objectives:** business outcome, critical journeys, quality priorities, document owner/version.
2. **Scope/context:** architecture boundary, release scope, users/data/dependencies, exclusions and rationale.
3. **Standards/obligations:** edition, contractual/policy source, applicability, control/evidence obligations.
4. **Governance:** responsibilities, review authority, release/risk acceptance, escalation/change control.
5. **Risk assessment:** method, register, treatment, residual risk, assumptions/dependencies.
6. **Test strategy/traceability:** levels/types/techniques, coverage, acceptance criteria, RTM, reviews.
7. **Environments/data:** topology, production gaps, access, representative data, observability, reset/retention.
8. **Automation/tools/CI:** selection rationale, suite layers/cadence, maintenance/flakiness, economics/capacity.
9. **Execution/defects/evidence:** entry criteria, result records, triage, causes, retest/regression, retention.
10. **Metrics/gates/reporting:** definitions, thresholds, statuses, exception policy, authorities, rollback evidence.
11. **Resources/schedule/improvement:** staffing/skills, effort ranges, milestones/dependencies, PDCA and effectiveness checks.

## Risk register

| Risk ID | Failure and affected asset/journey | Likelihood/impact and basis | Treatment/control | Test/gate links | Residual risk | Owner/date |
|---|---|---|---|---|---|---|

## Requirements traceability matrix

| Requirement ID/version/source | Acceptance criterion | Risk | Quality characteristic/edition | Verified control/edition | Tests | Valid run/evidence | Defects/gate | Gap |
|---|---|---|---|---|---|---|---|---|

Distinguish design coverage from passing execution coverage. Preserve individual links for many-to-many relationships; do not hide them behind an aggregate percentage.

## Test case

```text
ID / title:
Requirement / risk / quality characteristic:
Target quality characteristic and ISO/IEC 25010 edition:
Associated SQA stage(s), 1–7:
Objective / level / type:
Priority and rationale:
Preconditions, environment, roles:
Inputs and test data:
Steps:
Expected observable outcomes and measurement method:
Cleanup / side effects:
Automation suitability / cadence / owner:
Required evidence:
```

## Execution record

```text
Run ID / test ID and version:
Candidate build / environment / configuration / data or seed:
Executor / tool versions / timestamp and time zone:
Actual observations and measurements:
Outcome: Pass | Fail | Blocked | Not run | Inconclusive | Excluded
Evidence locations / limitations:
Linked defect / next action:
```

## Defect and corrective action

```text
Defect ID / title / business impact:
Affected version/environment / requirement/test:
Reproduction and expected/actual result:
Evidence:
Severity and rationale / priority and rationale:
Owner / status / workaround / target fix:
Root cause and evidence:
Fix / retest / regression:
Preventive action / owner / effectiveness measure and review date:
```

## Release scorecard

| Gate | Approved/proposed criterion and scope | Observation | Status | Evidence/limitations | Exception/action owner |
|---|---|---|---|---|---|

Finish with recommendation/rationale, residual risks, missing evidence, actions, and actual decision authority. Include acceptance details only when supplied.

## Metrics and automation business case

| Metric | Decision supported | Formula/unit/cohort/window | Source/owner | Baseline | Proposed/approved target | Limits |
|---|---|---|---|---|---|---|

| Automation candidate | Frequency/risk | Build effort | Maintenance/execution/triage | Manual baseline | Horizon/break-even | Coverage preserved | Decision |
|---|---|---|---|---|---|---|---|

## Standards and evidence index

| Framework/edition | Applicable requirement/outcome | Conceptual or verified-control mapping | Organizational control | Product evidence | Gap | Owner |
|---|---|---|---|---|---|---|

Use exact identifiers only when authoritative requirements are available. Mark inaccessible detail unverified rather than fabricating citations.

## Worked example: duplicate webhook

**Illustrative REQ-SYNC-01:** Re-delivering the same authenticated incident webhook must not create another ticket or repeat a one-time escalation.

**TC-SYNC-01, integration:** In an isolated tenant with an empty fixture, deliver valid webhook E1 and verify one associated ticket. Deliver it again, including concurrent delivery if the harness supports it. Query durable tickets and escalation effects by correlation ID. Expect one logical ticket and the policy-defined single escalation effect; verify duplicate acknowledgement against the API contract. Retain request/event IDs, database results, and audit records. Reset the fixture.

**Result:** Not run until executed against a named build. Confirm this illustrative requirement for the target integration before treating it as binding.

## Triple-Impact Review

For substantial plans, architectural decisions, and release recommendations, assess the same proposal through three separate lenses:

| Lens | Required assessment |
|---|---|
| Engineering | Feasibility, architecture/dependencies, testability, coverage, reliability/security consequences, operating and maintenance effort |
| Financial | Implementation/appraisal cost, rework avoidance, estimated technical-debt remediation, ongoing maintenance, uncertainty and horizon |
| Strategic | Business continuity, customer trust, procurement obligations, delivery commitments, adaptability and long-term capability |

Finish with one integrated recommendation, explaining any tradeoff among the three. Do not invent cost figures, guaranteed savings, or certification benefits. If data is missing, give qualitative impacts and name the inputs needed to quantify them. For minor defect reports include only consequential impacts.
