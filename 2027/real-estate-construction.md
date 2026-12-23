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

## Real Estate & Construction

### [Renewal calendar](https://thinkingforward.ai/real-estate-construction/renewal-calendar/) · 70/100

Financial impact 2 / Implementation complexity 1 / Data readiness 3 / Time to value 2 / Regulatory risk 2 / Scalability 3

- **Owner** Asset manager
- **KPI** Late reviews divided by due reviews
- **Problem** A revised notice period can leave a calendar reminder out of date.
- **Approach** Link each proposed reminder to the relevant clause and amendment.
- **Data** Lease dates, signed notices and amendment history
- **Controls** Ambiguous notice terms require the lease owner. Do not contact tenants.

[Full case and validation](https://thinkingforward.ai/real-estate-construction/renewal-calendar/) · [Cost model](https://thinkingforward.ai/real-estate-construction/value-case/#workflow-model-renewal-calendar)

### [Service charge audit](https://thinkingforward.ai/real-estate-construction/service-charges/) · 70/100

Financial impact 3 / Implementation complexity 2 / Data readiness 2 / Time to value 2 / Regulatory risk 2 / Scalability 3

- **Owner** Property accountant
- **KPI** Corrected lines divided by reviewed lines
- **Problem** Costs can be allocated to the wrong building or accounting period.
- **Approach** Match invoice lines to building codes, approved schedules and service periods.
- **Data** Supplier invoices, cost centres and allocation rules
- **Controls** Disputed splits go to finance. Do not invoice occupants.

[Full case and validation](https://thinkingforward.ai/real-estate-construction/service-charges/) · [Cost model](https://thinkingforward.ai/real-estate-construction/value-case/#workflow-model-service-charges)

### [Building maintenance](https://thinkingforward.ai/real-estate-construction/maintenance-routing/) · 65/100

Financial impact 2 / Implementation complexity 2 / Data readiness 3 / Time to value 3 / Regulatory risk 2 / Scalability 2

- **Owner** Facilities manager
- **KPI** Repeat jobs per asset and issue
- **Problem** Duplicate tenant reports create several work orders for one equipment fault.
- **Approach** Suggest related tickets using asset location and issue descriptions.
- **Data** Redacted tickets, asset register and maintenance history
- **Controls** Urgent reports always follow the existing escalation path. No automated closure.

[Full case and validation](https://thinkingforward.ai/real-estate-construction/maintenance-routing/) · [Cost model](https://thinkingforward.ai/real-estate-construction/value-case/#workflow-model-maintenance-routing)

### [Progress claims](https://thinkingforward.ai/real-estate-construction/progress-claims/) · 65/100

Financial impact 3 / Implementation complexity 2 / Data readiness 2 / Time to value 2 / Regulatory risk 2 / Scalability 2

- **Owner** Commercial manager
- **KPI** Sum of confirmed overlapping amounts
- **Problem** The same completed quantity can appear in more than one payment request.
- **Approach** Reconcile cumulative claims with prior certificates and inspection evidence.
- **Data** Claim lines, certificates and measured work records
- **Controls** Missing inspection evidence blocks the recommendation. Never release funds.

[Full case and validation](https://thinkingforward.ai/real-estate-construction/progress-claims/) · [Cost model](https://thinkingforward.ai/real-estate-construction/value-case/#workflow-model-progress-claims)

### [Defect handover](https://thinkingforward.ai/real-estate-construction/snag-list/) · 65/100

Financial impact 2 / Implementation complexity 2 / Data readiness 2 / Time to value 3 / Regulatory risk 1 / Scalability 2

- **Owner** Handover manager
- **KPI** Reopened defects divided by completed items
- **Problem** The same defect is logged by several inspectors with different descriptions.
- **Approach** Group possible duplicates by room, trade and issue for inspector review.
- **Data** Defect register, unit plan and inspection notes
- **Controls** Never close a defect automatically. Retain every original inspection.

[Full case and validation](https://thinkingforward.ai/real-estate-construction/snag-list/) · [Cost model](https://thinkingforward.ai/real-estate-construction/value-case/#workflow-model-snag-list)

### [Tender comparison](https://thinkingforward.ai/real-estate-construction/tender-comparison/) · 57.5/100

Financial impact 2 / Implementation complexity 2 / Data readiness 2 / Time to value 3 / Regulatory risk 2 / Scalability 2

- **Owner** Procurement lead
- **KPI** Unresolved exclusions divided by scope lines
- **Problem** Supplier totals conceal excluded installation or testing work.
- **Approach** Map every bid to the same scope lines and flag missing items.
- **Data** Redacted bids, specifications and tender clarifications
- **Controls** Unpriced scope requires buyer clarification. No award or supplier rejection.

[Full case and validation](https://thinkingforward.ai/real-estate-construction/tender-comparison/) · [Cost model](https://thinkingforward.ai/real-estate-construction/value-case/#workflow-model-tender-comparison)

### [Change order review](https://thinkingforward.ai/real-estate-construction/change-orders/) · 50/100

Financial impact 2 / Implementation complexity 2 / Data readiness 2 / Time to value 2 / Regulatory risk 2 / Scalability 2

- **Owner** Quantity surveyor
- **KPI** Median working hours to a documented recommendation
- **Problem** A variation quotes a superseded drawing and a different quantity from the signed scope.
- **Approach** Compare the request with the current drawing register and bill of quantities.
- **Data** Variation register, approved drawings and unit rates
- **Controls** Hold an outdated revision for the contract administrator. Never certify a payment.

[Full case and validation](https://thinkingforward.ai/real-estate-construction/change-orders/) · [Cost model](https://thinkingforward.ai/real-estate-construction/value-case/#workflow-model-change-orders)

### [Design clarification](https://thinkingforward.ai/real-estate-construction/rfi-routing/) · 50/100

Financial impact 1 / Implementation complexity 2 / Data readiness 3 / Time to value 3 / Regulatory risk 2 / Scalability 2

- **Owner** Design manager
- **KPI** Open requests past due divided by open requests
- **Problem** Site questions wait in a shared inbox while crews need a design clarification.
- **Approach** Match the request for information to its package, drawing and responsible discipline.
- **Data** RFI register, discipline directory and drawing index
- **Controls** Conflicting revisions require the design manager. Never issue design instructions.

[Full case and validation](https://thinkingforward.ai/real-estate-construction/rfi-routing/) · [Cost model](https://thinkingforward.ai/real-estate-construction/value-case/#workflow-model-rfi-routing)

### [Lease abstraction](https://thinkingforward.ai/real-estate-construction/lease-abstract/) · 47.5/100

Financial impact 1 / Implementation complexity 2 / Data readiness 2 / Time to value 3 / Regulatory risk 2 / Scalability 3

- **Owner** Lease administrator
- **KPI** Confirmed differences per reviewed lease
- **Problem** Rent schedules drift when amendments sit outside the property system.
- **Approach** Extract dates, amounts and clause references into a review sheet.
- **Data** Executed leases, amendments and rent roll
- **Controls** Conflicting terms need legal review. No posting or legal interpretation.

[Full case and validation](https://thinkingforward.ai/real-estate-construction/lease-abstract/) · [Cost model](https://thinkingforward.ai/real-estate-construction/value-case/#workflow-model-lease-abstract)

### [Handover files](https://thinkingforward.ai/real-estate-construction/handover-files/) · 42.5/100

Financial impact 1 / Implementation complexity 2 / Data readiness 2 / Time to value 3 / Regulatory risk 2 / Scalability 2

- **Owner** Document controller
- **KPI** Required files without a valid revision divided by required files
- **Problem** Asset warranties and manuals are missing at practical completion.
- **Approach** Reconcile the required document schedule with the accepted asset register.
- **Data** Asset tags, warranty register and document revisions
- **Controls** An unmatched asset goes to the package lead. Do not sign off completion.

[Full case and validation](https://thinkingforward.ai/real-estate-construction/handover-files/) · [Cost model](https://thinkingforward.ai/real-estate-construction/value-case/#workflow-model-handover-files)

## Reuse

© 2026 Thinking Forward. This 2027.1 edition licenses original data and publications under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may reuse and adapt them commercially with attribution, a license link and an indication of changes. Retain the source URL for each workflow. Code uses the [MIT license](../LICENSE). Earlier releases retain their original terms. No rights to unpublished internal materials are granted.
