"""
Build missing Cases:
case-13.json (pricing)
case-14.json (DD)
case-15.json (valuation)
"""

import json
import os

def build_case_13():
    c13 = {
        "id": "case-13",
        "title": "Dynamic pricing and battery subscription for commercial electric 3-wheelers",
        "type": "pricing",
        "priority": "P0",
        "difficulty": "hard",
        "estimatedMinutes": 20,
        "days": [10],
        "prompt": "## Client situation\n\n**GatiVidyut Fleet Pvt Ltd** (fictional) operates a fleet of 2,500 commercial electric 3-wheelers (L5 cargo e-3Ws) for quick-commerce delivery in Delhi-NCR and Mumbai. The company currently sells the vehicles outright bundled with a fixed lithium-ion battery pack at ₹3.80 lakh.\n\nSales velocity has stalled due to high upfront vehicle cost and driver anxiety regarding battery replacement expense (₹1.50 lakh at Year 3). Management is evaluating a transition to a **Battery-as-a-Service (BaaS) and energy subscription model**, where the vehicle is sold unbundled without battery for ₹2.30 lakh, and drivers pay a monthly subscription plus per-swap energy tariff.\n\n## The question\n\n**How should GatiVidyut price its BaaS subscription and energy swap fee to maximize Total Lifetime Customer Value (LTV) while beating diesel/CNG total cost of ownership (TCO) by at least 20%?**\n\n- Exhibit 1: ICE (CNG) vs e-3W baseline unit economics\n- Exhibit 2: Proposed BaaS pricing tiers and battery cycle economics\n- Exhibit 3: Customer adoption elasticity and cohort churn\n- Exhibit 4: Financing, residual value and swap station network capex\n\nAsk for exhibits as you structure your pricing recommendation.",
        "data": [
            {
                "title": "Exhibit 1: Daily unit economics & TCO comparison (₹ / day)",
                "columns": ["Cost head", "CNG Auto / Cargo", "Bundled e-3W (Status Quo)", "BaaS e-3W (Proposed)"],
                "rows": [
                    ["Daily operational distance", "120 km", "120 km", "120 km"],
                    ["Fuel / Energy cost (₹/day)", 420.0, 160.0, 210.0],
                    ["Daily vehicle EMI / Capex amortization (₹/day)", 310.0, 390.0, 240.0],
                    ["Battery reserve / Subscription fee (₹/day)", 0.0, 137.0, 150.0],
                    ["Maintenance & consumables (₹/day)", 110.0, 40.0, 40.0],
                    ["Total daily operating cost (TCO ₹/day)", 840.0, 727.0, 640.0],
                    ["TCO savings vs CNG (%)", "0.0%", "13.45%", "23.81%"]
                ],
                "unit": "₹ / day"
            },
            {
                "title": "Exhibit 2: BaaS battery pack capital & degradation parameters",
                "columns": ["Parameter", "Value", "Operational notes"],
                "rows": [
                    ["Battery capacity (usable)", "8.0 kWh", "Swappable LFP chemistry pack"],
                    ["Procurement cost per pack", "₹1,20,000", "Includes telematics and smart BMS"],
                    ["Useful cycle life to 80% SOH", "2,000 cycles", "1 cycle per day = ~5.5 years operational life"],
                    ["Swap station capex per pod", "₹18.0 lakh", "Houses 15 charging bays + 11 kW grid hookup"],
                    ["Electricity tariff paid by GatiVidyut", "₹6.50 / kWh", "Industrial EV tariff, Delhi-NCR"],
                    ["Energy dispensed per swap", "6.4 kWh (80% DOD)", "₹41.60 base electricity cost per swap"],
                    ["Proposed fee per swap (energy + service)", "₹110.00", "Gross margin = ₹68.40 per swap (62.2%)"]
                ],
                "unit": "mixed"
            },
            {
                "title": "Exhibit 3: Pricing tiers, adoption elasticity and fleet economics",
                "columns": ["Tier", "Upfront vehicle price", "Monthly base subscription", "Per-swap fee", "Projected annual unit sales"],
                "rows": [
                    ["A: Aggressive Swapping", "₹2,20,000", "₹1,800 / month", "₹95 / swap", 5200],
                    ["B: Balanced BaaS (Recommended)", "₹2,30,000", "₹2,200 / month", "₹110 / swap", 4400],
                    ["C: Premium Margin", "₹2,45,000", "₹2,800 / month", "₹130 / swap", 2800]
                ],
                "unit": "mixed"
            },
            {
                "title": "Exhibit 4: Fleet lifetime cash flow & battery residual salvage (5-year cohort)",
                "columns": ["Revenue & cost stream (per vehicle, 5 years)", "Tier A (Aggressive)", "Tier B (Balanced)", "Tier C (Premium)"],
                "rows": [
                    ["Vehicle hardware gross profit", "₹25,000", "₹35,000", "₹48,000"],
                    ["Total 5-year subscription revenue (₹)", "₹1,08,000", "₹1,32,000", "₹1,68,000"],
                    ["Total 5-year swap gross margin (₹)", "₹97,455", "₹1,24,830", "₹1,47,680"],
                    ["Battery depreciation & station opex (₹)", "₹1,35,000", "₹1,35,000", "₹1,35,000"],
                    ["Battery second-life grid storage salvage", "₹22,000", "₹22,000", "₹22,000"],
                    ["Net 5-Year Customer LTV (₹)", "₹1,17,455", "₹1,78,830", "₹2,50,680"],
                    ["Fleet gross cohort value (4,400 units, ₹ cr)", "-", "₹78.69 cr", "-"]
                ],
                "unit": "mixed"
            }
        ],
        "interviewerScript": [
            {
                "say": "GatiVidyut wants to transition from selling electric 3-wheelers outright to a Battery-as-a-Service model. How would you structure this pricing problem?",
                "expect": "Candidate identifies the core tension: lowering upfront capex friction vs recovering battery depreciation and financing costs through recurring cash flows. Uses a 3-part framework: (1) Total Cost of Ownership (TCO) parity vs diesel/CNG, (2) Unit economics of battery degradation and station charging opex, and (3) Lifetime Customer Value (LTV) maximization across subscription vs per-swap pay-as-you-go fees.",
                "hint": "Think about both sides of the two-part tariff: fixed monthly subscription vs variable pay-per-swap fee."
            },
            {
                "say": "Review Exhibit 1. How does the proposed BaaS model compare against CNG on daily TCO, and does it meet the client's 20% savings hurdle?",
                "reveal": "Exhibit 1: Daily unit economics & TCO comparison (₹ / day)",
                "expect": "Computes daily CNG TCO = ₹840/day. Status quo bundled e-3W TCO = ₹727/day (13.45% savings, failing the 20% hurdle). Proposed BaaS e-3W TCO = ₹640/day (saving ₹200/day vs CNG, or 23.81% savings), cleanly exceeding the 20% client hurdle.",
                "hint": "Calculate (840 - 640) / 840."
            },
            {
                "say": "Look at Exhibit 2. What is the gross margin per battery swap, and how long does a battery pack last if swapped 1.2 times per day?",
                "reveal": "Exhibit 2: BaaS battery pack capital & degradation parameters",
                "expect": "Calculates gross margin per swap: ₹110 revenue − (6.4 kWh × ₹6.50 = ₹41.60) = ₹68.40 per swap (62.18% gross margin). At 1.2 swaps/day (438 cycles/year), 2,000 cycles last 2,000 / 438 ≈ 4.57 years (approx 4.6 years).",
                "hint": "Check usable kWh per swap and electricity tariff."
            },
            {
                "say": "Compare the three pricing tiers in Exhibits 3 and 4. Why is Tier B superior to Tier A and Tier C?",
                "reveal": "Exhibit 3: Pricing tiers, adoption elasticity and fleet economics",
                "expect": "Analyzes trade-offs: Tier A has high volume (5,200) but low LTV (₹1,17,455) yielding ₹61.08 cr gross cohort value. Tier C has high LTV (₹2,50,680) but low adoption (2,800) yielding ₹70.19 cr and higher driver default risk. Tier B generates 4,400 units × ₹1,78,830 = ₹78.69 crore total cohort value, maximizing absolute gross margin while maintaining driver TCO savings at 23.8%.",
                "hint": "Multiply unit sales by net 5-year LTV for each tier."
            },
            {
                "say": "Deliver your 30-second final recommendation to the CEO.",
                "expect": "Answer first: Recommend launching Tier B BaaS pricing immediately (₹2.30 lakh unbundled vehicle, ₹2,200/month base subscription, and ₹110/swap). This unlocks 23.8% TCO savings vs CNG (beating the 20% hurdle), lowers driver purchase barrier by 39%, and generates ₹78.69 crore in 5-year cohort gross profit across 4,400 vehicles.",
                "hint": "Lead with the recommended price points, cite TCO savings vs CNG, and state total cohort profit."
            }
        ],
        "modelSolution": {
            "structure": "**Governing question:** How should GatiVidyut price its BaaS subscription and energy swap fee to maximize LTV while delivering >20% TCO savings vs CNG?\n\n1. **TCO Parity Analysis:** CNG baseline is ₹840/day. Bundled EV costs ₹727/day (13.4% savings). BaaS unbundled EV costs ₹640/day (23.81% savings), meeting the client hurdle.\n2. **Unit Economics & Margin:** At ₹110/swap, variable electricity cost is ₹41.60 (6.4 kWh @ ₹6.50), yielding ₹68.40 gross contribution (62.2%). At 1.2 swaps/day, battery pack survives 4.57 years.\n3. **Optimal Pricing Tier:** Tier B (₹2,200/mo + ₹110/swap) delivers ₹1,78,830 LTV per vehicle. At 4,400 annual unit adoption, total cohort gross profit reaches ₹78.69 crore (vs ₹61.08 cr for Tier A and ₹70.19 cr for Tier C).",
            "math": [
                {
                    "step": "Daily TCO savings of BaaS vs CNG (%)",
                    "expr": "(840 - 640) / 840 * 100",
                    "value": 23.81,
                    "unit": "%"
                },
                {
                    "step": "Gross margin per swap (₹)",
                    "expr": "110 - 6.4 * 6.50",
                    "value": 68.40,
                    "unit": "₹"
                },
                {
                    "step": "Gross margin percentage per swap (%)",
                    "expr": "(110 - 6.4 * 6.50) / 110 * 100",
                    "value": 62.18,
                    "unit": "%"
                },
                {
                    "step": "Tier B total 5-year cohort gross profit (₹ cr)",
                    "expr": "4400 * 178830 / 1e7",
                    "value": 78.69,
                    "unit": "₹ cr"
                }
            ],
            "recommendation": "**Answer first: Transition to Tier B Battery-as-a-Service (₹2.30 lakh vehicle, ₹2,200 monthly subscription, ₹110 per swap).**\n- Delivers **23.81% daily TCO savings** vs CNG, surpassing the client's 20% hurdle.\n- Reduces upfront capex friction by **39.5%** (from ₹3.80 lakh to ₹2.30 lakh).\n- Maximizes 5-year fleet gross profit at **₹78.69 crore** across 4,400 vehicles."
        },
        "scorecard": [
            {
                "criterion": "Pricing framework & TCO benchmarking",
                "weight": 25,
                "excellent": "Correctly separates fixed subscription from variable energy tariff, benchmarking against CNG TCO.",
                "poor": "Fails to compare against CNG or ignores two-part tariff structure."
            },
            {
                "criterion": "Unit economics & degradation math",
                "weight": 25,
                "excellent": "Accurately computes ₹68.40 gross contribution per swap and 4.57-year battery cycle life.",
                "poor": "Miscalculates electricity cost or confuses pack capacity with swap energy."
            },
            {
                "criterion": "Tier optimization & LTV evaluation",
                "weight": 25,
                "excellent": "Demonstrates why Tier B maximizes total cohort profit (₹78.69 cr) over Tiers A and C.",
                "poor": "Picks a tier based on intuition without computing total cohort value."
            },
            {
                "criterion": "Executive communication & risks",
                "weight": 25,
                "excellent": "Concise answer-first delivery addressing station capex utilization and battery residual salvage.",
                "poor": "Rambling recommendation with no clear operational price points."
            }
        ]
    }

    p = "src/content/cases/case-13.json"
    with open(p, "w", encoding="utf-8") as f:
        json.dump(c13, f, indent=2, ensure_ascii=False)
    print("Wrote case-13:", p)

