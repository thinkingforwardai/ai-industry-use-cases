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

## Telecommunications

### [Fibre installation](https://thinkingforward.ai/telecommunications/fibre-install/) · 80/100

Financial impact 3 / Implementation complexity 2 / Data readiness 3 / Time to value 3 / Regulatory risk 2 / Scalability 2

- **Owner** Installation manager
- **KPI** Failed visits divided by scheduled visits
- **Problem** Installers find blocked access after travelling to a property.
- **Approach** Check access confirmation, port availability and appointment evidence.
- **Data** Building access log, port inventory and work schedule
- **Controls** Missing access consent blocks the proposed appointment.

[Full case and validation](https://thinkingforward.ai/telecommunications/fibre-install/) · [Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-fibre-install)

### [Site energy review](https://thinkingforward.ai/telecommunications/site-power/) · 80/100

Financial impact 3 / Implementation complexity 2 / Data readiness 3 / Time to value 2 / Regulatory risk 1 / Scalability 2

- **Owner** Energy manager
- **KPI** Metered kWh divided by delivered GB
- **Problem** Meter changes can mask abnormal energy use at a tower.
- **Approach** Compare energy per traffic unit with similar sites and flag outliers.
- **Data** Meter readings, traffic aggregates and equipment changes
- **Controls** Exclude replaced meters pending engineering review. Never change power settings.

[Full case and validation](https://thinkingforward.ai/telecommunications/site-power/) · [Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-site-power)

### [Roaming reconciliation](https://thinkingforward.ai/telecommunications/roaming-charges/) · 77.5/100

Financial impact 3 / Implementation complexity 2 / Data readiness 3 / Time to value 2 / Regulatory risk 2 / Scalability 3

- **Owner** Roaming settlement lead
- **KPI** Sum of disputed amounts per billing period
- **Problem** Partner records disagree with rated usage after a tariff change.
- **Approach** Match usage windows to applicable tariff versions and list exceptions.
- **Data** Pseudonymous usage totals, tariff register and invoices
- **Controls** Overlapping tariffs require settlement review. Never issue a debit.

[Full case and validation](https://thinkingforward.ai/telecommunications/roaming-charges/) · [Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-roaming-charges)

### [Repair dispatch](https://thinkingforward.ai/telecommunications/field-repair/) · 72.5/100

Financial impact 3 / Implementation complexity 2 / Data readiness 2 / Time to value 3 / Regulatory risk 2 / Scalability 2

- **Owner** Field service lead
- **KPI** Return visits divided by repairs
- **Problem** A second visit is needed when crews arrive without the right spare.
- **Approach** Match the fault and equipment revision to van stock before dispatch.
- **Data** Work orders, equipment revisions and stock ledger
- **Controls** Flag a stale stock count for dispatch review. Do not assign a crew.

[Full case and validation](https://thinkingforward.ai/telecommunications/field-repair/) · [Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-field-repair)

### [Care queue routing](https://thinkingforward.ai/telecommunications/care-routing/) · 70/100

Financial impact 2 / Implementation complexity 2 / Data readiness 3 / Time to value 3 / Regulatory risk 2 / Scalability 3

- **Owner** Care operations lead
- **KPI** Transferred contacts divided by all contacts
- **Problem** Customers repeat their issue when support sends them to the wrong desk.
- **Approach** Suggest the queue from the stated issue and active service type.
- **Data** Redacted transcripts, queue rules and service types
- **Controls** Unclear language or intent goes to a human queue.

[Full case and validation](https://thinkingforward.ai/telecommunications/care-routing/) · [Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-care-routing)

### [Order recovery](https://thinkingforward.ai/telecommunications/order-fallout/) · 70/100

Financial impact 2 / Implementation complexity 2 / Data readiness 3 / Time to value 3 / Regulatory risk 2 / Scalability 3

- **Owner** Provisioning lead
- **KPI** Median hours from blockage to recovery
- **Problem** An order stops between sales and network provisioning without an owner.
- **Approach** Locate the last successful step and prepare an exception ticket.
- **Data** Order events, service inventory and activation status
- **Controls** Escalate duplicate service IDs. Do not activate lines.

[Full case and validation](https://thinkingforward.ai/telecommunications/order-fallout/) · [Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-order-fallout)

### [Bill explanation](https://thinkingforward.ai/telecommunications/billing-disputes/) · 62.5/100

Financial impact 2 / Implementation complexity 2 / Data readiness 2 / Time to value 3 / Regulatory risk 2 / Scalability 3

- **Owner** Billing manager
- **KPI** Reopened cases divided by closed disputes
- **Problem** Agents search several systems to explain a disputed bundle charge.
- **Approach** Draft an explanation with the charge line, package terms and effective date.
- **Data** Bill lines, product catalogue and effective dates
- **Controls** Route unmatched discounts to billing. Never grant a credit.

[Full case and validation](https://thinkingforward.ai/telecommunications/billing-disputes/) · [Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-billing-disputes)

### [Capacity planning](https://thinkingforward.ai/telecommunications/capacity-planning/) · 57.5/100

Financial impact 2 / Implementation complexity 2 / Data readiness 3 / Time to value 1 / Regulatory risk 1 / Scalability 2

- **Owner** Capacity planner
- **KPI** Absolute load error divided by observed nonzero load
- **Problem** Short events can look like persistent congestion in a busy sector.
- **Approach** Separate event spikes from recurrent load and rank sites for review.
- **Data** Aggregated load counters, site register and event calendar
- **Controls** Missing busy-hour samples stop ranking. No network changes.

[Full case and validation](https://thinkingforward.ai/telecommunications/capacity-planning/) · [Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-capacity-planning)

### [Service credit evidence](https://thinkingforward.ai/telecommunications/sla-evidence/) · 47.5/100

Financial impact 1 / Implementation complexity 2 / Data readiness 2 / Time to value 3 / Regulatory risk 2 / Scalability 3

- **Owner** Enterprise service lead
- **KPI** Total review minutes divided by claims
- **Problem** Multiple outage records make a service credit hard to verify.
- **Approach** Prepare a timeline with planned maintenance separated from interruption time.
- **Data** Service terms, maintenance calendar and incident history
- **Controls** Disputed exclusions go to the contract owner. No credit is posted.

[Full case and validation](https://thinkingforward.ai/telecommunications/sla-evidence/) · [Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-sla-evidence)

### [Outage triage](https://thinkingforward.ai/telecommunications/outage-triage/) · 42.5/100

Financial impact 2 / Implementation complexity 3 / Data readiness 2 / Time to value 3 / Regulatory risk 3 / Scalability 2

- **Owner** Incident commander
- **KPI** Median minutes from first alarm to verified fault
- **Problem** Alarm bursts hide the shared fault behind multiple cell outages.
- **Approach** Group alarms by upstream link and draft a single incident with affected sites.
- **Data** Alarm feed, topology snapshot and change log
- **Controls** Escalate conflicting topology to the duty engineer. Never reset a site.

[Full case and validation](https://thinkingforward.ai/telecommunications/outage-triage/) · [Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-outage-triage)

## Reuse

© 2026 Thinking Forward. This 2027.1 edition licenses original data and publications under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may reuse and adapt them commercially with attribution, a license link and an indication of changes. Retain the source URL for each workflow. Code uses the [MIT license](../LICENSE). Earlier releases retain their original terms. No rights to unpublished internal materials are granted.
