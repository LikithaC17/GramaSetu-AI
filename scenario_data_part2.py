# GramaSetu AI V2 Phase 3A - Scenario Data Part 2: Use Cases 5.3, 6.1, 7.1, 8.1, 8.2

def get_transportation_scenarios():
    """Returns 20 high-fidelity Affordable Transportation & Freight records (GS-V2-SYN-036 to GS-V2-SYN-055)."""
    scenarios = []

    # Detailed Transportation scenarios across Karnataka
    t_list = [
        ("GS-V2-SYN-036", "5.3", "Affordable Transportation and Freight", "Kolar", "Srinivaspur", "Tomato Crates to KR Market", 6, 160, 25, 4000, 35, "Consolidated 4-tonne truck vs individual auto-rickshaws for fresh tomato transit to Bengaluru"),
        ("GS-V2-SYN-037", "5.3", "Affordable Transportation and Freight", "Dharwad", "Navalgund", "Cotton Fabric Backhaul Return Trip", 1, 60, 50, 4500, 75, "Empty pickup truck return-load matching from Hubballi to Navalgund artisan cluster"),
        ("GS-V2-SYN-038", "5.3", "Affordable Transportation and Freight", "Belagavi", "Gokak", "Rural Milk-Run Multi-Village Route", 4, 180, 20, 3200, 28, "Scheduled 4-stop village milk-run collection for green vegetables to Gokak APMC yard"),
        ("GS-V2-SYN-039", "5.3", "Affordable Transportation and Freight", "Mysuru", "Nanjangud", "Shared Tata Ace Vegetable Dispatch", 12, 100, 10, 2200, 30, "Shared 1-tonne mini-truck freight allocation across 12 marginal vegetable farmers"),
        ("GS-V2-SYN-040", "5.3", "Affordable Transportation and Freight", "Tumakuru", "Tiptur", "Copra Bags Heavy Freight", 5, 250, 50, 6000, 35, "Copra freight optimization: volume vs weight capacity utilization in an 8-tonne truck"),
        ("GS-V2-SYN-041", "5.3", "Affordable Transportation and Freight", "Shivamogga", "Thirthahalli", "Arecanut Parcel Consolidation", 8, 80, 70, 3500, 60, "Consolidated tempo freight vs individual passenger bus parcel luggage rates to Mangaluru"),
        ("GS-V2-SYN-042", "5.3", "Affordable Transportation and Freight", "Hassan", "Sakleshpur", "Coffee Parchment Bag Haulage", 4, 120, 50, 4200, 45, "FPO collective coffee transport: moisture protection lining and negotiated ton-km rate"),
        ("GS-V2-SYN-043", "5.3", "Affordable Transportation and Freight", "Bagalkot", "Guledgudda", "Handloom Textile Parcel Aggregation", 25, 50, 20, 2500, 80, "Consolidating 50 textile parcels across 25 weavers into a bi-weekly shared dispatch"),
        ("GS-V2-SYN-044", "5.3", "Affordable Transportation and Freight", "Raichur", "Manvi", "Paddy Harvest Haulage Comparison", 3, 300, 75, 5500, 25, "Comparing tractor-trolley multi-trip haulage vs hired 6-wheel truck for bulk paddy transport"),
        ("GS-V2-SYN-045", "5.3", "Affordable Transportation and Freight", "Vijayapura", "Indi", "Pomegranate Fruit Box Transit", 10, 400, 12, 4800, 18, "Consolidated refrigerated transit cooling and crate cushioning for table pomegranates"),
        ("GS-V2-SYN-046", "5.3", "Affordable Transportation and Freight", "Haveri", "Byadgi", "Dry Red Chilli Low-Density Freight", 15, 150, 40, 5000, 45, "High-side body truck utilization for bulky, lightweight dry chilli bags to avoid volume penalty"),
        ("GS-V2-SYN-047", "5.3", "Affordable Transportation and Freight", "Mandya", "Maddur", "Sugarcane Stalk Transit Coordination", 5, 10, 1000, 3800, 450, "Time-critical morning cane haulage to prevent sucrose inversion and juice desiccation"),
        ("GS-V2-SYN-048", "5.3", "Affordable Transportation and Freight", "Ramanagara", "Channapatna", "Artisan Wooden Toy Export Cargo", 8, 40, 25, 2800, 90, "Consolidating 40 export toy cartons across 8 workshops for shared airport cargo drop-off"),
        ("GS-V2-SYN-049", "5.3", "Affordable Transportation and Freight", "Kalaburagi", "Sedam", "Tur Dal Pulse Freight Pooling", 6, 200, 50, 4500, 32, "Village processing unit pulse pooling to achieve full 10-tonne truckload economies"),
        ("GS-V2-SYN-050", "5.3", "Affordable Transportation and Freight", "Ballari", "Hosapete", "Rural Garment Cluster Fabric Transit", 12, 80, 30, 3200, 55, "Shared pickup logistics for weekly raw denim fabric roll delivery from taluk depot"),
        ("GS-V2-SYN-051", "5.3", "Affordable Transportation and Freight", "Gadag", "Shirahatti", "Bengal Gram Aggregation Hub", 18, 220, 50, 4400, 28, "Central village collection hub eliminating dispersed farm-gate pickup surcharges"),
        ("GS-V2-SYN-052", "5.3", "Affordable Transportation and Freight", "Udupi", "Kundapura", "Coastal Marine & Salt Transit", 7, 70, 40, 3600, 65, "Ghat route vehicle selection (insulated mini-truck) for coastal produce to hinterland markets"),
        ("GS-V2-SYN-053", "5.3", "Affordable Transportation and Freight", "Chikkaballapur", "Sidlaghatta", "Milk & Dairy Route Scheduling", 10, 120, 25, 2600, 30, "Cooperative dairy morning dispatch optimization to reduce milk souring transit risk"),
        ("GS-V2-SYN-054", "5.3", "Affordable Transportation and Freight", "Chamarajanagar", "Kollegal", "Sericulture Mulberry & Leaf Transit", 14, 90, 35, 2900, 42, "Empty return-trip backhaul utilization for rural pickup truck carrying silkworm feed"),
        ("GS-V2-SYN-055", "5.3", "Affordable Transportation and Freight", "Koppal", "Gangavathi", "Paddy Straw Baling & Freight", 8, 240, 25, 4200, 25, "Hydraulic straw baling to triple vehicle load density and slash per-ton transport cost")
    ]

    for sid, uid, uname, dist, tlk, comm, n_part, units, unit_wt, hire_cost, ind_cost, desc in t_list:
        total_wt_kg = units * unit_wt
        total_wt_ton = round(total_wt_kg / 1000, 2)
        ind_total_cost = units * ind_cost
        shared_cost_per_unit = round(hire_cost / units, 2)
        net_savings = ind_total_cost - hire_cost
        savings_pct = round(((ind_total_cost - hire_cost) / ind_total_cost) * 100, 1)

        prompt_text = (
            f"Scenario: A cluster of {n_part} rural producers in {tlk} taluk, {dist} district, requires transportation for {units} units of {comm} (total weight: approximately {total_wt_ton} tonnes). "
            f"If handled individually, local unorganized transport costs ₹{ind_cost:.2f} per unit. "
            f"By consolidating into a single dedicated commercial freight trip, vehicle hire and transit cost is ₹{hire_cost:,.2f} total. "
            f"Instructions: "
            f"1. Calculate the financial economics of consolidated freight vs individual dispatches and determine total net savings. "
            f"2. Compute the shared landed transport cost per unit and calculate the percentage freight savings. "
            f"3. Establish an operational dispatch schedule, route aggregation protocol, and in-transit loss prevention strategy."
        )

        completion_text = (
            f"### 1. Consolidated Freight Economics vs. Individual Sourcing\n\n"
            f"*   **Consolidated Volume:** {units:,} units ({total_wt_ton} tonnes) from {n_part} participants in {tlk} Taluk\n"
            f"*   **Individual Unorganized Dispatch Cost:** {units:,} units × ₹{ind_cost:.2f} = **₹{ind_total_cost:,.2f}**\n"
            f"*   **Consolidated Dedicated Vehicle Hire:** **₹{hire_cost:,.2f}**\n"
            f"*   **Net Financial Savings:** ₹{ind_total_cost:,.2f} - ₹{hire_cost:,.2f} = **₹{net_savings:,.2f} direct freight savings**.\n\n"
            f"---\n\n"
            f"### 2. Per-Unit Freight Allocation & Efficiency Metrics\n\n"
            f"*   **Shared Cost per Unit:** ₹{hire_cost:,.2f} ÷ {units:,} units = **₹{shared_cost_per_unit:.2f} / unit**\n"
            f"*   **Per-Unit Freight Reduction:** ₹{ind_cost:.2f} - ₹{shared_cost_per_unit:.2f} = **₹{ind_cost - shared_cost_per_unit:.2f} saved per unit**\n"
            f"*   **Freight Cost Reduction Rate:** **{savings_pct}% net freight cost reduction** through vehicle utilization.\n\n"
            f"---\n\n"
            f"### 3. Operational Routing & Transit Risk Mitigation\n\n"
            f"1.  **Single Aggregation Point:** Designate a central collection hub along the primary paved road to eliminate multi-point farm stops that consume diesel and delay transit.\n"
            f"2.  **Staggered Loading Window:** Producers receive 20-minute loading slots with numbered weight tags to complete vehicle loading in under 90 minutes.\n"
            f"3.  **Transit Damage Protection:** Use heavy-duty corner guards, double tarpaulin rain-covers, and verified payload tie-downs to ensure zero cargo shifting and zero transit damage."
        )

        reasoning_text = (
            f"[Synthesized Factual Reasoning Summary | GramaSetu AI V2 Phase 3A]\n"
            f"1. Context & Objective: Modeled freight consolidation and route optimization for {comm} transit in {dist} district.\n"
            f"2. Quantitative Verification: Verified individual freight (₹{ind_total_cost:,.2f}), pooled vehicle hire (₹{hire_cost:,.2f}), net savings (₹{net_savings:,.2f}), and unit cost (₹{shared_cost_per_unit:.2f}).\n"
            f"3. Operational Strategy: Established centralized village aggregation, timed loading slots, and physical transit shielding."
        )

        scenarios.append({
            "id": sid,
            "use_case_id": "5.3",
            "use_case_name": "Affordable Transportation and Freight",
            "district": dist,
            "taluk": tlk,
            "commodity": comm,
            "prompt": prompt_text,
            "completion": completion_text,
            "reasoning": reasoning_text,
            "assumptions": f"Assumes {n_part} participants, {units} units ({total_wt_ton} tonnes), ₹{ind_cost:.2f} individual cost, and ₹{hire_cost:.2f} consolidated freight."
        })

    return scenarios

