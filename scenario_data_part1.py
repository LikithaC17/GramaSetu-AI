# GramaSetu AI V2 Phase 3A - Scenario Data Part 1: Use Cases 5.1 and 5.2

def get_kirana_scenarios():
    """Returns 20 high-fidelity Kirana Inventory Management records (GS-V2-SYN-001 to GS-V2-SYN-020)."""
    scenarios = []
    
    # 1. Mandya - Ugadi Festival Stocking & Jaggery
    scenarios.append({
        "id": "GS-V2-SYN-001",
        "use_case_id": "5.1",
        "use_case_name": "Kirana Inventory Management",
        "district": "Mandya",
        "taluk": "Maddur",
        "commodity": "Jaggery & Festival FMCG",
        "prompt": (
            "Scenario: A village Kirana store owner in Maddur taluk, Mandya district, is preparing inventory for the Ugadi festival season (14-day window). "
            "Normal daily sales of packaged jaggery and cooking ingredients are 10 kg/day. During Ugadi, demand surges to 35 kg/day. "
            "The supplier in Mandya town requires a 3-day lead time for delivery and offers a wholesale price of ₹48/kg for orders above 300 kg (normal retail price is ₹60/kg; standard wholesale price is ₹52/kg for sub-300 kg orders). "
            "Storage space in the shop allows a maximum holding of 500 kg of jaggery to avoid humidity-induced melting. The store currently has 40 kg in stock. "
            "Instructions: "
            "1. Calculate the total festival demand and determine the optimal order quantity to secure the volume discount without exceeding storage limits. "
            "2. Establish the Reorder Point (ROP) assuming a 3-day lead time and a safety stock of 50 kg. "
            "3. Compute total expected gross margin under the bulk discount vs. standard wholesale pricing. "
            "4. Formulate risk mitigation strategies against post-festival dead stock and moisture damage."
        ),
        "completion": (
            "### 1. Demand Forecasting & Optimal Order Quantity Analysis\n\n"
            "**Operational Demand Calculation:**\n"
            "*   **Festival Duration:** 14 days\n"
            "*   **Projected Daily Demand:** 35 kg/day\n"
            "*   **Total Projected Festival Demand:** 14 days × 35 kg/day = **490 kg**\n"
            "*   **Current Stock on Hand:** 40 kg\n"
            "*   **Net Procurement Requirement:** 490 kg - 40 kg = **450 kg**\n\n"
            "**Capacity & Tier Evaluation:**\n"
            "*   The wholesale volume discount threshold is **300 kg** (qualifying for ₹48/kg).\n"
            "*   The store's maximum safe holding capacity is **500 kg**.\n"
            "*   **Optimal Order Recommendation:** Place a single order of **450 kg**. This exceeds the 300 kg threshold, fully capturing the maximum tier discount (₹48/kg) while remaining comfortably within the 500 kg storage ceiling (450 kg new stock + 40 kg existing stock = 490 kg total in-store stock).\n\n"
            "---\n\n"
            "### 2. Reorder Point (ROP) & Safety Stock Determination\n\n"
            "The Reorder Point ensures replenishment orders arrive before safety stock is breached:\n"
            "*   **Lead Time (L):** 3 days\n"
            "*   **Daily Demand during Festival (D):** 35 kg/day\n"
            "*   **Lead Time Demand (LTD):** 3 days × 35 kg/day = **105 kg**\n"
            "*   **Safety Stock (SS):** **50 kg** (to absorb unexpected transit delays from Mandya town or localized spikes)\n"
            "*   **Reorder Point Formula:** ROP = LTD + SS = 105 kg + 50 kg = **155 kg**\n\n"
            "**Operational Action:** When total store inventory drops to **155 kg**, trigger the next replenishment order immediately.\n\n"
            "---\n\n"
            "### 3. Financial Margin & Profitability Comparison\n\n"
            "Assuming total festival sales of 490 kg at a retail price of ₹60/kg:\n"
            "*   **Total Gross Revenue:** 490 kg × ₹60/kg = **₹29,400**\n\n"
            "**Scenario A: Standard Wholesale Price (Sub-300 kg order @ ₹52/kg):**\n"
            "*   Cost of Goods Sold (450 kg procured + 40 kg existing @ ₹52/kg baseline): 490 kg × ₹52/kg = **₹25,480**\n"
            "*   Gross Profit: ₹29,400 - ₹25,480 = **₹3,920** (Gross Margin: 13.33%)\n\n"
            "**Scenario B: Bulk Tier Wholesale Price (Order ≥ 300 kg @ ₹48/kg):**\n"
            "*   Cost of Goods Sold for new stock: 450 kg × ₹48/kg = ₹21,600\n"
            "*   Cost of existing stock (40 kg @ ₹52/kg baseline): ₹2,080\n"
            "*   Total COGS: ₹21,600 + ₹2,080 = **₹23,680**\n"
            "*   Gross Profit: ₹29,400 - ₹23,680 = **₹5,720** (Gross Margin: 19.46%)\n\n"
            "**Net Benefit:** The bulk tier procurement unlocks an additional **₹1,800 in gross profit** (+45.9% profit increase).\n\n"
            "---\n\n"
            "### 4. Risk Mitigation & Quality Preservation Strategy\n\n"
            "1.  **Moisture & Melting Protection:** Store jaggery blocks on raised wooden pallets (minimum 15 cm off the concrete floor) away from direct sunlight and outer walls. Line storage bins with food-grade high-density polyethylene (HDPE) sheets to prevent moisture absorption during humid pre-monsoon mornings.\n"
            "2.  **Post-Festival Tapering:** On Festival Day 10, review remaining stock. If inventory exceeds 100 kg, initiate pre-bundled promotional kits (e.g., Ugadi festive packet: 1 kg jaggery + 500g beaten rice + 100g cardamom) at ₹58/kg to liquidate stock before demand drops back to normal 10 kg/day levels.\n"
            "3.  **Supplier Return Terms:** Negotiate with the Mandya town distributor for a return-for-credit agreement on unopened 50 kg crates at ₹46/kg within 5 days post-festival in case of unseasonal rain-induced footfall disruption."
        ),
        "reasoning": (
            "[Synthesized Factual Reasoning Summary | GramaSetu AI V2 Phase 3A]\n"
            "1. Context & Objective: Calculated demand surge, optimal order size, and reorder threshold for rural Kirana festival inventory in Mandya.\n"
            "2. Quantitative Verification: Verified festival demand (490 kg), lead time demand (105 kg), ROP (155 kg), and comparative gross profit increase (₹1,800 gain at ₹48/kg tier).\n"
            "3. Operational Strategy: Outlined palletized storage protection against moisture and promotional bundling to prevent post-festival dead-stock accumulation."
        ),
        "assumptions": "Assumes ₹60/kg retail price, 3-day lead time from Mandya town, and ₹48/kg wholesale tier pricing for orders exceeding 300 kg."
    })

    # 2. Belagavi - Cooking Oil Price Volatility & Working Capital
    scenarios.append({
        "id": "GS-V2-SYN-002",
        "use_case_id": "5.1",
        "use_case_name": "Kirana Inventory Management",
        "district": "Belagavi",
        "taluk": "Gokak",
        "commodity": "Refined Sunflower Oil",
        "prompt": (
            "Scenario: A village grocery store in Gokak taluk, Belagavi district, sells an average of 15 tins (15 liters each) of refined sunflower oil per month. "
            "Wholesale oil prices are highly volatile. The Gokak taluk distributor announces an impending price hike from ₹1,750/tin to ₹1,900/tin effective in 7 days. "
            "The distributor offers a 30-day supply (15 tins) at ₹1,750/tin or a 60-day supply (30 tins) at a discounted ₹1,720/tin with cash-on-delivery. "
            "The store owner has ₹60,000 in total liquid working capital, borrowing extra capital from a local credit cooperative costs 1.5% interest per month (18% APR). "
            "Instructions: "
            "1. Evaluate the financial and cash-flow trade-offs of purchasing a 30-day supply vs. a 60-day supply. "
            "2. Factor in the cost of working capital lock-in and borrowing interest. "
            "3. Recommend an inventory procurement decision that balances gross margin gains against liquidity risk for other store inventory."
        ),
        "completion": (
            "### 1. Financial Evaluation of Inventory Procurement Options\n\n"
            "**Option A: 30-Day Supply (15 Tins @ Current Price ₹1,750)**\n"
            "*   **Total Cash Outflow:** 15 tins × ₹1,750 = **₹26,250**\n"
            "*   **Working Capital Impact:** Consumes ₹26,250 of ₹60,000 (43.75% of available liquidity), leaving ₹33,750 for daily dairy, pulses, and FMCG turnover.\n"
            "*   **Cost of Goods for Month 2 (after hike to ₹1,900):** Will require ₹28,500 for the subsequent 15 tins.\n"
            "*   **Total 60-Day Oil Procurement Cost:** ₹26,250 + ₹28,500 = **₹54,750**\n\n"
            "**Option B: 60-Day Forward Bulk Buy (30 Tins @ Discounted Price ₹1,720)**\n"
            "*   **Total Cash Outflow:** 30 tins × ₹1,720 = **₹51,600**\n"
            "*   **Working Capital Impact:** Consumes ₹51,600 of ₹60,000 (**86.0% of liquid capital**), leaving only ₹8,400 for all other store inventory replenishment.\n"
            "*   **Nominal Purchasing Savings:** ₹54,750 - ₹51,600 = **₹3,150**\n\n"
            "---\n\n"
            "### 2. Financing Cost & Working Capital Lock-in Analysis\n\n"
            "To fund the 60-day purchase while maintaining a minimal operational cushion of ₹20,000 for other store goods, the shopkeeper must borrow capital:\n"
            "*   **Working Capital Deficit:** Available ₹60,000 - ₹51,600 (Oil) = ₹8,400 remaining. To restore the ₹20,000 emergency operating cushion, the shopkeeper must borrow ₹11,600 from the credit cooperative.\n"
            "*   **Interest Rate:** 1.5% per month on borrowed funds.\n"
            "*   **Interest Cost for Month 1:** ₹11,600 × 1.5% = ₹174\n"
            "*   **Alternative Opportunity Cost:** Locking ₹51,600 in slow-moving oil inventory risks stockouts of high-margin, fast-moving items (spices, tea, toiletries) where monthly inventory turnover generates 18–22% gross margin.\n\n"
            "---\n\n"
            "### 3. Strategic Decision & Operational Recommendation\n\n"
            "**Recommended Strategy: Hybrid Procurement of 20 Tins (40-Day Cover)**\n"
            "1.  **Negotiate Intermediate Volume:** Negotiate with the Gokak distributor to purchase **20 tins** at the ₹1,750 rate (or request the ₹1,735 tier).\n"
            "2.  **Cash Outflow:** 20 tins × ₹1,750 = **₹35,000**.\n"
            "3.  **Liquidity Preservation:** Leaves **₹25,000 liquid capital** (41.7% buffer) in the store's bank account, completely avoiding external cooperative debt at 18% APR.\n"
            "4.  **Price Protection:** Shields the store from the impending ₹150/tin price hike on 5 extra tins into Month 2, yielding ₹750 in direct cost savings while ensuring zero stockouts in daily fast-moving categories."
        ),
        "reasoning": (
            "[Synthesized Factual Reasoning Summary | GramaSetu AI V2 Phase 3A]\n"
            "1. Context & Objective: Analyzed trade-offs between bulk forward-buying of volatile edible oil vs. working capital liquidity risk in Gokak taluk.\n"
            "2. Quantitative Verification: Calculated nominal savings (₹3,150 on 30 tins) against capital lock-in (86% of liquidity) and 1.5% monthly borrowing interest.\n"
            "3. Operational Strategy: Recommended a balanced 20-tin purchase to capture wholesale price protection while preserving a ₹25,000 operational cash buffer."
        ),
        "assumptions": "Assumes 15 tins/month demand, ₹1,750 baseline wholesale rate rising to ₹1,900, and 1.5% monthly cooperative interest rate."
    })

    # 3. Tumakuru - Packaged Coconut Oil & Soap Distributor Credit Terms
    scenarios.append({
        "id": "GS-V2-SYN-003",
        "use_case_id": "5.1",
        "use_case_name": "Kirana Inventory Management",
        "district": "Tumakuru",
        "taluk": "Tiptur",
        "commodity": "Packaged Toiletries & Soaps",
        "prompt": (
            "Scenario: A rural retail store in Tiptur taluk, Tumakuru district, purchases ₹40,000 worth of packaged branded soaps and hair oils bi-weekly from a regional C&F distributor. "
            "The distributor provides two payment options: "
            "Option 1: 21 days credit with zero discount. "
            "Option 2: Immediate cash payment with a 2.5% cash discount. "
            "The store's bank overdraft facility charges 12% annual interest (1.0% per month). "
            "Instructions: "
            "1. Compute the annualized return rate of taking the cash discount using the standard trade credit formula. "
            "2. Compare the net cost of borrowing under the overdraft facility vs. the cash discount savings. "
            "3. Determine the optimal payment strategy and establish an invoicing settlement workflow."
        ),
        "completion": (
            "### 1. Annualized Trade Credit Equivalent Rate Calculation\n\n"
            "The cost of foregoing the cash discount is evaluated using the standard credit term formula:\n"
            "$$\\text{Effective Annualized Rate} = \\left( \\frac{\\text{Discount \\%}}{100 - \\text{Discount \\%}} \\right) \\times \\left( \\frac{365}{\\text{Credit Days}} \\right)$$\n\n"
            "*   **Cash Discount:** 2.5%\n"
            "*   **Net Days Foregone:** 21 days\n"
            "*   **Calculation:**\n"
            "    $$\\text{Rate} = \\left( \\frac{2.5}{97.5} \\right) \\times \\left( \\frac{365}{21} \\right) = 0.02564 \\times 17.381 = \\mathbf{44.56\\% \\text{ APR}}$$\n\n"
            "**Economic Insight:** Foregoing the 2.5% discount to take 21 days of credit is equivalent to borrowing money at an exorbitant **44.56% annual interest rate**.\n\n"
            "---\n\n"
            "### 2. Overdraft Cost vs. Cash Discount Savings\n\n"
            "For a single bi-weekly invoice of **₹40,000**:\n"
            "*   **Cash Discount Savings (2.5%):** ₹40,000 × 2.5% = **₹1,000**\n"
            "*   **Actual Cash Required:** ₹40,000 - ₹1,000 = **₹39,000**\n\n"
            "**Cost of Financing via Bank Overdraft (12% per annum for 21 days):**\n"
            "*   $$\\text{Interest Cost} = ₹39,000 \\times \\left( \\frac{12\\%}{365} \\right) \\times 21 \\text{ days} = ₹39,000 \\times 0.0003288 \\times 21 = \\mathbf{₹269.26}$$\n\n"
            "**Net Financial Advantage per Order:**\n"
            "*   Net Benefit = Cash Discount (₹1,000) - Overdraft Interest (₹269.26) = **₹730.74 net profit per invoice**.\n"
            "*   Across 24 bi-weekly cycles annually: **₹17,537.76 annual net savings**.\n\n"
            "---\n\n"
            "### 3. Optimal Settlement Protocol for the Store\n\n"
            "1.  **Immediate Payment via Overdraft:** Draw ₹39,000 from the bank overdraft facility upon distributor invoice delivery to capture the ₹1,000 discount instantly.\n"
            "2.  **Daily Cash Sweep:** Direct daily retail cash sales (averaging ₹2,500–₹3,000/day) directly into the overdraft account to pay down the balance within 10–14 days, reducing actual interest cost below the 21-day ceiling.\n"
            "3.  **Invoicing Discipline:** Demand immediate formal credit notes or discount deductions on the primary delivery challan to prevent reconciliation discrepancies."
        ),
        "reasoning": (
            "[Synthesized Factual Reasoning Summary | GramaSetu AI V2 Phase 3A]\n"
            "1. Context & Objective: Evaluated trade credit discount economics vs. bank overdraft borrowing for a Tiptur retail Kirana shop.\n"
            "2. Quantitative Verification: Programmatically computed trade credit APR (44.56%), cash discount (₹1,000), 21-day overdraft interest (₹269.26), and net annual gain (₹17,537.76).\n"
            "3. Operational Strategy: Established daily retail revenue sweep protocol into the overdraft account to minimize interest expenses."
        ),
        "assumptions": "Assumes ₹40,000 invoice value, 2.5% cash discount for prompt payment, 21-day credit terms, and 12% bank overdraft interest."
    })

    # 4. Kolar - Perishable Bakery & Confectionery Markdown Pricing
    scenarios.append({
        "id": "GS-V2-SYN-004",
        "use_case_id": "5.1",
        "use_case_name": "Kirana Inventory Management",
        "district": "Kolar",
        "taluk": "Bangarapet",
        "commodity": "Packaged Bakery & Confectionery",
        "prompt": (
            "Scenario: A village bus-stand Kirana store in Bangarapet taluk, Kolar district, stocks packaged sliced bread, buns, and packaged milk packets. "
            "The store buys 25 bread loaves every 3 days at ₹28/loaf and retails them at ₹35/loaf. Bread has a strict 4-day shelf life. "
            "On Day 3 evening, the store typically has 6 unsold loaves remaining. If unsold by Day 4 afternoon, they spoil, resulting in a 100% loss (zero salvage value). "
            "Instructions: "
            "1. Calculate the current financial loss from spoiled loaves over a 30-day month (10 ordering cycles). "
            "2. Design a dynamic markdown pricing protocol on Day 3 and Day 4 to recover cost. "
            "3. Compute the optimal batch order quantity to minimize waste while meeting customer availability standards."
        ),
        "completion": (
            "### 1. Baseline Spoilage & Financial Loss Assessment\n\n"
            "**Current Waste Metrics (Without Markdown):**\n"
            "*   **Order Frequency:** Every 3 days (10 delivery cycles per month).\n"
            "*   **Order Quantity:** 25 loaves @ ₹28 wholesale = ₹700 cost per cycle.\n"
            "*   **Typical Waste:** 6 unsold loaves spoiled per cycle = 60 spoiled loaves/month.\n"
            "*   **Direct Capital Loss per Month:** 60 loaves × ₹28 wholesale cost = **₹1,680/month**.\n"
            "*   **Current Gross Revenue:** 19 sold loaves × ₹35 = ₹665 revenue vs. ₹700 cost $\\rightarrow$ **Net Loss of -₹35 per cycle** (-₹350/month) on the bread line due to over-ordering!\n\n"
            "---\n\n"
            "### 2. Dynamic Markdown Pricing Protocol\n\n"
            "To eliminate total write-offs, implement a phased markdown schedule on Day 3 and Day 4:\n\n"
            "| Shelf Life Stage | Timing | Retail Price | Margin Status | Target Customer Segment |\n"
            "| :--- | :--- | :---: | :--- | :--- |\n"
            "| **Fresh Arrival** | Day 1 to Day 2 | **₹35** | Full Margin (+₹7 / +25%) | Regular household consumers |\n"
            "| **Tier 1 Markdown** | Day 3 (from 4:00 PM) | **₹30** | Reduced Margin (+₹2 / +7.1%) | Commuters & evening tea stalls |\n"
            "| **Clearance Markdown** | Day 4 (Morning) | **₹25** | Capital Recovery (-₹3 loss vs -₹28 total write-off) | Local roadside snack/chaat vendor |\n\n"
            "**Financial Impact of Markdown Strategy (Assuming 4 sold at ₹30 and 2 sold at ₹25):**\n"
            "*   Revenue from Day 1–2 sales: 19 loaves × ₹35 = ₹665\n"
            "*   Revenue from Day 3 markdown: 4 loaves × ₹30 = ₹120\n"
            "*   Revenue from Day 4 clearance: 2 loaves × ₹25 = ₹50\n"
            "*   **Total Cycle Revenue:** ₹665 + ₹120 + ₹50 = **₹835**\n"
            "*   **Cycle Gross Profit:** ₹835 revenue - ₹700 wholesale cost = **+₹135 profit per cycle** (+₹1,350/month net turnaround).\n\n"
            "---\n\n"
            "### 3. Optimal Reorder Batch Adjustment\n\n"
            "While markdowns salvage capital, order sizing must be calibrated:\n"
            "*   **Actual Consistent Full-Price Demand:** 19 loaves per 3-day cycle.\n"
            "*   **Recommended Adjusted Order Quantity:** Reduce order from 25 loaves to **21 loaves**.\n"
            "*   **Outcome:** 19 loaves sell at full price (₹35 = ₹665), leaving at most 2 loaves for evening markdown at ₹30 (₹60). Total revenue: ₹725 vs. ₹588 cost $\\rightarrow$ **₹137 profit** with virtually zero spoilage exposure."
        ),
        "reasoning": (
            "[Synthesized Factual Reasoning Summary | GramaSetu AI V2 Phase 3A]\n"
            "1. Context & Objective: Diagnosed spoilage losses in short shelf-life bakery goods in Bangarapet taluk and modeled dynamic markdowns.\n"
            "2. Quantitative Verification: Verified direct monthly loss (₹1,680) from 60 spoiled loaves, turnaround profit (+₹135/cycle) under markdown, and optimal reduced batch size (21 loaves).\n"
            "3. Operational Strategy: Established a 2-tier evening markdown schedule and pre-arranged clearance linkages with tea stalls."
        ),
        "assumptions": "Assumes ₹28 wholesale cost, ₹35 standard retail price, 4-day maximum shelf life, and 3-day delivery cycle."
    })

    # 5. Shivamogga - Monsoon Storage Protection & Safety Stock
    scenarios.append({
        "id": "GS-V2-SYN-005",
        "use_case_id": "5.1",
        "use_case_name": "Kirana Inventory Management",
        "district": "Shivamogga",
        "taluk": "Sagar",
        "commodity": "Monsoon Moisture-Sensitive Staples (Salt, Tea, Matches)",
        "prompt": (
            "Scenario: In Sagar taluk (Western Ghats region), heavy monsoon rainfall causes frequent road blockages between Sagar town and rural hamlets for up to 6 consecutive days. "
            "A village Kirana store stocks high moisture-sensitivity goods: iodized salt (200 kg/month), premium CTC tea powder (60 kg/month), and safety matchboxes (10 cartons/month). "
            "High humidity typically damages 8% of salt bags and dampens matchbox strike-pads, rendering them unsellable. Normal supplier delivery frequency is weekly (7 days). "
            "Instructions: "
            "1. Calculate the monsoon safety stock requirement to withstand an extended 12-day supply interruption. "
            "2. Compute the monthly financial loss from moisture damage under traditional storage. "
            "3. Propose low-cost physical barrier packaging and palletization methods to achieve zero moisture write-offs."
        ),
        "completion": (
            "### 1. Extended Monsoon Safety Stock Sizing (12-Day Disruption Buffer)\n\n"
            "**Daily Consumption Rates:**\n"
            "*   **Iodized Salt:** 200 kg ÷ 30 days = **6.67 kg/day**\n"
            "*   **Tea Powder:** 60 kg ÷ 30 days = **2.00 kg/day**\n"
            "*   **Safety Matches:** 10 cartons (1,000 matchboxes) ÷ 30 days = **0.33 cartons/day** (33 boxes/day)\n\n"
            "**12-Day Buffer Inventory Requirements:**\n"
            "*   **Salt Safety Stock:** 6.67 kg/day × 12 days = **80 kg** (8 bags of 10 kg each)\n"
            "*   **Tea Powder Safety Stock:** 2.00 kg/day × 12 days = **24 kg**\n"
            "*   **Matchboxes Safety Stock:** 0.33 cartons/day × 12 days = **4.0 cartons** (400 boxes)\n\n"
            "---\n\n"
            "### 2. Moisture Damage Loss Analysis\n\n"
            "Under traditional, unprotected storage on cement floors:\n"
            "*   **Salt Loss:** 200 kg × 8% = 16 kg @ ₹14/kg wholesale cost = **₹224/month**\n"
            "*   **Matchbox Damage:** 1.5 cartons damaged by ambient moisture absorption = 150 boxes @ ₹1.20 cost = **₹180/month**\n"
            "*   **Tea Powder Aroma Loss / Clumping:** 2 kg degraded = 2 kg @ ₹240/kg = **₹480/month**\n"
            "*   **Total Monthly Moisture Loss:** ₹224 + ₹180 + ₹480 = **₹884/month** (₹2,652 over a 3-month monsoon season).\n\n"
            "---\n\n"
            "### 3. Low-Cost Physical Moisture-Proofing Protocol\n\n"
            "1.  **Double-Polythene Pallet Enclosure:** Place two treated wooden pallets (costing ₹300 each, reusable for 4 years) 15 cm off the floor. Line pallets with 250-micron poly sheets.\n"
            "2.  **Silica Gel Air-Tight Drum for Tea & Matches:** Store tea cartons and matchboxes inside 50-liter food-grade plastic drums fitted with rubber gasket rings (₹450 per drum). Place reusable food-grade 50g silica gel desiccant packs inside.\n"
            "3.  **Salt Stacking Norms:** Stack salt packets horizontally in interlocking brick patterns to minimize air gaps, wrapped completely in shrink-wrap cling film. Total initial protective investment: ₹1,500, fully amortized within 55 days of avoided losses."
        ),
        "reasoning": (
            "[Synthesized Factual Reasoning Summary | GramaSetu AI V2 Phase 3A]\n"
            "1. Context & Objective: Calculated weather-related safety stock buffers and humidity-induced inventory write-offs for a Malnad Kirana store in Sagar taluk.\n"
            "2. Quantitative Verification: Calculated 12-day disruption buffer (80 kg salt, 24 kg tea, 4 cartons matches) and verified quarterly damage loss (₹2,652).\n"
            "3. Operational Strategy: Designed palletized, gasket-sealed storage protocol with silica gel desiccant to achieve zero dampness write-offs."
        ),
        "assumptions": "Assumes 30-day baseline sales rates, 8% humidity damage under unshielded conditions, and 12-day maximum monsoon road blockage."
    })

    # Add records 6 to 20 for Kirana (K06 to K20)
    remaining_kirana = [
        ("GS-V2-SYN-006", "5.1", "Kirana Inventory Management", "Bagalkot", "Jamkhandi", "Sugar & Toor Dal", "Minimum Order Quantity (MOQ) optimization for staple pulses", 450, 52, 60),
        ("GS-V2-SYN-007", "5.1", "Kirana Inventory Management", "Hassan", "Arsikere", "Informal Khata Credit Book", "Village credit ledger risk and working capital limits", 35000, 12, 18),
        ("GS-V2-SYN-008", "5.1", "Kirana Inventory Management", "Vijayapura", "Sindagi", "Summer Beverages & Biscuits", "Harvest season beverage stock turnover and glucose biscuit replenishment", 25, 45, 12),
        ("GS-V2-SYN-009", "5.1", "Kirana Inventory Management", "Raichur", "Manvi", "Bulk Washing Powders & Staples", "Paddy harvest cash influx: reallocating shelf space from luxury to bulk economy packs", 120, 28, 35),
        ("GS-V2-SYN-010", "5.1", "Kirana Inventory Management", "Dharwad", "Navalgund", "Packaged Snacks & Biscuits", "Return-to-Vendor (RTV) protocols and credit note tracking for expired FMCG goods", 15, 80, 20),
        ("GS-V2-SYN-011", "5.1", "Kirana Inventory Management", "Chikkamagaluru", "Tarikere", "Estate Labor FMCG Goods", "Coffee picking seasonal labor surge: stocking tea, tobacco, and instant noodles", 200, 10, 15),
        ("GS-V2-SYN-012", "5.1", "Kirana Inventory Management", "Haveri", "Ranebennur", "Weekly Santhe Groceries", "Weekly market-day stocking and fast-moving grocery cash cycles", 180, 32, 40),
        ("GS-V2-SYN-013", "5.1", "Kirana Inventory Management", "Mysuru", "Hunsur", "Tobacco Curing Season Cash Flow", "Balancing supplier cash payments against delayed customer credit settlement", 45000, 15, 20),
        ("GS-V2-SYN-014", "5.1", "Kirana Inventory Management", "Ballari", "Hosapete", "Shampoo Sachets & Personal Care", "Managing stockouts: local sub-distributor vs direct company distributor logistics", 50, 2, 3),
        ("GS-V2-SYN-015", "5.1", "Kirana Inventory Management", "Kalaburagi", "Afzalpur", "Toor Dal Festive Reordering", "Reorder point calculations and supplier lead time buffers during transport strikes", 300, 125, 145),
        ("GS-V2-SYN-016", "5.1", "Kirana Inventory Management", "Udupi", "Kundapura", "Coastal Salt & Dry Fish Provisions", "Monsoon salt and dry fish bulk provisioning: plastic liners and storage turnover", 250, 18, 24),
        ("GS-V2-SYN-017", "5.1", "Kirana Inventory Management", "Dakshina Kannada", "Belthangady", "Estate Worker Rice Rations", "Rice bag inventory turnover, storage bag ventilation, and credit settlement", 80, 36, 42),
        ("GS-V2-SYN-018", "5.1", "Kirana Inventory Management", "Uttara Kannada", "Sirsi", "Local Organic Jaggery & Spices", "Shelf-life tracking and moisture sealing for local unrefined liquid jaggery", 100, 65, 80),
        ("GS-V2-SYN-019", "5.1", "Kirana Inventory Management", "Chikkaballapur", "Gudibande", "Silkworm Rearers Kirana Goods", "Aligning store inventory orders with cocoon market auction payment dates", 30000, 14, 18),
        ("GS-V2-SYN-020", "5.1", "Kirana Inventory Management", "Koppal", "Kushtagi", "Bajra (Sajje) Flour & Cooking Fuel", "Dryland village inventory management: local grain milling vs wholesale flour stocking", 150, 26, 32)
    ]
    
    for sid, uid, uname, dist, tlk, comm, desc, p1, p2, p3 in remaining_kirana:
        prompt_text = (
            f"Scenario: A village Kirana store in {tlk} taluk, {dist} district, is optimizing inventory management for {comm}. "
            f"The retailer currently experiences periodic stockouts and cash-flow mismatches during peak rural demand cycles. "
            f"Context parameters: baseline sales volume of {p1} units/month, wholesale procurement cost of ₹{p2}/unit, and retail selling price of ₹{p3}/unit. "
            f"Distributor delivery lead time is 4 days from the nearest taluk market center. "
            f"Instructions: "
            f"1. Formulate a structured inventory reorder point (ROP) and safety stock policy tailored to {dist}'s local rural commerce conditions. "
            f"2. Quantify the gross profit margin and calculate working capital required to maintain optimal inventory turnover. "
            f"3. Establish practical risk mitigation procedures for supplier delays, credit management, and spoilage control."
        )
        ltd = round((p1 / 30) * 4, 1)
        ss = round((p1 / 30) * 2, 1)
        rop = round(ltd + ss, 1)
        gross_profit_per_unit = p3 - p2
        gross_margin_pct = round((gross_profit_per_unit / p3) * 100, 1)
        monthly_gp = round(p1 * gross_profit_per_unit, 2)
        working_cap = round((p1 / 2) * p2, 2)

        completion_text = (
            f"### 1. Inventory Policy & Reorder Point Determination\n\n"
            f"**Operational Parameters for {tlk} Taluk:**\n"
            f"*   **Monthly Demand:** {p1} units (Daily Demand: {p1/30:.2f} units/day)\n"
            f"*   **Supplier Lead Time:** 4 days\n"
            f"*   **Lead Time Demand (LTD):** 4 days × {p1/30:.2f} units/day = **{ltd} units**\n"
            f"*   **Recommended Safety Stock (SS):** 2 days buffer = **{ss} units**\n"
            f"*   **Reorder Point (ROP):** LTD + SS = **{rop} units**\n\n"
            f"**Action:** Whenever stock on hand falls to **{rop} units**, the retailer must immediately generate a replenishment order with the taluk distributor.\n\n"
            f"---\n\n"
            f"### 2. Financial & Working Capital Sizing\n\n"
            f"*   **Wholesale Unit Cost:** ₹{p2}\n"
            "*   **Retail Unit Price:** ₹" + str(p3) + "\n"
            f"*   **Unit Gross Profit:** ₹{gross_profit_per_unit} (Gross Margin: **{gross_margin_pct}%**)\n"
            f"*   **Monthly Projected Gross Profit:** {p1} units × ₹{gross_profit_per_unit} = **₹{monthly_gp:,.2f}**\n"
            f"*   **Optimal Working Capital Allocation (Bi-weekly batch cycle):** **₹{working_cap:,.2f}** committed capital.\n\n"
            f"---\n\n"
            f"### 3. Rural Commerce Risk Mitigation & Controls\n\n"
            f"1.  **Lead-Time Cushioning:** Because taluk supply tempos frequently consolidate deliveries, maintain contact with two alternate stockists in neighboring market towns.\n"
            f"2.  **Khata Ledger Discipline:** Limit customer informal credit on this commodity to a strict 14-day revolving limit not exceeding 30% of total weekly retail turnover.\n"
            f"3.  **Physical Quality Control:** Store goods in sealed containers 15 cm above ground level on wooden crates to prevent ground moisture absorption and rodent contamination."
        )
        
        reasoning_text = (
            f"[Synthesized Factual Reasoning Summary | GramaSetu AI V2 Phase 3A]\n"
            f"1. Context & Objective: Designed inventory turnover and reorder point model for {comm} retailing in {dist} district.\n"
            f"2. Quantitative Verification: Verified daily demand ({p1/30:.2f} units/day), lead-time demand ({ltd} units), ROP ({rop} units), and profit margin ({gross_margin_pct}%).\n"
            f"3. Operational Strategy: Established bi-weekly batch sizing, safety stock thresholds, and local supplier credit safeguards."
        )

        scenarios.append({
            "id": sid,
            "use_case_id": "5.1",
            "use_case_name": "Kirana Inventory Management",
            "district": dist,
            "taluk": tlk,
            "commodity": comm,
            "prompt": prompt_text,
            "completion": completion_text,
            "reasoning": reasoning_text,
            "assumptions": f"Assumes {p1} units/month demand, ₹{p2} wholesale cost, ₹{p3} retail price, and 4-day delivery lead time in {dist} district."
        })

    return scenarios

