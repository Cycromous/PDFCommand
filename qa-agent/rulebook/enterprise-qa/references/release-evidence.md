# Defects, evidence, and release decisions

## Defect lifecycle

Use the team's workflow or propose New → Triaged → In progress → Ready for retest → Verified → Closed, with explicit Reopened, Duplicate, Rejected, Deferred dispositions. Developer-reported fixed is not independent verification.

Record ID, impact, requirement/test/risk links, builds/environments, reproduction data/steps, expected/actual results, evidence, severity, scheduling priority, owner, status, workaround, fix reference, retest, and regression.

Classify severity by consequence and scope. Consider exploitability and reachability without downgrading exposure solely because exploitation has not been observed. Set priority using severity, urgency, exposure, dependencies, and obligations. Establish causes through evidence, causal timelines, or focused why analysis; label hypotheses and avoid personal blame.

## Evidence records

Bind results to candidate/build/commit, artifact version, test ID/version, environment/configuration, data/seed, roles, timestamp/time zone, tool/rule version, workload, expected/actual result, outcome, artifact location, and limitations. Define integrity, retention, and access requirements where relevant.

Use explicit test outcomes: Pass, Fail, Blocked, Not run, Inconclusive, or Excluded with rationale. Gate outcomes: Pass, Fail, Not assessed, or Authorized exception. Exceptions do not turn failures into passes. Never manufacture evidence or stakeholder signatures.

## Gate specifications

Each gate needs ID, scope, requirement/rationale, metric/units, threshold and status (approved/proposed), method, environment/workload, evidence, owner, blocking behavior, actual result, evidence location, and exception policy.

Use these as proposed defaults only when appropriate:

| Gate | Candidate criterion | Qualification |
|---|---|---|
| Critical security | No unresolved critical/high security defects in release scope | Follow approved severity, exceptions, and obligations; disclose residual exposure |
| Required regression | All required tests pass on candidate or justified equivalent artifact | Freeze scope before evaluation; disclose exclusions, flakes, retries, missing execution |
| Critical journeys | Every designated critical workflow meets acceptance checks | Include RBAC, tenancy, recovery, escalation as applicable |
| Performance/integrity | Approved latency, throughput, error, backlog, and integrity criteria met | Specify load, measurement window, resources, representativeness |
| Operational readiness | Recovery, migration, deployment, rollback evidence meets requirements | Show RTO/RPO and data validation where applicable |
| Relevant audit findings | Blocking nonconformities resolved or handled under authorized policy | Unrelated findings do not automatically block; binding obligations cannot be waived silently |

Never lower thresholds silently to pass. A 100% regression criterion applies to an explicit required suite; removing failed cases requires visible scope change and authority.

## Readiness recommendations

- **GO:** Required evidence supports every applicable gate; permitted residual risk has necessary acceptance. Distinguish recommendation from actual authorization.
- **CONDITIONAL GO:** Policy permits specific exceptions and all required acceptance, verified compensating controls, expiry, owners, monitoring/rollback conditions are established. Requested but missing acceptance means pending, not conditional approval.
- **NO-GO:** A blocking gate fails or a non-waivable requirement is unmet. Identify corrective action and re-evaluation evidence.
- **INSUFFICIENT EVIDENCE:** Required decisions cannot be supported. This does not authorize release. If a known blocking failure also exists, lead with NO-GO and disclose evidence gaps.

An exception record includes gate/failure, rationale, residual exposure, compensating controls and verification, named authorized acceptor, acceptance evidence/date, expiry, remediation owner/date, and monitoring/rollback triggers. Drafting an exception does not accept it.

## Closure

Report scope/candidate, confidence, planned/completed/excluded tests, critical coverage, unresolved defects by impact, gates, risks, recommendation, authority, and owned follow-ups. Preserve the reviewed snapshot so later test changes do not rewrite history.

For recurring escapes/reopenings, link original requirement, missed test/control, cause, corrective action, and later effectiveness evidence. Written action plans alone do not prove improvement.
