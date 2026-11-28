"""
Perfect Batch 5 generator script for:
1. m3-investment-appraisal-framework
2. m4-modelling-best-practice
3. m4-excel-three-statement-build
4. m4-ppt-worked-storylines
"""

import json
import os
import math

def generate_all():
    print("Generating Batch 5 JSON files with exact schemas...")
    gen_m3_investment_appraisal()
    gen_m4_modelling_best_practice()
    gen_m4_excel_three_statement_build()
    gen_m4_ppt_worked_storylines()
    print("All Batch 5 JSON files written successfully!")

def gen_m3_investment_appraisal():
    lid = "m3-investment-appraisal-framework"
    mod = "m3"
    
    # 1. Questions
    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "investment-case", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A logistics firm evaluates a warehouse automation system costing ₹40 Crore. It generates annual net cash inflows of ₹12 Crore for 5 years. If the client's WACC is 10%, calculate the project's NPV in ₹ Crore (round to 2 decimal places).",
            "answer": 5.49, "check": "round(12 * (1 - (1.10)**-5) / 0.10 - 40, 2)", "unit": "₹ Crore", "tolerance": 0.05,
            "hint": "Use the annuity PV formula: PV = CF * [1 - (1+r)^(-n)] / r, then subtract initial cost.",
            "solutionSteps": [
                "Identify initial cost C0 = ₹40 Cr, CF = ₹12 Cr/year, n = 5 years, r = 10%.",
                "Annuity factor = [1 - (1.10)^(-5)] / 0.10 = [1 - 0.620921] / 0.10 = 3.790787.",
                "PV of inflows = 12 * 3.790787 = ₹45.489 Cr.",
                "NPV = 45.489 - 40.0 = ₹5.49 Crore."
            ],
            "commonMistake": "Forgetting to discount cash flows and calculating simple sum 12*5 - 40 = 20.",
            "interviewFrequency": "high", "estimatedSeconds": 90, "tags": ["npv", "annuity", "capital-budgeting"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "go-no-go", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "An engineering firm invests ₹150 Lakh in tooling equipment. The equipment delivers net cash inflows of ₹40 Lakh in Year 1, ₹50 Lakh in Year 2, ₹60 Lakh in Year 3, and ₹70 Lakh in Year 4. What is the simple payback period in years?",
            "answer": 3.0, "check": "float(3.0)", "unit": "years", "tolerance": 0.01,
            "hint": "Accumulate cash inflows year by year until ₹150 Lakh is reached.",
            "solutionSteps": [
                "Year 1 cumulative inflow = ₹40 Lakh.",
                "Year 2 cumulative inflow = 40 + 50 = ₹90 Lakh.",
                "Year 3 cumulative inflow = 90 + 60 = ₹150 Lakh.",
                "Exact initial outlay of ₹150 Lakh is reached at the end of Year 3. Payback = 3.0 years."
            ],
            "commonMistake": "Dividing 150 by average cash flow instead of cumulative actuals.",
            "interviewFrequency": "medium", "estimatedSeconds": 60, "tags": ["payback", "liquidity"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "scenario-analysis", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A private hospital considers adding an oncology wing. Scenario analysis indicates: Optimistic case (30% probability) NPV = ₹30 Cr; Base case (50% probability) NPV = ₹12 Cr; Pessimistic case (20% probability) NPV = -₹15 Cr. What is the expected NPV in ₹ Crore?",
            "answer": 12.0, "check": "0.30 * 30 + 0.50 * 12 + 0.20 * (-15)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Multiply each scenario NPV by its probability and sum them.",
            "solutionSteps": [
                "Optimistic contribution = 0.30 * 30 = ₹9.0 Cr.",
                "Base contribution = 0.50 * 12 = ₹6.0 Cr.",
                "Pessimistic contribution = 0.20 * (-15) = -₹3.0 Cr.",
                "Expected NPV = 9.0 + 6.0 - 3.0 = ₹12.0 Crore."
            ],
            "commonMistake": "Adding negative NPV as a positive number.",
            "interviewFrequency": "medium", "estimatedSeconds": 60, "tags": ["scenario-analysis", "expected-value"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "risk", "priority": "P1", "difficulty": "hard", "type": "numeric",
            "question": "A steel manufacturer has a capital budget of ₹100 Crore. Project Alpha requires ₹60 Cr capex and yields a PV of inflows of ₹84 Cr (PI = 1.40, NPV = ₹24 Cr). Project Beta requires ₹40 Cr capex and yields a PV of inflows of ₹60 Cr (PI = 1.50, NPV = ₹20 Cr). Project Gamma requires ₹100 Cr capex and yields a PV of inflows of ₹135 Cr (PI = 1.35, NPV = ₹35 Cr). Which combination or project maximizes total NPV within the budget, and what is that combined NPV in ₹ Crore?",
            "answer": 44.0, "check": "float(24.0 + 20.0)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Evaluate total NPV of combining Alpha + Beta (₹100 Cr) versus single Gamma (₹100 Cr).",
            "solutionSteps": [
                "NPV of Alpha = 84 - 60 = ₹24 Cr. Outlay = ₹60 Cr.",
                "NPV of Beta = 60 - 40 = ₹20 Cr. Outlay = ₹40 Cr.",
                "Combined Alpha + Beta outlay = 60 + 40 = ₹100 Cr. Total NPV = 24 + 20 = ₹44 Cr.",
                "Gamma outlay = ₹100 Cr. NPV = 135 - 100 = ₹35 Cr.",
                "Alpha + Beta yields higher total NPV (₹44 Cr vs ₹35 Cr)."
            ],
            "commonMistake": "Selecting Project Gamma because it has the largest single scale without checking divisible bundle.",
            "interviewFrequency": "high", "estimatedSeconds": 90, "tags": ["capital-rationing", "profitability-index"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "strategic-fit", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A company requires a minimum Profitability Index (PI) of 1.25 to approve capital investments. If an IoT sensor project costs ₹8 Crore, what is the minimum present value of future cash inflows in ₹ Crore required to pass this threshold?",
            "answer": 10.0, "check": "1.25 * 8", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "PI = PV of Inflows / Initial Outlay. Solve for PV of Inflows.",
            "solutionSteps": [
                "PI = PV / Initial Outlay.",
                "1.25 = PV / 8.",
                "PV = 1.25 * 8 = ₹10.0 Crore."
            ],
            "commonMistake": "Setting PV equal to NPV instead of total discounted gross cash flows.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["profitability-index", "hurdle-rate"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "scenario-analysis", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A consumer goods packaging project costs ₹25 Crore and yields constant annual net cash flows of ₹6 Crore. At a discount rate of 10%, calculate the Discounted Payback Period in years (round to 2 decimal places).",
            "answer": 5.66, "check": "round(5 + (25 - sum(6 / (1.10**t) for t in range(1, 6))) / (6 / (1.10**6)), 2)", "unit": "years", "tolerance": 0.05,
            "hint": "Discount each ₹6 Cr annual inflow at 10% and accumulate until ₹25 Cr is reached.",
            "solutionSteps": [
                "Yr 1 PV = 6 / 1.10 = 5.45 Cr. Cumulative = 5.45 Cr.",
                "Yr 2 PV = 6 / (1.10^2) = 4.96 Cr. Cumulative = 10.41 Cr.",
                "Yr 3 PV = 6 / (1.10^3) = 4.51 Cr. Cumulative = 14.92 Cr.",
                "Yr 4 PV = 6 / (1.10^4) = 4.10 Cr. Cumulative = 19.02 Cr.",
                "Yr 5 PV = 6 / (1.10^5) = 3.73 Cr. Cumulative = 22.75 Cr.",
                "Yr 6 PV = 6 / (1.10^6) = 3.39 Cr. Cumulative = 26.14 Cr.",
                "Remaining needed after Yr 5 = 25 - 22.75 = 2.25 Cr. Fraction of Yr 6 = 2.25 / 3.39 = 0.66 years.",
                "Discounted Payback = 5 + 0.66 = 5.66 years."
            ],
            "commonMistake": "Using simple payback 25 / 6 = 4.17 years without discounting.",
            "interviewFrequency": "high", "estimatedSeconds": 90, "tags": ["discounted-payback", "tvm"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "go-no-go", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "When evaluating two mutually exclusive projects of differing scales (Project A costs ₹20 Cr with 28% IRR; Project B costs ₹100 Cr with 20% IRR; Hurdle rate is 10%), what is the correct capital budgeting rule?",
            "options": [
                "Choose Project A because its IRR is 8 percentage points higher",
                "Choose Project B if the incremental cash flows from A to B generate an incremental IRR exceeding the 10% hurdle rate",
                "Choose Project A because it exposes less capital to downside risk",
                "Always choose the project with the shortest simple payback period"
            ],
            "correctIndex": 1,
            "hint": "For mutually exclusive projects, IRR can be misleading due to scale differences. Use incremental IRR or NPV.",
            "solutionSteps": [
                "IRR alone cannot rank mutually exclusive projects of differing scale.",
                "Project B deploys 5x more capital at an attractive 20% return (well above 10% hurdle).",
                "The incremental investment of ₹80 Cr must yield an incremental IRR > 10% to add more absolute rupee value (higher NPV)."
            ],
            "commonMistake": "Blindly choosing the higher IRR without evaluating absolute rupee wealth creation.",
            "interviewFrequency": "high", "estimatedSeconds": 75, "tags": ["mutually-exclusive", "incremental-irr"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "risk", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Which of the following cash flow items should be EXCLUDED from a capital investment appraisal?",
            "options": [
                "₹5 Crore spent on initial working capital buffer",
                "₹50 Lakh spent 6 months ago on an external market research report",
                "₹1 Crore annual cannibalization of existing product line gross profit",
                "₹2 Crore salvage value of equipment at the end of year 5"
            ],
            "correctIndex": 1,
            "hint": "Identify which cost has already been incurred and cannot be recovered regardless of the decision.",
            "solutionSteps": [
                "Sunk costs are historical expenditures that cannot be changed by the present decision.",
                "The ₹50 Lakh market study is a sunk cost and must be excluded.",
                "Working capital, cannibalization, and salvage values are incremental future cash flows and must be included."
            ],
            "commonMistake": "Excluding cannibalization or working capital, which are true economic cash drains.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["sunk-costs", "cash-flow-rules"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "strategic-fit", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is the primary role of 'Real Option Value' in strategic investment appraisal?",
            "options": [
                "It inflates the accounting net profit of the initial year to satisfy auditors",
                "It captures the strategic flexibility to expand, defer, or abandon subsequent phases based on future market feedback",
                "It eliminates the need for calculating discount rates in DCF models",
                "It converts debt repayments into tax-free equity distributions"
            ],
            "correctIndex": 1,
            "hint": "Real options value managerial flexibility under uncertainty.",
            "solutionSteps": [
                "Traditional DCF assumes static management that commits to all phases from day 1.",
                "Real option analysis values managerial flexibility: the ability to scale up if Phase 1 succeeds or abandon if market conditions sour."
            ],
            "commonMistake": "Confusing real options on physical assets with financial exchange-traded stock options.",
            "interviewFrequency": "medium", "estimatedSeconds": 60, "tags": ["real-options", "strategic-fit"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "go-no-go", "priority": "P1", "difficulty": "hard", "type": "numeric",
            "question": "An engineering division considers a ₹20 Crore automated tooling line. Annual fixed cash overhead is ₹3 Crore, unit price is ₹2,500, and variable cost is ₹1,500. Required annual capital recovery return is ₹5 Crore. What is the break-even volume in units per year?",
            "answer": 80000, "check": "int((30000000 + 50000000) / (2500 - 1500))", "unit": "units", "tolerance": 1,
            "hint": "Break-even volume = Total required annual cash cover / Unit contribution margin.",
            "solutionSteps": [
                "Unit contribution margin = 2,500 - 1,500 = ₹1,000 per unit.",
                "Total annual cash burden = ₹3 Cr (fixed cash overhead) + ₹5 Cr (capex return) = ₹8 Crore = ₹8,00,00,000.",
                "Break-even volume = 80,000,000 / 1,000 = 80,000 units."
            ],
            "commonMistake": "Ignoring the required capital recovery return and only breaking even on operating overhead.",
            "interviewFrequency": "high", "estimatedSeconds": 75, "tags": ["break-even", "capex-justification"]
        }
    ]
    
    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "investment-case", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Which investment appraisal metric is universally considered the gold standard for shareholder value maximization?",
            "options": [
                "Internal Rate of Return (IRR)",
                "Net Present Value (NPV)",
                "Accounting Rate of Return (ARR)",
                "Simple Payback Period"
            ],
            "correctIndex": 1,
            "hint": "Which metric measures the absolute rupee addition to shareholder equity?",
            "solutionSteps": [
                "NPV directly measures the expected rupee increase in shareholder wealth at the firm's cost of capital.",
                "IRR, ARR, and Payback suffer from reinvestment rate assumptions, accounting distortions, and truncation bias respectively."
            ],
            "commonMistake": "Selecting IRR because executive decks often feature percentage returns.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["npv", "gold-standard"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "risk", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is the primary drawback of using the Simple Payback Period method alone?",
            "options": [
                "It is too complicated for non-financial managers to understand",
                "It completely ignores cash flows generated after the payback cutoff date and ignores the time value of money",
                "It cannot be calculated if cash flows are positive in the first year",
                "It requires knowledge of the company's precise tax bracket"
            ],
            "correctIndex": 1,
            "hint": "Think about what happens to a project in years 4 and 5 if payback is achieved in year 3.",
            "solutionSteps": [
                "Simple payback sums nominal cash flows without discounting (violating TVM).",
                "It discards all value creation that occurs after the initial outlay is recovered, penalizing long-life high-return assets."
            ],
            "commonMistake": "Believing payback is flawed because it requires complex algebra.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["payback", "limitations"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "go-no-go", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Under what condition can a project have multiple Internal Rates of Return (IRRs)?",
            "options": [
                "When the initial investment is financed with both debt and equity",
                "When project cash flows exhibit unconventional signs with negative net cash flows occurring in later years",
                "When the project's tax rate changes mid-way through its life",
                "When the company uses straight-line depreciation rather than accelerated tax depreciation"
            ],
            "correctIndex": 1,
            "hint": "Descartes' rule of signs in polynomial equations: sign changes in net cash flow series.",
            "solutionSteps": [
                "The IRR equation is a polynomial of degree n.",
                "Every time the cash flow sequence changes sign (from negative to positive or vice versa), a new real mathematical root (IRR) can arise."
            ],
            "commonMistake": "Thinking multiple IRRs happen when multiple investors are involved.",
            "interviewFrequency": "medium", "estimatedSeconds": 60, "tags": ["irr", "multiple-roots"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "scenario-analysis", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "In consultant case presentations, what is 'Reverse Stress-Testing' (Break-Even Sensitivity)?",
            "options": [
                "Calculating how much debt the client can take before defaulting",
                "Determining what key operating variable threshold would cause project NPV to hit exactly zero",
                "Running 10,000 Monte Carlo simulations on software without human oversight",
                "Reversing the historical balance sheet to check past journal entries"
            ],
            "correctIndex": 1,
            "hint": "Asking 'What has to be true for this deal to fail?'",
            "solutionSteps": [
                "Rather than asking 'What is NPV under assumption X?', reverse stress-testing solves for the failure threshold.",
                "Example: 'By how much can raw material prices rise before our NPV becomes negative?'"
            ],
            "commonMistake": "Confusing reverse stress testing with standard base case modeling.",
            "interviewFrequency": "high", "estimatedSeconds": 60, "tags": ["reverse-stress-testing", "sensitivity"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "strategic-fit", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "If a proposed plant investment has an estimated Profitability Index (PI) of 0.92, what should the financial recommendation be?",
            "options": [
                "Accept, because PI is positive",
                "Reject, because a PI less than 1.0 indicates that the present value of future cash inflows is less than the initial outlay",
                "Accept conditionally if payback is under 5 years",
                "Increase the discount rate until PI reaches 1.0"
            ],
            "correctIndex": 1,
            "hint": "PI = PV of Inflows / C0. If PV < C0, what does that mean for NPV?",
            "solutionSteps": [
                "PI = PV / C0.",
                "If PI < 1.0, then PV < C0, which means NPV = PV - C0 < 0.",
                "A project with PI < 1.0 destroys shareholder value and must be rejected."
            ],
            "commonMistake": "Thinking any positive PI (above 0) is acceptable.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["pi", "decision-rule"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "risk", "priority": "P1", "difficulty": "hard", "type": "numeric",
            "question": "An industrial pump project requires ₹10 Crore initial outlay. Year 1 cash inflow is ₹4 Cr, Year 2 is ₹5 Cr, and Year 3 is ₹6 Cr. At a cost of capital of 10%, calculate the project's Profitability Index (PI) (round to 2 decimal places).",
            "answer": 1.23, "check": "round((4/1.10 + 5/(1.10**2) + 6/(1.10**3)) / 10.0, 2)", "unit": "ratio", "tolerance": 0.02,
            "hint": "Compute PV of all inflows at 10% and divide by 10.",
            "solutionSteps": [
                "Yr 1 PV = 4 / 1.10 = 3.636 Cr.",
                "Yr 2 PV = 5 / (1.10^2) = 4.132 Cr.",
                "Yr 3 PV = 6 / (1.10^3) = 4.508 Cr.",
                "Total PV of inflows = 3.636 + 4.132 + 4.508 = ₹12.276 Crore.",
                "PI = 12.276 / 10.0 = 1.23."
            ],
            "commonMistake": "Dividing NPV (2.28) by initial cost instead of total PV of inflows (12.28).",
            "interviewFrequency": "medium", "estimatedSeconds": 75, "tags": ["pi", "cash-flow"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "investment-case", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "When assessing an investment case in an Indian corporate context, why must working capital requirements be modeled dynamically alongside fixed asset capex?",
            "options": [
                "Because Indian GST rules require working capital to be expensed on day one",
                "Because business growth ties up additional cash in trade receivables and inventory buffer representing a direct operational cash drain",
                "Because working capital is tax-deductible against capital gains",
                "Because banks in India do not lend against plant and machinery"
            ],
            "correctIndex": 1,
            "hint": "Expanding revenue requires carrying higher inventory and receivables.",
            "solutionSteps": [
                "As a new plant ramps up sales, inventory must be stocked and customers demand 45-60 day payment credit.",
                "This delta in Net Working Capital (ΔNWC) consumes cash and must be deducted from Free Cash Flow."
            ],
            "commonMistake": "Assuming working capital is an accounting entry that has no cash impact.",
            "interviewFrequency": "high", "estimatedSeconds": 60, "tags": ["working-capital", "cash-flow"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "go-no-go", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Which of the following represents the most persuasive 30-second opening for a board-level investment recommendation?",
            "options": [
                "We did a discounted cash flow model in Excel across four sheets and found an internal rate of return of 18.4%",
                "I recommend a conditional Go on this ₹50 Cr packaging plant: it generates ₹14 Cr in expected NPV at our 12% hurdle with downside protected by customer off-take agreements",
                "Let us look at the background history of the packaging industry over the past 15 years before discussing the numbers",
                "The client can choose Option A, Option B, or Option C as all of them have pros and cons"
            ],
            "correctIndex": 1,
            "hint": "Follow the Pyramid Principle / Answer-First communication model.",
            "solutionSteps": [
                "Executive communication demands Answer-First (recommendation), followed by quantified economic value and primary risk protection.",
                "Option B provides an unambiguous decision, key metric (NPV), and commercial risk mitigation in 20 seconds."
            ],
            "commonMistake": "Starting with methodology, excel details, or lengthy historical context.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["pyramid-principle", "executive-communication"]
        }
    ]
    
    write_questions_json(mod, lid, practice_qs, quiz_qs)
    
    # 2. Flashcards
    cards = [
        {"id": f"{lid}-f01", "topic": "framework", "deck": "concept", "priority": "P1", "front": "What are the four pillars of a comprehensive investment appraisal framework?", "back": "1. Strategic Fit (alignment, moat, option value)\n2. Financial Economics (NPV, IRR, Payback, PI)\n3. Risk & Downside (sensitivity, break-even, execution)\n4. Alternatives & Capital Rationing (buy vs lease, do nothing)."},
        {"id": f"{lid}-f02", "topic": "npv-vs-irr", "deck": "concept", "priority": "P1", "front": "Why is NPV preferred over IRR for capital allocation decisions?", "back": "NPV measures absolute shareholder wealth addition in currency units and assumes reinvestment at WACC. IRR assumes reinvestment at the IRR itself and misleads when comparing projects of different scales."},
        {"id": f"{lid}-f03", "topic": "profitability-index", "deck": "formula", "priority": "P1", "front": "What is the formula for Profitability Index (PI) and its decision rule?", "back": "PI = PV of Future Cash Inflows / Initial Outlay.\nDecision rule: Accept if PI > 1.0. Used to rank independent projects under capital budget constraints."},
        {"id": f"{lid}-f04", "topic": "payback", "deck": "formula", "priority": "P1", "front": "How do you calculate simple Payback Period?", "back": "Payback = Full years before full recovery + (Unrecovered cost at start of year / Cash flow during year). Measures liquidity horizon, but ignores TVM and cash flows beyond recovery."},
        {"id": f"{lid}-f05", "topic": "reverse-stress-test", "deck": "concept", "priority": "P1", "front": "What is 'Reverse Stress-Testing' in project appraisal?", "back": "Solving backwards for the exact operational threshold (e.g., minimum volume, maximum raw material price) where project NPV drops to exactly zero."},
        {"id": f"{lid}-f06", "topic": "cash-flows", "deck": "concept", "priority": "P1", "front": "How should sunk costs and cannibalization be treated in cash flow forecasts?", "back": "Sunk costs (past studies, prior tests) must be EXCLUDED because they cannot be recovered.\nCannibalization (lost margins from existing products) must be INCLUDED as an incremental cash outflow."},
        {"id": f"{lid}-f07", "topic": "real-options", "deck": "concept", "priority": "P1", "front": "What is 'Real Option Value' in a phased capital project?", "back": "The strategic value of managerial flexibility to expand, defer, contract, or abandon subsequent project phases based on market feedback after Phase 1."},
        {"id": f"{lid}-f08", "topic": "working-capital", "deck": "formula", "priority": "P1", "front": "How does Net Working Capital (NWC) impact investment appraisal?", "back": "Incremental revenue requires carrying inventory and receivables. Increase in NWC (ΔNWC) represents a cash outflow; release of NWC at project termination is a cash inflow."}
    ]
    write_flashcards_json(mod, lid, cards)
    
    # 3. Interview
    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "case", "priority": "P1",
            "question": "A client is debating between Project A (₹20 Cr outlay, 35% IRR, 3-year life) and Project B (₹100 Cr outlay, 22% IRR, 10-year life). The hurdle rate is 12%. Which project should they choose?",
            "whatInterviewerIsTesting": "Understanding of scale differences between NPV and IRR, incremental IRR logic, and capital rationing.",
            "modelAnswer": "They should choose based on incremental NPV, not standalone IRR. While Project A boasts a 35% IRR, Project B deploys 5x more capital at an attractive 22% return (10 percentage points above the 12% WACC) over a full decade. If the incremental ₹80 Crore investment in Project B generates an incremental IRR higher than the 12% hurdle rate, Project B creates far greater absolute rupee wealth for shareholders. Only if the client faces severe capital rationing and can reinvest the ₹80 Crore surplus into other 35% IRR projects should Project A be preferred.",
            "followUps": [
                {"q": "What if the client has a strict ₹20 Crore total capex budget this year?", "a": "Under a hard budget constraint of ₹20 Cr, Project B cannot be funded. Project A is selected, and its generated cash flows can fund future expansions."}
            ],
            "commonMistakes": ["Instantly picking Project A solely because 35% is higher than 22% without considering project scale and duration."]
        },
        {
            "id": f"{lid}-i02", "category": "technical", "priority": "P1",
            "question": "Walk me through how you would evaluate an acquisition or greenfield capex proposal in a 3-minute executive summary.",
            "whatInterviewerIsTesting": "Structured consulting communication, MECE framework application, and commercial risk balancing.",
            "modelAnswer": "I structure the evaluation into four pillars. First, Strategic Rationale: does this capex strengthen our competitive moat, enter a high-growth market, or protect critical supply chains? Second, Project Economics: I establish the baseline NPV at the client's WACC, verify that IRR comfortably clears the hurdle rate, and check the payback horizon. Third, Risk and Break-Even Sensitivity: I run reverse stress-testing to pinpoint the exact capacity utilization or price threshold where NPV turns negative. Fourth, Execution Feasibility and Alternatives: I compare the greenfield build against contract manufacturing, leasing, or joint ventures. I close with an answer-first recommendation, identifying the single most sensitive assumption and proposing phased milestones to mitigate downside.",
            "followUps": [
                {"q": "What is the single most important number in that executive pitch?", "a": "The break-even sensitivity driver: what threshold of volume or price causes NPV to hit zero."}
            ],
            "commonMistakes": ["Listing formulas (NPV = sum of discounted cash flows) instead of outlining a strategic business decision framework."]
        },
        {
            "id": f"{lid}-i03", "category": "case", "priority": "P1",
            "question": "Why might a company deliberately approve an investment with a negative standalone DCF NPV?",
            "whatInterviewerIsTesting": "Awareness of real options, platform strategy, and mandatory compliance capex.",
            "modelAnswer": "A company may rationally approve a negative-NPV project if it holds significant Real Option Value or regulatory necessity. For example, a pilot plant in a new geographic market may lose ₹2 Crore on a standalone DCF basis, but it establishes local regulatory licenses, vendor relationships, and distribution infrastructure. This grants the firm an asymmetric call option to execute a ₹50 Crore expansion if demand surges, while retaining the right to abandon with minimal loss if it does not. Other valid reasons include mandatory ESG/safety compliance, or pre-empting a competitor from locking up a strategic supply bottleneck.",
            "followUps": [
                {"q": "How do you value that pilot in a presentation?", "a": "Present it as Expanded NPV = Standalone DCF (-₹2 Cr) + Real Call Option Value (+₹15 Cr) = Net +₹13 Cr."}
            ],
            "commonMistakes": ["Insisting that finance theory strictly forbids ever investing in a negative NPV project under any circumstances."]
        },
        {
            "id": f"{lid}-i04", "category": "technical", "priority": "P1",
            "question": "How do you explain the difference between simple payback and discounted payback to a non-financial CEO?",
            "whatInterviewerIsTesting": "Clarity of intuitive explanation without confusing non-technical stakeholders.",
            "modelAnswer": "Simple payback tells you when you get your nominal rupee count back — if you spend ₹10 Crore and make ₹2.5 Crore a year, simple payback is 4 years. But that ignores the fact that ₹2.5 Crore received four years from now is worth far less than ₹2.5 Crore today due to inflation and your cost of capital. Discounted payback accounts for this: it discounts each future cash flow back to today's purchasing power before checking when the ₹10 Crore hole is filled. In reality, discounted payback might take 5.5 years, giving the CEO a realistic timeline of when the company's capital is truly back at breakeven.",
            "followUps": [
                {"q": "Which metric would a lender care about more?", "a": "Lenders care about discounted payback and debt service coverage because debt has an explicit compounding interest cost."}
            ],
            "commonMistakes": ["Using heavy jargon like 'discount factors' and 'annuity integrals' rather than simple rupee purchasing power intuition."]
        }
    ]
    write_interview_json(mod, lid, interview_qs)

def gen_m4_modelling_best_practice():
    lid = "m4-modelling-best-practice"
    mod = "m4"
    
    # 1. Questions (P0 requires >=15 practice, 10 quiz)
    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "colour-coding", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "According to standard investment banking and consulting modeling conventions, what color should font be for manual inputs and historical numbers?",
            "options": ["Blue", "Black", "Green", "Red"], "correctIndex": 0,
            "hint": "Blue for inputs, black for local formulas, green for external links.",
            "solutionSteps": [
                "Standard financial modeling convention dictates: Blue font for manual inputs and hardcodes.",
                "Black font for internal formulas within the same sheet.",
                "Green font for cross-sheet links."
            ],
            "commonMistake": "Thinking black is for inputs and blue is for links.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["formatting", "color-coding"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "no-hardcodes", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "An analyst extracts a hardcoded formula `=C10 * 1.12 + 8` into dynamic cells. If base revenue C10 is ₹50 Crore, growth rate is 12%, and new contract addition is ₹8 Crore, what is the resulting projected revenue in ₹ Crore?",
            "answer": 64.0, "check": "50 * 1.12 + 8", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Calculate 50 * 1.12 + 8.",
            "solutionSteps": [
                "Base revenue = ₹50 Cr.",
                "Growth factor = 1 + 0.12 = 1.12.",
                "Base organic growth = 50 * 1.12 = ₹56 Cr.",
                "Adding new contract = 56 + 8 = ₹64 Crore."
            ],
            "commonMistake": "Applying growth rate to the new contract addition as well: (50 + 8) * 1.12.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["formula-hygiene", "no-hardcodes"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "checks", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "A balance sheet check cell evaluates `=Total_Assets - (Total_Liabilities + Equity)`. If Total Assets are ₹824.50 Crore, Total Liabilities are ₹412.30 Crore, and Equity is ₹412.20 Crore, what is the absolute imbalance in ₹ Crore?",
            "answer": 0.0, "check": "round(824.50 - (412.30 + 412.20), 4)", "unit": "₹ Crore", "tolerance": 0.001,
            "hint": "Subtract liabilities and equity from assets.",
            "solutionSteps": [
                "Total Liabilities + Equity = 412.30 + 412.20 = ₹824.50 Cr.",
                "Total Assets = ₹824.50 Cr.",
                "Difference = 824.50 - 824.50 = ₹0.00 Cr."
            ],
            "commonMistake": "Adding liabilities and assets together.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["balance-check", "integrity"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "model-structure", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "In the FAST modelling standard, what does the acronym 'FAST' stand for?",
            "options": [
                "Flexible, Appropriate, Structured, Transparent",
                "Fast, Accurate, Simple, Timely",
                "Financial, Analytical, Strategic, Technical",
                "Formulaic, Automated, Scalable, Tested"
            ],
            "correctIndex": 0,
            "hint": "Focus on the four core architectural qualities of professional spreadsheets.",
            "solutionSteps": [
                "FAST stands for Flexible, Appropriate, Structured, Transparent.",
                "It is the globally recognized financial modeling standard championed by modeling institutes."
            ],
            "commonMistake": "Thinking 'Fast' refers to speed of typing formulas.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["fast-standard", "principles"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "audit", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "Which Excel keyboard shortcut opens the 'Go To Special' dialog to immediately highlight all hardcoded constants or formulas across a sheet?",
            "options": ["F5 then Alt+S", "Ctrl + F", "Alt + H + O + I", "F9"], "correctIndex": 0,
            "hint": "F5 opens Go To, then Special allows selecting Constants or Formulas.",
            "solutionSteps": [
                "Press F5 (or Ctrl+G) to open the Go To dialog.",
                "Click Special (Alt+S) to select Constants, Formulas, Blanks, or Precedents."
            ],
            "commonMistake": "Using Ctrl+F which only searches for specific text strings.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["excel-shortcuts", "audit"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "checks", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "A revolving credit facility has an opening balance of ₹15 Crore. During the year, the business generates ₹22 Crore in free cash flow before debt service. The facility has an agreement to sweep 100% of available cash towards debt repayment. What is the debt repayment amount in ₹ Crore?",
            "answer": 15.0, "check": "min(15.0, 22.0)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Repayment is bounded by MIN(Beginning Balance, Available Cash).",
            "solutionSteps": [
                "Beginning debt balance = ₹15 Cr.",
                "Available cash = ₹22 Cr.",
                "Repayment = MIN(15, 22) = ₹15 Crore.",
                "The business cannot repay more debt than it currently owes."
            ],
            "commonMistake": "Repaying the entire ₹22 Crore, creating a negative debt balance of -₹7 Cr.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["debt-corkscrew", "bounded-logic"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "model-structure", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "What is the recommended best practice for formatting timeline columns across multiple sheets in a 3-statement model?",
            "options": [
                "Place the timeline in whichever column has space on each sheet",
                "Ensure identical columns represent identical time periods across every single tab",
                "Alternate historical and forecast columns horizontally",
                "Stack balance sheet years vertically in rows rather than columns"
            ],
            "correctIndex": 1,
            "hint": "Consistency allows copy-pasting formulas across sheets without column misalignment.",
            "solutionSteps": [
                "Consistent timeline alignment is a cornerstone of professional modeling.",
                "If Column E represents FY25E on the Income Statement, it must represent FY25E on the Balance Sheet, Cash Flow, and Debt schedules."
            ],
            "commonMistake": "Aligning columns haphazardly, forcing complex offset formulas.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["structure", "timeline"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "no-hardcodes", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "Why is the practice of 'one formula per row' strictly enforced in institutional financial models?",
            "options": [
                "Because Excel crashes if a row has more than one formula",
                "Because users should be able to copy a formula across an entire forecast row without checking for hidden modifications in specific years",
                "Because auditors charge fees per unique formula",
                "Because it reduces file size by 90%"
            ],
            "correctIndex": 1,
            "hint": "If Year 3 has a different formula than Year 2 and Year 4, copy-pasting causes silent corruption.",
            "solutionSteps": [
                "One formula per row ensures that anyone auditing or updating the model can drag row formulas across new years reliably.",
                "Year-specific logic must be handled through dynamic flags or inputs, not by hardcoding a custom formula in a single column."
            ],
            "commonMistake": "Modifying Year 3 formula manually to account for a one-time acquisition.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["formula-consistency", "audit"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "checks", "priority": "P0", "difficulty": "hard", "type": "numeric",
            "question": "A model has four balance checks. Their deviations are: Check 1 = 0.002, Check 2 = -0.008, Check 3 = 0.005, Check 4 = -0.001. If the tolerance threshold is 0.010, what is the maximum absolute deviation across all checks (round to 3 decimal places)?",
            "answer": 0.008, "check": "max(abs(0.002), abs(-0.008), abs(0.005), abs(-0.001))", "unit": "deviation", "tolerance": 0.001,
            "hint": "Find the maximum of the absolute values of the four numbers.",
            "solutionSteps": [
                "Absolute values: |0.002| = 0.002, |-0.008| = 0.008, |0.005| = 0.005, |-0.001| = 0.001.",
                "Max absolute deviation = 0.008.",
                "Since 0.008 < 0.010, the master error check passes."
            ],
            "commonMistake": "Taking the maximum of signed numbers without absolute value, which would pick 0.005 and miss -0.008.",
            "interviewFrequency": "medium", "estimatedSeconds": 60, "tags": ["error-checks", "aggregation"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "audit", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "Instead of hiding sensitive or intermediate rows/columns, what Excel feature should be used to allow collapsible clean presentation?",
            "options": [
                "Data Grouping (Shift + Alt + Right Arrow)",
                "Changing text color to white",
                "Deleting the row and storing data on another sheet",
                "Setting column width to 0.1"
            ],
            "correctIndex": 0,
            "hint": "Grouping creates +/- outlines in the sheet margin that can be expanded or collapsed safely.",
            "solutionSteps": [
                "Data Grouping (Shift + Alt + Right Arrow) creates structured collapsible brackets.",
                "Unlike hidden rows, grouped rows are clearly visible on screen margins with outline numbers 1 and 2, preventing accidental overwrite."
            ],
            "commonMistake": "Right-clicking and selecting 'Hide', which obscures formulas from reviewers.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["grouping", "best-practice"]
        },
        {
            "id": f"{lid}-p11", "module": mod, "topic": "model-structure", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "A company has Gross PP&E of ₹120 Crore at the start of the year. Capex during the year is ₹30 Crore and Depreciation expense is ₹15 Crore. What is the ending Net PP&E if accumulated depreciation was ₹40 Crore at the start of the year in ₹ Crore?",
            "answer": 95.0, "check": "(120 - 40) + 30 - 15", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Ending Net PP&E = Beg Net PP&E + Capex - Depreciation.",
            "solutionSteps": [
                "Beginning Net PP&E = 120 - 40 = ₹80 Crore.",
                "Add Capex = +₹30 Crore.",
                "Less Depreciation = -₹15 Crore.",
                "Ending Net PP&E = 80 + 30 - 15 = ₹95 Crore."
            ],
            "commonMistake": "Adding depreciation instead of subtracting it from Net PP&E.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["ppe-corkscrew", "balance-sheet"]
        },
        {
            "id": f"{lid}-p12", "module": mod, "topic": "colour-coding", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "When linking cell D15 on the 'Forecast' sheet to cell B6 on the 'Assumptions' sheet, what font color should the formula in D15 ideally be formatted with under strict standards?",
            "options": ["Green", "Blue", "Black", "Orange"], "correctIndex": 0,
            "hint": "Cross-sheet links are colored green in standard Wall Street and consulting models.",
            "solutionSteps": [
                "Standard convention: Green font indicates an off-sheet link (referencing a different worksheet).",
                "Black font indicates an internal link (referencing cells on the same worksheet)."
            ],
            "commonMistake": "Using black for everything or confusing green with external workbook files.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["colour-coding", "off-sheet-links"]
        },
        {
            "id": f"{lid}-p13", "module": mod, "topic": "no-hardcodes", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "An operating lease schedule calculates rental payments using an inflation escalator. Year 1 lease is ₹10.0 Crore. The escalator is 5.0% annually. What is the lease expense in Year 3 in ₹ Crore (round to 2 decimal places)?",
            "answer": 11.03, "check": "round(10.0 * (1.05**2), 2)", "unit": "₹ Crore", "tolerance": 0.02,
            "hint": "Year 3 = Year 1 * (1 + g)^2.",
            "solutionSteps": [
                "Year 1 = ₹10.00 Cr.",
                "Year 2 = 10.00 * 1.05 = ₹10.50 Cr.",
                "Year 3 = 10.50 * 1.05 = ₹11.025 Cr.",
                "Rounded to 2 decimal places = ₹11.03 Crore."
            ],
            "commonMistake": "Multiplying by 1.15 (simple 3*5%) instead of compounding: 10 * 1.15 = 11.50.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["escalator", "compounding"]
        },
        {
            "id": f"{lid}-p14", "module": mod, "topic": "checks", "priority": "P0", "difficulty": "hard", "type": "mcq",
            "question": "How should an interest circularity reference between the Cash Flow Statement, Debt schedule, and Income Statement be handled without turning on iterative calculation?",
            "options": [
                "Base interest expense on beginning debt balance or provide a circularity toggle that switches between average and beginning balance",
                "Delete the interest line from the Income Statement",
                "Hardcode the interest expense number in black font",
                "Use the solver add-in on every sheet calculation"
            ],
            "correctIndex": 0,
            "hint": "Beginning balance interest avoids circularity entirely because it does not depend on current year ending cash.",
            "solutionSteps": [
                "Circularity arises because ending debt depends on ending cash, which depends on net income, which depends on interest.",
                "Calculating interest on beginning debt (or using a toggle to break the loop) eliminates circularity completely while keeping the model stable."
            ],
            "commonMistake": "Relying on Excel's 'Enable iterative calculation' checkbox, which hides real circular errors.",
            "interviewFrequency": "high", "estimatedSeconds": 60, "tags": ["circularity", "interest-toggle"]
        },
        {
            "id": f"{lid}-p15", "module": mod, "topic": "audit", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "A model review checklist assesses 5 categories worth 20 points each: Structure, Formatting, Checks, Formula Integrity, and Documentation. A model scores 18 in Structure, 14 in Formatting, 20 in Checks, 16 in Formula Integrity, and 12 in Documentation. What is the total audit score out of 100?",
            "answer": 80.0, "check": "float(18 + 14 + 20 + 16 + 12)", "unit": "points", "tolerance": 0.01,
            "hint": "Sum the scores across all five categories.",
            "solutionSteps": [
                "Total score = 18 + 14 + 20 + 16 + 12 = 80.",
                "Total possible = 100.",
                "Score percentage = 80%."
            ],
            "commonMistake": "Miscalculating the sum of five 2-digit numbers.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["model-audit", "scorecard"]
        },
        {
            "id": f"{lid}-p16", "module": mod, "topic": "model-structure", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "Why is it dangerous to link an active financial model to external workbooks located on someone else's personal computer drive?",
            "options": [
                "External links break with `#REF!` errors the moment the file is emailed to a client or opened on another laptop",
                "External links automatically erase all local formulas",
                "Excel limits workbooks to exactly one external link",
                "External links are blocked by Windows Defender"
            ],
            "correctIndex": 0,
            "hint": "C:\\Users\\John\\Documents\\Budget.xlsx will not exist on the client's laptop.",
            "solutionSteps": [
                "External workbook links create fragile file-path dependencies.",
                "When the model is shared, copied, or uploaded to a shared drive, the external paths break, filling the model with `#REF!` or `#VALUE!` errors."
            ],
            "commonMistake": "Assuming external links update automatically over email.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["external-links", "file-hygiene"]
        }
    ]
    
    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "colour-coding", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "In financial modeling standards, what does a red cell fill or red text typically indicate?",
            "options": [
                "An error alert, balance sheet mismatch, or out-of-bounds warning",
                "A cell that contains revenue data",
                "A cell that has been audited by a partner",
                "A cell containing foreign currency"
            ],
            "correctIndex": 0,
            "hint": "Red represents an alert or error requiring immediate attention.",
            "solutionSteps": [
                "Red is universally reserved for error flags, broken balance checks, and critical warnings."
            ],
            "commonMistake": "Using red for normal expenses like COGS or taxes.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["formatting", "error-color"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "no-hardcodes", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "Which of the following formulas represents the best modeling practice?",
            "options": [
                "`=C14 * (1 + Assumptions!$B$5)` where B5 is labeled 'Revenue Growth Rate' and formatted as `15.0%` in blue font",
                "`=C14 * 1.15` where 1.15 represents the 15% growth rate",
                "`=C14 * 1.15 + 2.5` where 2.5 is an unrecorded adjustment",
                "`=SUM(C14:C20) * 1.085`"
            ],
            "correctIndex": 0,
            "hint": "No hardcodes inside formulas; all drivers live in labeled assumption cells.",
            "solutionSteps": [
                "Option A separates inputs from calculation logic, allowing transparent audit and dynamic sensitivity analysis."
            ],
            "commonMistake": "Accepting Option B as 'close enough' for a quick model.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["formula-hygiene", "best-practice"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "checks", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "What is the primary purpose of a 'Checks' tab in a multi-sheet financial model?",
            "options": [
                "To consolidate all balance, cash, and schedule tie-outs in one central place with automated error alerts",
                "To print out physical bank checks for company vendors",
                "To store employee salary details",
                "To hold draft notes before copying them to PowerPoint"
            ],
            "correctIndex": 0,
            "hint": "A centralized dashboard for model integrity.",
            "solutionSteps": [
                "The Checks tab acts as the central diagnostic hub, gathering every mathematical balance check from across the model into a single master pass/fail flag."
            ],
            "commonMistake": "Scattering check cells randomly across 10 different tabs without consolidation.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["checks", "audit"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "model-structure", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "What does a 'corkscrew' structure refer to in financial modeling schedules?",
            "options": [
                "A roll-forward mechanism: Beginning Balance + Additions - Deductions = Ending Balance, where Ending Balance links to next period's Beginning Balance",
                "A spiral 3D chart used in client decks",
                "A circular reference that crashes Excel",
                "A formula that calculates compound interest in reverse"
            ],
            "correctIndex": 0,
            "hint": "Think of roll-forward schedules for PP&E, Debt, or Retained Earnings.",
            "solutionSteps": [
                "Corkscrew schedules roll forward balance sheet items cleanly across periods: Beg + Inflows - Outflows = End, with End becoming next year's Beg."
            ],
            "commonMistake": "Thinking corkscrews refer to circular formulas.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["corkscrew", "roll-forward"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "audit", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "When reviewing a third-party Excel model, what is the fastest way to trace which cells feed into a complex formula?",
            "options": [
                "Formulas > Trace Precedents (or keyboard shortcut `Ctrl + [`)",
                "Print out the spreadsheet and use a ruler",
                "Re-type the formula from memory",
                "Delete the sheet and check which other sheets show `#REF!`"
            ],
            "correctIndex": 0,
            "hint": "Trace Precedents draws audit arrows directly on the sheet.",
            "solutionSteps": [
                "Trace Precedents (`Ctrl + [` or Alt+M+P) draws blue arrows pointing from all precedent input cells directly to the active formula cell."
            ],
            "commonMistake": "Using Trace Dependents instead of Trace Precedents.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["trace-precedents", "excel-audit"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "checks", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "A model check tests if Retained Earnings rolls forward correctly: `=Beg_RE + Net_Income - Dividends - End_RE`. If Beg RE is ₹100 Cr, Net Income is ₹45 Cr, Dividends are ₹15 Cr, and End RE is recorded as ₹130 Cr, what is the check variance in ₹ Crore?",
            "answer": 0.0, "check": "100 + 45 - 15 - 130", "unit": "₹ Crore", "tolerance": 0.001,
            "hint": "100 + 45 - 15 - 130.",
            "solutionSteps": [
                "Expected End RE = 100 + 45 - 15 = ₹130 Cr.",
                "Recorded End RE = ₹130 Cr.",
                "Check variance = 130 - 130 = ₹0.00 Crore."
            ],
            "commonMistake": "Adding dividends to retained earnings instead of subtracting them.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["retained-earnings", "check"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "model-structure", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "Why should historical periods and forecast periods be clearly visually separated on a financial model?",
            "options": [
                "To prevent users from mistakenly editing audited historical data and to clarify where predictive drivers begin",
                "Because tax authorities only allow 3 columns per worksheet",
                "To make the sheet printable on black-and-white printers",
                "Because historical data must be stored in uppercase text"
            ],
            "correctIndex": 0,
            "hint": "Audited actuals are immutable; forecasts are scenario-driven.",
            "solutionSteps": [
                "Visual separation (distinct column borders, headers like FY24A vs FY25E, and color shading) protects historical actuals from accidental edits and highlights forecast assumptions."
            ],
            "commonMistake": "Assuming historical and forecast numbers can be mixed freely in the same row.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["actuals-vs-forecast", "visual-design"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "no-hardcodes", "priority": "P0", "difficulty": "hard", "type": "numeric",
            "question": "An analyst models working capital accounts receivable using DSO: `=Revenue * (DSO / 365)`. If projected revenue is ₹730 Crore and DSO is 45 days, what is the projected Accounts Receivable in ₹ Crore?",
            "answer": 90.0, "check": "730 * (45 / 365)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "730 * (45 / 365). Note 730 / 365 = 2.0.",
            "solutionSteps": [
                "Daily revenue = 730 / 365 = ₹2.0 Crore/day.",
                "Accounts Receivable = 2.0 * 45 = ₹90.0 Crore."
            ],
            "commonMistake": "Dividing by 360 instead of 365 or multiplying DSO by 365.",
            "interviewFrequency": "high", "estimatedSeconds": 60, "tags": ["dso", "working-capital"]
        },
        {
            "id": f"{lid}-q09", "module": mod, "topic": "audit", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "When stress-testing a financial model with extreme inputs to verify robustness, what happens in a well-built model when Revenue Growth is set to -50%?",
            "options": [
                "The model displays `#DIV/0!` errors across all operating schedules",
                "The model recalculates smoothly, shows reduced profits or losses, sweeps cash, draws revolver if needed, and balance checks remain zero",
                "The balance sheet immediately goes out of balance by 50%",
                "Excel crashes due to circular logic"
            ],
            "correctIndex": 1,
            "hint": "A robust model handles extreme downside without breaking mathematical integrity.",
            "solutionSteps": [
                "A resilient model uses bounds (MAX/MIN) on corkscrews and cash balances, ensuring that even under severe distress, the balance sheet balances and no `#DIV/0!` errors occur."
            ],
            "commonMistake": "Believing negative revenue growth naturally causes balance sheets to unbalance.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["stress-testing", "resilience"]
        },
        {
            "id": f"{lid}-q10", "module": mod, "topic": "model-structure", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "What is the recommended file naming convention for financial model version control?",
            "options": [
                "`ProjectName_Model_v1.0_2026-11-28.xlsx` with explicit version numbers and dates",
                "`Model_Final_final_v2_FINAL_USETHISONE.xlsx`",
                "`New Microsoft Excel Worksheet.xlsx`",
                "`Sheet1.xlsx`"
            ],
            "correctIndex": 0,
            "hint": "Professional version control includes project name, version tag, and ISO date.",
            "solutionSteps": [
                "Clear file naming conventions with semantic versioning (v1.0, v1.1) and dates prevent team members and clients from working on obsolete versions."
            ],
            "commonMistake": "Using ambiguous names like 'Final_v2_final'.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["version-control", "file-hygiene"]
        }
    ]
    
    write_questions_json(mod, lid, practice_qs, quiz_qs)
    
    # 2. Flashcards (10 cards)
    cards = [
        {"id": f"{lid}-f01", "topic": "fast-standard", "deck": "concept", "priority": "P0", "front": "What does the FAST modeling standard stand for?", "back": "Flexible (handles new scenarios and periods), Appropriate (fits decision purpose without needless complexity), Structured (Inputs -> Schedules -> Outputs), Transparent (readable, simple formulas)."},
        {"id": f"{lid}-f02", "topic": "color-coding", "deck": "concept", "priority": "P0", "front": "What is the universal color coding standard in institutional financial modeling?", "back": "Blue font = User inputs, historical numbers, hardcodes.\nBlack font = Formulas referencing cells on the current sheet.\nGreen font = Off-sheet links referencing other tabs.\nRed font/fill = Error flags and balance alerts."},
        {"id": f"{lid}-f03", "topic": "no-hardcodes", "deck": "concept", "priority": "P0", "front": "What is the 'Zero Hardcodes' rule?", "back": "Never embed raw numbers inside formulas (e.g., `=B14*1.15+4.5`). Every growth rate, inflation figure, or expense adjustment must sit in a labeled, blue-coded cell on the Assumptions sheet."},
        {"id": f"{lid}-f04", "topic": "corkscrew", "deck": "formula", "priority": "P0", "front": "What is a 'Corkscrew' schedule and where is it used?", "back": "A roll-forward schedule: Beginning Balance + Additions - Deductions = Ending Balance (with Ending Balance becoming next year's Beginning). Used for PP&E, Debt, Retained Earnings, and Tax Losses."},
        {"id": f"{lid}-f05", "topic": "bounded-logic", "deck": "formula", "priority": "P0", "front": "How do you prevent negative balances on debt or cash schedules?", "back": "Use bounded logic:\nRepayment = MIN(Beginning Debt, Available Cash Flow).\nEnding Balance = MAX(0, Beg + Inflows - Outflows)."},
        {"id": f"{lid}-f06", "topic": "circularity", "deck": "concept", "priority": "P0", "front": "How do you resolve interest expense circularity without iterative calculations?", "back": "Calculate interest on beginning-of-period debt, or implement an assumption toggle (1 = Average Balance, 0 = Beginning Balance) that can be switched to 0 during debugging."},
        {"id": f"{lid}-f07", "topic": "formula-hygiene", "deck": "concept", "priority": "P0", "front": "What is the 'one formula per row' rule?", "back": "Every cell in a forecast row must share the exact same formula syntax across timeline columns so that copying across years introduces zero silent logic errors."},
        {"id": f"{lid}-f08", "topic": "checks", "deck": "formula", "priority": "P0", "front": "What is the Master Integrity Check formula structure?", "back": "`=IF(MAX(ABS(Checks_Range)) < 0.01, \"OK\", \"ERROR\")`. Consolidates all balance sheet, cash tie-out, and roll-forward checks into a single master dashboard alert."},
        {"id": f"{lid}-f09", "topic": "audit", "deck": "concept", "priority": "P0", "front": "What are the 3 steps of a 10-Minute Model Audit?", "back": "1. F5 > Special > Constants to spot rogue hardcodes in calc rows.\n2. Verify Balance Sheet check row is zero across all columns.\n3. Run stress-test with extreme 0% and -50% growth inputs to verify bounds and error flags."},
        {"id": f"{lid}-f10", "topic": "client-diplomacy", "deck": "concept", "priority": "P0", "front": "How should you diplomatically tell a client their financial model is fragile?", "back": "Praise the strategic intent first, explain that structural fragility (buried hardcodes, circular loops) creates risks with lenders/investors, and offer to refactor into FAST layout with automated tie-outs."}
    ]
    write_flashcards_json(mod, lid, cards)
    
    # 3. Interview (4 questions)
    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P0",
            "question": "What is your approach to reviewing someone else's complex financial model in 10 minutes?",
            "whatInterviewerIsTesting": "Structured audit routine, diagnostic speed, and familiarity with Excel error vectors.",
            "modelAnswer": "I follow a structured 4-step diagnostic. First, I check structural integrity: does the Balance Sheet tie out across every single historical and forecast year (`Assets - Liab - Equity == 0`), and is there an automated Checks tab? Second, I scan for rogue hardcodes by hitting `F5 > Special > Constants` on calculation rows to spot numbers buried inside formulas. Third, I check timeline and formula consistency across columns to verify that row formulas don't randomly mutate halfway across the sheet. Fourth, I test dynamic sensitivity: I change a blue assumption cell — such as revenue growth or tax rate — and confirm that the change flows seamlessly through EBITDA, Net Income, Cash Flow, and Balance Sheet without triggering circularity or `#REF!` errors.",
            "followUps": [
                {"q": "What is the first thing you do if the balance sheet doesn't balance?", "a": "Check the magnitude of the difference: if it equals a known line item like Capex or Depreciation, that indicates an unlinked cash flow or non-cash item."}
            ],
            "commonMistakes": ["Saying you would read every single formula one cell at a time from top to bottom."]
        },
        {
            "id": f"{lid}-i02", "category": "technical", "priority": "P0",
            "question": "Why do institutional investors and private equity firms care so much about colour coding in Excel?",
            "whatInterviewerIsTesting": "Understanding of audit risk, modeling standards, and team collaboration protocols.",
            "modelAnswer": "Colour coding is not aesthetic decoration; it is a vital risk control protocol. When an associate or partner opens a 15-tab model during a live multi-million-dollar deal, they need to know within two seconds which cells are safe to edit (Blue inputs) and which cells are core mathematical infrastructure (Black formulas). If hardcodes are disguised in black font or formulas are overwritten, the model becomes an un-auditable black box. Green font tells the reviewer that a cell links to another sheet, drastically speeding up precedent tracing during due diligence.",
            "followUps": [
                {"q": "What color do you use for external workbook links?", "a": "Dark red or maroon font, warning reviewers of an external file dependency that could break over email."}
            ],
            "commonMistakes": ["Treating color coding as optional or subjective personal preference."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P0",
            "question": "How do you handle interest expense circularity in a three-statement model without turning on iterative calculation?",
            "whatInterviewerIsTesting": "Technical financial engineering knowledge, understanding of Excel recalculation loops.",
            "modelAnswer": "Iterative calculation is dangerous because it masks genuine accidental circular errors and can freeze Excel during large model recalculations. I avoid it by introducing a dedicated Circularity Toggle on the Assumptions tab. In production mode, interest is calculated on beginning debt balance (`Beg_Debt * Rate`), which has zero circularity because beginning debt is completely known from the prior period. Alternatively, if average debt is strictly requested, I write the formula with a toggle: `=IF(Toggle=1, AVERAGE(Beg_Debt, End_Debt)*Rate, Beg_Debt*Rate)`. If the model ever shows an error or gets stuck, switching the toggle to 0 instantly breaks the loop and stabilizes the workbook.",
            "followUps": [
                {"q": "Is beginning balance interest materially different from average balance in a stable business?", "a": "For a mature company with predictable cash flows, the difference between beginning and average balance interest is typically under 1-2% of net income, easily absorbed within normal modeling precision."}
            ],
            "commonMistakes": ["Recommending that the user simply check the 'Enable iterative calculation' box in Excel settings."]
        },
        {
            "id": f"{lid}-i04", "category": "fit", "priority": "P0",
            "question": "How would you handle a situation where a client insists their model is ready, but your checks show the balance sheet is out of balance by ₹50 Lakh in Year 3?",
            "whatInterviewerIsTesting": "Client diplomacy, stakeholder management, and professional integrity.",
            "modelAnswer": "I never confront a client with 'your model is broken'. Instead, I isolate the exact root cause first — usually an omitted non-cash item or working capital mismatch on the cash flow statement. Then I schedule a brief working call and say: 'Your commercial projections and operating drivers are compelling. While reviewing the cash flow mechanics for Year 3, I noticed that our cash reconciliation shows a minor ₹50 Lakh variance against the balance sheet, likely due to an unlinked depreciation or inventory movement. Let me plug that linkage so the balance sheet balances to the exact rupee, ensuring the investment committee has 100% confidence in your presentation.'",
            "followUps": [
                {"q": "What if the client tells you to ignore it because ₹50 Lakh is immaterial?", "a": "I politely explain that while ₹50 Lakh may seem immaterial in absolute terms, investment committees and lenders view an unbalanced sheet as a red flag that calls all other model outputs into question. Fixing it takes 5 minutes and protects the deal's credibility."}
            ],
            "commonMistakes": ["Blaming the client, embarrassing them in an email, or silently hiding the variance in an 'Other Assets' plug."]
        }
    ]
    write_interview_json(mod, lid, interview_qs)

def gen_m4_excel_three_statement_build():
    lid = "m4-excel-three-statement-build"
    mod = "m4"
    
    # 1. Questions (P1 requires >=10 practice, 8 quiz)
    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "three-statement-model", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A retail company has FY25 projected Revenue of ₹730 Crore and COGS of ₹438 Crore. Working capital assumptions are DSO = 40 days, DIO = 60 days, and DPO = 45 days (using 365 days). What is the projected Accounts Receivable at year-end in ₹ Crore?",
            "answer": 80.0, "check": "730 * (40 / 365)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "AR = Revenue * (DSO / 365).",
            "solutionSteps": [
                "Revenue = ₹730 Cr, DSO = 40 days.",
                "AR = 730 * (40 / 365).",
                "730 / 365 = 2.0.",
                "AR = 2.0 * 40 = ₹80.0 Crore."
            ],
            "commonMistake": "Using COGS instead of Revenue to calculate Accounts Receivable.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["ar", "dso", "working-capital"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "working-capital-schedule", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "Using the data from question 1 (COGS = ₹438 Crore, DIO = 60 days, DPO = 45 days, 365 days/year), what is the projected Inventory at year-end in ₹ Crore?",
            "answer": 72.0, "check": "438 * (60 / 365)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Inventory = COGS * (DIO / 365).",
            "solutionSteps": [
                "COGS = ₹438 Cr, DIO = 60 days.",
                "Inventory = 438 * (60 / 365).",
                "438 * 60 = 26,280.",
                "26,280 / 365 = ₹72.0 Crore."
            ],
            "commonMistake": "Using Revenue instead of COGS to calculate Inventory.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["inventory", "dio", "working-capital"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "working-capital-schedule", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "Using the data from question 1 (COGS = ₹438 Crore, DPO = 45 days, 365 days/year), what is the projected Accounts Payable at year-end in ₹ Crore?",
            "answer": 54.0, "check": "438 * (45 / 365)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "AP = COGS * (DPO / 365).",
            "solutionSteps": [
                "COGS = ₹438 Cr, DPO = 45 days.",
                "AP = 438 * (45 / 365).",
                "438 * 45 = 19,710.",
                "19,710 / 365 = ₹54.0 Crore."
            ],
            "commonMistake": "Using Revenue to calculate Accounts Payable.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["ap", "dpo", "working-capital"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "ppe-schedule", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "Apex Corp starts the year with Net PP&E of ₹150 Crore. Current year capital expenditures are ₹45 Crore and depreciation expense is ₹25 Crore. There were no asset sales. What is ending Net PP&E in ₹ Crore?",
            "answer": 170.0, "check": "150 + 45 - 25", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Ending Net PP&E = Beginning Net PP&E + Capex - Depreciation.",
            "solutionSteps": [
                "Beginning Net PP&E = ₹150 Cr.",
                "Add Capex = +₹45 Cr.",
                "Less Depreciation = -₹25 Cr.",
                "Ending Net PP&E = 150 + 45 - 25 = ₹170 Crore."
            ],
            "commonMistake": "Adding depreciation expense to Net PP&E instead of deducting it.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["ppe", "corkscrew"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "debt-schedule", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A term loan has an opening balance of ₹80 Crore. Scheduled principal repayment is ₹15 Crore per year. Interest is 10% per annum, calculated on the AVERAGE debt balance. What is the interest expense for the year in ₹ Crore?",
            "answer": 7.25, "check": "((80 + (80 - 15)) / 2) * 0.10", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Ending debt = 80 - 15 = 65. Average debt = (80 + 65) / 2. Interest = Avg Debt * 10%.",
            "solutionSteps": [
                "Beginning Debt = ₹80 Cr.",
                "Scheduled Repayment = ₹15 Cr.",
                "Ending Debt = 80 - 15 = ₹65 Cr.",
                "Average Debt = (80 + 65) / 2 = ₹72.50 Cr.",
                "Interest Expense = 72.50 * 10% = ₹7.25 Crore."
            ],
            "commonMistake": "Calculating interest on beginning debt (80 * 10% = 8.0) or ending debt (65 * 10% = 6.5).",
            "interviewFrequency": "high", "estimatedSeconds": 60, "tags": ["debt", "interest-expense"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "cash-sweep", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A company has beginning cash of ₹25 Crore. Cash flow from operations is ₹60 Crore, cash flow from investing is -₹30 Crore, and cash flow from financing is -₹20 Crore. What is the ending cash balance on the Balance Sheet in ₹ Crore?",
            "answer": 35.0, "check": "25 + 60 - 30 - 20", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Net change in cash = CFO + CFI + CFF. Ending cash = Beg cash + Net change.",
            "solutionSteps": [
                "Net change in cash = 60 + (-30) + (-20) = ₹10 Crore.",
                "Beginning cash = ₹25 Crore.",
                "Ending cash = 25 + 10 = ₹35 Crore."
            ],
            "commonMistake": "Forgetting to add beginning cash balance.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["cfs", "ending-cash"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "three-statement-model", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "Beginning Retained Earnings is ₹85 Crore. During the year, the firm earns Net Income of ₹30 Crore and pays out ₹10 Crore in dividends. What is the ending Retained Earnings in ₹ Crore?",
            "answer": 105.0, "check": "85 + 30 - 10", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Ending RE = Beg RE + Net Income - Dividends.",
            "solutionSteps": [
                "Beginning RE = ₹85 Cr.",
                "Add Net Income = +₹30 Cr.",
                "Less Dividends = -₹10 Cr.",
                "Ending RE = 85 + 30 - 10 = ₹105 Crore."
            ],
            "commonMistake": "Adding dividends to Retained Earnings.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["retained-earnings", "equity-rollforward"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "three-statement-model", "priority": "P1", "difficulty": "hard", "type": "mcq",
            "question": "If an analyst accidentally records capital expenditure as an operational expense on the Income Statement rather than capitalizing it on the Balance Sheet, what happens to the model?",
            "options": [
                "The Balance Sheet will still balance, but Net Income and operating cash flow will be understated while investing cash flow will be overstated",
                "The Balance Sheet check will immediately show an imbalance equal to the Capex amount",
                "Gross profit will turn negative automatically",
                "Excel will display a circular reference warning"
            ],
            "correctIndex": 0,
            "hint": "Expensing reduces net income and cash flow from operations by the exact same amount as investing cash flow increases.",
            "solutionSteps": [
                "Expensing capex reduces Net Income (and Retained Earnings) and reduces CFO by the exact same amount.",
                "Cash is reduced, Equity is reduced by the same amount, so the Balance Sheet still balances mathematically, but statement classifications and EBITDA are severely distorted."
            ],
            "commonMistake": "Assuming any accounting misclassification naturally causes the balance sheet to unbalance.",
            "interviewFrequency": "high", "estimatedSeconds": 75, "tags": ["statement-linkages", "accounting-error"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "debt-schedule", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "In a 3-statement model with an automated cash sweep, what formula should determine debt repayment from surplus cash?",
            "options": [
                "`=MIN(Beginning_Debt_Balance, MAX(0, Cash_Available_For_Debt_Service))`",
                "`=Cash_Available_For_Debt_Service`",
                "`=Beginning_Debt_Balance * 0.50`",
                "`=Total_Revenue - Total_Expenses`"
            ],
            "correctIndex": 0,
            "hint": "Repayment cannot exceed the beginning debt balance and cannot be negative if cash flow is negative.",
            "solutionSteps": [
                "Debt repayment must be bounded: you cannot repay more than the outstanding debt, and you cannot repay negative amounts if cash is negative.",
                "`=MIN(Beg_Debt, MAX(0, CFADS))` safely bounds the repayment between 0 and outstanding debt."
            ],
            "commonMistake": "Sweeping all cash available even when it exceeds the total debt owed.",
            "interviewFrequency": "high", "estimatedSeconds": 60, "tags": ["cash-sweep", "debt-formula"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "three-statement-model", "priority": "P1", "difficulty": "hard", "type": "numeric",
            "question": "A model's balance sheet check shows Total Assets = ₹520 Cr and Total Liabilities + Equity = ₹495 Cr (Difference = ₹25 Cr). The analyst discovers that ₹25 Cr of raw material inventory purchased on 60-day supplier credit was added to Inventory on the Balance Sheet, but omitted from Accounts Payable. Once Accounts Payable is updated to include the ₹25 Cr, what is the new balance sheet variance in ₹ Crore?",
            "answer": 0.0, "check": "520 - (495 + 25)", "unit": "₹ Crore", "tolerance": 0.001,
            "hint": "Adding 25 Cr to Accounts Payable increases Liabilities by 25 Cr.",
            "solutionSteps": [
                "Original Liabilities & Equity = ₹495 Cr.",
                "Adding ₹25 Cr to Accounts Payable increases Liabilities & Equity to 495 + 25 = ₹520 Cr.",
                "Total Assets = ₹520 Cr.",
                "New variance = 520 - 520 = ₹0.00 Crore."
            ],
            "commonMistake": "Subtracting 25 Cr from assets instead of adding to liabilities.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["balance-debugging", "tie-out"]
        },
        {
            "id": f"{lid}-p11", "module": mod, "topic": "ppe-schedule", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A company sells a machine that originally cost ₹40 Crore with accumulated depreciation of ₹30 Crore for ₹15 Crore cash. What is the accounting gain on sale of asset to be recorded on the Income Statement in ₹ Crore?",
            "answer": 5.0, "check": "15 - (40 - 30)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Gain = Sale Price - Net Book Value. NBV = Gross Cost - Accumulated Depreciation.",
            "solutionSteps": [
                "Gross cost = ₹40 Cr, Acc Depr = ₹30 Cr.",
                "Net Book Value (NBV) = 40 - 30 = ₹10 Crore.",
                "Cash Sale Proceeds = ₹15 Crore.",
                "Gain on sale = 15 - 10 = ₹5.0 Crore."
            ],
            "commonMistake": "Treating the entire ₹15 Crore cash sale as accounting profit.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["asset-disposal", "gain-on-sale"]
        },
        {
            "id": f"{lid}-p12", "module": mod, "topic": "three-statement-model", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "How is the Cash line item on the Balance Sheet linked in a properly integrated 3-statement model?",
            "options": [
                "It is dynamically linked directly to the Ending Cash Balance line on the Cash Flow Statement",
                "It is calculated as a plug formula: `Total Liabilities + Equity - All Other Assets`",
                "It is hardcoded from management's cash target",
                "It equals Net Income multiplied by the tax rate"
            ],
            "correctIndex": 0,
            "hint": "Cash flow drives balance sheet cash; never plug cash.",
            "solutionSteps": [
                "In institutional financial modeling, Balance Sheet Cash is strictly an output linked directly from the bottom of the Cash Flow Statement (`=CFS!Ending_Cash`)."
            ],
            "commonMistake": "Plugging cash to force the balance sheet to balance.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["cash-linkage", "best-practice"]
        }
    ]
    
    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "three-statement-model", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the very first step in constructing an integrated 3-statement model from scratch?",
            "options": [
                "Set up the Assumptions sheet with all historical numbers and forward-looking operational drivers",
                "Type the Balance Sheet line items",
                "Write the terminal value formula",
                "Create a PowerPoint summary slide"
            ],
            "correctIndex": 0,
            "hint": "The model engine cannot run without its inputs and drivers.",
            "solutionSteps": [
                "Step 1 is always setting up the Assumptions and historical inputs sheet, establishing the timeline and driver foundation."
            ],
            "commonMistake": "Jumping straight into typing statement formulas without drivers.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["order-of-build", "assumptions"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "working-capital-schedule", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "When Accounts Receivable increases by ₹15 Crore from FY24 to FY25, how does this affect the Cash Flow Statement?",
            "options": [
                "It is recorded as a ₹15 Crore cash outflow under Cash Flow from Operations",
                "It is recorded as a ₹15 Crore cash inflow under Cash Flow from Financing",
                "It has no impact on cash because revenue was already recognized",
                "It increases investing cash flow by ₹15 Crore"
            ],
            "correctIndex": 0,
            "hint": "Higher receivables means revenue was recognized but cash has not yet been collected.",
            "solutionSteps": [
                "An increase in an operating asset consumes cash.",
                "Because revenue recognized on the P&L exceeds cash collected, the increase in AR must be deducted from Net Income in CFO."
            ],
            "commonMistake": "Adding the increase in AR to cash flow because receivables are assets.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["cfo", "receivables"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "debt-schedule", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Why does calculating interest expense on average debt balance create a circular reference in a 3-statement model?",
            "options": [
                "Average debt depends on ending debt, which depends on ending cash, which depends on Net Income, which depends on interest expense",
                "Because Excel does not support the AVERAGE formula in financial sheets",
                "Because debt is tax-deductible in India",
                "Because banks only charge interest on round numbers"
            ],
            "correctIndex": 0,
            "hint": "Follow the loop: Interest -> Net Income -> Cash Flow -> Ending Debt -> Average Debt -> Interest.",
            "solutionSteps": [
                "The classic circularity loop: Interest affects Net Income, which affects Cash, which affects Debt repayment and Ending Debt, which feeds back into Average Debt and Interest."
            ],
            "commonMistake": "Thinking circularity is a bug in Excel rather than a genuine mathematical dependency.",
            "interviewFrequency": "high", "estimatedSeconds": 60, "tags": ["circularity", "debt-schedule"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "three-statement-model", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "If Total Assets are ₹650.0 Crore, Total Liabilities are ₹250.0 Crore, and Total Equity is ₹400.0 Crore, what is the value of the balance check formula `=Total_Assets - Total_Liabilities - Total_Equity` in ₹ Crore?",
            "answer": 0.0, "check": "650.0 - 250.0 - 400.0", "unit": "₹ Crore", "tolerance": 0.001,
            "hint": "650 - 250 - 400.",
            "solutionSteps": [
                "650 - 250 - 400 = 0.0 Crore.",
                "The balance sheet balances perfectly."
            ],
            "commonMistake": "Adding liabilities and equity together and subtracting assets in reverse.",
            "interviewFrequency": "easy", "estimatedSeconds": 30, "tags": ["balance-check", "accounting-identity"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "ppe-schedule", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Where does Capital Expenditure (Capex) appear on the three financial statements?",
            "options": [
                "As a cash outflow in Cash Flow from Investing (CFI) and as an addition to Gross PP&E on the Balance Sheet; it does not appear on the Income Statement",
                "As an operating expense on the Income Statement",
                "As a financing cash outflow on the Cash Flow Statement",
                "Directly in Retained Earnings"
            ],
            "correctIndex": 0,
            "hint": "Capex is capitalized, not expensed immediately.",
            "solutionSteps": [
                "Capex is capitalized: it flows to CFI on the cash flow statement and increases Gross PP&E on the balance sheet.",
                "Only the gradual depreciation of the asset touches the Income Statement over time."
            ],
            "commonMistake": "Looking for Capex as an expense line item on the Income Statement.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["capex", "statement-flow"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "cash-sweep", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A company has cash flow from operations of ₹80 Crore and Capex of ₹30 Crore. Minimum cash buffer required is ₹10 Crore. Beginning cash is already at the ₹10 Crore buffer. What is Free Cash Flow available for debt service / dividends in ₹ Crore?",
            "answer": 50.0, "check": "80.0 - 30.0", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "FCF = CFO - Capex.",
            "solutionSteps": [
                "CFO = ₹80 Cr.",
                "Capex = ₹30 Cr.",
                "Free cash flow = 80 - 30 = ₹50 Crore.",
                "Since beginning cash is already at minimum buffer, all ₹50 Cr is available for debt service or distribution."
            ],
            "commonMistake": "Deducting the ₹10 Cr cash buffer again even though it was already funded at the beginning of the period.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["fcf", "cash-sweep"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "three-statement-model", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "When debugging a balance sheet that is out of balance by exactly ₹14.0 Crore, which of the following is the most probable cause?",
            "options": [
                "A specific line item of ₹14.0 Crore was entered on the P&L or CFS but omitted from the Balance Sheet",
                "The analyst used Arial font instead of Calibri",
                "Excel auto-save corrupted the file",
                "The company changed auditors"
            ],
            "correctIndex": 0,
            "hint": "Imbalances always map directly to broken statement linkages.",
            "solutionSteps": [
                "A discrete imbalance of ₹14 Cr almost always corresponds to a specific ₹14 Cr cash flow or P&L line item (e.g., dividend, tax payment, or capex) that was not linked to its balance sheet counterpart."
            ],
            "commonMistake": "Re-building the entire model from scratch without checking individual line item magnitudes.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["debugging", "linkages"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "working-capital-schedule", "priority": "P1", "difficulty": "hard", "type": "numeric",
            "question": "In FY25, a firm reports COGS of ₹365 Crore and Accounts Payable increases from ₹40 Crore in FY24 to ₹50 Crore in FY25. How does this ₹10 Crore change in Accounts Payable affect Cash Flow from Operations in ₹ Crore?",
            "answer": 10.0, "check": "50.0 - 40.0", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Suppliers provided more trade credit, preserving cash.",
            "solutionSteps": [
                "An increase in Accounts Payable represents cash preserved because the firm has delayed paying its suppliers.",
                "Increase in AP = 50 - 40 = +₹10 Crore.",
                "It is added back as a positive cash inflow of ₹10.0 Crore in CFO."
            ],
            "commonMistake": "Treating increased payables as a cash outflow.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["ap", "cfo-inflow"]
        }
    ]
    
    write_questions_json(mod, lid, practice_qs, quiz_qs)
    
    # 2. Flashcards (8 cards)
    cards = [
        {"id": f"{lid}-f01", "topic": "order-of-build", "deck": "concept", "priority": "P1", "front": "What is the golden order of building a 3-statement financial model?", "back": "1. Assumptions & historical data\n2. Operating schedules (Revenue, Working Capital, PP&E, Debt)\n3. Income Statement\n4. Cash Flow Statement\n5. Balance Sheet (with Cash driven by CFS ending cash)."},
        {"id": f"{lid}-f02", "topic": "cash-linkage", "deck": "concept", "priority": "P1", "front": "Why should you NEVER plug Cash on the Balance Sheet?", "back": "Plugging cash masks fundamental modeling and linkage errors. In a sound model, Cash is driven strictly by CFS ending cash, and the Balance Sheet balances naturally via the accounting identity."},
        {"id": f"{lid}-f03", "topic": "cfo-working-capital", "deck": "formula", "priority": "P1", "front": "How do changes in Working Capital affect Cash Flow from Operations?", "back": "Increase in Current Assets (AR, Inv) = Cash Outflow (-).\nIncrease in Current Liabilities (AP) = Cash Inflow (+).\nFormula: CFO ΔNWC = -ΔAR - ΔInv + ΔAP."},
        {"id": f"{lid}-f04", "topic": "ppe-corkscrew", "deck": "formula", "priority": "P1", "front": "What is the PP&E roll-forward corkscrew equation?", "back": "Ending Net PP&E = Beginning Net PP&E + Capex - Depreciation Expense - Net Book Value of Disposals."},
        {"id": f"{lid}-f05", "topic": "retained-earnings", "deck": "formula", "priority": "P1", "front": "How does Retained Earnings link between the statements?", "back": "Ending Retained Earnings = Beginning Retained Earnings + Net Income (from P&L) - Dividends Paid (from CFS Financing)."},
        {"id": f"{lid}-f06", "topic": "circularity-resolution", "deck": "concept", "priority": "P1", "front": "Why does interest on average debt cause circularity and how is it resolved?", "back": "Interest affects Net Income -> Cash Flow -> Ending Debt -> Average Debt -> Interest. Resolved by basing interest on beginning debt or using a circularity toggle (1=Avg, 0=Beg)."},
        {"id": f"{lid}-f07", "topic": "ar-formula", "deck": "formula", "priority": "P1", "front": "What is the formula for Accounts Receivable based on DSO?", "back": "AR = Revenue * (DSO / 365). (Uses Revenue because receivables arise from credit sales)."},
        {"id": f"{lid}-f08", "topic": "inventory-ap-formula", "deck": "formula", "priority": "P1", "front": "What is the formula for Inventory and Accounts Payable based on DIO and DPO?", "back": "Inventory = COGS * (DIO / 365).\nAccounts Payable = COGS * (DPO / 365).\n(Both use COGS because inventory is valued at cost and payables reflect inventory purchases)."}
    ]
    write_flashcards_json(mod, lid, cards)
    
    # 3. Interview
    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P1",
            "question": "If you build a 3-statement model and the balance sheet is out of balance by ₹10 Crore, how do you debug it in under 2 minutes?",
            "whatInterviewerIsTesting": "Systematic accounting debugging methodology and speed.",
            "modelAnswer": "I follow a rapid 4-step diagnostic. First, I check if the imbalance is constant across all forecast years or appears in a single year. If it's constant, it's likely a balance sheet opening balance or historical equity typo. Second, I check the magnitude of the difference: is ₹10 Crore exactly equal to Capex, Depreciation, or Dividends? If so, that line item was entered on the P&L or CFS but omitted from the Balance Sheet. Third, I verify the Cash Flow sign conventions: was an increase in inventory accidentally added instead of subtracted in CFO? Fourth, I inspect the Retained Earnings roll-forward to confirm Net Income and Dividends tied out exactly. In 95% of cases, the error is an unlinked non-cash item or an inverted working capital sign.",
            "followUps": [
                {"q": "What if the difference is off by a strange decimal like ₹3.67 Crore?", "a": "Check tax expense or working capital change: usually an unlinked tax payable account or a rounding difference in inventory days."}
            ],
            "commonMistakes": ["Saying you would randomly click around cells or plug the ₹10 Crore into 'Other Current Assets'."]
        },
        {
            "id": f"{lid}-i02", "category": "technical", "priority": "P1",
            "question": "How do you model an automated cash sweep with a revolving credit line (revolver)?",
            "whatInterviewerIsTesting": "Advanced debt scheduling, cash waterfall mechanics, and bounded formula design.",
            "modelAnswer": "An automated cash sweep manages liquidity dynamically. I define a minimum operating cash buffer (e.g., ₹10 Crore). In any year where cash flow before financing would leave cash below ₹10 Crore, the model automatically draws on the Revolver: `Drawdown = MAX(0, Min_Cash - Projected_Cash)`. Conversely, if cash exceeds ₹10 Crore and there is an outstanding balance on the revolver or term debt, the surplus cash is swept to prepay principal: `Repayment = MIN(Outstanding_Debt, MAX(0, Projected_Cash - Min_Cash))`. This ensures the company never runs out of cash and surplus cash automatically deleverages the balance sheet.",
            "followUps": [
                {"q": "How do you prevent the revolver from creating a circular reference?", "a": "Base the revolver interest on the beginning-of-period revolver balance rather than ending balance."}
            ],
            "commonMistakes": ["Allowing debt repayment to exceed outstanding debt, resulting in negative debt balances."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P1",
            "question": "Why do Inventory and Accounts Payable link to COGS rather than Revenue?",
            "whatInterviewerIsTesting": "Deep understanding of accounting matching principles and working capital drivers.",
            "modelAnswer": "Because of matching and valuation accounting principles. Inventory is held on the Balance Sheet at cost (raw materials, direct labor, and manufacturing overhead), not at retail selling price; hence it must be driven by Cost of Goods Sold. Accounts Payable represents trade credit owed to suppliers for raw materials and component purchases, which directly feed into the cost of production (COGS). Linking them to Revenue would artificially distort working capital requirements by baking in the company's gross profit markup.",
            "followUps": [
                {"q": "Under what circumstance would you ever link payables to something other than COGS?", "a": "If SG&A contains substantial outsourced services on 30-day credit terms, a blended driver of COGS plus non-personnel SG&A can be used."}
            ],
            "commonMistakes": ["Assuming all working capital accounts are driven by Revenue."]
        },
        {
            "id": f"{lid}-i04", "category": "technical", "priority": "P1",
            "question": "Walk me through how a ₹100 Crore capital expenditure financed with ₹80 Crore debt and ₹20 Crore cash flows through the three statements.",
            "whatInterviewerIsTesting": "Mastery of 3-statement linkages, cash flows, and balance sheet debits/credits.",
            "modelAnswer": "On the Income Statement, there is zero immediate impact on operating profit or net income because capex is capitalized, though interest and depreciation will begin in subsequent periods. On the Cash Flow Statement: in CFI, there is a ₹100 Crore cash outflow for Capex; in CFF, there is an ₹80 Crore cash inflow from debt issuance. Net change in cash is negative ₹20 Crore (-100 + 80). On the Balance Sheet: Cash drops by ₹20 Crore, Net PP&E increases by ₹100 Crore, so Total Assets increase by net ₹80 Crore. On the liabilities side, Long-Term Debt increases by ₹80 Crore. Total Liabilities and Equity increase by ₹80 Crore, perfectly balancing the ₹80 Crore net asset increase.",
            "followUps": [
                {"q": "What happens in Year 2 when ₹10 Crore of straight-line depreciation is recorded?", "a": "P&L Net Income drops by ₹10 Cr * (1 - Tax); CFI has no capex; CFO adds back ₹10 Cr non-cash depr; Cash increases by tax shield; Net PP&E drops by ₹10 Cr; Balance sheet ties."}
            ],
            "commonMistakes": ["Recording the ₹100 Crore capex as an operating expense on the Income Statement."]
        }
    ]
    write_interview_json(mod, lid, interview_qs)

def gen_m4_ppt_worked_storylines():
    lid = "m4-ppt-worked-storylines"
    mod = "m4"
    
    # 1. Questions (P1 requires >=10 practice, 8 quiz)
    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "action-titles", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Which of the following represents an executive Action Title according to consulting presentation standards?",
            "options": [
                "Valuation Analysis and Comps Overview",
                "Target is fairly valued at ₹420–₹460 per share, offering a 15% margin of safety at current market prices",
                "Summary of Competitor Landscape in India",
                "Cost Reduction Initiatives"
            ],
            "correctIndex": 1,
            "hint": "An action title is a full declarative sentence stating an actionable conclusion, not a topic label.",
            "solutionSteps": [
                "Option B is an Action Title: it asserts a complete, quantified conclusion that the reader can absorb in 3 seconds.",
                "Options A, C, and D are passive topic labels that provide zero insight without reading the rest of the slide."
            ],
            "commonMistake": "Selecting short noun phrases because they look like traditional chapter titles.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["action-titles", "pyramid-principle"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "chart-choice", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Which chart type is standard for presenting the step-by-step walk from Reported EBITDA to Normalized Adjusted EBITDA during due diligence?",
            "options": [
                "Waterfall / Bridge Chart",
                "Pie Chart",
                "Scatter Plot",
                "Radar Chart"
            ],
            "correctIndex": 0,
            "hint": "A bridge chart shows positive and negative adjustments connecting a starting number to an ending number.",
            "solutionSteps": [
                "A Waterfall (or Bridge) chart visually displays starting reported EBITDA, sequential positive/negative adjustments (one-offs, owner perqs, FX), and final adjusted EBITDA."
            ],
            "commonMistake": "Using a pie chart or stacked bar chart which cannot show subtractions cleanly.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["waterfall", "bridge-chart"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "valuation-deck", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "In a valuation storyline, an analyst presents a normalized EBITDA of ₹60 Crore and recommends an acquisition multiple of 8.5x EV/EBITDA. If the target company has ₹110 Crore of debt and ₹20 Crore of cash, what is the implied Equity Value in ₹ Crore?",
            "answer": 420.0, "check": "(60 * 8.5) - (110 - 20)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "EV = EBITDA * Multiple. Equity Value = EV - Debt + Cash.",
            "solutionSteps": [
                "Enterprise Value (EV) = 60 * 8.5 = ₹510 Crore.",
                "Net Debt = 110 - 20 = ₹90 Crore.",
                "Equity Value = EV - Net Debt = 510 - 90 = ₹420 Crore."
            ],
            "commonMistake": "Adding debt and subtracting cash when bridging from EV to Equity Value.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["valuation-bridge", "equity-value"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "market-entry-deck", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A consumer brand market entry deck models unit economics per SKU: Retail price (MRP) is ₹200. Retailer margin is 30% of MRP, COGS is ₹60, and freight/logistics is ₹25. What is the contribution margin per unit in ₹?",
            "answer": 55.0, "check": "200 - (200 * 0.30) - 60 - 25", "unit": "₹", "tolerance": 0.01,
            "hint": "Retailer margin = 200 * 0.30 = 60. Net realized revenue = 200 - 60 = 140. Contribution = 140 - 60 - 25.",
            "solutionSteps": [
                "Retailer Margin = 200 * 30% = ₹60.",
                "Net Realized Revenue to brand = 200 - 60 = ₹140.",
                "Variable costs = ₹60 (COGS) + ₹25 (Freight) = ₹85.",
                "Contribution Margin = 140 - 85 = ₹55 per unit."
            ],
            "commonMistake": "Subtracting retailer margin from COGS instead of revenue.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["unit-economics", "market-entry"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "dd-summary", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A lender due diligence slide calculates Debt Service Coverage Ratio (DSCR). If Cash Flow Available for Debt Service (CFADS) is ₹45 Crore and annual debt service (principal repayment + interest) is ₹30 Crore, what is the DSCR ratio (round to 2 decimal places)?",
            "answer": 1.5, "check": "round(45.0 / 30.0, 2)", "unit": "x", "tolerance": 0.01,
            "hint": "DSCR = CFADS / Debt Service.",
            "solutionSteps": [
                "CFADS = ₹45 Crore.",
                "Debt Service = ₹30 Crore.",
                "DSCR = 45 / 30 = 1.50x."
            ],
            "commonMistake": "Dividing debt service by CFADS.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["dscr", "credit-dd"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "storyline", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is a 'Ghost Deck' in management consulting workflow?",
            "options": [
                "A draft slide deck created with empty chart placeholders and action titles before conducting deep financial modeling",
                "A slide deck that has been deleted from the company server",
                "An anonymous presentation sent to competitors",
                "A presentation used strictly for Halloween team events"
            ],
            "correctIndex": 0,
            "hint": "A storyboard created upfront to define what data needs to be gathered.",
            "solutionSteps": [
                "A ghost deck outlines the entire slide-by-slide storyline with hypotheses and empty chart frames before running models, ensuring analysis is targeted and efficient."
            ],
            "commonMistake": "Thinking ghost decks are completed presentations with hidden slides.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["ghost-deck", "storyline"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "valuation-deck", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Which chart type is universally expected by Private Equity investment committees to summarize multiple valuation methodology ranges side-by-side?",
            "options": [
                "Football Field Chart (horizontal floating bars)",
                "Doughnut Chart",
                "Area Chart",
                "Candlestick Chart"
            ],
            "correctIndex": 0,
            "hint": "Horizontal floating bars showing min and max per share values across DCF, Comps, Precedents, and 52-week range.",
            "solutionSteps": [
                "The Football Field chart displays valuation ranges (DCF, Trading Comps, Precedent Transactions, 52-week trading) as horizontal floating bars, allowing instant comparison."
            ],
            "commonMistake": "Using a standard vertical bar chart which cannot show floating ranges.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["football-field", "valuation"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "dd-summary", "priority": "P1", "difficulty": "hard", "type": "numeric",
            "question": "During quality of earnings due diligence, an analyst reviews a target company with reported EBITDA of ₹50 Crore. The audit uncovers: ₹8 Cr of non-recurring insurance claim gains, ₹3 Cr of personal family travel expensed to the company, and ₹5 Cr of capitalized software R&D that should have been expensed. What is the normalized Adjusted EBITDA in ₹ Crore?",
            "answer": 40.0, "check": "50 - 8 + 3 - 5", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Adjusted EBITDA = Reported EBITDA - Non-recurring gains + Personal expenses added back - R&D expensed.",
            "solutionSteps": [
                "Reported EBITDA = ₹50 Cr.",
                "Less: Non-recurring insurance gain = -₹8 Cr.",
                "Plus: Owner personal travel add-back = +₹3 Cr.",
                "Less: Capitalized R&D that must be expensed = -₹5 Cr.",
                "Adjusted EBITDA = 50 - 8 + 3 - 5 = ₹40.0 Crore."
            ],
            "commonMistake": "Adding the insurance gain or subtracting personal travel.",
            "interviewFrequency": "high", "estimatedSeconds": 60, "tags": ["qoe", "ebitda-normalization"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "action-titles", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "How should an analyst rewrite the passive slide header: 'Customer Concentration Analysis'?",
            "options": [
                "Top 3 clients account for 68% of total revenue, creating significant renewal vulnerability if key contracts are renegotiated",
                "Analysis of Customer Concentration Across Segments",
                "Customer Concentration: Chart 1 and Table 2",
                "Why Customer Concentration Matters to Lenders"
            ],
            "correctIndex": 0,
            "hint": "Provide a complete declarative sentence with quantified takeaway.",
            "solutionSteps": [
                "Option A is an Action Title: it quantifies the concentration (68%) and states the strategic business implication (renewal vulnerability)."
            ],
            "commonMistake": "Choosing Option B because it adds more words without asserting a conclusion.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["action-titles", "rewrite"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "market-entry-deck", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A market entry presentation shows that the total addressable market in India is ₹6,000 Crore. The client aims for a 2.5% market share by Year 3, yielding a 16% EBITDA margin. What is the projected Year 3 EBITDA in ₹ Crore?",
            "answer": 24.0, "check": "(6000 * 0.025) * 0.16", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Year 3 Revenue = 6000 * 2.5%. Year 3 EBITDA = Revenue * 16%.",
            "solutionSteps": [
                "Year 3 Revenue = 6,000 * 2.5% = ₹150 Crore.",
                "Year 3 EBITDA = 150 * 16% = ₹24.0 Crore."
            ],
            "commonMistake": "Multiplying 6000 directly by 16% without factoring in market share.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["tam", "market-entry"]
        },
        {
            "id": f"{lid}-p11", "module": mod, "topic": "storyline", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Under the SCQA framework popularized by Barbara Minto, in what order should an executive storyline unfold?",
            "options": [
                "Situation -> Complication -> Question -> Answer",
                "Answer -> Question -> Situation -> Complication",
                "Complication -> Data -> Analysis -> Solution",
                "Methodology -> Equations -> Results -> Conclusion"
            ],
            "correctIndex": 0,
            "hint": "Start with agreed baseline context, introduce the disruption, frame the core dilemma, and provide the answer.",
            "solutionSteps": [
                "Minto SCQA sequence: Situation (uncontroversial baseline), Complication (the catalyst or problem), Question (the strategic dilemma), Answer (the core recommendation)."
            ],
            "commonMistake": "Starting with methodology and technical equations.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["scqa", "pyramid-principle"]
        },
        {
            "id": f"{lid}-p12", "module": mod, "topic": "deck-outline", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is the primary objective of Slide 1 in a modern management consulting presentation deck?",
            "options": [
                "Deliver the headline recommendation and key findings immediately so busy executives understand the verdict in the first 30 seconds",
                "List the names of all junior analysts who worked on the model",
                "Show the corporate logo and legal disclaimers in 14-point font",
                "Explain the history of the consulting firm"
            ],
            "correctIndex": 0,
            "hint": "Answer-first communication ensures the audience grasps the core verdict immediately.",
            "solutionSteps": [
                "Executive communication is Answer-First. Slide 1 must deliver the complete recommendation and core quantitative support upfront, allowing executives to follow the subsequent evidence with context."
            ],
            "commonMistake": "Treating Slide 1 as a table of contents or firm credential dump.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["executive-summary", "slide-1"]
        }
    ]
    
    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "action-titles", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the key grammatical characteristic of an effective action title?",
            "options": [
                "It is a complete declarative sentence containing a subject, an active verb, and a clear takeaway",
                "It must be exactly two words long",
                "It must be phrased as a question",
                "It must contain Latin words"
            ],
            "correctIndex": 0,
            "hint": "Subject + verb + quantified finding.",
            "solutionSteps": [
                "An effective action title is a complete grammatical sentence that asserts an insight rather than just naming a topic."
            ],
            "commonMistake": "Writing fragments like 'Market Overview and Observations'.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["action-titles", "grammar"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "chart-choice", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "When presenting a comparison of 5 competitors across two independent continuous metrics (e.g., EBITDA Margin % vs Revenue Growth %), which chart format is best?",
            "options": [
                "2x2 Bubble / Scatter Matrix",
                "Pie Chart",
                "Waterfall Chart",
                "Area Chart"
            ],
            "correctIndex": 0,
            "hint": "X-axis = Margin, Y-axis = Growth, bubble size = revenue.",
            "solutionSteps": [
                "A 2x2 Bubble / Scatter plot maps competitors across two independent quantitative dimensions (e.g., Growth vs Profitability), allowing instant quadrant benchmarking."
            ],
            "commonMistake": "Trying to show two continuous metrics on a pie chart.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["scatter-plot", "competitor-matrix"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "valuation-deck", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "In an M&A valuation deck, the standalone equity value is ₹500 Crore. Operational synergies have an estimated net present value of ₹80 Crore. If the buyer pays a purchase price of ₹540 Crore, what is the net value created for the buyer in ₹ Crore?",
            "answer": 40.0, "check": "(500 + 80) - 540", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Net Value Created = Total Value (Standalone + Synergies) - Purchase Price.",
            "solutionSteps": [
                "Total value to buyer = Standalone (500) + Synergies (80) = ₹580 Crore.",
                "Purchase price paid = ₹540 Crore.",
                "Net value created = 580 - 540 = ₹40.0 Crore."
            ],
            "commonMistake": "Subtracting synergies from the purchase price.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["synergies", "value-creation"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "deck-outline", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "In an 8-slide executive deck, how many primary messages should a single slide attempt to convey?",
            "options": [
                "Exactly one primary message supported by relevant visual evidence",
                "At least five distinct messages to maximize slide space",
                "None; slides should only display raw data tables",
                "Ten messages in bullet points"
            ],
            "correctIndex": 0,
            "hint": "The 1-1-1 rule: One slide, one message, one clear takeaway.",
            "solutionSteps": [
                "Consulting decks follow the 1-1-1 rule: 1 slide = 1 central takeaway message supported by 1 primary chart or structured visual."
            ],
            "commonMistake": "Packing multiple unrelated messages onto one crowded slide.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["1-1-1-rule", "slide-hygiene"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "dd-summary", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "In a lender credit due diligence deck, why is it critical to compare Reported Net Income with Cash Flow from Operations (CFO) side by side?",
            "options": [
                "To expose aggressive revenue recognition and uncollected receivables: if Net Income is high but CFO is negative, the company is not generating real cash",
                "To satisfy Indian corporate filing colors",
                "Because lenders are legally forbidden from reading balance sheets",
                "To prove the company paid its taxes early"
            ],
            "correctIndex": 0,
            "hint": "Accounting profit does not pay debt service; cash does.",
            "solutionSteps": [
                "A classic due diligence red flag is positive accounting Net Income accompanied by negative operating cash flow, indicating that revenue is locked in uncollected receivables or inventory build-up."
            ],
            "commonMistake": "Assuming that high reported net income guarantees debt repayment capacity.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["qoe", "cash-vs-accrual"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "market-entry-deck", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A consumer brand market entry pilot requires ₹6 Crore in marketing spend and ₹2 Crore in working capital setup. If the pilot generates ₹3 Crore in contribution margin in Year 1 and ₹7 Crore in Year 2, what is the net cumulative 2-year profit before tax in ₹ Crore?",
            "answer": 2.0, "check": "(3 + 7) - (6 + 2)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Total Outlay = 6 + 2 = 8 Cr. Total Inflows = 3 + 7 = 10 Cr.",
            "solutionSteps": [
                "Total pilot investment = ₹6 Cr (marketing) + ₹2 Cr (setup) = ₹8.0 Crore.",
                "Cumulative contribution = 3 + 7 = ₹10.0 Crore.",
                "Cumulative net profit = 10.0 - 8.0 = ₹2.0 Crore."
            ],
            "commonMistake": "Ignoring the Year 1 marketing outlay.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["pilot-economics", "cumulative-profit"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "storyline", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the 'Horizontal Logic' (or Action Title run) of a presentation deck?",
            "options": [
                "Reading only the action titles of all slides in order forms a coherent, logical 60-second executive narrative",
                "The alignment of chart axis labels from left to right",
                "Printing the slides in landscape orientation",
                "The width of text boxes across the slide canvas"
            ],
            "correctIndex": 0,
            "hint": "If a CEO only reads the slide headers, the entire story should be clear.",
            "solutionSteps": [
                "Horizontal logic means that reading just the action titles across slides 1 through 8 tells a complete, compelling story from problem to recommendation without looking at the body."
            ],
            "commonMistake": "Thinking horizontal logic refers to landscape page orientation.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["horizontal-logic", "narrative"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "chart-choice", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Why are pie charts strongly discouraged in professional consulting presentations when showing more than 3-4 categories?",
            "options": [
                "Human perception is poor at comparing radial angles, making it difficult to distinguish relative slice sizes compared to horizontal bar charts",
                "Excel does not support 3D pie charts in modern versions",
                "Pie charts take up 4x more disk space",
                "Clients prefer square shapes over circles"
            ],
            "correctIndex": 0,
            "hint": "The human eye easily compares bar lengths along a common baseline, but struggles with angles.",
            "solutionSteps": [
                "Data visualization research proves that human perception judges linear lengths far more accurately than radial angles or slice areas.",
                "Horizontal bar charts sorted by size communicate categorical comparisons with much higher clarity."
            ],
            "commonMistake": "Believing pie charts are the best way to show any percentage data.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["chart-design", "pie-charts"]
        }
    ]
    
    write_questions_json(mod, lid, practice_qs, quiz_qs)
    
    # 2. Flashcards (8 cards)
    cards = [
        {"id": f"{lid}-f01", "topic": "action-titles", "deck": "concept", "priority": "P1", "front": "What is an Action Title and why is it mandatory?", "back": "A complete sentence at the top of a slide that states the key takeaway (e.g., 'Target is fairly valued at ₹420/share, offering a 15% safety margin'). Replaces passive topic labels so executives grasp the core point instantly."},
        {"id": f"{lid}-f02", "topic": "horizontal-logic", "deck": "concept", "priority": "P1", "front": "What is 'Horizontal Logic' across a presentation deck?", "back": "When you read only the action titles of all slides sequentially, they form a cohesive, persuasive narrative that makes sense without reading the body content."},
        {"id": f"{lid}-f03", "topic": "ghost-deck", "deck": "concept", "priority": "P1", "front": "What is a 'Ghost Deck'?", "back": "A storyboard created before data analysis: empty slide layouts with draft action titles and placeholder chart types, used to align the team on the narrative and direct analytical work efficiently."},
        {"id": f"{lid}-f04", "topic": "football-field", "deck": "concept", "priority": "P1", "front": "What is a Valuation Football Field chart?", "back": "A horizontal floating-bar chart comparing valuation ranges across multiple methodologies (DCF, Trading Comps, Precedents, 52-week trading range) against current share price."},
        {"id": f"{lid}-f05", "topic": "waterfall-chart", "deck": "concept", "priority": "P1", "front": "When should you use a Waterfall (Bridge) chart?", "back": "When explaining step-by-step additions and deductions connecting two metrics, such as Reported EBITDA to Adjusted EBITDA, or Enterprise Value to Equity Value."},
        {"id": f"{lid}-f06", "topic": "slide-design", "deck": "concept", "priority": "P1", "front": "What is the '1-1-1 Rule' for slide design?", "back": "1 Slide = 1 Core Message = 1 Supporting Chart / Visual. Prevents cluttered 'data graveyard' slides and maintains clear audience focus."},
        {"id": f"{lid}-f07", "topic": "credit-dd", "deck": "concept", "priority": "P1", "front": "What are the core components of a Lender Due Diligence Red-Flag deck?", "back": "1. Credit verdict (Leverage & DSCR)\n2. Customer concentration risks\n3. Working capital cash burn (CFO vs Net Income)\n4. Quality of earnings EBITDA haircuts\n5. Collateral recovery and covenant package."},
        {"id": f"{lid}-f08", "topic": "whiteboard-pitch", "deck": "concept", "priority": "P1", "front": "How do you sketch a 5-slide deck on a whiteboard in 5 minutes?", "back": "Draw 5 rectangles. In each: write the Action Title across the top, sketch a simple chart wireframe (KPI box, 2x2 matrix, Football field, Waterfall, or Gantt), and write a 1-line 'So What?' at the bottom."}
    ]
    write_flashcards_json(mod, lid, cards)
    
    # 3. Interview
    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "case", "priority": "P1",
            "question": "How do you convert a complex, 50-tab financial model into an 8-slide presentation for a board of directors?",
            "whatInterviewerIsTesting": "Executive synthesis, Pyramid Principle structuring, and audience adaptation.",
            "modelAnswer": "I never present the model's inner mechanics; I present the strategic decision that the model enables. I structure the 8 slides using the Pyramid Principle. Slide 1 states the headline recommendation and valuation range upfront. Slides 2 and 3 establish the market context and competitive moat. Slides 4 and 5 present the financial bridge and quality-of-earnings adjustments. Slide 6 features the valuation football field, showing where our proposed offer price sits relative to DCF and trading comps. Slide 7 breaks down the operational synergy roadmap, and Slide 8 outlines immediate execution risks and stage-gate milestones. Every slide has an action title, and all supporting technical sensitivities are relegated to an appendix.",
            "followUps": [
                {"q": "What do you do if a board member asks for cell-level sensitivity on WACC vs g?", "a": "Point directly to the backup sensitivity matrix in the Appendix, showing you have the rigorous mathematical backing ready."}
            ],
            "commonMistakes": ["Attempting to paste Excel screenshots of balance sheets or formula tables into PowerPoint slides."]
        },
        {
            "id": f"{lid}-i02", "category": "technical", "priority": "P1",
            "question": "What is the difference between a weak slide title and an executive action title? Give an example.",
            "whatInterviewerIsTesting": "Consulting communication standards and clarity of thought.",
            "modelAnswer": "A weak title is a passive topic label that tells the reader what the slide is about, but forces them to study the chart to figure out why it matters. For example: 'Working Capital Overview'. An executive action title is an active, complete sentence that delivers the conclusion directly. For example: 'DSO expanded from 65 to 110 days in FY24, locking ₹45 Crore of operational cash in uncollected government receivables.' An executive reading only the action title immediately understands the problem, the magnitude, and the business risk without reading further.",
            "followUps": [
                {"q": "Can an action title be two lines long?", "a": "Ideally it fits on one line or two compact lines, kept punchy and under 20 words."}
            ],
            "commonMistakes": ["Giving an example that is still just a noun phrase with adjectives rather than a complete declarative sentence."]
        },
        {
            "id": f"{lid}-i03", "category": "case", "priority": "P1",
            "question": "When presenting to a private equity investment committee, how do you defend an acquisition price that sits near the high end of the valuation range?",
            "whatInterviewerIsTesting": "Valuation defense, synergy quantification, and margin of safety logic.",
            "modelAnswer": "I defend it by anchoring on cash flow certainty and tangible operational synergies rather than aggressive multiple expansion. First, I demonstrate through the football field that while our offer is at the upper end of trading comps, it reflects a conservative DCF with an unlevered hurdle rate of 14% and a defensible terminal growth rate. Second, I walk through the EBITDA synergy bridge: we have identified ₹18 Crore of concrete cost synergies in procurement and logistics that de-risk the effective entry multiple from 11x to 8.2x by Year 2. Third, I present reverse sensitivity: even if revenue growth slows by 300 basis points, the investment still clears our 18% target IRR, proving the margin of safety.",
            "followUps": [
                {"q": "How do you prove synergies are achievable to skeptical partners?", "a": "Break synergies into Run-rate EBITDA vs One-time Implementation Costs, and tie each initiative to named accountable operational leaders."}
            ],
            "commonMistakes": ["Saying 'we have to pay whatever the seller demands to win the deal' without quantitative synergy backing."]
        },
        {
            "id": f"{lid}-i04", "category": "technical", "priority": "P1",
            "question": "Why is a Waterfall chart superior to a table when presenting due diligence EBITDA adjustments to a credit committee?",
            "whatInterviewerIsTesting": "Cognitive visual design and understanding of credit committee psychology.",
            "modelAnswer": "A credit committee reviews dozens of loan memos and needs to see the risk profile instantly. A table with 10 rows of numbers forces members to do mental arithmetic to grasp the cumulative damage. A Waterfall chart visually shows the tall pillar of Reported EBITDA, followed by red downward blocks for non-recurring gains, capitalized R&D, and uncollectible receivables, ending in a much shorter green pillar of Certified Cash EBITDA. The visual drop-off immediately communicates the severity of the quality-of-earnings haircut, anchoring the committee on actual debt-servicing capacity.",
            "followUps": [
                {"q": "What other chart would you pair with this in a credit deck?", "a": "A side-by-side bar chart showing Reported Net Income versus Cash Flow from Operations over the last 3 years."}
            ],
            "commonMistakes": ["Saying tables are better because they show exact decimals, missing the power of cognitive visual communication."]
        }
    ]
    write_interview_json(mod, lid, interview_qs)

def write_questions_json(mod, lid, practice, quiz):
    path = f"src/content/questions/{mod}/{lid}.json"
    data = {
        "lesson": lid,
        "module": mod,
        "practice": practice,
        "quiz": quiz
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Wrote questions: {path}")

def write_flashcards_json(mod, lid, cards):
    path = f"src/content/flashcards/{mod}/{lid}.json"
    data = {
        "lesson": lid,
        "module": mod,
        "cards": cards
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Wrote flashcards: {path}")

def write_interview_json(mod, lid, questions):
    path = f"src/content/interview/{mod}/{lid}.json"
    data = {
        "lesson": lid,
        "module": mod,
        "questions": questions
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Wrote interview: {path}")

if __name__ == "__main__":
    generate_all()
