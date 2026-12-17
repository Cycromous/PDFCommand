# QA audit report

Use relevant sections only. Replace field instructions with observed values or explicit unknowns. Do not leave empty tables or invent evidence.

## Outcome and scope

- Mode and scope:
- Scoped conclusion, or release recommendation when requested:
- Candidate/base/head and working-tree identity:
- Reviewed date/time/time zone:
- Rulebook and criteria sources/editions:
- SQA stages and quality characteristics:
- Evidence basis: independently executed / supplied / static inspection:
- Coverage limits and confidence:
- Source snapshot before/after, unexpected mutations and evidence impact:

## Material findings

For each finding:

- ID / category / title:
- Severity / priority / confidence and reasons:
- Location (file:line or exact symbol):
- Requirement and risk links:
- Preconditions and affected users/data/workflows:
- Expected / actual behavior:
- Evidence, reproduction steps, and execution status:
- Impact and root cause (confirmed or hypothesis):
- Recommendation: concrete change, rationale, benefit, trade-offs, regression risk:
- Verification: inputs/roles, steps, expected results, required evidence:
- Suggested owner, dependencies, and completion criteria:

## Optional code improvements

Keep these distinct from defects and blocking requirements.

| ID / priority | Location and evidence | Proposed change | Benefit and trade-offs | Verification and owner |
|---|---|---|---|---|

## Criteria and traceability

| Criterion / source / approved or proposed | Applicability and risk | Quality characteristic / edition | Check and evidence | Finding / gate / gap |
|---|---|---|---|---|

## Execution and evidence

| Check / command / working directory | Candidate and environment | Outcome / exit code / counts | Evidence source and timestamp | Limitations / retries |
|---|---|---|---|---|

Include a separate result for tests, lint, type checks, build and configured security/static checks. Include actual command, exit code, duration/timeout, artifact paths, and source-integrity observations. Disclose blocked, skipped, not-run, inconclusive, failed, retried, and excluded work. Designed coverage and verified coverage are separate. If no execution was possible, state that plainly and provide runner handoff commands with prerequisites and expected evidence.

## Release gates (only for release assessment)

| Gate / scope / owner | Approved criterion and blocking policy | Actual outcome and evidence | Exception and acceptance evidence | Required action |
|---|---|---|---|---|

Decision: GO / CONDITIONAL GO / NO-GO / INSUFFICIENT EVIDENCE.
Rationale, missing evidence, and decision authority. A recommendation is not authorization.

## Prioritized handoff

1. Required corrections and verified closure criteria.
2. Evidence needed and responsible role.
3. Optional improvements in benefit/risk order.

For significant decisions add brief Engineering, Financial, and Strategic impacts with assumptions. For retests add original finding, new snapshot, retest/regression evidence, and Verified / Still failing / Unverified disposition.