def get_farmer_market_scenarios():
    """Returns 5 high-fidelity Farmer Market Access records (GS-V2-SYN-056 to GS-V2-SYN-060)."""
    scenarios = []

    f_list = [
        ("GS-V2-SYN-056", "6.1", "Farmer Market Access", "Haveri", "Byadgi", "Dry Red Chilli (Kaddi & Dabbi)", 40, 18500, 22000, 1500, 280, "Assaying and grade-based price discovery at Byadgi APMC via e-NAM online auction"),
        ("GS-V2-SYN-057", "6.1", "Farmer Market Access", "Kolar", "Kolar APMC", "Table Tomatoes (Semi-Ripe)", 150, 12, 17, 300, 45, "Arrival timing optimization: comparing early morning auction prices vs afternoon arrivals"),
        ("GS-V2-SYN-058", "6.1", "Farmer Market Access", "Raichur", "Sindhanur", "Sona Masuri Paddy", 80, 1950, 2250, 90, 35, "Farm-gate private trader sale vs transporting to APMC mandi after deducting cess and transport"),
        ("GS-V2-SYN-059", "6.1", "Farmer Market Access", "Tumakuru", "Tiptur", "Milling Copra (Grade 1)", 60, 10500, 12200, 250, 120, "On-farm grading and moisture verification to avoid rejection and price penalties at Tiptur APMC"),
        ("GS-V2-SYN-060", "6.1", "Farmer Market Access", "Dharwad", "Navalgund", "Bengal Gram (Chana)", 50, 4800, 5440, 75, 40, "Comparing private mandi commission agent sale vs government MSP procurement center registration")
    ]

    for sid, uid, uname, dist, tlk, comm, vol, p_low, p_high, t_cost, fees, desc in f_list:
        gross_low = vol * p_low
        gross_high = vol * p_high
        deductions = (t_cost * (vol if vol < 20 else (vol/10 if p_high > 1000 else vol))) + (fees * (vol if vol < 20 else (vol/10 if p_high > 1000 else vol)))
        net_high = gross_high - deductions
        net_gain = net_high - gross_low

        prompt_text = (
            f"Scenario: A farmer in {tlk} taluk, {dist} district, has harvested {vol} units of {comm} and is evaluating market access channels. "
            f"A local village trader offers an immediate cash purchase at ₹{p_low:,.2f} per unit at the farm gate. "
            f"Alternatively, marketing through the nearest regulated APMC mandi offers an expected modal auction price of ₹{p_high:,.2f} per unit. "
            f"Transportation and handling to the mandi costs approximately ₹{t_cost:,.2f}, and statutory mandi cess / market deductions total ₹{fees:,.2f}. "
            f"Instructions: "
            f"1. Compute the net financial realization of selling at the farm gate vs through the APMC mandi. "
            f"2. Evaluate quality grading parameters (moisture, foreign matter, color) required to achieve the top auction price. "
            f"3. Propose a risk mitigation strategy for payment delays and price volatility during the auction window."
        )

        completion_text = (
            f"### 1. Financial Net Realization: Farm Gate vs. APMC Mandi\n\n"
            f"*   **Marketed Volume:** {vol} units of {comm} in {tlk} Taluk\n\n"
            f"**Channel A: Village Trader Farm-Gate Sale**\n"
            f"*   Offered Price: ₹{p_low:,.2f} / unit\n"
            f"*   Deductions: ₹0 (Trader absorbs transport)\n"
            f"*   **Net Farm-Gate Cash Realization:** {vol} units × ₹{p_low:,.2f} = **₹{gross_low:,.2f}**\n\n"
            f"**Channel B: Regulated APMC Mandi Channel**\n"
            f"*   Projected Auction Revenue: {vol} units × ₹{p_high:,.2f} = ₹{gross_high:,.2f}\n"
            f"*   Consolidated Freight & Mandi Charges: ₹{deductions:,.2f}\n"
            f"*   **Net APMC Market Realization:** ₹{gross_high:,.2f} - ₹{deductions:,.2f} = **₹{net_high:,.2f}**\n\n"
            f"**Net Comparative Benefit:** Marketing via APMC yields an incremental **₹{net_gain:,.2f}** net profit over the village trader.\n\n"
            "---\n\n"
            "### 2. Quality Assaying & Grading Optimization\n\n"
            "To secure the top modal price tier:\n"
            "1.  **Moisture Verification:** Ensure moisture content strictly meets APMC statutory limits (e.g., <12% for pulses/cereals, <6% for copra) using calibrated digital meters prior to loading.\n"
            "2.  **Physical Pre-Cleaning:** Sieve out broken grains, dust, and chaff on farm to avoid visual discount penalties by commission buyers.\n"
            "3.  **Lot Homogeneity:** Pack in standard, unblemished 50 kg gunny bags to project premium quality during the morning auction lot inspection.\n\n"
            "---\n\n"
            "### 3. Payment Security & Price Protection Workflow\n\n"
            "1.  **e-NAM Digital Settlement:** Insist on direct bank transfer settlement through the e-NAM/ReMS portal to avoid bouncing post-dated trader cheques.\n"
            "2.  **Reserve Price Setting:** Set a firm floor reserve price based on the previous day's official Agmarknet modal report; if bidding falls below the floor, exercise the statutory right to store produce in the APMC warehouse under a 7-day free grace period."
        )

        reasoning_text = (
            f"[Synthesized Factual Reasoning Summary | GramaSetu AI V2 Phase 3A]\n"
            f"1. Context & Objective: Modeled market access net realization and quality assaying for {comm} in {dist} district.\n"
            f"2. Quantitative Verification: Calculated farm-gate revenue (₹{gross_low:,.2f}), APMC net realization (₹{net_high:,.2f}), and incremental profit gain (₹{net_gain:,.2f}).\n"
            f"3. Operational Strategy: Established pre-mandi moisture verification and electronic ReMS payment settlement to safeguard farmer income."
        )

        scenarios.append({
            "id": sid,
            "use_case_id": "6.1",
            "use_case_name": "Farmer Market Access",
            "district": dist,
            "taluk": tlk,
            "commodity": comm,
            "prompt": prompt_text,
            "completion": completion_text,
            "reasoning": reasoning_text,
            "assumptions": f"Assumes {vol} units, ₹{p_low:,.2f} farm-gate price, ₹{p_high:,.2f} APMC price, and verified mandi deductions."
        })

    return scenarios