def build_case_14():
    c14 = {
        "id": "case-14",
        "title": "Commercial and financial due diligence of a B2B healthcare SaaS platform",
        "type": "DD",
        "priority": "P0",
        "difficulty": "hard",
        "estimatedMinutes": 20,
        "days": [11],
        "prompt": "## Client situation\n\n**Apex Growth Equity Partners** is conducting commercial and financial due diligence on **MedPulse Solutions Pvt Ltd** (fictional), a Gurugram-based B2B SaaS platform that provides clinical workflow management, electronic health records (EHR), and insurance claim analytics to mid-sized hospital chains in India and Southeast Asia.\n\nMedPulse is seeking a **₹120 crore Series B growth investment** at an entry valuation of **₹480 crore pre-money** (7.5x FY26 ARR of ₹64.0 crore). Apex requires a **25.0% gross fund IRR** over a 4-year holding period.\n\n## The question\n\n**Should Apex proceed with the ₹120 crore investment? Evaluate ARR quality, Net Revenue Retention (NRR), customer acquisition payback, EBITDA bridge, and key due diligence red flags.**\n\n- Exhibit 1: Historical ARR build, logo churn, and cohort Net Retention (NRR)\n- Exhibit 2: Unit economics (LTV/CAC and CAC payback period)\n- Exhibit 3: P&L, software capitalization, and quality of earnings (QoE) adjustments\n- Exhibit 4: Customer concentration, contract tenure, and regulatory compliance\n\nStructure your due diligence findings and deliver an investment verdict.",
        "data": [
            {
                "title": "Exhibit 1: ARR waterfall and retention metrics (₹ cr unless stated)",
                "columns": ["Metric", "FY24", "FY25", "FY26"],
                "rows": [
                    ["Ending ARR (₹ cr)", 28.0, 44.0, 64.0],
                    ["ARR growth rate (%)", "86.7%", "57.1%", "45.5%"],
                    ["Starting ARR (₹ cr)", 15.0, 28.0, 44.0],
                    ["New logo ARR added (₹ cr)", 14.5, 18.0, 22.0],
                    ["Expansion ARR from existing accounts (₹ cr)", 2.5, 4.8, 6.4],
                    ["Contraction & churned ARR (₹ cr)", -4.0, -6.8, -8.4],
                    ["Net Revenue Retention (NRR %)", "90.0%", "92.9%", "95.5%"],
                    ["Logo churn (% per year)", "14.2%", "13.8%", "13.1%"]
                ],
                "unit": "₹ cr / %"
            },
            {
                "title": "Exhibit 2: Sales efficiency & unit economics (FY26)",
                "columns": ["Parameter", "Reported Value", "Diligence Adjusted Value", "Benchmark (High-Growth SaaS)"],
                "rows": [
                    ["Gross margin on subscription revenue", "78.0%", "68.5%", "> 75.0%"],
                    ["Sales & marketing expense (₹ cr)", 18.0, 22.5, "-"],
                    ["Net new ARR added in FY26 (₹ cr)", 20.0, 20.0, "-"],
                    ["Magic Number (Net New ARR / Prior Q S&M)", 1.11, 0.89, "> 0.75"],
                    ["Customer Acquisition Cost (CAC) per hospital", "₹14.4 lakh", "₹18.0 lakh", "-"],
                    ["Average ARR per hospital client", "₹18.0 lakh", "₹18.0 lakh", "-"],
                    ["CAC Payback period (months)", "12.3 mos", "17.5 mos", "< 14.0 mos"],
                    ["LTV / CAC ratio", "4.8x", "2.9x", "> 3.5x"]
                ],
                "unit": "mixed"
            },
            {
                "title": "Exhibit 3: Quality of Earnings (QoE) & EBITDA adjustments (FY26, ₹ cr)",
                "columns": ["Line item", "Reported P&L", "QoE Adjustment", "Normalized EBITDA"],
                "rows": [
                    ["Revenue (ARR + Implementation)", 68.0, -3.5, 64.5],
                    ["COGS (hosting, cloud, onboarding support)", -15.0, -5.4, -20.4],
                    ["Gross Profit", 53.0, -8.9, 44.1],
                    ["Sales & Marketing", -18.0, -4.5, -22.5],
                    ["R&D (expensed)", -14.0, -6.8, -20.8],
                    ["G&A", -8.0, -1.2, -9.2],
                    ["EBITDA (reported vs normalized)", 13.0, -21.4, -8.4],
                    ["Software development capex (capitalized R&D)", 6.8, -6.8, 0.0]
                ],
                "unit": "₹ cr"
            },
            {
                "title": "Exhibit 4: Customer concentration & Southeast Asia contract pipeline",
                "columns": ["Customer / Market", "% of FY26 ARR", "Contract renewal date", "Payment terms & status"],
                "rows": [
                    ["Hospital Chain Alpha (India)", "24.5%", "September 2026", "On time; negotiating 15% discount on renewal"],
                    ["Hospital Chain Beta (Indonesia)", "16.0%", "March 2027", "90-day DSO; pending data localization audit"],
                    ["Hospital Chain Gamma (India)", "11.5%", "December 2026", "Consolidated into larger healthcare group"],
                    ["Top 3 Customer Concentration", "52.0%", "-", "High single-point renewal vulnerability"],
                    ["Remaining 65 hospital logos", "48.0%", "Staggered", "Average contract duration = 2.2 years"]
                ],
                "unit": "% / mixed"
            }
        ],
        "interviewerScript": [
            {
                "say": "Apex Growth Equity is evaluating a ₹120 crore Series B check into MedPulse. How would you structure this commercial and financial due diligence?",
                "expect": "Candidate structures into 4 diligence pillars: (1) ARR quality and retention dynamics (NRR, churn, expansion), (2) Unit economics validity (true CAC payback and LTV/CAC), (3) Quality of Earnings (QoE adjustments, capitalized R&D, true cash EBITDA), and (4) Commercial risks (customer concentration, contract renewal cliff, regulatory compliance).",
                "hint": "Make sure you separate reported SaaS metrics from adjusted cash realities."
            },
            {
                "say": "Review Exhibit 1. What does the NRR trend tell you about the health of the core product?",
                "reveal": "Exhibit 1: ARR waterfall and retention metrics (₹ cr unless stated)",
                "expect": "Identifies that while NRR has improved from 90.0% to 95.5%, it remains below 100% (the institutional benchmark for enterprise B2B SaaS). Gross ARR churn is high at ₹8.4 cr (13.1% logo churn), meaning existing cohorts contract by 4.5% net each year. The business must constantly run on a treadmill of new customer acquisition to maintain headline growth.",
                "hint": "Any NRR below 100% means existing cohorts shrink without new sales."
            },
            {
                "say": "Look at Exhibit 3. Explain the Quality of Earnings (QoE) adjustments. What is the real cash EBITDA?",
                "reveal": "Exhibit 3: Quality of Earnings (QoE) & EBITDA adjustments (FY26, ₹ cr)",
                "expect": "Highlights that MedPulse reported ₹13.0 cr EBITDA, but aggressive accounting distorted the picture: (1) ₹6.8 cr of core software engineering maintenance was capitalized as intangible capex rather than expensed in R&D, (2) ₹5.4 cr of customer onboarding and tier-1 support was hidden in G&A/opex rather than COGS (diluting true gross margin from 78% to 68.5%), and (3) ₹4.5 cr of sales commissions were deferred. Normalized EBITDA is actually -₹8.4 crore (a massive ₹21.4 cr negative swing!).",
                "hint": "Check capitalized R&D and misclassified support costs."
            },
            {
                "say": "Review Exhibits 2 and 4. What are the key valuation and risk implications for Apex's ₹120 crore investment?",
                "reveal": "Exhibit 4: Customer concentration & Southeast Asia contract pipeline",
                "expect": "Identifies severe risks: (1) Top 3 customers account for 52.0% of ARR, with #1 negotiating a discount and #2 facing Indonesian data localization regulatory friction. (2) True CAC payback stretches from 12.3 to 17.5 months, and LTV/CAC drops from 4.8x to 2.9x (below the 3.5x hurdle). (3) At ₹480 cr pre-money on -₹8.4 cr normalized EBITDA and sub-100% NRR, 7.5x ARR is significantly overpriced.",
                "hint": "Look at Top 3 customer concentration and adjusted CAC payback."
            },
            {
                "say": "Deliver your final recommendation to the Apex Investment Committee.",
                "expect": "Answer first: **Reject the investment at current terms (or conditionally renegotiate entry valuation down by 35-40%).** The business is burning cash (-₹8.4 cr normalized EBITDA vs ₹13 cr reported), NRR of 95.5% indicates leaky cohorts, 52% of ARR sits in 3 vulnerable clients, and true LTV/CAC is only 2.9x. The ₹480 crore pre-money valuation fails to clear Apex's 25% IRR hurdle.",
                "hint": "Lead with 'Do not invest at current valuation', cite QoE EBITDA swing (-₹8.4 cr), and note customer concentration."
            }
        ],
        "modelSolution": {
            "structure": "**Governing question:** Should Apex invest ₹120 crore in MedPulse at ₹480 crore pre-money valuation?\n\n1. **ARR Quality & NRR:** Headline ARR grew 45.5% to ₹64.0 cr, but NRR is sub-100% (95.5%) with 13.1% annual logo churn. Cohorts are contracting.\n2. **Quality of Earnings (QoE) Red Flags:** Reported EBITDA of +₹13.0 cr is an accounting fiction. Capitalized R&D (₹6.8 cr), customer support misclassification (₹5.4 cr COGS uplift), and sales commission normalization swing true EBITDA to **-₹8.4 crore**.\n3. **Unit Economics & Concentration:** Adjusted CAC payback is 17.5 months (vs 12.3 mos reported), LTV/CAC is 2.9x (below 3.5x hurdle), and Top 3 clients represent 52.0% of ARR with upcoming renewal cliffs.",
            "math": [
                {
                    "step": "Normalized FY26 EBITDA after QoE adjustments (₹ cr)",
                    "expr": "13.0 - 21.4",
                    "value": -8.4,
                    "unit": "₹ cr"
                },
                {
                    "step": "Net Revenue Retention in FY26 (%)",
                    "expr": "(44.0 + 6.4 - 8.4) / 44.0 * 100",
                    "value": 95.45,
                    "unit": "%"
                },
                {
                    "step": "Diligence-adjusted LTV/CAC ratio (x)",
                    "expr": "(18.0 * 0.685 / 0.17) / 18.0",
                    "value": 2.9,
                    "unit": "x"
                },
                {
                    "step": "Top 3 customer concentration (%)",
                    "expr": "24.5 + 16.0 + 11.5",
                    "value": 52.0,
                    "unit": "%"
                }
            ],
            "recommendation": "**Answer first: Pass on the deal at current terms; do not issue term sheet at ₹480 crore pre-money.**\n- **Quality of Earnings deficit:** Real cash EBITDA is **-₹8.4 crore**, driven by aggressive capitalization of core R&D (₹6.8 cr) and support costs.\n- **Cohort leakage:** Sub-100% NRR (**95.5%**) and 13.1% logo churn force unsustainable sales treadmill.\n- **Concentration cliff:** **52.0%** of ARR rests in 3 hospital chains facing near-term renewal discounts and Indonesian data audits."
        },
        "scorecard": [
            {
                "criterion": "Commercial SaaS DD framework",
                "weight": 25,
                "excellent": "Comprehensive coverage of NRR, CAC payback, customer concentration, and QoE EBITDA adjustments.",
                "poor": "Evaluates the company purely on headline revenue growth without auditing cash burn or retention."
            },
            {
                "criterion": "Financial accounting & QoE rigor",
                "weight": 25,
                "excellent": "Correctly quantifies the ₹21.4 cr negative EBITDA bridge, identifying capitalized software and support COGS.",
                "poor": "Accepts reported EBITDA of ₹13.0 crore at face value."
            },
            {
                "criterion": "Unit economics & retention insight",
                "weight": 25,
                "excellent": "Recognizes that sub-100% NRR indicates product-market fit friction in enterprise healthcare.",
                "poor": "Misinterprets 95.5% NRR as strong retention."
            },
            {
                "criterion": "Decisive investment thesis",
                "weight": 25,
                "excellent": "Clear 'Pass or Renegotiate' recommendation supported by quantitative IRR and valuation benchmarks.",
                "poor": "Vague recommendation that avoids taking an investment stance."
            }
        ]
    }

    p = "src/content/cases/case-14.json"
    with open(p, "w", encoding="utf-8") as f:
        json.dump(c14, f, indent=2, ensure_ascii=False)
    print("Wrote case-14:", p)