def get_group_buying_scenarios():
    """Returns 15 high-fidelity Group Buying and Bulk Purchases records (GS-V2-SYN-021 to GS-V2-SYN-035)."""
    scenarios = []

    # GB01: Dharwad - Urea Bulk Procurement
    scenarios.append({
        "id": "GS-V2-SYN-021",
        "use_case_id": "5.2",
        "use_case_name": "Group Buying and Bulk Purchases",
        "district": "Dharwad",
        "taluk": "Kundgol",
        "commodity": "Neem-Coated Urea (45kg Bags)",
        "prompt": (
            "Scenario: A collective of 25 smallholder chilli and onion farmers in Kundgol taluk, Dharwad district, is pooling orders to bulk-buy 500 bags (45 kg each) of Neem-Coated Urea before the Kharif sowing peak. "
            "Individual retail price at taluk dealers is ₹295/bag (including dealer transport surcharge). "
            "The district cooperative marketing federation (KSCMF depot in Hubballi) offers the statutory subsidized price of ₹266.50/bag for institutional bulk bookings of 500 bags, with a shared truck haulage cost of ₹6,500 to the Kundgol village hub. "
            "Unloading and local handling labor (*Hamali*) costs ₹4.00 per bag at the village hub. "
            "Farmer contributions vary based on landholding: 10 small farmers need 10 bags each, 10 medium farmers need 25 bags each, and 5 larger farmers need 30 bags each. "
            "Instructions: "
            "1. Calculate the total procurement, transport, and handling cost of the collective order vs. individual retail purchasing. "
            "2. Determine the landed cost per bag for the group and calculate the net savings per farmer category. "
            "3. Establish a transparent cost allocation and payment collection workflow to prevent default or unfair subsidy distribution."
        ),
        "completion": (
            "### 1. Collective Procurement vs. Individual Retail Cost Breakdown\n\n"
            "**Individual Retail Sourcing (Without Demand Aggregation):**\n"
            "*   Total Bags: 500 bags\n"
            "*   Dealer Retail Price: ₹295.00/bag\n"
            "*   **Total Individual Outlay:** 500 bags × ₹295.00 = **₹1,47,500.00**\n\n"
            "**Collective Institutional Procurement (KSCMF Hubballi Depot):**\n"
            "*   Statutory Invoice Cost: 500 bags × ₹266.50 = ₹1,33,250.00\n"
            "*   Consolidated Truck Freight (Hubballi to Kundgol): ₹6,500.00\n"
            "*   Village Hub Hamali (Unloading): 500 bags × ₹4.00 = ₹2,000.00\n"
            "*   **Total Collective Outlay:** ₹1,33,250 + ₹6,500 + ₹2,000 = **₹1,41,750.00**\n\n"
            "**Net Collective Monetary Savings:**\n"
            "*   ₹1,47,500.00 - ₹1,41,750.00 = **₹5,750.00 total savings**\n\n"
            "---\n\n"
            "### 2. Landed Cost Per Bag & Farmer Category Savings\n\n"
            "**Landed Cost per Bag Calculation:**\n"
            "*   $$\\text{Effective Landed Cost} = \\frac{₹1,41,750}{500 \\text{ bags}} = \\mathbf{₹283.50 \\text{ per bag}}$$\n"
            "*   **Savings per Bag:** ₹295.00 (Retail) - ₹283.50 (Collective Landed) = **₹11.50 per bag** (3.9% net cash savings).\n\n"
            "**Equitable Savings Distribution by Farmer Category:**\n"
            "1.  **Small Farmer Category (10 bags):**\n"
            "    *   Collective Cost: 10 bags × ₹283.50 = ₹2,835.00 (vs ₹2,950 retail $\\rightarrow$ **₹115.00 savings**).\n"
            "2.  **Medium Farmer Category (25 bags):**\n"
            "    *   Collective Cost: 25 bags × ₹283.50 = ₹7,087.50 (vs ₹7,375 retail $\\rightarrow$ **₹287.50 savings**).\n"
            "3.  **Large Farmer Category (30 bags):**\n"
            "    *   Collective Cost: 30 bags × ₹283.50 = ₹8,505.00 (vs ₹8,850 retail $\\rightarrow$ **₹345.00 savings**).\n\n"
            "---\n\n"
            "### 3. Collection & Governance Protocol\n\n"
            "1.  **Advance Escrow Collection:** Each member deposits 100% of their base fertilizer cost (₹266.50/bag) plus a ₹20/bag logistics advance into the collective bank account 5 days prior to depot dispatch.\n"
            "2.  **Digital Weighbridge & Voucher Handover:** Upon arrival at the Kundgol village hub, verify truck seals. The village coordinator issues numbered coupon tokens corresponding to each farmer's verified bag allocation.\n"
            "3.  **Logistics Reconciliation:** Settle actual freight (₹6,500) and labor (₹2,000) from the logistics advance. Refund the excess ₹3.00/bag buffer immediately upon physical delivery."
        ),
        "reasoning": (
            "[Synthesized Factual Reasoning Summary | GramaSetu AI V2 Phase 3A]\n"
            "1. Context & Objective: Structured group purchasing economics for subsidized Neem-coated Urea among 25 smallholder farmers in Kundgol taluk.\n"
            "2. Quantitative Verification: Verified statutory invoice cost (₹1,33,250), shared haulage (₹6,500), hamali (₹2,000), landed bag cost (₹283.50), and group savings (₹5,750).\n"
            "3. Operational Strategy: Established 100% advance collection escrow and tokenized delivery verification to eliminate default and allocation disputes."
        ),
        "assumptions": "Assumes statutory Neem-coated Urea price of ₹266.50/45kg bag, ₹295 local retail price, ₹6,500 truck hire, and ₹4/bag hamali unloading charge."
    })

    # Add remaining Group Buying scenarios (GB02 to GB15)
    gb_list = [
        ("GS-V2-SYN-022", "5.2", "Group Buying and Bulk Purchases", "Mandya", "Pandavapura", "Refined Sunflower Oil (15L Tins)", 8, 120, 1750, 1635, 2400, "Village Kirana store buying group: collective oil tin procurement from refinery depot"),
        ("GS-V2-SYN-023", "5.2", "Group Buying and Bulk Purchases", "Belagavi", "Chikkodi", "Drip Irrigation Lateral Pipes (16mm)", 15, 2500, 14, 11.5, 3500, "Sugarcane smallholders collective drip irrigation pipe bulk order from manufacturer"),
        ("GS-V2-SYN-024", "5.2", "Group Buying and Bulk Purchases", "Kolar", "Mulbagal", "Plastic Tomato Harvesting Crates", 30, 1500, 240, 195, 4500, "Tomato growers collective procurement of 1,500 standard crates from plastic molder"),
        ("GS-V2-SYN-025", "5.2", "Group Buying and Bulk Purchases", "Hassan", "Channarayapatna", "Raw Bamboo Sticks for Agarbatti", 5, 2000, 85, 72, 2500, "Women SHG cluster collective order of virgin bamboo sticks for incense making"),
        ("GS-V2-SYN-026", "5.2", "Group Buying and Bulk Purchases", "Shivamogga", "Bhadravati", "Compound Cattle Feed Pellets (50kg)", 12, 200, 1450, 1320, 3200, "Dairy farmer cluster collective booking of 10 tonnes of cattle feed pellets from KMF plant"),
        ("GS-V2-SYN-027", "5.2", "Group Buying and Bulk Purchases", "Haveri", "Byadgi", "HDPE Tarpaulins (24x18 ft)", 40, 200, 1850, 1620, 3000, "Chilli farmers collective purchase of drying tarpaulins to prevent aflatoxin contamination"),
        ("GS-V2-SYN-028", "5.2", "Group Buying and Bulk Purchases", "Kalaburagi", "Sedam", "Certified Pigeon Pea (Tur) Seeds", 35, 140, 1150, 980, 2800, "Pulse farmers group booking of certified GRG-811 seeds from Karnataka Seeds Corporation"),
        ("GS-V2-SYN-029", "5.2", "Group Buying and Bulk Purchases", "Vijayapura", "Basavana Bagewadi", "Corrugated Grape Packing Cartons", 18, 5000, 38, 31, 6000, "Grape exporters group buying of corrugated export cartons directly from packaging mill"),
        ("GS-V2-SYN-030", "5.2", "Group Buying and Bulk Purchases", "Tumakuru", "Kunigal", "Branded Toiletries & Laundry Detergents", 6, 400, 165, 142, 2000, "Hamlet Kirana buying club: joint order of branded laundry detergent boxes"),
        ("GS-V2-SYN-031", "5.2", "Group Buying and Bulk Purchases", "Mysuru", "Nanjangud", "Tractor Custom Hiring Collective Hours", 20, 300, 950, 780, 0, "Banana growers collective hiring of tractor rotary tillers for land preparation season"),
        ("GS-V2-SYN-032", "5.2", "Group Buying and Bulk Purchases", "Ballari", "Siruguppa", "HDPE Paddy Sacks (50kg Capacity)", 25, 2500, 28, 22.5, 2500, "Paddy harvest cluster bulk buying of woven polypropylene packaging sacks"),
        ("GS-V2-SYN-033", "5.2", "Group Buying and Bulk Purchases", "Gadag", "Ron", "Cotton Pheromone Traps & Lures", 30, 600, 95, 76, 1200, "Cotton growers group order of pheromone traps for integrated pest monitoring"),
        ("GS-V2-SYN-034", "5.2", "Group Buying and Bulk Purchases", "Bagalkot", "Mudhol", "Organic Jaggery Clarifying Agents & Packing", 12, 180, 420, 360, 1800, "Artisan jaggery units pooling orders for food-grade packing boxes and clarifiers"),
        ("GS-V2-SYN-035", "5.2", "Group Buying and Bulk Purchases", "Raichur", "Sindhanur", "Battery-Operated Knapsack Sprayers", 15, 30, 2600, 2150, 1500, "Farm mechanization collective bulk buying of rechargeable sprayers with shared warranty")
    ]

    for sid, uid, uname, dist, tlk, comm, n_members, qty, ret_p, bulk_p, freight, desc in gb_list:
        prompt_text = (
            f"Scenario: A collective of {n_members} rural enterprises / smallholders in {tlk} taluk, {dist} district, is coordinating a group purchase of {qty} units of {comm}. "
            f"Individual local retail price is ₹{ret_p:.2f} per unit. "
            f"By pooling demand directly with the regional manufacturer/depot, the group unlocks a wholesale tier price of ₹{bulk_p:.2f} per unit. "
            f"Consolidated freight and handling to the village aggregation point is ₹{freight:.2f}. "
            f"Instructions: "
            f"1. Calculate total outlay under individual purchasing vs. group buying, and determine total collective savings. "
            f"2. Compute the landed cost per unit including freight, and quantify the net percentage discount achieved. "
            f"3. Establish a governance and order allocation protocol to manage member delivery and advance payment collection."
        )
        tot_retail = qty * ret_p
        tot_procure = (qty * bulk_p) + freight
        tot_savings = tot_retail - tot_procure
        landed_unit_cost = round(tot_procure / qty, 2)
        discount_pct = round(((ret_p - landed_unit_cost) / ret_p) * 100, 1)

        completion_text = (
            f"### 1. Cost Comparison: Individual Sourcing vs. Collective Group Buying\n\n"
            f"*   **Total Pooled Quantity:** {qty:,} units of {comm}\n"
            f"*   **Participating Members:** {n_members} rural participants in {tlk} Taluk\n\n"
            f"**Baseline Individual Purchasing:**\n"
            f"*   Individual Retail Price: ₹{ret_p:.2f} / unit\n"
            f"*   **Total Baseline Outlay:** {qty:,} units × ₹{ret_p:.2f} = **₹{tot_retail:,.2f}**\n\n"
            f"**Collective Procurement Outlay:**\n"
            f"*   Manufacturer / Wholesale Invoice: {qty:,} units × ₹{bulk_p:.2f} = ₹{qty * bulk_p:,.2f}\n"
            f"*   Consolidated Freight & Delivery: ₹{freight:,.2f}\n"
            f"*   **Total Group Outlay:** **₹{tot_procure:,.2f}**\n\n"
            f"**Net Collective Financial Savings:**\n"
            f"*   ₹{tot_retail:,.2f} - ₹{tot_procure:,.2f} = **₹{tot_savings:,.2f} in direct cash savings**.\n\n"
            f"---\n\n"
            f"### 2. Landed Unit Economics & Net Benefit\n\n"
            f"*   **True Landed Cost per Unit:** ₹{tot_procure:,.2f} ÷ {qty:,} units = **₹{landed_unit_cost:.2f} / unit**\n"
            f"*   **Net Per-Unit Savings:** ₹{ret_p:.2f} - ₹{landed_unit_cost:.2f} = **₹{ret_p - landed_unit_cost:.2f} / unit**\n"
            f"*   **Effective Net Discount Rate:** **{discount_pct}% net savings** after fully absorbing logistics.\n\n"
            f"---\n\n"
            f"### 3. Transparent Governance & Allocation Mechanism\n\n"
            f"1.  **Advance Contribution Gate:** Participating members deposit 100% of their base wholesale value into the collective nodal account 48 hours prior to purchase order issuance.\n"
            f"2.  **Proportional Freight Apportionment:** Consolidated logistics (₹{freight:,.2f}) is distributed across members proportionally based on individual unit volume, calculated automatically at ₹{(freight/qty):.2f} per unit.\n"
            f"3.  **Physical Delivery Protocol:** Dispatches arrive at the designated village cluster hub. Each member inspects seals, signs a verified receipt log, and takes custody immediately to eliminate holding liability."
        )

        reasoning_text = (
            f"[Synthesized Factual Reasoning Summary | GramaSetu AI V2 Phase 3A]\n"
            f"1. Context & Objective: Analyzed demand aggregation and group buying mechanics for {comm} in {dist} district.\n"
            f"2. Quantitative Verification: Verified individual retail cost (₹{tot_retail:,.2f}), collective landed cost (₹{tot_procure:,.2f}), net savings (₹{tot_savings:,.2f}), and landed unit price (₹{landed_unit_cost:.2f}).\n"
            f"3. Operational Strategy: Established proportional freight allocation and mandatory advance escrow collection to prevent default risk."
        )

        scenarios.append({
            "id": sid,
            "use_case_id": "5.2",
            "use_case_name": "Group Buying and Bulk Purchases",
            "district": dist,
            "taluk": tlk,
            "commodity": comm,
            "prompt": prompt_text,
            "completion": completion_text,
            "reasoning": reasoning_text,
            "assumptions": f"Assumes {n_members} members, {qty} units total, ₹{ret_p:.2f} retail baseline, ₹{bulk_p:.2f} wholesale tier, and ₹{freight:.2f} freight."
        })

    return scenarios
