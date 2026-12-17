# Standards interpretation and source coverage

## Provenance

Derived from the supplied **qa_learning_module(2).md**, titled *Software Quality Assurance Learning Module — IT Security Command Center with Integrated Ticketing System*. Its concepts are translated into operating instructions, decision rules, templates, and applied scenarios. The user-supplied Gemini implementation also informs the explicit architect/governance role, main-entry lifecycle map, visible quality/stage labels, scoped hard-gate discipline, and separate Triple-Impact Review for substantial decisions. Evidence, applicability, and edition rules qualify its rigid defaults.

Standards and Claude package guidance were checked on **2026-09-16**. This is a dated baseline. For formal conformance, verify the edition required by the organization/contract and consult authoritative requirements. Public summaries do not establish clause-level compliance.

## Corrections and interpretation

| Source statement | Accurate use |
|---|---|
| ISO/IEC 25010 has eight characteristics | Label the source model 2011. The 2023 product model has nine; interaction capability/flexibility replace usability/portability headings, and safety is added. Do not mix editions. |
| NIST CSF has five functions | Older terminology. CSF 2.0 adds Govern to Identify, Protect, Detect, Respond, Recover. |
| CISQ means Consortium for IT Software Quality | Use Consortium for Information & Software Quality. Structural measures support, but do not exhaustively measure, product quality. |
| OWASP Top 10 as the test checklist | Use Top 10 for awareness/risk framing; versioned ASVS requirements plus threat analysis for verification. |
| PCI DSS only for storing/processing/transmitting card data | Also evaluate entities/systems that can affect the cardholder-data environment; storing no card numbers alone does not establish exclusion. |
| Static scores determine defect density/financial debt | Separate structural findings, confirmed defects, and estimated remediation. Explain transformations and assumptions. |
| Audit findings feed defect escape rate | Count only confirmed product defects meeting the cohort definition; track other findings separately. |
| 60–80% automation plus 20–40% manual effort | Contextual guidance with different denominators, not a universal ratio or release gate. |
| Certain gaps are the “most common” cause | Treat as plausible mechanisms unless evidence supports the ranking; omit unsupported superlatives. |
| 100% regression; no audit nonconformities | Define required suite and relevant blocking findings. Disclose exceptions/gaps without weakening binding policies. |
| Near-zero loss, sub-second response, tamper-proof audit | Translate into approved threat models, delivery guarantees, workloads, measurement boundaries, and criteria. |

## Standards relationship map

| Framework | Proper role/evidence | Boundary |
|---|---|---|
| ISO 9001 | Organizational QMS: context, leadership, planning, support, operation, evaluation, improvement; audits, management review, corrective action | Certification covers a defined QMS scope, not defect-free code |
| ISO/IEC 25010 | Product quality vocabulary for requirements/evaluation; characteristic-to-test links | Mapping is not product certification |
| CISQ | Automated structural reliability, performance efficiency, security, maintainability measures; separate corrective-maintenance estimation | Verify rules/coverage; does not replace runtime/human-centered evaluation |
| ISO/IEC 27001 | Organizational ISMS, risk treatment, operating controls and evidence | Application tests alone do not establish certification |
| SOC 2 | Independent attestation for selected Trust Services Criteria; Type I design at a date, Type II includes operating effectiveness over a period | Not certification; do not assume all five categories apply or a universal reporting period |
| NIST CSF 2.0 | Govern, Identify, Protect, Detect, Respond, Recover outcomes; current/target profiles and context | Not pass/fail certification; tiers do not confer maturity certification |
| OWASP ASVS | Versioned security requirements and verification levels chosen by risk | Verify edition, level, exact IDs; ASVS 5.0 was released in 2025 |
| OWASP Top 10 | Awareness of prominent web risks; reviewed baseline is 2025 | Not exhaustive verification or certification |
| PCI DSS | Payment data protection within actual environment/service scope | Scope with the responsible organization; billing presence alone does not define scope |
| ISO/IEC/IEEE 12207 | Lifecycle-process context including acquisition, supply, development, operation, maintenance | Map relevant processes; verify editions before asserting conformance |
| ISO/IEC/IEEE 29119 | Test processes, documentation, techniques across relevant parts/editions | Inspired schemas differ from verified conformance |
| TMMi | Evidence-based testing-process improvement/maturity assessment | Informal gap assessment does not confer an assessed level |

SOC 2's criteria categories are Security, Availability, Processing Integrity, Confidentiality, Privacy. ISO 9001's source clauses 4–10 provide high-level orientation; confirm the adopted edition for formal mapping. Procurement obligations vary; do not claim all enterprise buyers require every report/certificate.

## Product model translation

Keep 2011 terminology when an assignment/contract requires it: functional suitability, performance efficiency, compatibility, usability, reliability, security, maintainability, portability. Preserve underlying source concepts such as completeness/correctness/appropriateness; time behavior/resource utilization/capacity; coexistence/interoperability; learnability/operability/accessibility/error protection; maturity/availability/fault tolerance/recoverability; confidentiality/integrity/non-repudiation/accountability/authenticity; modularity/reusability/analyzability/modifiability/testability; adaptability/installability/replaceability. The source's lists are selective, not exhaustive. Verify precise sub-characteristic names/placement for formal mapping.

For 2023 use functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, flexibility, safety. Changed headings do not remove accessibility or human-factor concerns. Do not reconstruct an exhaustive normative sub-characteristic list from memory.

## Source coverage

| Module section | Operational home |
|---|---|
| 1. Definitions and PDCA | SKILL.md; governance-lifecycle.md |
| 2. Standards 2.1–2.6 | This reference; test-design.md; release-evidence.md |
| 3. Seven-stage process | governance-lifecycle.md |
| 4. Testing methodology | test-design.md |
| 5. Automation | automation-metrics.md |
| 6. Every listed KPI | automation-metrics.md |
| 7. Three plans and mappings | security-command-center.md |
| 8. Gates | release-evidence.md |
| 9. Glossary | Definitions below and operating references |
| 10. Integrated engineering/financial/strategic reasoning | SKILL.md; lifecycle rationale; automation economics |

## Glossary

- **SQA plan:** objectives, scope, roles, resources, methods, evidence, and decisions for assuring quality.
- **RTM:** bidirectional requirement-to-verification links; links alone are not passing evidence.
- **Technical debt, CISQ context:** estimated corrective-maintenance effort for structural weaknesses; calibrate local costs.
- **Alert storm:** burst of security events beyond usual demand; specify workload for meaningful testing.
- **SLA escalation:** policy-defined priority, notification, or ownership change when timing conditions are met or at risk.
- **Shift left:** address risks/testability earlier through requirements, design, and code review; complement with operational feedback.

## Authoritative sources

- [ISO/IEC 25010:2011](https://www.iso.org/standard/35733.html) and [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html): model and edition distinction.
- [NIST: CSF 2.0](https://www.nist.gov/news-events/news/2024/02/nist-releases-version-20-landmark-cybersecurity-framework): six functions and Govern.
- [CISQ standards](https://www.it-cisq.org/standards/): name, structural measures, technical debt.
- [OWASP ASVS repository](https://github.com/OWASP/ASVS): versioned verification requirements.
- [OWASP Top 10](https://owasp.org/www-project-top-ten/): awareness scope and edition.
- [PCI SSC: PCI DSS](https://www.pcisecuritystandards.org/standards/pci-dss/): applicability/scope.
- [Anthropic: creating custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills): metadata, references, package structure.

Templates, scenario expansions, metric definitions, exception processes, and the eleven-section plan are operational elaborations, not new mandatory rules asserted by those standards.