def build_case_15():
    c15 = {
        "id": "case-15",
        "title": "Private equity growth buyout of an Indian sterile injectables CDMO",
        "type": "valuation",
        "priority": "P0",
        "difficulty": "hard",
        "estimatedMinutes": 20,
        "days": [11],
        "prompt": "## Client situation\n\n**TrueNorth Healthcare Partners** is evaluating the **100% buyout of SteriCare Formulations Ltd** (fictional), a Gujarat-based contract development and manufacturing organization (CDMO) specializing in sterile injectables, lyophilized vials, and pre-filled syringes (PFS) for US FDA and EU-regulated generic pharmaceutical markets.\n\nSteriCare generated **₹420 crore Revenue** and **₹105 crore EBITDA (25.0% margin)** in FY26. The sellers are demanding an **Enterprise Value of ₹1,470 crore** (14.0x EV/EBITDA). TrueNorth plans to finance the transaction with **₹630 crore senior secured debt (6.0x EBITDA leverage)** and **₹840 crore sponsor equity**.\n\n## The question\n\n**Does SteriCare justify a 14.0x EV/EBITDA acquisition multiple? Evaluate TrueNorth's 5-year returns (target 22.0% Equity IRR and 2.7x MoIC), debt serviceability, capacity expansion capex, and FDA regulatory compliance risks.**\n\n- Exhibit 1: 5-year operational forecast & capacity utilization\n- Exhibit 2: CDMO peer valuation & trading multiples (US/EU vs Indian peers)\n- Exhibit 3: LBO debt financing terms, repayment waterfall, and cash sweeps\n- Exhibit 4: US FDA inspection history (Form 483 observations and remediation capex)\n\nDeliver your valuation assessment and LBO underwriting verdict.",
        "data": [
            {
                "title": "Exhibit 1: 5-year financial forecast & capacity expansion (FY26–FY31, ₹ cr)",
                "columns": ["Financial Line item (₹ cr)", "FY26 (Base)", "FY27", "FY28", "FY29", "FY30", "FY31 (Exit)"],
                "rows": [
                    ["Revenue", 420.0, 495.0, 580.0, 680.0, 790.0, 910.0],
                    ["Revenue growth (%)", "-", "17.9%", "17.2%", "17.2%", "16.2%", "15.2%"],
                    ["EBITDA", 105.0, 128.7, 156.6, 190.4, 225.2, 263.9],
                    ["EBITDA margin (%)", "25.0%", "26.0%", "27.0%", "28.0%", "28.5%", "29.0%"],
                    ["Depreciation & Amortization", -24.0, -28.0, -34.0, -40.0, -45.0, -50.0],
                    ["Maintenance capex", -15.0, -18.0, -20.0, -22.0, -25.0, -28.0],
                    ["Growth capex (PFS Line 3)", 0.0, -65.0, -40.0, 0.0, 0.0, 0.0],
                    ["Vial capacity utilization (%)", "84.0%", "88.0%", "92.0%", "75.0% (Post-exp)", "82.0%", "89.0%"]
                ],
                "unit": "₹ cr / %"
            },
            {
                "title": "Exhibit 2: Public CDMO comparables and transaction multiples",
                "columns": ["Peer Company", "Geography", "EBITDA Margin (%)", "EV / FY26 EBITDA (x)", "P/E Multiple (x)"],
                "rows": [
                    ["Gland Pharma Ltd", "India / Global", "28.5%", "16.5x", "24.0x"],
                    ["Syngene International", "India", "29.0%", "18.0x", "27.5x"],
                    ["Recipharm AB", "Europe", "22.0%", "12.5x", "19.0x"],
                    ["Catalent Inc (Pre-buyout)", "USA", "21.5%", "13.0x", "21.0x"],
                    ["Indian Sterile CDMO Median", "India", "26.5%", "15.0x", "22.5x"],
                    ["SteriCare Transaction Multiple", "India", "25.0%", "14.0x", "20.5x"]
                ],
                "unit": "mixed"
            },
            {
                "title": "Exhibit 3: Debt structure and credit parameters (₹ cr)",
                "columns": ["Facility", "Amount (₹ cr)", "Interest rate", "Tenure & Amortization"],
                "rows": [
                    ["Senior Term Loan A", 380.0, "9.5% p.a.", "5-year quarterly amortizing (₹76.0 cr/year)"],
                    ["Subordinated Mezzanine Debt", 250.0, "12.5% p.a.", "5-year bullet repayment (interest-only)"],
                    ["Total Opening Debt", 630.0, "10.69% blended", "Opening Leverage = 6.00x EBITDA"],
                    ["Opening Cash on Balance Sheet", 40.0, "-", "Minimum operating cash balance"],
                    ["Opening Net Debt", 590.0, "-", "5.62x opening EBITDA"]
                ],
                "unit": "₹ cr / %"
            },
            {
                "title": "Exhibit 4: Regulatory compliance & US FDA inspection log",
                "columns": ["Inspection Date", "Facility", "Outcome", "Action & Remediation status"],
                "rows": [
                    ["November 2023", "Ahmedabad Injectables Line 1", "EIR (Zero 483)", "Cleared without observation"],
                    ["February 2025", "Sanand Sterile PFS Line 2", "Form 483 (3 observations)", "Aseptic gowning protocol & smoke study airflow drift; remediation completed in July 2025"],
                    ["Pending (Q3 FY27)", "PFS Line 3 Greenfield", "Pre-Approval Inspection (PAI)", "Critical milestone for US commercial launch; failure delays ₹90 cr revenue by 12 months"]
                ],
                "unit": "mixed"
            }
        ],
        "interviewerScript": [
            {
                "say": "TrueNorth is evaluating a 14.0x EV/EBITDA buyout of SteriCare. How would you structure this LBO and valuation assessment?",
                "expect": "Structures into 4 key areas: (1) Valuation benchmark vs listed peers (Gland, Syngene, global medians), (2) LBO debt serviceability and cash flow deleveraging from 6.0x opening leverage, (3) 5-year returns model (IRR, MoIC at 13.0x-14.0x exit multiples), and (4) Operational/regulatory risk underwriting (FDA PAI approval on PFS Line 3).",
                "hint": "Start with peer multiple benchmarking, then evaluate cash deleveraging."
            },
            {
                "say": "Review Exhibit 2. Is 14.0x EV/EBITDA reasonable for SteriCare?",
                "reveal": "Exhibit 2: Public CDMO comparables and transaction multiples",
                "expect": "Identifies that 14.0x is at a modest discount to the Indian peer median (15.0x, Gland at 16.5x, Syngene at 18.0x) and in line with global peers (Recipharm 12.5x, Catalent 13.0x). Given SteriCare's 25.0% EBITDA margin and 17% growth, 14.0x is defensible if FDA compliance holds and PFS Line 3 expands margin toward 29%.",
                "hint": "Compare 14.0x to Indian peers (15-18x) and global peers (12.5-13x)."
            },
            {
                "say": "Review Exhibits 1 and 3. How does debt deleverage over the 5-year hold, and what is the closing net debt in FY31?",
                "reveal": "Exhibit 1: 5-year financial forecast & capacity expansion (FY26–FY31, ₹ cr)",
                "expect": "Calculates debt paydown: Term Loan A amortizes ₹76 cr/year across 5 years (₹380 cr total paid off). Mezzanine debt remains ₹250 cr bullet. Total debt drops from ₹630 cr to ₹250 cr. With cumulative free cash flow post-capex and interest accumulating approx ₹180 cr surplus cash, closing Net Debt drops to ~₹70.0 cr (0.27x FY31 EBITDA), representing massive balance sheet deleveraging from 5.62x to 0.27x.",
                "hint": "Track Term Loan A amortization (₹76 cr x 5 years)."
            },
            {
                "say": "Calculate the 5-year sponsor returns at an exit multiple of 13.0x FY31 EBITDA. Does it hit TrueNorth's 22% IRR / 2.7x MoIC target?",
                "reveal": "Exhibit 3: Debt structure and credit parameters (₹ cr)",
                "expect": "Computes exit EV at 13.0x × ₹263.9 cr FY31 EBITDA = ₹3,430.7 crore. Less closing Net Debt of ~₹70.0 cr = Exit Equity Value of **₹3,360.7 crore**. Sponsor equity invested was ₹840 crore. MoIC = 3,360.7 / 840 = **4.00x MoIC**! 5-year IRR = (4.00)^(1/5) - 1 = **31.95% IRR**, cleanly beating the 22% IRR and 2.7x MoIC target.",
                "hint": "Exit EV = 13.0 x 263.9 cr; subtract ending net debt to get exit equity."
            },
            {
                "say": "Deliver your final investment recommendation to the Investment Committee.",
                "expect": "Answer first: **Approve the buyout of SteriCare at ₹1,470 crore EV.** At 14.0x EV/EBITDA, the transaction is priced below Indian peers (15.0x-18.0x). The 6.0x opening leverage is safely serviceable via ₹105-156 cr EBITDA, deleveraging to 0.27x Net Debt by Year 5. Under a conservative 13.0x exit multiple (1.0x multiple contraction), the deal delivers **31.95% Gross IRR and 4.0x MoIC**, far exceeding TrueNorth's 22% / 2.7x hurdle. Key closing condition: complete pre-closing mock FDA audit for PFS Line 3.",
                "hint": "Lead with 'Approve buyout', state 31.9% IRR / 4.0x MoIC, and cite deleveraging from 6.0x to 0.27x."
            }
        ],
        "modelSolution": {
            "structure": "**Governing question:** Does SteriCare justify a ₹1,470 crore EV (14.0x EBITDA) buyout for TrueNorth?\n\n1. **Multiple Benchmarking:** 14.0x EV/EBITDA is at a discount to Indian sterile CDMO peers (median 15.0x, Gland Pharma 16.5x, Syngene 18.0x), reflecting fair pricing for 25% margin and 17% CAGR.\n2. **Deleveraging & Debt Service:** Opening debt of ₹630 cr (6.0x leverage) is de-risked by amortizing Term Loan A (₹76 cr/yr). Ending debt drops to ₹250 cr, and net debt drops to ₹70.0 cr (0.27x EBITDA).\n3. **Return Economics:** At 13.0x exit multiple (1.0x multiple contraction), FY31 EV is ₹3,430.7 cr, yielding ₹3,360.7 cr equity. On ₹840 cr sponsor equity, the deal generates **31.95% Gross IRR and 4.00x MoIC**, beating the 22% / 2.7x hurdle.",
            "math": [
                {
                    "step": "Opening Enterprise Value at 14.0x FY26 EBITDA (₹ cr)",
                    "expr": "14.0 * 105.0",
                    "value": 1470.0,
                    "unit": "₹ cr"
                },
                {
                    "step": "FY31 Exit Enterprise Value at 13.0x EBITDA (₹ cr)",
                    "expr": "13.0 * 263.9",
                    "value": 3430.7,
                    "unit": "₹ cr"
                },
                {
                    "step": "FY31 Exit Equity Value post ₹70.0 cr net debt (₹ cr)",
                    "expr": "3430.7 - 70.0",
                    "value": 3360.7,
                    "unit": "₹ cr"
                },
                {
                    "step": "5-year Sponsor MoIC (x)",
                    "expr": "3360.7 / 840.0",
                    "value": 4.0,
                    "unit": "x"
                },
                {
                    "step": "5-year Gross Sponsor IRR (%)",
                    "expr": "((3360.7 / 840.0) ** (1/5) - 1) * 100",
                    "value": 31.95,
                    "unit": "%"
                }
            ],
            "recommendation": "**Answer first: Approve the 100% buyout of SteriCare Formulations at ₹1,470 crore EV.**\n- **Attractive entry multiple:** 14.0x EV/EBITDA is below Indian sterile peers (15.0x-18.0x).\n- **High return hurdle clearance:** Generates **31.95% Gross IRR and 4.00x MoIC** even with a 1.0x multiple contraction at exit (13.0x), handily beating the 22.0% / 2.7x target.\n- **Robust deleveraging:** Cash generation amortizes Term Loan A fully, reducing leverage from **6.00x to 0.27x**.\n- **Condition precedent:** Mandate third-party mock FDA audit and escrow ₹40 crore for PFS Line 3 PAI inspection readiness."
        },
        "scorecard": [
            {
                "criterion": "LBO structure & valuation benchmarking",
                "weight": 25,
                "excellent": "Benchmarks 14.0x against Indian and global CDMO peers and structures 6.0x debt leverage appropriately.",
                "poor": "Evaluates valuation without peer context or ignores debt structure."
            },
            {
                "criterion": "Cash flow deleveraging & debt service",
                "weight": 25,
                "excellent": "Accurately models Term Loan A amortization (₹76 cr/yr) and cash accumulation to 0.27x closing leverage.",
                "poor": "Fails to track debt paydown or assumes debt remains constant."
            },
            {
                "criterion": "Return math (IRR and MoIC)",
                "weight": 25,
                "excellent": "Flawlessly computes exit EV (₹3,430.7 cr), exit equity (₹3,360.7 cr), MoIC (4.0x), and IRR (31.95%).",
                "poor": "Miscalculates exit equity value or fails to discount multiple."
            },
            {
                "criterion": "Operational & regulatory risk underwriting",
                "weight": 25,
                "excellent": "Identifies FDA Pre-Approval Inspection (PAI) risk on PFS Line 3 and proposes escrow/mock audits.",
                "poor": "Ignores FDA regulatory risks in sterile pharmaceuticals."
            }
        ]
    }

    p = "src/content/cases/case-15.json"
    with open(p, "w", encoding="utf-8") as f:
        json.dump(c15, f, indent=2, ensure_ascii=False)
    print("Wrote case-15:", p)

if __name__ == '__main__':
    build_case_13()
    build_case_14()
    build_case_15()
    print("All 3 missing cases created successfully!")