def get_artisan_scenarios():
    """Returns 20 high-fidelity Artisan Market Access records (GS-V2-SYN-061 to GS-V2-SYN-080)."""
    scenarios = []

    a_list = [
        ("GS-V2-SYN-061", "7.1", "Artisan Market Access", "Ramanagara", "Channapatna", "Lacquered Wooden Stacking Rings", 15, 600, 140, 85, 250, "Wooden toy collective raw material (Hale wood & natural lacquer) bulk buying and B2C exhibition pricing"),
        ("GS-V2-SYN-062", "7.1", "Artisan Market Access", "Bagalkot", "Ilkal", "Traditional Silk-Border Ilkal Sarees", 20, 80, 2400, 1850, 3800, "Weaver cooperative collective procurement of pure mulberry silk yarn to lower weaving unit cost"),
        ("GS-V2-SYN-063", "7.1", "Artisan Market Access", "Koppal", "Kinhal", "Handcrafted Wooden Kinhal Wall Panels", 12, 120, 450, 320, 850, "Kinhal craft collective packaging design and protective casing for e-commerce courier transit"),
        ("GS-V2-SYN-064", "7.1", "Artisan Market Access", "Bidar", "Bidar City", "Silver Inlay Bidriware Vases", 10, 50, 1800, 1350, 3200, "Bidri metalcraft guild bulk purchasing of zinc/copper ingots and pure silver wire to boost margins"),
        ("GS-V2-SYN-065", "7.1", "Artisan Market Access", "Dharwad", "Navalgund", "Geometric Jamkhana Cotton Durries", 18, 90, 850, 620, 1500, "Navalgund weaver collective direct contract negotiation with urban boutique decor chains"),
        ("GS-V2-SYN-066", "7.1", "Artisan Market Access", "Bagalkot", "Guledgudda", "Handwoven Khun Blouse Fabric", 25, 500, 95, 72, 160, "Khun fabric weavers group dyeing and yarn procurement for standardized designer apparel batches"),
        ("GS-V2-SYN-067", "7.1", "Artisan Market Access", "Ramanagara", "Kanakapura", "Natural Silk Cocoon Reeling", 14, 200, 480, 390, 650, "Sericulture artisan reelers testing denier uniformity and pricing yarn for handloom cooperatives"),
        ("GS-V2-SYN-068", "7.1", "Artisan Market Access", "Shivamogga", "Sagar", "Hand-Carved Shivani Wood Idols", 8, 40, 1200, 850, 2400, "Artisan carving guild transitioning to sustainable Shivani timber with certified GI tagging"),
        ("GS-V2-SYN-069", "7.1", "Artisan Market Access", "Dakshina Kannada", "Mangaluru", "Terracotta Clay Cooking Cookware", 16, 350, 75, 48, 140, "Terracotta pottery cooperative shared downdraft kiln operation to reduce firing fuel costs"),
        ("GS-V2-SYN-070", "7.1", "Artisan Market Access", "Mandya", "Malavalli", "Eco-Friendly Bamboo Storage Baskets", 22, 600, 45, 28, 85, "Green bamboo artisan cluster negotiating bulk pole procurement from forest department depot"),
        ("GS-V2-SYN-071", "7.1", "Artisan Market Access", "Belagavi", "Vadgaon", "Handloom Cotton Kitchen Linen", 15, 450, 65, 42, 110, "Export-quality inspection checklist and fabric pre-shrinking standardization for artisan linen"),
        ("GS-V2-SYN-072", "7.1", "Artisan Market Access", "Gadag", "Betageri", "Cotton-Silk Blended Dress Material", 12, 300, 180, 135, 280, "Handloom cluster thread-count pricing and working capital revolving credit fund management"),
        ("GS-V2-SYN-073", "7.1", "Artisan Market Access", "Tumakuru", "Chiknayakanhalli", "Biodegradable Coir Nursery Pots", 20, 2000, 12, 7.5, 20, "Coir artisan cluster bulk buying of husks from local oil mills to produce eco-friendly pots"),
        ("GS-V2-SYN-074", "7.1", "Artisan Market Access", "Ramanagara", "Channapatna", "Wooden Bead & Lacquer Jewelry", 18, 500, 60, 38, 120, "Online marketplace order fulfillment: standardized SKU tagging, labeling, and bubble-pack packaging"),
        ("GS-V2-SYN-075", "7.1", "Artisan Market Access", "Bagalkot", "Ilkal", "Custom Saree Boutique Cataloging", 10, 60, 2800, 2100, 4500, "Direct B2B digital catalog creation with standard color fidelity for urban boutique orders"),
        ("GS-V2-SYN-076", "7.1", "Artisan Market Access", "Hassan", "Holenarasipura", "Glazed Earthen Clay Tableware", 14, 250, 90, 58, 175, "Clay tableware collective fuel cost optimization (coconut husks vs biomass pellets)"),
        ("GS-V2-SYN-077", "7.1", "Artisan Market Access", "Udupi", "Karkala", "Traditional Cast Bronze Temple Bells", 6, 30, 2200, 1650, 3800, "Lost-wax casting bronze artisans collective procurement of beeswax and tin-copper alloys"),
        ("GS-V2-SYN-078", "7.1", "Artisan Market Access", "Bagalkot", "Mahalingpur", "Azo-Free Dyed Handloom Fabrics", 15, 350, 110, 80, 190, "Textile cluster chemical testing and compliance with non-toxic azo-free dye export standards"),
        ("GS-V2-SYN-079", "7.1", "Artisan Market Access", "Mysuru", "Mysuru City", "Rosewood Inlay Wall Art Plaques", 8, 45, 1600, 1150, 2900, "Artisan guild shared precision motorized jigsaw and wood-seasoning chamber access"),
        ("GS-V2-SYN-080", "7.1", "Artisan Market Access", "Koppal", "Yelburga", "Hand-Painted Kinhal Folk Statues", 10, 50, 850, 580, 1600, "Artisan wage rate formula accounting for 25 hours of specialized hand painting per piece")
    ]

    for sid, uid, uname, dist, tlk, comm, n_art, units, raw_p, bulk_raw, ret_p, desc in a_list:
        raw_savings_per_unit = raw_p - bulk_raw
        total_raw_savings = units * raw_savings_per_unit
        gross_profit_per_unit = ret_p - bulk_raw
        total_profit = units * gross_profit_per_unit
        margin_pct = round((gross_profit_per_unit / ret_p) * 100, 1)

        prompt_text = (
            f"Scenario: A cooperative cluster of {n_art} traditional craft artisans in {tlk} taluk, {dist} district, produces {comm}. "
            f"Currently, each artisan individually purchases raw materials from local retail merchants at ₹{raw_p:,.2f} per unit. "
            f"By pooling raw material orders across all {n_art} artisans for a total batch of {units} units, the cooperative can source raw inputs directly from primary suppliers at ₹{bulk_raw:,.2f} per unit. "
            f"Finished products retail at ₹{ret_p:,.2f} in urban exhibitions and digital marketplaces. "
            f"Instructions: "
            f"1. Calculate the total raw material cost savings achieved through collective procurement across the batch. "
            f"2. Determine the net gross margin percentage per finished unit under collective sourcing. "
            f"3. Establish a quality standardization protocol and collective branding/packaging strategy for urban and e-commerce distribution."
        )

        completion_text = (
            f"### 1. Raw Material Collective Procurement Savings\n\n"
            f"*   **Cooperative Size:** {n_art} artisan workshops in {tlk} Taluk, {dist} District\n"
            f"*   **Batch Volume:** {units:,} finished units of {comm}\n\n"
            f"**Raw Material Outlay Comparison:**\n"
            f"*   Individual Retail Sourcing: {units:,} units × ₹{raw_p:,.2f} = **₹{units * raw_p:,.2f}**\n"
            f"*   Collective Direct Sourcing: {units:,} units × ₹{bulk_raw:,.2f} = **₹{units * bulk_raw:,.2f}**\n"
            f"*   **Total Raw Material Cash Savings:** **₹{total_raw_savings:,.2f}** (₹{raw_savings_per_unit:,.2f} saved per unit).\n\n"
            f"---\n\n"
            f"### 2. Unit Economics & Gross Profitability\n\n"
            f"*   **Retail Selling Price:** ₹{ret_p:,.2f} / unit\n"
            f"*   **Landed Raw Material Cost:** ₹{bulk_raw:,.2f} / unit\n"
            f"*   **Gross Value Added per Unit:** ₹{ret_p:,.2f} - ₹{bulk_raw:,.2f} = **₹{gross_profit_per_unit:,.2f}** (Gross Margin: **{margin_pct}%**)\n"
            f"*   **Total Batch Gross Realization:** {units:,} units × ₹{gross_profit_per_unit:,.2f} = **₹{total_profit:,.2f}** to cover artisan labor and group reserves.\n\n"
            f"---\n\n"
            f"### 3. Quality Control & Collective Brand Packaging Strategy\n\n"
            f"1.  **Strict Dimension & Moisture Specifications:** Implement standard caliper gauges and wood/yarn moisture meters (<10% moisture) before lacquering, weaving, or firing.\n"
            f"2.  **Unified Geographical Indication (GI) Tagging:** Affix an official collective authenticity tag with a QR code tracing the master artisan's village lineage and natural dye certification.\n"
            f"3.  **Transit-Resistant Protective Packaging:** Use modular cardboard packaging with molded recycled paper pulp inserts, reducing parcel transit damage to below 1.5% during courier shipments."
        )

        reasoning_text = (
            f"[Synthesized Factual Reasoning Summary | GramaSetu AI V2 Phase 3A]\n"
            f"1. Context & Objective: Modeled artisan collective raw material procurement and direct market pricing for {comm} in {dist} district.\n"
            f"2. Quantitative Verification: Calculated individual material cost (₹{units * raw_p:,.2f}), collective cost (₹{units * bulk_raw:,.2f}), total savings (₹{total_raw_savings:,.2f}), and profit margin ({margin_pct}%).\n"
            f"3. Operational Strategy: Established GI tag traceability, dimensional quality tolerances, and impact-resistant e-commerce packaging."
        )

        scenarios.append({
            "id": sid,
            "use_case_id": "7.1",
            "use_case_name": "Artisan Market Access",
            "district": dist,
            "taluk": tlk,
            "commodity": comm,
            "prompt": prompt_text,
            "completion": completion_text,
            "reasoning": reasoning_text,
            "assumptions": f"Assumes {n_art} artisans, {units} units batch, ₹{raw_p:,.2f} individual raw cost, ₹{bulk_raw:,.2f} collective cost, and ₹{ret_p:,.2f} retail price."
        })

    return scenarios

