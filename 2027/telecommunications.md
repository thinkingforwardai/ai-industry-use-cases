# The Enterprise AI Value Playbook 2027

By Jakub Polec & Thinking Forward · [Interactive edition](https://thinkingforward.ai/value-2027/) · 22 December 2026 UTC

90 AI Use Cases. 9 Industries. Executive KPIs.

Thinking Forward AI Value Index v1.0 uses editorial assumptions for a supervised pilot at an established operator with historical records. No company supplied performance data or validated these scores. All numerical targets in the cases are illustrative. The index measures priority for investigation. It cannot predict returns or authorize deployment.

## Thinking Forward AI Value Index

Rate each dimension from 1 to 3. Higher time-to-value ratings mean faster evidence. Replace complexity and risk with 4 minus the raw rating. For each adjusted rating subtract 1, multiply by half its percentage weight and sum. Range 0 to 100. We give financial exposure twice the weight of each operational constraint. Reuse matters less for a first pilot.

- **Financial impact (30%)** 1 capacity only / 2 indirect margin or avoided spend / 3 direct unit cost, loss or margin exposure
- **Implementation complexity (15%)** 1 read-only analysis / 2 joined systems or review queues / 3 live integration or critical dependencies
- **Data readiness (15%)** 1 sparse labels or fragmented evidence / 2 records need reconciliation / 3 routine structured history
- **Time to value (15%)** 1 long outcome cycle / 2 one operating cycle / 3 feedback on individual transactions or batches
- **Regulatory risk (15%)** 1 internal support / 2 sensitive records or contractual consequences / 3 regulated or safety-critical decisions
- **Scalability (10%)** 1 local design / 2 repeatable within a business unit / 3 reusable across sites with common rules

A one-level change in financial impact moves the index by 15 points. Treat smaller differences cautiously. For example, 3 / 2 / 2 / 3 / 1 / 2 gives 30 + 7.5 + 7.5 + 15 + 15 + 5 = 80. Without reconciled data or approval for the intended use, pause regardless of score.

## Telecommunications

Trace tickets to the first alarm and the last repair. A shorter call can create a second truck roll. Compare total cost per resolved fault and check repeat visits.

### [Fibre installation](https://thinkingforward.ai/telecommunications/fibre-install/) · 80/100

Financial impact 3 / Implementation complexity 2 / Data readiness 3 / Time to value 3 / Regulatory risk 2 / Scalability 2

- **Owner** Installation manager
- **KPI** Failed visits divided by scheduled visits
- **Problem** Installers find blocked access after travelling to a property.
- **Approach** Check access confirmation, port availability and appointment evidence.
- **Data** Building access log, port inventory and work schedule
- **Controls** Missing access consent blocks the proposed appointment.
- **First test** Replay closed cases with the installation manager. Compare the proposed output with recorded decisions. Match cancellations to access records and count false blocks.
- **Validation** Match cancellations to access records and count false blocks.

[Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-fibre-install)

### [Site energy review](https://thinkingforward.ai/telecommunications/site-power/) · 80/100

Financial impact 3 / Implementation complexity 2 / Data readiness 3 / Time to value 2 / Regulatory risk 1 / Scalability 2

- **Owner** Energy manager
- **KPI** Metered kWh divided by delivered GB
- **Problem** Meter changes can mask abnormal energy use at a tower.
- **Approach** Compare energy per traffic unit with similar sites and flag outliers.
- **Data** Meter readings, traffic aggregates and equipment changes
- **Controls** Exclude replaced meters pending engineering review. Never change power settings.
- **First test** Replay closed cases with the energy manager. Compare the proposed output with recorded decisions. Check like-for-like sites and invoices after approved work.
- **Validation** Check like-for-like sites and invoices after approved work.

[Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-site-power)

### [Roaming reconciliation](https://thinkingforward.ai/telecommunications/roaming-charges/) · 77.5/100

Financial impact 3 / Implementation complexity 2 / Data readiness 3 / Time to value 2 / Regulatory risk 2 / Scalability 3

- **Owner** Roaming settlement lead
- **KPI** Sum of disputed amounts per billing period
- **Problem** Partner records disagree with rated usage after a tariff change.
- **Approach** Match usage windows to applicable tariff versions and list exceptions.
- **Data** Pseudonymous usage totals, tariff register and invoices
- **Controls** Overlapping tariffs require settlement review. Never issue a debit.
- **First test** Replay closed cases with the roaming settlement lead. Compare the proposed output with recorded decisions. Reconcile confirmed corrections with partner settlements.
- **Validation** Reconcile confirmed corrections with partner settlements.

[Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-roaming-charges)

### [Repair dispatch](https://thinkingforward.ai/telecommunications/field-repair/) · 72.5/100

Financial impact 3 / Implementation complexity 2 / Data readiness 2 / Time to value 3 / Regulatory risk 2 / Scalability 2

- **Owner** Field service lead
- **KPI** Return visits divided by repairs
- **Problem** A second visit is needed when crews arrive without the right spare.
- **Approach** Match the fault and equipment revision to van stock before dispatch.
- **Data** Work orders, equipment revisions and stock ledger
- **Controls** Flag a stale stock count for dispatch review. Do not assign a crew.
- **First test** Replay closed cases with the field service lead. Compare the proposed output with recorded decisions. Reconcile visit IDs with closed jobs by equipment type.
- **Validation** Reconcile visit IDs with closed jobs by equipment type.

[Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-field-repair)

### [Care queue routing](https://thinkingforward.ai/telecommunications/care-routing/) · 70/100

Financial impact 2 / Implementation complexity 2 / Data readiness 3 / Time to value 3 / Regulatory risk 2 / Scalability 3

- **Owner** Care operations lead
- **KPI** Transferred contacts divided by all contacts
- **Problem** Customers repeat their issue when support sends them to the wrong desk.
- **Approach** Suggest the queue from the stated issue and active service type.
- **Data** Redacted transcripts, queue rules and service types
- **Controls** Unclear language or intent goes to a human queue.
- **First test** Replay closed cases with the care operations lead. Compare the proposed output with recorded decisions. Audit incorrect routing by language and product.
- **Validation** Audit incorrect routing by language and product.

[Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-care-routing)

### [Order recovery](https://thinkingforward.ai/telecommunications/order-fallout/) · 70/100

Financial impact 2 / Implementation complexity 2 / Data readiness 3 / Time to value 3 / Regulatory risk 2 / Scalability 3

- **Owner** Provisioning lead
- **KPI** Median hours from blockage to recovery
- **Problem** An order stops between sales and network provisioning without an owner.
- **Approach** Locate the last successful step and prepare an exception ticket.
- **Data** Order events, service inventory and activation status
- **Controls** Escalate duplicate service IDs. Do not activate lines.
- **First test** Replay closed cases with the provisioning lead. Compare the proposed output with recorded decisions. Check elapsed time and repeat failures for the same product.
- **Validation** Check elapsed time and repeat failures for the same product.

[Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-order-fallout)

### [Bill explanation](https://thinkingforward.ai/telecommunications/billing-disputes/) · 62.5/100

Financial impact 2 / Implementation complexity 2 / Data readiness 2 / Time to value 3 / Regulatory risk 2 / Scalability 3

- **Owner** Billing manager
- **KPI** Reopened cases divided by closed disputes
- **Problem** Agents search several systems to explain a disputed bundle charge.
- **Approach** Draft an explanation with the charge line, package terms and effective date.
- **Data** Bill lines, product catalogue and effective dates
- **Controls** Route unmatched discounts to billing. Never grant a credit.
- **First test** Replay closed cases with the billing manager. Compare the proposed output with recorded decisions. Compare repeat contacts for matched dispute categories.
- **Validation** Compare repeat contacts for matched dispute categories.

[Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-billing-disputes)

### [Capacity planning](https://thinkingforward.ai/telecommunications/capacity-planning/) · 57.5/100

Financial impact 2 / Implementation complexity 2 / Data readiness 3 / Time to value 1 / Regulatory risk 1 / Scalability 2

- **Owner** Capacity planner
- **KPI** Absolute load error divided by observed nonzero load
- **Problem** Short events can look like persistent congestion in a busy sector.
- **Approach** Separate event spikes from recurrent load and rank sites for review.
- **Data** Aggregated load counters, site register and event calendar
- **Controls** Missing busy-hour samples stop ranking. No network changes.
- **First test** Replay closed cases with the capacity planner. Compare the proposed output with recorded decisions. Backtest against later busy hours and the current planning rule.
- **Validation** Backtest against later busy hours and the current planning rule.

[Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-capacity-planning)

### [Service credit evidence](https://thinkingforward.ai/telecommunications/sla-evidence/) · 47.5/100

Financial impact 1 / Implementation complexity 2 / Data readiness 2 / Time to value 3 / Regulatory risk 2 / Scalability 3

- **Owner** Enterprise service lead
- **KPI** Total review minutes divided by claims
- **Problem** Multiple outage records make a service credit hard to verify.
- **Approach** Prepare a timeline with planned maintenance separated from interruption time.
- **Data** Service terms, maintenance calendar and incident history
- **Controls** Disputed exclusions go to the contract owner. No credit is posted.
- **First test** Replay closed cases with the enterprise service lead. Compare the proposed output with recorded decisions. Recompute sampled windows against approved service records.
- **Validation** Recompute sampled windows against approved service records.

[Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-sla-evidence)

### [Outage triage](https://thinkingforward.ai/telecommunications/outage-triage/) · 42.5/100

Financial impact 2 / Implementation complexity 3 / Data readiness 2 / Time to value 3 / Regulatory risk 3 / Scalability 2

- **Owner** Incident commander
- **KPI** Median minutes from first alarm to verified fault
- **Problem** Alarm bursts hide the shared fault behind multiple cell outages.
- **Approach** Group alarms by upstream link and draft a single incident with affected sites.
- **Data** Alarm feed, topology snapshot and change log
- **Controls** Escalate conflicting topology to the duty engineer. Never reset a site.
- **First test** Replay closed cases with the incident commander. Compare the proposed output with recorded decisions. Compare with resolved incidents and count missed priority sites.
- **Validation** Compare with resolved incidents and count missed priority sites.

[Cost model](https://thinkingforward.ai/telecommunications/value-case/#workflow-model-outage-triage)

