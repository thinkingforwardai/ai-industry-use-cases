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

## Retail & E-Commerce

Use matched stores with similar traffic. Follow discounts through returns and disposal. A promotion that moves demand forward can look profitable until the next replenishment cycle.

### [Dynamic markdown optimisation](https://thinkingforward.ai/retail-ecommerce/markdowns/) · 85/100

Financial impact 3 / Implementation complexity 2 / Data readiness 3 / Time to value 2 / Regulatory risk 1 / Scalability 3

- **Owner** Head of Pricing / Chief Merchant
- **KPI** Gross margin after markdowns
- **Problem** Blanket end-of-season percentage cuts discount strong styles unnecessarily while leaving slow sizes stranded past peak demand.
- **Approach** Model weekly SKU-store price elasticity under EU Omnibus 30-day prior-price rules. Buyers approve targeted markdown batches before ERP price publication.
- **Data** 24 months of POS net sales, end-of-day store stock by size, landed COGS and historical price-change logs.
- **Controls** EU Omnibus 30-day lowest prior price compliance, brand price perception and contractual MAP floors.
- **First test** Select one seasonal category representing 15–20% of margin. Run a matched control-store test over one clearance window.
- **Validation** Compare realized gross margin dollars and residual stock value against matched control stores after full-price and clearance periods.

