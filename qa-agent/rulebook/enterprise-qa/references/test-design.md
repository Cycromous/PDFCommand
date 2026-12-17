# Test design and quality coverage

## Levels and techniques

| Level/activity | Purpose | Evidence |
|---|---|---|
| Unit | Small-unit rules, calculations, validation, edge conditions | Assertions against independent oracles; useful branch coverage |
| Integration | API contracts, persistence, identity, messaging, dependencies | Contract results, request/response records, database/event assertions |
| System/end-to-end | Critical journeys across deployed components | Observable outcomes and correlated backend evidence |
| UAT | Fitness for actual business operations | Named stakeholder, scenario, outcome, acceptance and limitations |
| Exploratory | Unanticipated behaviors through guided investigation | Charter, timebox, observations, evidence, follow-up cases |

Use equivalence partitions/boundaries for inputs, decision tables for interacting rules, state transitions for workflows, pairwise selection for configuration spaces, and abuse/fault scenarios for operational risks. Explain how the technique addresses the failure mechanism. Pairwise coverage does not justify omitting known high-risk combinations.

Specify stable test ID, requirement/risk links, quality characteristic, objective, level/type, prerequisites, data/roles, reproducible actions, expected observable result, cleanup, automation suitability, owner, and evidence needs. Avoid “works correctly.” Separate case design from execution records.

## Functional design

Cover happy paths, invalid inputs, boundaries, denied access, invalid state transitions, concurrency, retries, duplicates, partial failure, timeout, recovery, and cancellation when applicable. Verify intended changes and absence of unintended effects. Check persisted state and emitted events, not only status codes or UI messages.

Maintain bidirectional RTM links. Every in-scope requirement needs coverage or an explicit gap; every test needs a purpose. Separate requirement, critical-workflow, code, and standards coverage. Multiple trivial assertions do not establish multiple critical workflows.

## Product quality

The following uses ISO/IEC 25010:2023 terminology. Consult the standards reference for the source's 2011 terminology. Practical examples are not verbatim normative requirements.

| Characteristic | Investigate | Evidence/criterion design |
|---|---|---|
| Functional suitability | Completeness, correctness, appropriateness | Required outcomes, invalid operations, business-rule oracles |
| Performance efficiency | Time behavior, utilization, capacity | Throughput, p95/p99 latency, saturation, backlog, errors under specified workloads |
| Compatibility | Coexistence, interoperability | Supported-version contracts, browser/platform checks, resource interference |
| Interaction capability | Learnability, operation, assistance, inclusivity, error prevention | Task completion, error observations, keyboard/assistive-technology evaluation |
| Reliability | Availability, fault tolerance, recovery, consistency | Scoped fault injection, failover/restore, RTO/RPO, integrity and stability |
| Security | Identity, confidentiality, integrity, accountability, resistance to abuse | Role/action/resource/tenant matrices, sessions, encryption, audit, ASVS checks |
| Maintainability | Modularity, analysis, changeability, reuse, testability | Structural findings, impact analysis, builds, test seams, diagnostic capability |
| Flexibility | Adaptation, installation, replacement, scaling | Deployment/rollback, configuration migration, upgrades, portability, scaling |
| Safety | Harm prevention and handling where applicable | Hazard scenarios, constraints, safe failure, warnings, integration |

Assess all characteristics for applicability and justify exclusions. Do not force safety-critical testing onto unrelated software, but consider indirect harm from consequential automated actions.

## Performance and resilience

Distinguish load (expected/peak demand), stress (beyond capacity and failure behavior), and soak (sustained operation, leaks, degradation). Specify arrival rate, concurrency, payload distribution, dataset size, geography, duration, warm-up, dependencies, and resource limits. Monitor the generator so its bottleneck is not mistaken for system capacity.

Define percentile measurement boundaries and windows. Measure ingestion-to-durable-store and ingestion-to-dashboard separately. Pair speed with errors and integrity. Without capacity/SLO requirements, propose calibration runs instead of inventing passing thresholds.

Test recovery: restores must validate data; failover must preserve delivery guarantees; queues must drain; retry storms must subside. Define recovery time objective (RTO) and recovery point objective (RPO, acceptable data loss expressed in time), then add event-count or integrity criteria as appropriate.

## Security and accessibility

Build threat-informed coverage across trust boundaries, flows, identities, privileges, and tenancy. Test allowed and denied role/action/resource combinations. Include horizontal/vertical authorization, object-level access, privilege changes, session invalidation, MFA recovery, service accounts, secrets, and audit evidence where relevant.

Use SAST, dependency analysis, secret scanning, DAST, manual review, and authorized penetration testing for their distinct blind spots. Pin tools/rules, triage false positives, and disclose inaccessible scope. A passing scanner does not prove absence of vulnerabilities.

Combine automated accessibility checks with keyboard, focus, screen-reader, error-message, and task evaluation. Use the applicable organizational baseline/version; a tool score does not establish legal compliance.