def get_shg_scenarios():
    """Returns 10 high-fidelity Women's SHG Management records (GS-V2-SYN-081 to GS-V2-SYN-090)."""
    scenarios = []

    s_list = [
        ("GS-V2-SYN-081", "8.1", "Women's SHG Management", "Hassan", "Alur", "Handmade Natural Incense Sticks", 12, 5000, 22, 14.5, 30, "SHG agarbatti micro-enterprise: raw material budgeting, rolling labor payout, and break-even sales volume"),
        ("GS-V2-SYN-082", "8.1", "Women's SHG Management", "Mandya", "Nagamangala", "Roasted Ragi Flour (Ragi Hurihittu)", 10, 1500, 38, 26, 50, "Processing and food-grade packaging of traditional sprouted roasted finger millet flour pouches"),
        ("GS-V2-SYN-083", "8.1", "Women's SHG Management", "Dharwad", "Kalghatgi", "Artisanal Mango & Lemon Pickles", 15, 800, 65, 42, 90, "FSSAI compliance, oil/salt preservation ratios, and consignment sales pricing for village Kiranas"),
        ("GS-V2-SYN-084", "8.1", "Women's SHG Management", "Belagavi", "Bailhongal", "Turmeric & Coriander Spice Powders", 14, 1200, 55, 34, 75, "Federation of 3 SHGs purchasing a shared electric pulverizing unit and digital weighing scale"),
        ("GS-V2-SYN-085", "8.1", "Women's SHG Management", "Tumakuru", "Gubbi", "Dehydrated Coconut Chips & Sweets", 10, 600, 70, 45, 95, "Group accounting, member labor daily wage logs, and weekly profit dividend distribution"),
        ("GS-V2-SYN-086", "8.1", "Women's SHG Management", "Kolar", "Srinivaspur", "Mango Pulp & Fruit Leather Sheets", 16, 2000, 35, 21, 45, "Seasonal glut processing: hot-fill pouch packaging vs cold storage holding economics"),
        ("GS-V2-SYN-087", "8.1", "Women's SHG Management", "Shivamogga", "Soraba", "Biodegradable Areca Leaf Plates", 12, 10000, 3.2, 1.8, 4.5, "Hydraulic leaf-press leasing, fallen raw leaf gathering costs, and wholesale carton packing"),
        ("GS-V2-SYN-088", "8.1", "Women's SHG Management", "Dakshina Kannada", "Bantwal", "Crispy Jackfruit Chips & Papads", 10, 1000, 48, 29, 65, "Nitrogen-flushed packaging to prevent rancidity and direct supply contracts with taluk bakeries"),
        ("GS-V2-SYN-089", "8.1", "Women's SHG Management", "Bagalkot", "Badami", "Traditional Sambar & Rasam Masalas", 15, 900, 75, 48, 105, "Batch recipe standardization, hygienic drying, and local cooperative exhibition sales pricing"),
        ("GS-V2-SYN-090", "8.1", "Women's SHG Management", "Kalaburagi", "Jevargi", "Cleaned & Graded Tur Dal Packs", 12, 2500, 115, 92, 135, "SHG micro-milling unit: vibratory pulse cleaning and 1kg branded pouch packaging for local retail")
    ]

    for sid, uid, uname, dist, tlk, comm, n_women, packs, raw_cost, prod_cost, ret_p, desc in s_list:
        tot_production_cost = packs * prod_cost
        tot_revenue = packs * ret_p
        net_profit = tot_revenue - tot_production_cost
        margin_pct = round(((ret_p - prod_cost) / ret_p) * 100, 1)
        payout_per_member = round(net_profit / n_women, 2)

        prompt_text = (
            f"Scenario: A Women's Self-Help Group (SHG) comprising {n_women} members in {tlk} taluk, {dist} district, operates a collective micro-enterprise producing {comm}. "
            f"The group is planning a monthly production run of {packs:,} packaged units. "
            f"Total production costs (including raw materials, roasting/processing energy, food-grade packaging pouches, and labeling) amount to ₹{prod_cost:.2f} per unit. "
            f"The finished product is sold to local Kirana stores and community markets at ₹{ret_p:.2f} per unit. "
            f"Instructions: "
            f"1. Compute the total production capital required, gross revenue, and monthly net profit generated by the SHG enterprise. "
            f"2. Calculate the net profit dividend earned per participating member after setting aside 15% for the SHG capital reserve fund. "
            f"3. Outline an inventory tracking, quality inspection, and bookkeeping protocol compliant with Sanjeevini (KSRLPS) standards."
        )

        reserve_fund = round(net_profit * 0.15, 2)
        distributable_profit = net_profit - reserve_fund
        dividend_per_member = round(distributable_profit / n_women, 2)

        completion_text = (
            f"### 1. Production Economics & Monthly Profitability Analysis\n\n"
            f"*   **Enterprise Profile:** {n_women} Women Members in {tlk} Taluk, {dist} District\n"
            f"*   **Monthly Production Volume:** {packs:,} units of {comm}\n\n"
            f"**Financial Inflow & Outflow Breakdown:**\n"
            f"*   Unit Production Cost (Materials + Energy + Packaging): ₹{prod_cost:.2f} / unit\n"
            f"*   **Total Monthly Working Capital Required:** {packs:,} units × ₹{prod_cost:.2f} = **₹{tot_production_cost:,.2f}**\n"
            f"*   Unit Retail / Wholesale Price: ₹{ret_p:.2f} / unit\n"
            f"*   **Total Projected Gross Revenue:** {packs:,} units × ₹{ret_p:.2f} = **₹{tot_revenue:,.2f}**\n"
            f"*   **Total Net Group Profit:** ₹{tot_revenue:,.2f} - ₹{tot_production_cost:,.2f} = **₹{net_profit:,.2f}** (Profit Margin: **{margin_pct}%**)\n\n"
            f"---\n\n"
            f"### 2. Capital Reserve Retention & Member Dividend Distribution\n\n"
            f"*   **Total Net Profit:** ₹{net_profit:,.2f}\n"
            f"*   **Statutory SHG Reserve Fund Allocation (15%):** ₹{net_profit:,.2f} × 15% = **₹{reserve_fund:,.2f}** (retained in SHG bank account for equipment maintenance and raw material advance)\n"
            f"*   **Net Distributable Earnings:** ₹{net_profit:,.2f} - ₹{reserve_fund:,.2f} = **₹{distributable_profit:,.2f}**\n"
            f"*   **Monthly Cash Dividend per Member:** ₹{distributable_profit:,.2f} ÷ {n_women} members = **₹{dividend_per_member:,.2f} per woman**.\n\n"
            f"---\n\n"
            f"### 3. Sanjeevini (KSRLPS) Standard Bookkeeping & Quality Protocols\n\n"
            f"1.  **Dual-Signature Stock Ledger:** Maintain a physical and digital stock book recording raw materials received, batch weight produced, packaging date, and batch expiry.\n"
            f"2.  **Daily Member Attendance & Labor Register:** Record individual hours worked to ensure transparent and equitable dividend distribution.\n"
            f"3.  **Hygienic Standards & Seal Integrity:** Use food-grade certified pouches (minimum 50 microns), heat-sealing quality checks, and clear labeling displaying net weight, MRP, FSSAI registration number, and SHG contact."
        )

        reasoning_text = (
            f"[Synthesized Factual Reasoning Summary | GramaSetu AI V2 Phase 3A]\n"
            f"1. Context & Objective: Structured micro-enterprise financial model and dividend distribution for Women's SHG producing {comm} in {dist} district.\n"
            f"2. Quantitative Verification: Verified total production cost (₹{tot_production_cost:,.2f}), revenue (₹{tot_revenue:,.2f}), net profit (₹{net_profit:,.2f}), 15% reserve fund (₹{reserve_fund:,.2f}), and dividend (₹{dividend_per_member:,.2f}/member).\n"
            f"3. Operational Strategy: Established Sanjeevini-compliant inventory registers, food-grade sealing checks, and transparent reserve fund retention."
        )

        scenarios.append({
            "id": sid,
            "use_case_id": "8.1",
            "use_case_name": "Women's SHG Management",
            "district": dist,
            "taluk": tlk,
            "commodity": comm,
            "prompt": prompt_text,
            "completion": completion_text,
            "reasoning": reasoning_text,
            "assumptions": f"Assumes {n_women} members, {packs:,} units, ₹{prod_cost:.2f} unit production cost, ₹{ret_p:.2f} retail price, and 15% reserve fund."
        })

    return scenarios

