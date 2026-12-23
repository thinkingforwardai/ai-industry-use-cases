# The Enterprise AI Value Playbook 2027

Polec, J. & Thinking Forward (2026). *Thinking Forward AI Value Index*, dataset edition 2027.1. [Source edition](https://github.com/thinkingforwardai/ai-industry-use-cases/releases/tag/value-2027.1) · [Original methodology](https://thinkingforward.ai/value-2027/#method) · [Python implementation](https://github.com/thinkingforwardai/ai-value-index)

Thinking Forward AI Value Index v1.0 uses editorial assumptions for a supervised pilot at an established operator with historical records. No company supplied performance data or validated these scores. All numerical targets in the cases are illustrative. The index measures priority for investigation. It cannot predict returns or authorize deployment.

Rate each dimension from 1 to 3. Higher time-to-value ratings mean faster evidence. Replace complexity and risk with 4 minus the raw rating. For each adjusted rating subtract 1, multiply by half its percentage weight and sum. Range 0 to 100. We give financial exposure twice the weight of each operational constraint. Reuse matters less for a first pilot.

- **Financial impact (30%)** 1 capacity only / 2 indirect margin or avoided spend / 3 direct unit cost, loss or margin exposure
- **Implementation complexity (15%)** 1 read-only analysis / 2 joined systems or review queues / 3 live integration or critical dependencies
- **Data readiness (15%)** 1 sparse labels or fragmented evidence / 2 records need reconciliation / 3 routine structured history
- **Time to value (15%)** 1 long outcome cycle / 2 one operating cycle / 3 feedback on individual transactions or batches
- **Regulatory risk (15%)** 1 internal support / 2 sensitive records or contractual consequences / 3 regulated or safety-critical decisions
- **Scalability (10%)** 1 local design / 2 repeatable within a business unit / 3 reusable across sites with common rules

A one-level change in financial impact moves the index by 15 points. Treat smaller differences cautiously. For example, 3 / 2 / 2 / 3 / 1 / 2 gives 30 + 7.5 + 7.5 + 15 + 15 + 5 = 80. Without reconciled data or approval for the intended use, pause regardless of score.

Use the workflow title to open its implementation and financial validation guide.

## Financial Services

### [Real-time payment & card fraud detection](https://thinkingforward.ai/financial-services/payment-fraud/) · 70/100

Financial impact 3 / Implementation complexity 3 / Data readiness 3 / Time to value 3 / Regulatory risk 3 / Scalability 3

- **Owner** Head of Fraud Risk
- **KPI** Fraud losses (bps of volume)
- **Problem** Static velocity rules lag emerging instant-payment scam patterns while creating costly false declines on genuine customers.
- **Approach** Score card and instant-transfer transactions using graph and sequence ML models in real time with calibrated challenge/block rules.
- **Data** Real-time payment switch streams, device telemetry, historical chargeback/scam labels and cardholder dispute logs.
- **Controls** Sub-100ms authorization SLA, strong customer authentication (SCA) and immediate fallback to deterministic rules on timeout.

[Full case and validation](https://thinkingforward.ai/financial-services/payment-fraud/) · [Cost model](https://thinkingforward.ai/financial-services/value-case/#workflow-model-payment-fraud)

### [P&C claims triage, leakage & STP](https://thinkingforward.ai/financial-services/claims-stp/) · 55/100

Financial impact 3 / Implementation complexity 3 / Data readiness 2 / Time to value 2 / Regulatory risk 3 / Scalability 3

- **Owner** Chief Claims Officer
- **KPI** Loss ratio & LAE
- **Problem** Manual FNOL intake and unverified repair invoices lengthen claim cycles while padding and inconsistent line items drain loss ratio.
- **Approach** Automate intake, computer-vision photo damage scoring and repair-tariff audits so adjusters focus strictly on high-severity or flagged claims.
- **Data** Policy admin records (Guidewire/Duck Creek), historical claims photos, repair invoices and closed settlement outcomes.
- **Controls** Policyholder fairness, transparent human escalation on disputed estimates and anti-fraud audit trails.

[Full case and validation](https://thinkingforward.ai/financial-services/claims-stp/) · [Cost model](https://thinkingforward.ai/financial-services/value-case/#workflow-model-claims-stp)

### [Subrogation & recovery mining](https://thinkingforward.ai/financial-services/subrogation/) · 50/100

Financial impact 3 / Implementation complexity 2 / Data readiness 2 / Time to value 1 / Regulatory risk 3 / Scalability 2

- **Owner** Head of Claims Recovery
- **KPI** Net loss ratio (cash recovery)
- **Problem** Adjusters close high-volume claim files without spotting buried third-party liability clues inside unstructured police and repair notes.
- **Approach** Scan open and closed claim narratives with NLP/ML to rank overlooked subrogation recovery candidates for specialist recovery teams.
- **Data** Unstructured adjuster notes, police/accident PDFs, historical subrogation recovery outcomes and policy terms.
- **Controls** Statute-of-limitations tracking and verified documentary evidence before issuing third-party recovery demands.

[Full case and validation](https://thinkingforward.ai/financial-services/subrogation/) · [Cost model](https://thinkingforward.ai/financial-services/value-case/#workflow-model-subrogation)

### [AML alert triage & narrative prep](https://thinkingforward.ai/financial-services/aml-triage/) · 47.5/100

Financial impact 2 / Implementation complexity 2 / Data readiness 2 / Time to value 2 / Regulatory risk 3 / Scalability 3

- **Owner** Chief Compliance Officer / MLRO
- **KPI** False-positive rate & cost per alert
- **Problem** False alarms from transaction monitoring leave analysts with a backlog of repetitive checks.
- **Approach** Score alerts with calibrated ML and deploy atomic investigation agents to assemble cited KYC, UBO and transaction dossiers for L2 analysts.
- **Data** 12+ months of closed AML alerts, confirmed SAR labels, core transaction history and sanctions/UBO feeds.
- **Controls** Validate recall against known cases before rollout and retain immutable audit logs.

[Full case and validation](https://thinkingforward.ai/financial-services/aml-triage/) · [Cost model](https://thinkingforward.ai/financial-services/value-case/#workflow-model-aml-triage)

### [Retail credit underwriting & risk scoring](https://thinkingforward.ai/financial-services/credit-scoring/) · 47.5/100

Financial impact 3 / Implementation complexity 3 / Data readiness 2 / Time to value 1 / Regulatory risk 3 / Scalability 3

- **Owner** Chief Risk Officer
- **KPI** Cost of Risk (bps) & RWA
- **Problem** Static bureau scorecards miss real-time cash-flow stress, driving preventable IFRS 9 provisions or overly conservative declines.
- **Approach** Combine bureau history with open-banking cash-flow features in explainable ML scorecards (SHAP) governed under tiered Model Risk Management (SR 11-7).
- **Data** Loan performance vintages, bureau feeds, consented open-banking streams and MRM validation datasets.
- **Controls** Independent MRM validation, fair-lending disparate-impact audits and full challenger-champion explainability.

[Full case and validation](https://thinkingforward.ai/financial-services/credit-scoring/) · [Cost model](https://thinkingforward.ai/financial-services/value-case/#workflow-model-credit-scoring)

### [Corporate KYC/KYB refresh & onboarding](https://thinkingforward.ai/financial-services/kyc-onboarding/) · 47.5/100

Financial impact 2 / Implementation complexity 3 / Data readiness 2 / Time to value 3 / Regulatory risk 3 / Scalability 3

- **Owner** Head of Client Onboarding
- **KPI** Onboarding turnaround & STP rate
- **Problem** Manual extraction of bylaws, registry filings and complex UBO hierarchies delays commercial revenue and burns operations capacity.
- **Approach** Extract corporate entity trees, validate documents against policy checklists and route only ownership exceptions to analysts.
- **Data** Historical KYC/KYB dossiers, national corporate registry APIs, policy checklists and CRM onboarding timestamps.
- **Controls** Zero PII leakage outside sovereign VPC and mandatory human disposition on high-risk jurisdictions.

[Full case and validation](https://thinkingforward.ai/financial-services/kyc-onboarding/) · [Cost model](https://thinkingforward.ai/financial-services/value-case/#workflow-model-kyc-onboarding)

### [Commercial & SME credit memo drafting](https://thinkingforward.ai/financial-services/credit-memo/) · 40/100

Financial impact 1 / Implementation complexity 2 / Data readiness 2 / Time to value 3 / Regulatory risk 3 / Scalability 3

- **Owner** Head of Corporate / SME Banking
- **KPI** Time-to-yes & RM deal capacity
- **Problem** Analysts spend days re-keying PDF balance sheets and tax filings into credit committee memos while borrowers move to faster lenders.
- **Approach** Spread audited financials deterministically and draft structured memos with inline page citations; credit officers retain full underwriting judgment.
- **Data** Audited SME financial PDFs, historical credit committee memos, internal rating templates and LOS records.
- **Controls** Deterministic numerical spreading (zero LLM arithmetic on financial ratios) and strict human credit approval.

[Full case and validation](https://thinkingforward.ai/financial-services/credit-memo/) · [Cost model](https://thinkingforward.ai/financial-services/value-case/#workflow-model-credit-memo)

### [Actuarial P&C pricing & renewal elasticity](https://thinkingforward.ai/financial-services/actuarial-pricing/) · 37.5/100

Financial impact 3 / Implementation complexity 3 / Data readiness 2 / Time to value 1 / Regulatory risk 3 / Scalability 1

- **Owner** Chief Actuary
- **KPI** Combined ratio & net earned premium
- **Problem** Coarse actuarial rating tables under-price high-risk segments and over-price loyal renewals, driving anti-selection and lapse.
- **Approach** Combine granular technical risk models with renewal price-elasticity optimisation under strict regulatory non-discrimination constraints.
- **Data** Multi-year policy, exposure and claims triangles, quote-to-bind logs and renewal conversion histories.
- **Controls** Insurance fair-pricing conduct rules, actuarial transparency and full supervisory model documentation.

[Full case and validation](https://thinkingforward.ai/financial-services/actuarial-pricing/) · [Cost model](https://thinkingforward.ai/financial-services/value-case/#workflow-model-actuarial-pricing)

### [RM & wealth advisor copilot](https://thinkingforward.ai/financial-services/wealth-copilot/) · 32.5/100

Financial impact 1 / Implementation complexity 2 / Data readiness 2 / Time to value 2 / Regulatory risk 3 / Scalability 3

- **Owner** Head of Wealth / Retail Distribution
- **KPI** AuM per advisor & audit defect rate
- **Problem** Relationship managers spend hours preparing portfolio packs and typing mandatory suitability and advisory compliance logs.
- **Approach** Generate pre-meeting portfolio briefings and draft auditable suitability logs strictly from approved product sheets; advisors own all advice.
- **Data** CRM notes, core portfolio holdings, approved product catalogues and institutional suitability templates.
- **Controls** Strict policy blocking unauthorised investment recommendations and zero client PII outside sovereign VPC.

[Full case and validation](https://thinkingforward.ai/financial-services/wealth-copilot/) · [Cost model](https://thinkingforward.ai/financial-services/value-case/#workflow-model-wealth-copilot)

### [Legacy core code modernisation & QA](https://thinkingforward.ai/financial-services/core-modernization/) · 27.5/100

Financial impact 2 / Implementation complexity 3 / Data readiness 1 / Time to value 1 / Regulatory risk 2 / Scalability 2

- **Owner** CIO / Head of Core Engineering
- **KPI** IT Change-the-Bank velocity
- **Problem** Undocumented COBOL and PL/I logic makes it hard to change core systems and test for regressions.
- **Approach** Deploy architect-supervised agentic coding factories to map legacy business logic, generate automated test suites and accelerate cloud migration.
- **Data** Legacy source repositories, production interface schemas, automated CI/CD harnesses and senior architect reviewers.
- **Controls** Zero unreviewed AI code merged to production, deterministic regression equivalence tests and strict release-change controls.

[Full case and validation](https://thinkingforward.ai/financial-services/core-modernization/) · [Cost model](https://thinkingforward.ai/financial-services/value-case/#workflow-model-core-modernization)

## Reuse

© 2026 Thinking Forward. This 2027.1 edition licenses original data and publications under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may reuse and adapt them commercially with attribution, a license link and an indication of changes. Retain the source URL for each workflow. Code uses the [MIT license](../LICENSE). Earlier releases retain their original terms. No rights to unpublished internal materials are granted.
