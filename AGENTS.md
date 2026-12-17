# Project guidance for IDE agents

Read the project's primary documentation (`README.md`, architecture/plan documents, and any existing QA or handoff documentation) before making edits. Treat active plans, contracts, and handoff records as authoritative for scope; do not assume external environment or production qualification is complete unless explicitly verified.

Use mocked, offline, or deterministic local tests by default. Preserve existing safety guards, write/mutation guards, dry-run or safe defaults, strict source trust and validation checks, state/scope isolation, and configured quotas or caps. Do not replace unknown or unmeasured values, versions, or metrics with guessed or fabricated values, and do not equate partial steps (such as state sync, scheduling, or mocked execution) with full installation, deployment, or runtime verification. Do not introduce real credentials, secrets, or unauthorized bundled binaries/installers. Treat environment-specific settings and privileged commands as reviewed inputs.

Independent QA is expected in the user's IDE. Discover and run the project's applicable test suite, linter, type checker, build, and configured static/security checks (as defined in project configs, CI, or `qa-agent/EXECUTION.md`) before reporting verification. Record which platform, hardware, or live service/integration checks were actually performed versus mocked or skipped. Never describe mocked or partial tests as production acceptance.

## Baseline acceptance criteria for automated QA and security checks

`qa-auditor` must treat the following as baseline acceptance criteria in addition to its standard checks and project-specific requirements, sourced from the guidance above:
- Tests run mocked/offline by default unless a live or external check is explicitly authorized;
- No unknown or unverified value, version, or metric is replaced with a guessed or fabricated value;
- No real credentials, secrets, or unauthorized bundled installers/binaries are introduced;
- Existing safety/mutation guards, dry-run defaults, strict source trust and authority checks, durable state/scope isolation, and configured resource/membership caps or quotas are preserved;
- Unrelated dirty, staged, or untracked work in the working tree is preserved without destructive version-control operations.

A report that does not check for these criteria is incomplete regardless of test pass rate.

## Automatic QA after implementation

For the main coding agent: read and follow `qa-agent/AUTO-AUDIT.md`. After each completed product feature, bug fix, or behavior-affecting code change, invoke `qa-auditor` in standard QA mode before claiming completion. The auditor must execute the applicable available tests, lint, type checks, and build checks, then report defects, evidence gaps, and actionable improvements. No separate user request to run standard QA is needed.

Pass the complete candidate and requirements, pause concurrent edits, wait for the report, and retest after source fixes. Audit-only means the auditor leaves source fixes to the implementing agent; generated check output is allowed under `qa-agent/EXECUTION.md`.

If you are the `qa-auditor` subagent, follow `qa-agent/AUDIT-CONTRACT.md` instead and do not recursively invoke this workflow. Never treat missing or blocked checks as passed. Respect existing permissions and disclose unavailable independent review.

## On-demand security vulnerability evaluation

Security vulnerability evaluation is handled by the `qa-auditor` subagent and is **not** triggered automatically after routine code edits. Invoke `qa-auditor` in security evaluation mode **only when the user explicitly asks to evaluate the security of the system** (or a specific module/diff).

When triggered by the user, `qa-auditor` must automatically execute configured static/security checks and evaluate the system for possible security vulnerabilities, including:
- Command, shell, SQL, template, or code injection and unsafe deserialization/execution sinks;
- Authentication, authorization, permission, sandbox, or trust-boundary bypasses;
- Path traversal, arbitrary file read/write, and unsafe symlink/archive handling;
- Server-side request forgery (SSRF), unauthorized network egress, and unvalidated external inputs;
- Hardcoded secrets, credential leakage in logs/artifacts, weak cryptography, and insecure defaults;
- Resource exhaustion, denial-of-service vectors, race conditions, and dependency/supply-chain risks.

Treat a confirmed Critical/High vulnerability or a blocked required security check the same as a failed QA check: do not present the security evaluation as passing, report the specific finding with concrete remediation and verification steps, and re-verify with `qa-auditor` after authorized fixes.

## Scope of automated sign-off

A pass from `qa-auditor` (in standard QA or on-demand security evaluation mode) reflects code-level correctness and static/local security verification within the reviewed scope only. It does not constitute live environment qualification, external service verification, active penetration testing, or production readiness, which remain separate, explicitly authorized steps.

## Test generation subagent

For requests to design or generate tests, follow `test_generation_subagent/AGENT.md`.

Generate test cases and a blueprint for review. Do not run generated tests or report them as passing. CI or a human reviewer handles execution.