[Cost model](https://thinkingforward.ai/retail-ecommerce/value-case/#workflow-model-markdowns)

### [Demand forecasting & replenishment](https://thinkingforward.ai/retail-ecommerce/replenishment/) · 85/100

Financial impact 3 / Implementation complexity 2 / Data readiness 3 / Time to value 2 / Regulatory risk 1 / Scalability 3

- **Owner** VP Supply Chain
- **KPI** On-shelf availability & DIO
- **Problem** Static ERP min/max rules and spreadsheet overrides leave bestsellers out of stock while working capital piles up in slow movers.
- **Approach** Replace manual rules with SKU-store-day ML forecasts incorporating promos, weather and local events, routing only exception POs to planners.
- **Data** 24 months POS sales, daily stock snapshots, WMS receipts, supplier lead times and promo calendars.
- **Controls** Phantom-inventory accuracy and planner override governance so manual edits do not degrade WAPE.
- **First test** Audit book-vs-physical inventory on top 20% SKUs, then shadow-test replenishment recommendations in 20 pilot stores.
- **Validation** Count working-capital reduction as one-time cash release; count OOS sales recovery at net contribution margin.

[Cost model](https://thinkingforward.ai/retail-ecommerce/value-case/#workflow-model-replenishment)

### [Fresh waste & expiry markdown (Grocery)](https://thinkingforward.ai/retail-ecommerce/fresh-waste/) · 80/100

Financial impact 3 / Implementation complexity 2 / Data readiness 2 / Time to value 3 / Regulatory risk 1 / Scalability 2

- **Owner** Fresh Category Director
- **KPI** Fresh shrink % of sales
- **Problem** In grocery and food chains, static evening discount stickers fail to clear perishable bakery, produce and meat before expiry.
- **Approach** Combine lot expiry dates, weather and hourly store traffic to trigger dynamic intra-day expiry markdowns and FEFO cold-chain allocation.
- **Data** Hourly fresh POS scans, batch expiry/FEFO logs, store waste write-offs and DC cold-chain receipts.
- **Controls** Food safety cut-offs and simple store-staff mobile handheld label printing.
- **First test** Pilot dynamic expiry pricing across bakery and chilled produce in 15 stores against 15 matched control stores.
- **Validation** Measure net fresh gross margin dollars after markdowns minus waste write-offs at comparable store footfall.

[Cost model](https://thinkingforward.ai/retail-ecommerce/value-case/#workflow-model-fresh-waste)

### [Returns prevention & fraud triage](https://thinkingforward.ai/retail-ecommerce/returns/) · 77.5/100

Financial impact 3 / Implementation complexity 2 / Data readiness 2 / Time to value 3 / Regulatory risk 2 / Scalability 3

- **Owner** VP Operations / Loss Prevention
- **KPI** Reverse-logistics cost & refund leakage
- **Problem** High apparel fit returns and serial policy abuse drive reverse-logistics fees and unsaleable open-box write-offs.
- **Approach** Surface size-fit risk prompts pre-checkout and score incoming return requests to fast-track genuine customers while inspecting abusive claims.
- **Data** OMS order and return reason logs, garment fit feedback, carrier scan events and refund history.
- **Controls** Genuine VIP customer experience so fraud rules never wrongly block loyal multi-size shoppers.
- **First test** Audit return reasons on top 100 high-return SKUs and shadow-score refund claims for 30 days.
- **Validation** Track net reduction in return freight, grading labour and fraudulent refund write-offs per 10,000 orders.

[Cost model](https://thinkingforward.ai/retail-ecommerce/value-case/#workflow-model-returns)

### [Semantic search & personalisation](https://thinkingforward.ai/retail-ecommerce/search/) · 77.5/100

Financial impact 3 / Implementation complexity 3 / Data readiness 3 / Time to value 3 / Regulatory risk 2 / Scalability 3

- **Owner** Head of E-Commerce
- **KPI** Digital conversion & AOV
- **Problem** Keyword-only site search returns zero results for natural queries while rule-based recommendations push low-margin or high-return SKUs.
- **Approach** Deploy intent-aware semantic search and basket recommendations trained on net contribution margin after expected returns and live stock.
- **Data** E-commerce clickstream, order and return logs, live inventory API and clean PIM product attributes.
- **Controls** GDPR consent boundaries and page-load latency (<150ms search API response).
- **First test** Run a 4-week A/B split test on top search categories measuring net margin per session after returns.
- **Validation** Apply a 30–40% attribution check via controlled A/B holdouts and deduct inference and platform costs.

[Cost model](https://thinkingforward.ai/retail-ecommerce/value-case/#workflow-model-search)

### [Promotional & trade-spend elasticity](https://thinkingforward.ai/retail-ecommerce/promotions/) · 72.5/100

Financial impact 3 / Implementation complexity 2 / Data readiness 2 / Time to value 2 / Regulatory risk 1 / Scalability 2

- **Owner** Commercial Director
- **KPI** Net promotional margin
- **Problem** Headline promo sales look strong while halo, forward-buying and brand cannibalisation quietly reduce net category profit.
- **Approach** Decompose true incremental uplift from cannibalisation and arm buyers with evidence to renegotiate supplier back-margin funding.
- **Data** Basket-level POS transactions, historical promo calendars, supplier rebate terms and media support dates.
- **Controls** Traffic-driving KVI (known value item) price image and joint vendor trading agreements.
- **First test** Audit last year’s top 50 promotional events in two core categories to quantify value-destroying discounts.
- **Validation** Measure net category gross margin plus supplier funding recovery against prior comparable promotional periods.

[Cost model](https://thinkingforward.ai/retail-ecommerce/value-case/#workflow-model-promotions)

### [Store labour scheduling](https://thinkingforward.ai/retail-ecommerce/store-labor/) · 72.5/100

Financial impact 3 / Implementation complexity 2 / Data readiness 3 / Time to value 2 / Regulatory risk 2 / Scalability 2

- **Owner** Director of Store Operations
- **KPI** Store payroll % of net sales
- **Problem** Fixed weekly shift templates leave checkouts understaffed during peaks and overstaffed during quiet windows.
- **Approach** Forecast 15-minute traffic, delivery unload and checkout workload per store and optimise compliant shift rosters for store manager approval.
- **Data** 15-minute POS transaction timestamps, footfall counters, delivery schedules and labour-law shift rules.
- **Controls** Employee shift predictability, local labour regulations and store-manager override authority.
- **First test** Backtest 15-minute workload forecasts in 10 stores and compare scheduled vs. actual peak coverage.
- **Validation** Verify lower overtime and agency hours alongside checkout wait time and store conversion rates.

[Cost model](https://thinkingforward.ai/retail-ecommerce/value-case/#workflow-model-store-labor)

### [Product catalog enrichment (GenAI)](https://thinkingforward.ai/retail-ecommerce/catalog/) · 62.5/100

Financial impact 1 / Implementation complexity 2 / Data readiness 3 / Time to value 3 / Regulatory risk 1 / Scalability 3

- **Owner** Head of Catalog Operations
- **KPI** Time-to-site & catalog cost
- **Problem** Merchandisers spend weeks rekeying inconsistent supplier files, writing localized descriptions and fixing missing product filters.
- **Approach** Extract structured attributes, check mandatory compliance labels and draft localized SEO copy automatically for merchant approval.
- **Data** PIM taxonomy rules, supplier PDF/Excel sheets, brand tone guides and historical approved product pages.
- **Controls** Regulated product data (food allergens, cosmetics ingredients, electronics safety) via mandatory human sign-off.
- **First test** Process one seasonal intake batch of 500 SKUs and audit attribute accuracy and merchant review minutes.
- **Validation** Measure lower agency/catalog ops spend directly and track incremental full-price selling days gained.

[Cost model](https://thinkingforward.ai/retail-ecommerce/value-case/#workflow-model-catalog)

### [Localized assortment & clustering](https://thinkingforward.ai/retail-ecommerce/assortment/) · 57.5/100

Financial impact 2 / Implementation complexity 2 / Data readiness 3 / Time to value 1 / Regulatory risk 1 / Scalability 2

- **Owner** Head of Merchandising
- **KPI** Sales per square metre
- **Problem** Chain-wide range templates force urban convenience stores and suburban flagships to carry the same slow-turning tail SKUs.
- **Approach** Cluster stores by local basket demographics, price sensitivity and fixture capacity so category managers tailor SKU breadth per cluster.
- **Data** Basket-level POS receipts, loyalty demographics, planogram fixture data and DC picking constraints.
- **Controls** Supplier minimum order quantities (MOQs) and distribution-centre slotting complexity.
- **First test** Cluster one multi-format category and test localised planograms across two store clusters before chain rollout.
- **Validation** Compare LFL sales, gross margin per linear metre and slow-mover write-offs against unchanged control clusters.

[Cost model](https://thinkingforward.ai/retail-ecommerce/value-case/#workflow-model-assortment)

### [Checkout & receiving shrink detection](https://thinkingforward.ai/retail-ecommerce/shrink-cv/) · 37.5/100

Financial impact 3 / Implementation complexity 3 / Data readiness 1 / Time to value 2 / Regulatory risk 3 / Scalability 1

- **Owner** VP Loss Prevention
- **KPI** Shrink % of sales
- **Problem** Missed scans, switched tickets and receiving discrepancies can hide inventory losses.
- **Approach** Combine POS scan-event logs with non-biometric object/action computer vision to flag high-probability missed scans in real time.
- **Data** POS scan logs, overhead lane cameras in top-shrink stores and WMS receiving discrepancy records.
- **Controls** Strict GDPR non-biometric operation (object/action detection only, zero facial recognition) and full hardware TCO.
- **First test** Deploy in the top 15% highest-shrink stores first after verifying full camera, edge GPU and wiring TCO.
- **Validation** Compare quarterly cycle-count shrink loss minus full hardware, edge compute and maintenance costs.

[Cost model](https://thinkingforward.ai/retail-ecommerce/value-case/#workflow-model-shrink-cv)

