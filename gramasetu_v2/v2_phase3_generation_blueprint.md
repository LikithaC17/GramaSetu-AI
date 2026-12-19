# GramaSetu AI Version 2 – Synthetic Data Generation Blueprint (Phase 3A)

**Document Version:** V2.0 (Phase 3A Design Blueprint)  
**Date:** December 5, 2026  
**Status:** Blueprint Ready for Review (Zero Synthetic Records Generated)  
**Companion Matrix:** [v2_phase3_scenario_matrix.csv](file:///c:/Users/LIKITHA/OneDrive/Desktop/GramaSetu-AI/gramasetu_v2/v2_phase3_scenario_matrix.csv)  

---

## 1. Approved Planning Baseline & Target Reconciliation

Based on the verified Phase 1 and Phase 2 deliverables, the Version 2 dataset targets exactly **2,000 curated records**:

| Dataset Component | Record Count | Share | Source / Artifact |
|---|---:|---:|---|
| **Phase 1 Clean Baseline** | 406 | 20.3% | `gramasetu_v2/v2_phase1_cleaned.csv` (Preserved, immutable) |
| **Phase 2 Tier 1 Approved** | 102 | 5.1% | `gramasetu_v2/v2_phase2_approved.csv` (Preserved, immutable) |
| **Phase 3 Planned Synthetic** | **1,492** | **74.6%** | **Governed by this Blueprint** |
| **FINAL V2 TARGET CORPUS** | **2,000** | **100.0%** | Merged only after all Phase 3 quality gates pass |

### Use-Case Synthetic Augmentation Targets (`1,492` Records)

| Use Case ID | Use Case Name | Phase 1 Baseline | Phase 2 Approved | Planned Synthetic Target | Final V2 Total | Scenario Archetypes (`v2_phase3_scenario_matrix.csv`) |
|---|---|---:|---:|---:|---:|---:|
| **5.1** | Kirana Inventory Management | 124 | 0 | **276** | 400 | 12 (`SC-5.1-01` to `SC-5.1-12`) |
| **5.2** | Group Buying & Bulk Purchases | 174 | 18 | **308** | 500 | 12 (`SC-5.2-01` to `SC-5.2-12`) |
| **5.3** | Affordable Transportation & Freight *(Deficit Pillar)* | 15 | 41 | **244** | 300 | 11 (`SC-5.3-01` to `SC-5.3-11`) |
| **6.1** | Farmer Market Access | 37 | 41 | **222** | 300 | 11 (`SC-6.1-01` to `SC-6.1-11`) |
| **7.1** | Artisan Market Access *(Deficit Pillar)* | 11 | 1 | **188** | 200 | 10 (`SC-7.1-01` to `SC-7.1-10`) |
| **8.1** | Women's SHG Management & Fulfilment | 39 | 1 | **160** | 200 | 9 (`SC-8.1-01` to `SC-8.1-09`) |
| **8.2** | Rural Youth Employment *(Deficit Pillar)* | 6 | 0 | **94** | 100 | 8 (`SC-8.2-01` to `SC-8.2-08`) |
| **TOTAL** | **All 7 GramaSetu Use Cases** | **406** | **102** | **1,492** | **2,000** | **73 Distinct Archetypes** |

---

## 2. Anti-Templating & Scenario Diversity Architecture

To strictly prevent template fatigue (swapping only district names, commodities, or numbers across rigid boilerplate), every synthetic record will vary independently across **six structural axes**:

### 2.1 Axis 1 — Problem Archetypes (`73` Distinct Scenarios)
Rather than generic "how do I optimize X?" prompts, all 1,492 synthetic records are distributed across **73 non-overlapping operational problem archetypes** in [v2_phase3_scenario_matrix.csv](file:///c:/Users/LIKITHA/OneDrive/Desktop/GramaSetu-AI/gramasetu_v2/v2_phase3_scenario_matrix.csv), spanning:
- **5.1 Kirana Inventory (276 records / 12 archetypes):** Festive vs daily working-capital splits, coastal/Malnad monsoon hygroscopic spoilage, khata credit defaults, distributor push dead-stock, daily bread/milk newsvendor sizing, micro-sachetization for daily-wage demand, interior-village freight-adjusted EOQ, Kharif/Rabi labour-peak forecasting, ledger-to-UPI shrinkage tracking, calibrated-weight pre-packing, trade-credit vs cash-discount APR tradeoffs, and visi-cooler capex traps under power cuts.
- **5.2 Group Buying & Bulk Purchases (308 records / 12 archetypes):** Horizontal kirana buying clubs, varietal seed aggregation before sowing cutoffs, statutory Aadhaar-POS fertilizer pooling, discount-slab boundary/carrying-cost traps, micro-irrigation + technician bundling, crate/CFB/hermetic packaging MOQs, artisan raw-material yarn/wood co-ops, shared CHC machinery scheduling, SHG jar/oil consolidation, member dropout/free-rider crisis rules, dairy feed cluster rotation, and drying-sheet community procurement.
- **5.3 Affordable Transportation & Freight (244 records / 11 archetypes):** Milk-run VRPTW pickup scheduling, outbound-crop + inbound-kirana backhaul matching, volumetric-vs-weight fair cost splitting, fleet right-sizing (EV 3W vs 1T pickup vs 5T/10T truck), ambient non-reefer transit cooling, hamlet-to-highway two-tier transshipment, cold-room pre-cooling queue discipline, shock-proof craft transit packing, morning milk-can feeder coordination, monsoon road-closure contingency routing, and consolidated farmer lot manifests for checkpost/weighbridge transparency.
- **6.1 Farmer Market Access (222 records / 11 archetypes):** Farmgate trader vs APMC net-back arbitrage, on-farm sorting/moisture grading splits, hermetic storage + e-NWR vs distress sales, non-chemical co-op aflatoxin/condensation triage, institutional B2B continuity contracts, village mini-mill value-addition ROI, urban D2C weekly subscription baskets, contract side-selling price-band governance, negative-ROI cold storage avoidance, mandi assaying/karda audits, and single-origin GI/millet lot traceability.
- **7.1 Artisan Market Access (188 records / 10 archetypes):** Breaking middleman dependence via tiered B2B/B2C pricing, off-season handloom inventory liquidation & yarn pivots, low-cost gift packaging & heritage cards, multi-artisan corporate gifting MOQ fulfillment, craft mela stall break-even math, non-toxic preschool toy/cookware compliance, youth-assisted digital photo catalogs, monsoon craft humidity/mold prevention, eco-resort/homestay B2B slab quoting, and apprentice piece-rate retention economics.
- **8.1 Women's SHG Management (160 records / 9 archetypes):** Part-time domestic-adjusted 10-member production scheduling, net profit payout vs 20% revolving reserve rules, school/hostel nutrition sieving & sealing SOPs, full-costing audits including hidden fuel & imputed women's wages, GP-level multi-SHG cluster co-branding QC, circular areca-plate/banana-fibre press economics, festive hamper advance financing, internal corpus vs bank credit mix, and weekly haat + commuter counter fulfillment.
- **8.2 Rural Youth Employment (94 records / 8 archetypes):** Multi-stream EV 3W last-mile feeder routes, portable moisture/grading + e-NAM infomediary desks, pay-per-crate solar cold-room micro-hubs, mobile farm-equipment repair vans, solar-pump/inverter AMC franchises, kirana parcel micro-warehouses, artisan/SHG commission-based digital catalog agents, and village soil-sampling + vermicompost delivery loops.

### 2.2 Axis 2 — Karnataka Regional & Agro-Climatic Rebalancing
An audit of the **508 verified Phase 1 + Phase 2 records** showed heavy concentration in Bengaluru/Mandya/Belagavi/Mysuru and near-zero coverage (`0–1` record) of **Yadgir, Vijayanagara, Dakshina Kannada, Udupi, Uttara Kannada, Kodagu, Bidar, Kalaburagi, Koppal, Ballari, Vijayapura, and Chamarajanagar**. Phase 3 intentionally covers all **4 administrative divisions** and **31 districts** according to authentic regional economies:
- **Belagavi Division (~28%):** Byadgi chilli (`Haveri`), Ilkal sarees & Guledgudda khana (`Bagalkot`), Navalgund durries (`Dharwad`), sugarcane/jaggery/groundnut (`Belagavi`), grapes/pomegranates/tur/jowar (`Vijayapura`), green gram/onion (`Gadag`), betel-nut/spices/bamboo/coconut crafts (`Uttara Kannada`).
- **Kalaburagi Division (~24%):** Toor dal & dryland pulses (`Kalaburagi`, `Yadgir`), Bidriware (`Bidar`), Kinhal wooden toys (`Koppal`), irrigated paddy & maize (`Raichur`), chilli/cotton/ironware & agro-spares (`Ballari`, `Vijayanagara`).
- **Bengaluru Division (~24%):** Ball copra/coconut (`Tumakuru`), tomatoes/milk/silk/floriculture (`Kolar`, `Chikkaballapur`), Channapatna lacquer toys & silk cocoons (`Ramanagara`), peri-urban B2B/parcel hubs (`Bengaluru Rural`), arecanut & Shikaripura terracotta (`Shivamogga`), millet & onion (`Chitradurga`), puffed rice/maize/cotton (`Davanagere`).
- **Mysuru Division (~24%):** Ragi/sugarcane/jaggery/dairy (`Mandya`), handloom/banana/incense/turmeric (`Mysuru`, `Chamarajanagar`), potatoes/arecanut/ginger (`Hassan`), coffee/pepper/honey (`Kodagu`, `Chikkamagaluru`), coastal monsoon kirana, areca-sheath plates & jackfruit/cashew/kokum (`Dakshina Kannada`, `Udupi`).

### 2.3 Axis 3 — Prompt Persona, Voice & Structural Style Distribution
To match real user inputs across rural Karnataka, prompts are rotated across **6 distinct styles** (minimum 12% share each, capped at 25%):
1. **First-Person Conversational Owner / Farmer Query** (informal constraints, partial memory, immediate decision needed)
2. **Cooperative / Storekeeper / Packhouse Shift Log** (bulleted observations, conflicting arrival notes, tight testing budget)
3. **Structured Scenario / Financial Dilemma** (explicit quantities, competing supplier/buyer options, multi-part questions)
4. **SHG / FPO Governance & Dispute Resolution Prompt** (member dropouts, profit-reserve fights, uneven quality across households)
5. **Voice-Note / Mobile-Transcribed Urgent Triage** (short sentences, monsoon/power-cut emergencies, high stakes)
6. **Regional Youth Entrepreneur Business Feasibility Brief** (loan EMI pressure, multi-stream route design, seasonal idle-time risk)

### 2.4 Axis 4 — Complexity Tiers
- **Level 1 (`L1` Operational Triage — ~25%):** Practical low-tech workflow fixes, segregation, sanitation, moisture/visual checks under severe resource/power/staffing limits (no fabricated precision where sensors are missing).
- **Level 2 (`L2` Quantitative & Financial Optimization — ~50%):** Multi-step rupee calculations, break-even thresholds, freight-per-kg splits, margin comparisons, and boundary checks using **explicitly labelled hypothetical parameters**.
- **Level 3 (`L3` Institutional & Ecosystem Design — ~25%):** Governance contracts, quality assurance SOPs, revolving working capital, backhaul coordination, and multi-stakeholder trust mechanisms.

### 2.5 Axis 5 — Business Scale & Economic Vulnerability Spectrum
Every archetype varies across micro-subsistence enterprises (Rs 8,000 working capital, 2 workers, no electricity backup), emerging smallholder collectives (10–25 members), established Gram Panchayat kiranas/SHGs (Rs 1L–3L monthly turnover), and taluk-level FPO hubs (50–100+ producers).

### 2.6 Axis 6 — Negative / Edge-Case Realism
At least **15%** of `L2`/`L3` prompts intentionally mirror real-world negative outcomes (e.g., cold-storage hold that *loses* money vs immediate sale, visi-cooler EMI that is *unprofitable*, truck-only beating motorcycle combination, or a bulk threshold trap requiring 1 extra unit) so the fine-tuned model learns **honest rejection of bad investments** rather than blindly affirming every business idea.

---

## 3. Factual & Safety Safeguards

### 3.1 Strict Non-Fabrication Rules
1. **No Invented Live Data:** Never invent current APMC mandi modal prices, MSP notifications, diesel/electricity tariffs, or bank interest rates as real-world quotes. Every numerical price/rate in a synthetic scenario MUST be introduced inside the prompt as a **scenario premise** or explicitly tagged in the completion/assumptions as an **illustrative example** (`"Assuming the scenario rate of ₹X..."` or `"Illustrative baseline example"`).
2. **No Invented Entities, Contacts, or URLs:** Never invent realistic NGO names, distributor names, FPO brand names, phone numbers, Aadhaar/UPI IDs, GST numbers, or web URLs (`http://...`, `.gov.in` guesswork). Reference only generic roles (`"a licensed district dealer"`, `"the taluk APMC yard"`) or verified high-level statutory frameworks without inventing unverified circular numbers.
3. **No Fake Case Studies or Imagery Claims:** Strictly forbid `"Example case XXXX"`, `"Case Reference NNNN"`, `"in the photo provided"`, or citing fabricated academic/KVK trial statistics.
4. **Honest Handling of Missing Information:** When a scenario omits a required measurement (e.g., no moisture meter or missing buyer grade sheet), the assistant MUST explicitly acknowledge the uncertainty and prescribe safe observation/segregation steps rather than inventing sensor readings.

### 3.2 Chemical, Agrochemical & Regulatory Safety Boundaries
- **Zero Chemical Pesticide / Fumigant Application Advice:** Generated synthetic data MUST NEVER recommend, dose, or instruct application of chemical pesticides, insecticides, fungicides, herbicides, rodenticides, plant growth regulators (`Ethrel`/`ethephon`), or grain fumigants (`Aluminium Phosphide`, `Celphos`, `Quickphos`, `Methyl Bromide`, `Zinc Phosphide`, `Malathion`, `DDVP`/`Dichlorvos`, `Chlorpyrifos`, `Monocrotophos`, `Endosulfan`, `Phorate`).
- **Non-Chemical Post-Harvest Only:** Storage preservation guidance is restricted strictly to moisture reduction (solar tarpaulin drying), hermetic multi-layer bags, clean elevated dunnage, passive wall-buffer ventilation, FIFO zoning, physical sorting, and non-toxic traditional repellents (dried neem leaves) where benign.
- **Food & Child Safety:** No chemical food preservatives, artificial ripening agents (`calcium carbide`), or toxic craft paints/glazes.
- **No Unverified Legal/Medical/Tax Directives:** No binding legal advice, GST filing rate tables asserted as current statute, or veterinary drug prescriptions.

### 3.3 Factual Reasoning Summaries (`reasoning_trace`)
- Never generate private simulated chain-of-thought (`"Hmm, let me think..."`, `<think>` tags, or internal monologue).
- Every synthetic `reasoning_trace` MUST be a concise, structured **Factual Reasoning Summary** (60–150 words) explicitly prefixed with `[Factual Reasoning Summary | Synthetic V2]` stating:
  1. Target use-case & rural operational constraint identified
  2. Verified decision variables / arithmetic logic applied (distinguishing prompt-given values from illustrative assumptions)
  3. Safety & localization boundary honored

---

## 4. Dataset Schema & Provenance Preservation

All generated Phase 3 records preserve the exact **5-column core training schema** established in [gramasetu_rural_commerce (augmented) (1).csv](file:///c:/Users/LIKITHA/OneDrive/Desktop/GramaSetu-AI/gramasetu_rural_commerce%20(augmented)%20(1).csv) while adding non-destructive provenance fields matching [v2_phase1_cleaned.csv](file:///c:/Users/LIKITHA/OneDrive/Desktop/GramaSetu-AI/gramasetu_v2/v2_phase1_cleaned.csv) plus a companion manifest (`v2_phase3_synthetic_manifest.csv`):

### 4.1 Core Schema Columns (Preserved 1:1)
1. `original_prompt`: Realistic base rural user prompt / scenario statement (concise natural query — never `"N/A"` if generated freshly, or aligned cleanly to base user turn).
2. `original_completion`: Concise direct summary answer or `""` when only enhanced full-instruction pair is generated *(standardized rule: populate concise actionable summary or mirror clean baseline convention without fabricating fake V1 provenance; exact convention logged in manifest)*.
3. `enhanced_prompt`: Complete, self-contained contextualized rural Karnataka prompt including operational constraints and decision criteria.
4. `enhanced_completion`: Structured, actionable, math-verified, assumption-labelled assistant response.
5. `reasoning_trace`: Structured `[Factual Reasoning Summary | Synthetic V2]` trace (non-CoT).

### 4.2 Separate Provenance & Companion Manifest Fields
Every synthetic record carries explicit non-destructive metadata in separate columns (`v2_phase3_synthetic_generated.csv`) AND in a companion manifest (`v2_phase3_synthetic_manifest.csv`):
- `synthetic_record_id` (e.g., `GS-V2-P3-0001` through `GS-V2-P3-1492`)
- `is_synthetic` (always `TRUE`)
- `v2_provenance` (`synthetic_v2_phase3`)
- `batch_id` (e.g., `BATCH_3B1_PILOT_100` .. `BATCH_3B6_FINAL`)
- `archetype_id` (foreign key to [v2_phase3_scenario_matrix.csv](file:///c:/Users/LIKITHA/OneDrive/Desktop/GramaSetu-AI/gramasetu_v2/v2_phase3_scenario_matrix.csv))
- `use_case_id` & `use_case_name`
- `karnataka_division` & `target_district`
- `complexity_tier` (`L1 Operational Triage` | `L2 Quantitative` | `L3 Institutional/Workflow`)
- `prompt_style`
- `illustrative_assumptions` (explicit list of any illustrative numbers/rates introduced)
- `factual_and_safety_status` (`GATE_PASSED` / `REJECTED_REGENERATE`)
- `generation_timestamp`

When merging into the final 2,000-record V2 training JSONL/CSV (only after Phase 3 approval), training extractors read strictly `(enhanced_prompt, enhanced_completion, reasoning_trace)` while retaining `v2_provenance` and `is_synthetic` for auditability.