def get_youth_scenarios():
    """Returns 10 high-fidelity Rural Youth Employment records (GS-V2-SYN-091 to GS-V2-SYN-100)."""
    scenarios = []

    y_list = [
        ("GS-V2-SYN-091", "8.2", "Rural Youth Employment", "Mandya", "Maddur", "Last-Mile Delivery Route Operator", 5, 25, 45, 12, 150, "GramaSetu village delivery champion: two-wheeler delivery route for 5 villages, fuel allowance and per-parcel commission"),
        ("GS-V2-SYN-092", "8.2", "Rural Youth Employment", "Belagavi", "Savadatti", "Village Micro-Hub Consolidation Manager", 8, 40, 60, 15, 250, "Operating a 200 sq. ft. village staging room for Kirana bulk shipments, receiving goods and dispatching to local shops"),
        ("GS-V2-SYN-093", "8.2", "Rural Youth Employment", "Kolar", "Malur", "Agri-Logistics Produce Aggregator", 12, 50, 80, 20, 200, "Aggregating daily tomato crate shipments from 12 smallholders, coordinating tempo pickup with a per-crate facilitation fee"),
        ("GS-V2-SYN-094", "8.2", "Rural Youth Employment", "Haveri", "Byadgi", "Mandi Quality Assaying Runner", 15, 30, 120, 10, 180, "Using digital moisture meters to test chilli lots in village collection centers on behalf of remote APMC buyers"),
        ("GS-V2-SYN-095", "8.2", "Rural Youth Employment", "Tumakuru", "Tiptur", "Village Digital Assisted-Commerce Agent", 20, 20, 50, 5, 100, "Assisting non-smartphone elderly farmers and SHG members in booking bulk fertilizer deliveries and tracking orders"),
        ("GS-V2-SYN-096", "8.2", "Rural Youth Employment", "Mysuru", "Periyapatna", "Freight Return-Trip Booking Coordinator", 10, 15, 150, 25, 300, "Operating a WhatsApp matching board for local tempo drivers to find return loads between taluk mandi and villages"),
        ("GS-V2-SYN-097", "8.2", "Rural Youth Employment", "Dharwad", "Hubballi Rural", "E-Loader Farm-to-Kirana Logistics Driver", 6, 35, 70, 18, 220, "Operating a 3-wheel electric cargo vehicle delivering fresh farm produce directly to peri-urban Kirana clusters"),
        ("GS-V2-SYN-098", "8.2", "Rural Youth Employment", "Bagalkot", "Guledgudda", "Artisan E-Commerce Packaging Agent", 25, 40, 65, 8, 150, "Packing, barcoding, and booking courier parcels for 25 weaver households at nearest taluk speed-post franchise"),
        ("GS-V2-SYN-099", "8.2", "Rural Youth Employment", "Kalaburagi", "Chincholi", "Custom Hiring Equipment Booking Agent", 15, 20, 180, 20, 250, "Managing booking schedules and maintenance records for shared farm equipment (weeders, sprayers) across 3 Panchayats"),
        ("GS-V2-SYN-100", "8.2", "Rural Youth Employment", "Shivamogga", "Shikaripura", "Organic Produce Aggregator & Scale Operator", 10, 25, 90, 12, 160, "Operating mobile certified digital scale for organic grain procurement with printed transaction slips")
    ]

    for sid, uid, uname, dist, tlk, comm, n_vil, tasks_day, comm_task, fuel_day, fixed_day, desc in y_list:
        monthly_days = 26
        monthly_variable_income = tasks_day * comm_task * monthly_days
        monthly_fixed_stipend = fixed_day * monthly_days
        total_gross_income = monthly_variable_income + monthly_fixed_stipend
        monthly_fuel_expense = fuel_day * monthly_days
        net_monthly_earnings = total_gross_income - monthly_fuel_expense

        prompt_text = (
            f"Scenario: A rural youth in {tlk} taluk, {dist} district, is establishing a micro-livelihood as a GramaSetu {comm}. "
            f"The service covers a cluster of {n_vil} villages. The youth handles an average of {tasks_day} operational tasks/deliveries per day. "
            f"Compensation structure: a base operating stipend of ₹{fixed_day:,.2f}/day plus a performance commission of ₹{comm_task:,.2f} per completed task. "
            f"Vehicle operating fuel expense averages ₹{fuel_day:,.2f}/day for 26 operating days per month. "
            f"Instructions: "
            f"1. Compute the gross monthly income, operating fuel deductions, and net monthly take-home earnings. "
            f"2. Calculate the break-even number of daily tasks required to cover all operating costs if the base stipend is absent. "
            f"3. Establish a standard operating procedure (SOP) for customer proof-of-delivery (POD), cash collection security, and digital logging."
        )

        breakeven_tasks = round(fuel_day / comm_task, 1)

        completion_text = (
            f"### 1. Monthly Financial Earnings & Compensation Breakdown\n\n"
            f"*   **Service Role:** GramaSetu {comm} ({tlk} Taluk, {dist} District)\n"
            f"*   **Operational Coverage:** {n_vil} Villages | 26 Working Days/Month\n"
            f"*   **Daily Task Volume:** {tasks_day} tasks/day\n\n"
            f"**Monthly Income Calculation (26 Operating Days):**\n"
            f"*   Base Operating Stipend: 26 days × ₹{fixed_day:,.2f}/day = ₹{monthly_fixed_stipend:,.2f}\n"
            f"*   Performance Commission: 26 days × ({tasks_day} tasks × ₹{comm_task:,.2f}) = **₹{monthly_variable_income:,.2f}**\n"
            f"*   **Total Monthly Gross Inflow:** ₹{monthly_fixed_stipend:,.2f} + ₹{monthly_variable_income:,.2f} = **₹{total_gross_income:,.2f}**\n\n"
            f"**Operating Expense Deductions:**\n"
            f"*   Vehicle Fuel & Daily Maintenance: 26 days × ₹{fuel_day:,.2f}/day = **₹{monthly_fuel_expense:,.2f}**\n\n"
            f"**Net Monthly Take-Home Income:**\n"
            f"*   ₹{total_gross_income:,.2f} - ₹{monthly_fuel_expense:,.2f} = **₹{net_monthly_earnings:,.2f} net monthly income**.\n\n"
            f"---\n\n"
            f"### 2. Standalone Commission Break-Even Analysis\n\n"
            f"If operating strictly on variable commission (without fixed stipend):\n"
            f"*   Daily Operating Cost: ₹{fuel_day:,.2f}/day\n"
            f"*   Commission per Task: ₹{comm_task:,.2f}\n"
            f"*   **Daily Break-Even Volume:** ₹{fuel_day:,.2f} ÷ ₹{comm_task:,.2f} = **{breakeven_tasks} tasks/day**.\n"
            f"*   *Conclusion:* Completing just {breakeven_tasks} deliveries covers all daily fuel costs; every subsequent delivery generates pure personal income.\n\n"
            f"---\n\n"
            f"### 3. Standard Operating Procedure (SOP) & Digital Governance\n\n"
            f"1.  **Digital Proof-of-Delivery (POD):** Capture a smartphone timestamped photo of the delivered goods and obtain a 4-digit customer confirmation OTP or digital signature.\n"
            f"2.  **Cash-on-Delivery (COD) Reconciliation:** For cash transactions, deposit daily collected cash into the village banking correspondent (BC) point before 6:00 PM to eliminate personal loss liability.\n"
            f"3.  **Customer Service SLA:** Maintain a strict 4-hour delivery window from taluk hub pickup, reporting any road transit delays via automated SMS alerts to receiving Kirana owners."
        )

        reasoning_text = (
            f"[Synthesized Factual Reasoning Summary | GramaSetu AI V2 Phase 3A]\n"
            f"1. Context & Objective: Modeled rural youth gig logistics and micro-enterprise compensation for {comm} in {dist} district.\n"
            f"2. Quantitative Verification: Verified gross earnings (₹{total_gross_income:,.2f}), fuel costs (₹{monthly_fuel_expense:,.2f}), net monthly income (₹{net_monthly_earnings:,.2f}), and commission break-even threshold ({breakeven_tasks} tasks/day).\n"
            f"3. Operational Strategy: Established digital OTP proof-of-delivery, daily cash reconciliation protocols, and customer delivery timeframes."
        )

        scenarios.append({
            "id": sid,
            "use_case_id": "8.2",
            "use_case_name": "Rural Youth Employment",
            "district": dist,
            "taluk": tlk,
            "commodity": comm,
            "prompt": prompt_text,
            "completion": completion_text,
            "reasoning": reasoning_text,
            "assumptions": f"Assumes {n_vil} villages, {tasks_day} tasks/day, ₹{comm_task:.2f} commission, ₹{fuel_day:.2f} daily fuel, ₹{fixed_day:.2f} daily stipend, 26 days/month."
        })

    return scenarios
