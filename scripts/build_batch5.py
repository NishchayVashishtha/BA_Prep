"""
Script to build Batch 5:
1. m3-investment-appraisal-framework
2. m4-modelling-best-practice
3. m4-excel-three-statement-build
4. m4-ppt-worked-storylines
"""

import json
import os
import math

def build_batch5():
    print("Building Batch 5 content...")
    
    # -------------------------------------------------------------
    # 1. m3-investment-appraisal-framework
    # -------------------------------------------------------------
    build_m3_investment_appraisal()
    
    # -------------------------------------------------------------
    # 2. m4-modelling-best-practice
    # -------------------------------------------------------------
    build_m4_modelling_best_practice()
    
    # -------------------------------------------------------------
    # 3. m4-excel-three-statement-build
    # -------------------------------------------------------------
    build_m4_excel_three_statement_build()
    
    # -------------------------------------------------------------
    # 4. m4-ppt-worked-storylines
    # -------------------------------------------------------------
    build_m4_ppt_worked_storylines()
    
    print("Batch 5 complete!")

def build_m3_investment_appraisal():
    lesson_id = "m3-investment-appraisal-framework"
    mod = "m3"
    
    mdx_content = """---
id: m3-investment-appraisal-framework
module: m3
title: "Investment Appraisal Framework"
priority: P1
estMinutes: 25
prerequisites: [m2-capital-budgeting]
days: []
jd: "Conduct financial appraisal and commercial feasibility for client capital investments"
summary: Framework for evaluating investment decisions balancing financial returns (NPV, IRR, Payback, PI), scenario sensitivity, strategic fit, execution risks, and decisive go/no-go recommendations.
---

## TL;DR

<TLDR>

- Investment appraisal in consulting is never just calculating textbook NPV; it is a holistic decision framework assessing **Market Opportunity**, **Project Economics**, **Execution Capability**, and **Downside Risk**.
- Financial appraisal hinges on four key metrics: **NPV** (absolute rupee value added at WACC), **IRR** (hurdle rate comparison), **Payback / Discounted Payback** (liquidity and downside risk horizon), and **Profitability Index (PI)** (capital rationing efficiency).
- Always pair DCF project economics with **reverse stress-testing** (what has to be true for NPV to equal zero) and probabilistic scenario weighting (Bull, Base, Bear).
- Strategic intangibles frequently override pure standalone DCF: real option value (future expansion rights), platform capabilities, competitor pre-emption, and regulatory compliance.
- In interviews, deliver an answer-first recommendation: state Go or No-Go in the first 15 seconds, quantify the risk-adjusted return, and name the single assumption that makes or breaks the deal.

</TLDR>

## Learning objectives

- Apply a structured 4-pillar investment appraisal framework (Strategic Fit, Economics, Risks, Alternatives) to client capital allocations.
- Bridge quantitative metrics (NPV, IRR, Payback, Profitability Index) to executive board-level decisions under capital rationing.
- Conduct scenario-weighted expected return modeling and reverse stress-testing (break-even analysis).
- Evaluate strategic option value, scalability, and execution risks alongside financial cash flows.
- Structure and communicate a 3-minute executive investment committee recommendation.

## Why this matters at PS

At Preferred Square, Business Analysts evaluate multi-crore capital expenditure proposals, joint ventures, and plant expansions for corporate clients and private equity sponsors. While financial analysts calculate the IRR in a spreadsheet, consultants are hired to answer the executive question: *"Should our client invest ₹100 Crore in this greenfield facility or return capital to shareholders?"* You must translate spreadsheet cash flows into commercial probability, stress-test fragile volume assumptions, and defend an unambiguous recommendation to senior partners.

## L0 Intuition

Imagine you are evaluating whether to buy a commercial delivery van for your logistics business:

- **Financial Economics:** The van costs ₹15 Lakh and will generate ₹4 Lakh in annual net cash flow for 5 years. Does the discounted stream exceed your cost of capital (positive NPV)? Does the return beat your cost of debt (IRR greater than hurdle rate)?
- **Strategic Fit:** Does this van allow you to enter refrigerated pharma transport, unlocking a lucrative new client segment that competitors cannot service?
- **Risk and Scenario:** What happens if diesel prices jump 25% or vehicle utilization drops to 60% due to local warehouse delays? If the investment only breaks even at 90% capacity, it is fragile.
- **Alternatives and Opportunity Cost:** Could you lease the van instead, keeping ₹15 Lakh liquid to expand your sales team?

An investment decision is sound only when commercial strategy, robust cash flow economics, and risk tolerance align.

## L1 Mechanics

### 1. The 4-Pillar Investment Appraisal Structure

When presented with an investment case, structure your analysis around four MECE buckets:

```
                  ┌──────────────────────────────────────────────┐
                  │    Should the Client Invest? (Go / No-Go)    │
                  └──────────────────────┬───────────────────────┘
         ┌───────────────────┬───────────┴───────────┬───────────────────┐
         ▼                   ▼                       ▼                   ▼
  1. Strategic Fit    2. Financial Case       3. Risk & Downside   4. Alternatives
  • Core alignment    • NPV at Hurdle Rate    • Execution delays   • Buy vs Lease
  • Market growth     • IRR vs Cost of Cap    • Capex overruns     • Partner / JV
  • Moat / IP         • Payback & Liquidity   • Demand volatility  • Organic build
  • Option value      • Capital rationing(PI) • Macro / Regulatory • Do nothing
```

### 2. Core Quantitative Hurdle Metrics

| Metric | Formula | Decision Rule | Strategic Limitation |
| :--- | :--- | :--- | :--- |
| **Net Present Value (NPV)** | $\sum_{t=1}^n \frac{\text{CF}_t}{(1+r)^t} - C_0$ | Accept if $\text{NPV} > 0$ | Does not account for project scale or capital rationing. |
| **Internal Rate of Return (IRR)** | Rate $r$ where $\text{NPV} = 0$ | Accept if $\text{IRR} > \text{Hurdle}$ | Assumes intermediate cash flows reinvested at IRR; multiple IRRs on unconventional flows. |
| **Payback Period** | Years to recover initial $C_0$ | Accept if $\le \text{Threshold}$ | Ignores time value of money and all cash flows occurring after payback. |
| **Discounted Payback** | Years to recover $C_0$ using discounted CFs | Accept if $\le \text{Threshold}$ | Ignores cash flows beyond the break-even cut-off date. |
| **Profitability Index (PI)** | $\frac{\text{PV of Future Cash Flows}}{C_0}$ | Accept if $\text{PI} > 1.0$ | Best for ranking mutually independent projects under budget constraints. |

### 3. Scenario & Reverse Stress-Testing

Do not present a single DCF point estimate. Build a 3-scenario matrix:

$$\mathbb{E}[\text{NPV}] = p_{\text{Bull}} \times \text{NPV}_{\text{Bull}} + p_{\text{Base}} \times \text{NPV}_{\text{Base}} + p_{\text{Bear}} \times \text{NPV}_{\text{Bear}}$$

Then calculate the **Break-Even Driver**:
$$\text{Break-Even Capacity} = \frac{\text{Annual Capex Depreciation / Financing Cost} + \text{Fixed Overhead}}{\text{Unit Contribution Margin}}$$

## L2 Worked examples

### Example 1: Greenfield Plant Capital Appraisal

An automotive component manufacturer in Pune is evaluating a ₹100 Crore greenfield facility. 
- Cost of Capital ($WACC$): $12\%$
- Projected annual net free cash flows: Year 1: ₹30 Cr, Year 2: ₹35 Cr, Year 3: ₹40 Cr, Year 4: ₹45 Cr, Year 5: ₹50 Cr.

Calculate the project's NPV, simple Payback Period, and Profitability Index (PI).

**Step 1: Compute Present Value of Cash Flows**
- Year 1 PV: $30 / (1.12)^1 = 26.79$ Cr
- Year 2 PV: $35 / (1.12)^2 = 27.90$ Cr
- Year 3 PV: $40 / (1.12)^3 = 28.47$ Cr
- Year 4 PV: $45 / (1.12)^4 = 28.60$ Cr
- Year 5 PV: $50 / (1.12)^5 = 28.37$ Cr
- Total PV of Inflows: $26.79 + 27.90 + 28.47 + 28.60 + 28.37 = 140.13$ Cr

**Step 2: Compute NPV**
$$\text{NPV} = 140.13 - 100.00 = 40.13\text{ Crore}$$
<Result expr="round(sum([30/(1.12**1), 35/(1.12**2), 40/(1.12**3), 45/(1.12**4), 50/(1.12**5)]) - 100, 2)" value={40.13} />

**Step 3: Simple Payback Period**
- Year 1 cumulative: ₹30 Cr
- Year 2 cumulative: ₹65 Cr
- Year 3 cumulative: ₹105 Cr (crosses ₹100 Cr outlay)
- Fraction of Year 3: $(100 - 65) / 40 = 35 / 40 = 0.875$ years
- Payback: $2 + 0.88 = 2.88$ years.
<Result expr="round(2 + (100 - 65) / 40, 2)" value={2.88} />

**Step 4: Profitability Index (PI)**
$$\text{PI} = \frac{\text{PV of Cash Inflows}}{\text{Initial Outlay}} = \frac{140.13}{100.00} = 1.40$$
<Result expr="round(sum([30/(1.12**1), 35/(1.12**2), 40/(1.12**3), 45/(1.12**4), 50/(1.12**5)]) / 100, 2)" value={1.4} />

### Example 2: Scenario-Weighted Decision Matrix

A pharmaceuticals client is deciding whether to acquire an active pharmaceutical ingredient (API) patent for ₹50 Crore. Cash flows depend heavily on US FDA regulatory approval.
- Bull Case (Early FDA approval, high market share): Probability = 25%, NPV = ₹60 Crore.
- Base Case (Standard timeline, moderate share): Probability = 50%, NPV = ₹20 Crore.
- Bear Case (Regulatory query, 2-year delay): Probability = 25%, NPV = -₹35 Crore.

Calculate the probability-weighted expected NPV ($\mathbb{E}[\text{NPV}]$) and state the recommendation.

$$\mathbb{E}[\text{NPV}] = (0.25 \times 60) + (0.50 \times 20) + (0.25 \times -35)$$
$$\mathbb{E}[\text{NPV}] = 15.00 + 10.00 - 8.75 = 16.25\text{ Crore}$$
<Result expr="round(0.25 * 60 + 0.50 * 20 + 0.25 * (-35), 2)" value={16.25} />

**Recommendation:** While expected NPV is positive at ₹16.25 Crore, the bear case yields a substantial ₹35 Crore loss. The client should proceed only if they can structure the transaction as an earnout (e.g., ₹25 Cr upfront, ₹25 Cr upon FDA approval) to truncate downside exposure.

### Example 3: Break-Even Volume for Capital Expenditure

A consumer electronics manufacturer considers investing ₹20 Crore in an automated assembly line. 
- Annual fixed operating costs (maintenance, software, dedicated staff): ₹3 Crore/year.
- Selling price per unit: ₹2,500.
- Variable cost per unit: ₹1,500.
- Required annual debt service / target capex return: ₹5 Crore/year.

Calculate the unit contribution margin and the minimum annual production volume needed to break even on operating and capital commitments.

**Step 1: Unit Contribution Margin**
$$\text{CM} = 2,500 - 1,500 = ₹1,000\text{ per unit}$$
<Result expr="2500 - 1500" value={1000} />

**Step 2: Total Required Cash Cover**
$$\text{Total Required Cash Cover} = ₹3\text{ Cr (Fixed Costs)} + ₹5\text{ Cr (Target Return)} = ₹8\text{ Crore} = ₹8,00,00,000$$

**Step 3: Break-Even Units**
$$\text{Break-Even Volume} = \frac{80,000,000}{1,000} = 80,000\text{ units per year}$$
<Result expr="int((30000000 + 50000000) / 1000)" value={80000} />

### Example 4: Strategic Option Value vs Standalone NPV

A retail conglomerate is assessing a pilot pilot-store expansion in Tier-2 Indian cities requiring ₹10 Crore outlay.
- Standalone 3-year discounted cash flows yield an NPV of -₹1.5 Crore.
- However, if the pilot succeeds (60% probability), it unlocks an exclusive state-wide franchise right with an estimated expansion NPV of ₹30 Crore. If it fails (40% probability), the franchise is abandoned with zero further capex.

Evaluate the expanded investment decision including real option value.

**Expanded NPV calculation:**
$$\text{Expanded NPV} = \text{Standalone NPV} + \text{Option Value}$$
$$\text{Option Value} = 0.60 \times ₹30\text{ Cr} + 0.40 \times ₹0\text{ Cr} = ₹18.0\text{ Crore}$$
$$\text{Expanded Project NPV} = -1.5 + 18.0 = 16.5\text{ Crore}$$
<Result expr="round(-1.5 + 0.60 * 30, 2)" value={16.5} />

**Conclusion:** Rejecting the pilot based on standalone DCF (-₹1.5 Cr) would be a classic strategic error. The pilot buys an asymmetric call option worth ₹18 Crore for a net cost of ₹1.5 Crore.

## Common mistakes

- **Equating High IRR with Superior Value:** A ₹10 Lakh project with a 50% IRR generates far less absolute economic profit than a ₹100 Crore project with an 18% IRR. When capital is unconstrained, always maximize NPV, not IRR.
- **Ignoring Working Capital Cash Drag:** Counting plant machinery capex but forgetting that operating a larger factory requires ₹15 Crore of inventory and accounts receivable buffer from Day 1.
- **Treating Sunk Costs as Incremental:** Including ₹2 Crore already spent on market feasibility studies in the project's initial investment outflow. Sunk costs are irrecoverable and must be excluded.
- **Assuming Reinvestment at the IRR:** Using IRR to rank mutually exclusive projects without realizing that IRR assumes interim cash flows can be reinvested at 35% rather than the realistic cost of capital.
- **Neglecting Option Value:** Dismissing pilots or modular roll-outs because Phase 1 has a slightly negative standalone NPV.

## Practice questions

Test your understanding of investment appraisal, capital allocation, and scenario analysis.

## Mini quiz

Quick conceptual check on capital budgeting rules, hurdle rates, and strategic evaluation.

## L3 Interview angle

In case interviews or partner discussions at Preferred Square, investment appraisal questions are designed to test executive poise. Avoid reading formulas aloud. Use this 3-step delivery:

1. **State the Verdict First (5-10 sec):** *"I recommend a conditional Go on this ₹80 Crore packaging facility. At a 12% WACC, the project generates an expected NPV of ₹24 Crore with a 3.2-year payback."*
2. **Flag the Critical Pivot Assumption (15 sec):** *"However, the entire economic justification hinges on plant capacity utilization staying above 68%. If raw material supply bottlenecks reduce utilization to 55%, NPV turns negative ₹8 Crore."*
3. **Offer Concrete Risk Mitigation (20 sec):** *"To protect the client, I suggest phasing the capex: commit ₹45 Crore for Line 1 today, and release Phase 2 capital only after tying up 60% of output via long-term take-or-pay off-take contracts."*

## Further reading

- Review <L id="m2-capital-budgeting">Capital Budgeting: NPV, IRR & Payback</L> for fundamental formula mechanics.
- Study <L id="m3-feasibility-study">Feasibility Studies</L> to understand commercial and operational due diligence workflows.
- Explore <L id="m3-mece-issue-trees">MECE & Issue Trees</L> to structure multi-faceted strategic evaluation trees.
"""
    write_lesson(mod, lesson_id, mdx_content)
    
    # Questions
    questions_data = {
        "practice": [
            {
                "id": "m3-investment-appraisal-framework-q01",
                "module": "m3",
                "topic": "investment case",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A logistics firm evaluates a warehouse automation system costing ₹40 Crore. It generates annual net cash inflows of ₹12 Crore for 5 years. If the client's WACC is 10%, calculate the project's NPV in ₹ Crore (round to 2 decimal places).",
                "hint": "Use the annuity PV formula: PV = CF * [1 - (1+r)^(-n)] / r, then subtract initial cost.",
                "solutionSteps": [
                    "Identify initial cost C0 = ₹40 Cr, CF = ₹12 Cr/year, n = 5 years, r = 10%.",
                    "Annuity factor = [1 - (1.10)^(-5)] / 0.10 = [1 - 0.620921] / 0.10 = 3.790787.",
                    "PV of inflows = 12 * 3.790787 = ₹45.489 Cr.",
                    "NPV = 45.489 - 40.0 = ₹5.49 Crore."
                ],
                "commonMistake": "Forgetting to discount cash flows and calculating simple sum 12*5 - 40 = 20.",
                "answer": 5.49,
                "check": "abs(answer - 5.49) < 0.05"
            },
            {
                "id": "m3-investment-appraisal-framework-q02",
                "module": "m3",
                "topic": "go/no-go",
                "priority": "P1",
                "difficulty": "easy",
                "type": "numeric",
                "question": "An engineering firm invests ₹150 Lakh in tooling equipment. The equipment delivers net cash inflows of ₹40 Lakh in Year 1, ₹50 Lakh in Year 2, ₹60 Lakh in Year 3, and ₹70 Lakh in Year 4. What is the simple payback period in years?",
                "hint": "Accumulate cash inflows year by year until ₹150 Lakh is reached.",
                "solutionSteps": [
                    "Year 1 cumulative inflow = ₹40 Lakh.",
                    "Year 2 cumulative inflow = 40 + 50 = ₹90 Lakh.",
                    "Year 3 cumulative inflow = 90 + 60 = ₹150 Lakh.",
                    "Exact initial outlay of ₹150 Lakh is reached at the end of Year 3. Payback = 3.0 years."
                ],
                "commonMistake": "Dividing 150 by average cash flow instead of cumulative actuals.",
                "answer": 3.0,
                "check": "abs(answer - 3.0) < 0.01"
            },
            {
                "id": "m3-investment-appraisal-framework-q03",
                "module": "m3",
                "topic": "scenario analysis",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A private hospital considers adding an oncology wing. Scenario analysis indicates: Optimistic case (30% probability) NPV = ₹30 Cr; Base case (50% probability) NPV = ₹12 Cr; Pessimistic case (20% probability) NPV = -₹15 Cr. What is the expected NPV in ₹ Crore?",
                "hint": "Multiply each scenario NPV by its probability and sum them.",
                "solutionSteps": [
                    "Optimistic contribution = 0.30 * 30 = ₹9.0 Cr.",
                    "Base contribution = 0.50 * 12 = ₹6.0 Cr.",
                    "Pessimistic contribution = 0.20 * (-15) = -₹3.0 Cr.",
                    "Expected NPV = 9.0 + 6.0 - 3.0 = ₹12.0 Crore."
                ],
                "commonMistake": "Adding negative NPV as a positive number.",
                "answer": 12.0,
                "check": "abs(answer - 12.0) < 0.01"
            },
            {
                "id": "m3-investment-appraisal-framework-q04",
                "module": "m3",
                "topic": "risk",
                "priority": "P1",
                "difficulty": "hard",
                "type": "numeric",
                "question": "A steel manufacturer has a capital budget of ₹100 Crore. Project Alpha requires ₹60 Cr capex and yields a PV of inflows of ₹84 Cr (PI = 1.40). Project Beta requires ₹40 Cr capex and yields a PV of inflows of ₹60 Cr (PI = 1.50). Project Gamma requires ₹100 Cr capex and yields a PV of inflows of ₹135 Cr (PI = 1.35). Which combination or project maximizes total NPV within the budget, and what is that combined NPV in ₹ Crore?",
                "hint": "Evaluate total NPV of combining Alpha + Beta (₹100 Cr) versus single Gamma (₹100 Cr).",
                "solutionSteps": [
                    "NPV of Alpha = 84 - 60 = ₹24 Cr. Outlay = ₹60 Cr.",
                    "NPV of Beta = 60 - 40 = ₹20 Cr. Outlay = ₹40 Cr.",
                    "Combined Alpha + Beta outlay = 60 + 40 = ₹100 Cr. Total NPV = 24 + 20 = ₹44 Cr.",
                    "Gamma outlay = ₹100 Cr. NPV = 135 - 100 = ₹35 Cr.",
                    "Alpha + Beta yields higher total NPV (₹44 Cr vs ₹35 Cr)."
                ],
                "commonMistake": "Selecting Project Gamma because it has the largest single scale without checking divisible bundle.",
                "answer": 44.0,
                "check": "abs(answer - 44.0) < 0.01"
            },
            {
                "id": "m3-investment-appraisal-framework-q05",
                "module": "m3",
                "topic": "strategic fit",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A company requires a minimum Profitability Index (PI) of 1.25 to approve capital investments. If an IoT sensor project costs ₹8 Crore, what is the minimum present value of future cash inflows in ₹ Crore required to pass this threshold?",
                "hint": "PI = PV of Inflows / Initial Outlay. Solve for PV of Inflows.",
                "solutionSteps": [
                    "PI = PV / Initial Outlay.",
                    "1.25 = PV / 8.",
                    "PV = 1.25 * 8 = ₹10.0 Crore."
                ],
                "commonMistake": "Setting PV equal to NPV instead of total discounted gross cash flows.",
                "answer": 10.0,
                "check": "abs(answer - 10.0) < 0.01"
            },
            {
                "id": "m3-investment-appraisal-framework-q06",
                "module": "m3",
                "topic": "scenario analysis",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A consumer goods packaging project costs ₹25 Crore and yields constant annual net cash flows of ₹6 Crore. At a discount rate of 10%, calculate the Discounted Payback Period in years (round to 2 decimal places).",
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
                "answer": 5.66,
                "check": "abs(answer - 5.66) < 0.05"
            },
            {
                "id": "m3-investment-appraisal-framework-q07",
                "module": "m3",
                "topic": "go/no-go",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "When evaluating two mutually exclusive projects of differing scales (Project A costs ₹20 Cr with 28% IRR; Project B costs ₹100 Cr with 20% IRR; Hurdle rate is 10%), what is the correct capital budgeting rule?",
                "options": [
                    "Choose Project A because its IRR is 8 percentage points higher.",
                    "Choose Project B if the incremental cash flows from A to B generate an incremental IRR exceeding the 10% hurdle rate.",
                    "Choose Project A because it exposes less capital to downside risk.",
                    "Always choose the project with the shortest simple payback period."
                ],
                "hint": "For mutually exclusive projects, IRR can be misleading due to scale differences. Use incremental IRR or NPV.",
                "solutionSteps": [
                    "IRR alone cannot rank mutually exclusive projects of differing scale.",
                    "Project B deploys 5x more capital at an attractive 20% return (well above 10% hurdle).",
                    "The incremental investment of ₹80 Cr must yield an incremental IRR > 10% to add more absolute rupee value (higher NPV)."
                ],
                "commonMistake": "Blindly choosing the higher IRR without evaluating absolute rupee wealth creation.",
                "answer": "Choose Project B if the incremental cash flows from A to B generate an incremental IRR exceeding the 10% hurdle rate."
            },
            {
                "id": "m3-investment-appraisal-framework-q08",
                "module": "m3",
                "topic": "risk",
                "priority": "P1",
                "difficulty": "easy",
                "type": "mcq",
                "question": "Which of the following cash flow items should be EXCLUDED from a capital investment appraisal?",
                "options": [
                    "₹5 Crore spent on initial working capital buffer.",
                    "₹50 Lakh spent 6 months ago on an external market research report.",
                    "₹1 Crore annual cannibalization of existing product line gross profit.",
                    "₹2 Crore salvage value of equipment at the end of year 5."
                ],
                "hint": "Identify which cost has already been incurred and cannot be recovered regardless of the decision.",
                "solutionSteps": [
                    "Sunk costs are historical expenditures that cannot be changed by the present decision.",
                    "The ₹50 Lakh market study is a sunk cost and must be excluded.",
                    "Working capital, cannibalization, and salvage values are incremental future cash flows and must be included."
                ],
                "commonMistake": "Excluding cannibalization or working capital, which are true economic cash drains.",
                "answer": "₹50 Lakh spent 6 months ago on an external market research report."
            },
            {
                "id": "m3-investment-appraisal-framework-q09",
                "module": "m3",
                "topic": "strategic fit",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "What is the primary role of 'Real Option Value' in strategic investment appraisal?",
                "options": [
                    "It inflates the accounting net profit of the initial year to satisfy auditors.",
                    "It captures the strategic flexibility to expand, defer, or abandon subsequent phases based on future market feedback.",
                    "It eliminates the need for calculating discount rates in DCF models.",
                    "It converts debt repayments into tax-free equity distributions."
                ],
                "hint": "Real options value managerial flexibility under uncertainty.",
                "solutionSteps": [
                    "Traditional DCF assumes static management that commits to all phases from day 1.",
                    "Real option analysis values managerial flexibility: the ability to scale up if Phase 1 succeeds or abandon if market conditions sour."
                ],
                "commonMistake": "Confusing real options on physical assets with financial exchange-traded stock options.",
                "answer": "It captures the strategic flexibility to expand, defer, or abandon subsequent phases based on future market feedback."
            },
            {
                "id": "m3-investment-appraisal-framework-q10",
                "module": "m3",
                "topic": "go/no-go",
                "priority": "P1",
                "difficulty": "hard",
                "type": "numeric",
                "question": "A renewable energy company is evaluating a solar farm project. Initial outlay is ₹80 Crore. Expected annual EBITDA is ₹15 Crore for 10 years, with zero tax during the tax holiday. If the sponsor requires an IRR of at least 12%, does the project qualify, and what is the exact project IRR percentage (round to 2 decimal places)?",
                "hint": "Solve for r where 80 = 15 * [1 - (1+r)^(-10)] / r.",
                "solutionSteps": [
                    "Equation: 80 = 15 * [1 - (1+r)^(-10)] / r.",
                    "Annuity factor = 80 / 15 = 5.3333.",
                    "At 12%, factor is [1 - (1.12)^(-10)] / 0.12 = 5.6502.",
                    "At 14%, factor is [1 - (1.14)^(-10)] / 0.14 = 5.2161.",
                    "Interpolating between 13% and 14%: r = 13.43%.",
                    "IRR = 13.43%, which exceeds the 12% hurdle."
                ],
                "commonMistake": "Assuming simple return 15 / 80 = 18.75% as the project IRR.",
                "answer": 13.43,
                "check": "abs(answer - 13.43) < 0.1"
            }
        ],
        "quiz": [
            {
                "id": "m3-investment-appraisal-framework-q11",
                "module": "m3",
                "topic": "investment case",
                "priority": "P1",
                "difficulty": "easy",
                "type": "mcq",
                "question": "Which investment appraisal metric is generally considered the gold standard for shareholder value maximization?",
                "options": [
                    "Internal Rate of Return (IRR)",
                    "Net Present Value (NPV)",
                    "Accounting Rate of Return (ARR)",
                    "Simple Payback Period"
                ],
                "hint": "Which metric measures the absolute rupee addition to shareholder equity?",
                "solutionSteps": [
                    "NPV directly measures the expected rupee increase in shareholder wealth at the firm's cost of capital.",
                    "IRR, ARR, and Payback suffer from reinvestment rate assumptions, accounting distortions, and truncation bias respectively."
                ],
                "commonMistake": "Selecting IRR because executive decks often feature percentage returns.",
                "answer": "Net Present Value (NPV)"
            },
            {
                "id": "m3-investment-appraisal-framework-q12",
                "module": "m3",
                "topic": "risk",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "What is the primary drawback of using the Simple Payback Period method alone?",
                "options": [
                    "It is too complicated for non-financial managers to understand.",
                    "It completely ignores cash flows generated after the payback cutoff date and ignores the time value of money.",
                    "It cannot be calculated if cash flows are positive in the first year.",
                    "It requires knowledge of the company's precise tax bracket."
                ],
                "hint": "Think about what happens to a project in years 4 and 5 if payback is achieved in year 3.",
                "solutionSteps": [
                    "Simple payback sums nominal cash flows without discounting (violating TVM).",
                    "It discards all value creation that occurs after the initial outlay is recovered, penalizing long-life high-return assets."
                ],
                "commonMistake": "Believing payback is flawed because it requires complex algebra.",
                "answer": "It completely ignores cash flows generated after the payback cutoff date and ignores the time value of money."
            },
            {
                "id": "m3-investment-appraisal-framework-q13",
                "module": "m3",
                "topic": "go/no-go",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "Under what condition can a project have multiple Internal Rates of Return (IRRs)?",
                "options": [
                    "When the initial investment is financed with both debt and equity.",
                    "When project cash flows exhibit unconventional signs (e.g., negative cash flows occur in later years due to decommissioning or overhaul).",
                    "When the project's tax rate changes mid-way through its life.",
                    "When the company uses straight-line depreciation rather than accelerated tax depreciation."
                ],
                "hint": "Descartes' rule of signs in polynomial equations: sign changes in net cash flow series.",
                "solutionSteps": [
                    "The IRR equation is a polynomial of degree n.",
                    "Every time the cash flow sequence changes sign (from negative to positive or vice versa), a new real mathematical root (IRR) can arise."
                ],
                "commonMistake": "Thinking multiple IRRs happen when multiple investors are involved.",
                "answer": "When project cash flows exhibit unconventional signs (e.g., negative cash flows occur in later years due to decommissioning or overhaul)."
            },
            {
                "id": "m3-investment-appraisal-framework-q14",
                "module": "m3",
                "topic": "scenario analysis",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "In consultant case presentations, what is 'Reverse Stress-Testing' (Break-Even Sensitivity)?",
                "options": [
                    "Calculating how much debt the client can take before defaulting.",
                    "Determining what key operating variable (e.g., price drop, capacity utilization, input cost) would cause the project's NPV to hit exactly zero.",
                    "Running 10,000 Monte Carlo simulations on software without human oversight.",
                    "Reversing the historical balance sheet to check past journal entries."
                ],
                "hint": "Asking 'What has to be true for this deal to fail?'",
                "solutionSteps": [
                    "Rather than asking 'What is NPV under assumption X?', reverse stress-testing solves for the failure threshold.",
                    "Example: 'By how much can raw material prices rise before our NPV becomes negative?'"
                ],
                "commonMistake": "Confusing reverse stress testing with standard base case modeling.",
                "answer": "Determining what key operating variable (e.g., price drop, capacity utilization, input cost) would cause the project's NPV to hit exactly zero."
            },
            {
                "id": "m3-investment-appraisal-framework-q15",
                "module": "m3",
                "topic": "strategic fit",
                "priority": "P1",
                "difficulty": "easy",
                "type": "mcq",
                "question": "If a proposed plant investment has an estimated Profitability Index (PI) of 0.92, what should the financial recommendation be?",
                "options": [
                    "Accept, because PI is positive.",
                    "Reject, because a PI less than 1.0 indicates that the present value of future cash inflows is less than the initial outlay (negative NPV).",
                    "Accept conditionally if payback is under 5 years.",
                    "Increase the discount rate until PI reaches 1.0."
                ],
                "hint": "PI = PV of Inflows / C0. If PV < C0, what does that mean for NPV?",
                "solutionSteps": [
                    "PI = PV / C0.",
                    "If PI < 1.0, then PV < C0, which means NPV = PV - C0 < 0.",
                    "A project with PI < 1.0 destroys shareholder value and must be rejected."
                ],
                "commonMistake": "Thinking any positive PI (above 0) is acceptable.",
                "answer": "Reject, because a PI less than 1.0 indicates that the present value of future cash inflows is less than the initial outlay (negative NPV)."
            },
            {
                "id": "m3-investment-appraisal-framework-q16",
                "module": "m3",
                "topic": "risk",
                "priority": "P1",
                "difficulty": "hard",
                "type": "numeric",
                "question": "An industrial pump project requires ₹10 Crore initial outlay. Year 1 cash inflow is ₹4 Cr, Year 2 is ₹5 Cr, and Year 3 is ₹6 Cr. At a cost of capital of 10%, calculate the project's Profitability Index (PI) (round to 2 decimal places).",
                "hint": "Compute PV of all inflows at 10% and divide by 10.",
                "solutionSteps": [
                    "Yr 1 PV = 4 / 1.10 = 3.636 Cr.",
                    "Yr 2 PV = 5 / (1.10^2) = 4.132 Cr.",
                    "Yr 3 PV = 6 / (1.10^3) = 4.508 Cr.",
                    "Total PV of inflows = 3.636 + 4.132 + 4.508 = ₹12.276 Crore.",
                    "PI = 12.276 / 10.0 = 1.23."
                ],
                "commonMistake": "Dividing NPV (2.28) by initial cost instead of total PV of inflows (12.28).",
                "answer": 1.23,
                "check": "abs(answer - 1.23) < 0.02"
            },
            {
                "id": "m3-investment-appraisal-framework-q17",
                "module": "m3",
                "topic": "investment case",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "When assessing an investment case in an Indian corporate context, why must working capital requirements be modeled dynamically alongside fixed asset capex?",
                "options": [
                    "Because Indian GST rules require working capital to be expensed on day one.",
                    "Because business growth ties up additional cash in trade receivables and inventory buffer, representing a direct operational cash drain.",
                    "Because working capital is tax-deductible against capital gains.",
                    "Because banks in India do not lend against plant and machinery."
                ],
                "hint": "Expanding revenue requires carrying higher inventory and receivables.",
                "solutionSteps": [
                    "As a new plant ramps up sales, inventory must be stocked and customers demand 45-60 day payment credit.",
                    "This delta in Net Working Capital (ΔNWC) consumes cash and must be deducted from Free Cash Flow."
                ],
                "commonMistake": "Assuming working capital is an accounting entry that has no cash impact.",
                "answer": "Because business growth ties up additional cash in trade receivables and inventory buffer, representing a direct operational cash drain."
            },
            {
                "id": "m3-investment-appraisal-framework-q18",
                "module": "m3",
                "topic": "go/no-go",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "Which of the following represents the most persuasive 30-second opening for a board-level investment recommendation?",
                "options": [
                    "We did a discounted cash flow model in Excel across four sheets and found an internal rate of return of 18.4%.",
                    "I recommend moving forward with the ₹50 Cr packaging plant: it generates ₹14 Cr in expected NPV at our 12% hurdle, with downside protected by existing customer letters of intent.",
                    "Let's look at the background history of the packaging industry over the past 15 years before discussing the numbers.",
                    "The client can choose Option A, Option B, or Option C; all of them have pros and cons."
                ],
                "hint": "Follow the Pyramid Principle / Answer-First communication model.",
                "solutionSteps": [
                    "Executive communication demands Answer-First (recommendation), followed by quantified economic value and primary risk protection.",
                    "Option B provides an unambiguous decision, key metric (NPV), and commercial risk mitigation in 20 seconds."
                ],
                "commonMistake": "Starting with methodology, excel details, or lengthy historical context.",
                "answer": "I recommend moving forward with the ₹50 Cr packaging plant: it generates ₹14 Cr in expected NPV at our 12% hurdle, with downside protected by existing customer letters of intent."
            }
        ]
    }
    write_questions(mod, lesson_id, questions_data)
    
    # Flashcards
    flashcards_data = [
        {"front": "What are the four pillars of a comprehensive investment appraisal framework?", "back": "1. Strategic Fit (alignment, moat, option value)\n2. Financial Economics (NPV, IRR, Payback, PI)\n3. Risk & Downside (sensitivity, break-even, execution)\n4. Alternatives & Capital Rationing (buy vs lease, do nothing)."},
        {"front": "Why is NPV preferred over IRR for capital allocation decisions?", "back": "NPV measures absolute shareholder wealth addition in currency units and assumes reinvestment at WACC. IRR assumes reinvestment at the IRR itself and misleads when comparing projects of different scales."},
        {"front": "What is the formula for Profitability Index (PI) and its decision rule?", "back": "PI = PV of Future Cash Inflows / Initial Outlay.\nDecision rule: Accept if PI > 1.0. Used to rank independent projects under capital budget constraints."},
        {"front": "How do you calculate simple Payback Period?", "back": "Payback = Full years before full recovery + (Unrecovered cost at start of year / Cash flow during year). Measures liquidity horizon, but ignores TVM and cash flows beyond recovery."},
        {"front": "What is 'Reverse Stress-Testing' in project appraisal?", "back": "Solving backwards for the exact operational threshold (e.g., minimum volume, maximum raw material price) where project NPV drops to exactly zero."},
        {"front": "How should sunk costs and cannibalization be treated in cash flow forecasts?", "back": "Sunk costs (past studies, prior tests) must be EXCLUDED because they cannot be recovered.\nCannibalization (lost margins from existing products) must be INCLUDED as an incremental cash outflow."},
        {"front": "What is 'Real Option Value' in a phased capital project?", "back": "The strategic value of managerial flexibility to expand, defer, contract, or abandon subsequent project phases based on market feedback after Phase 1."},
        {"front": "How does Net Working Capital (NWC) impact investment appraisal?", "back": "Incremental revenue requires carrying inventory and receivables. Increase in NWC (ΔNWC) represents a cash outflow; release of NWC at project termination is a cash inflow."}
    ]
    write_flashcards(mod, lesson_id, flashcards_data)
    
    # Interview
    interview_data = [
        {
            "question": "A client is debating between Project A (₹20 Cr outlay, 35% IRR, 3-year life) and Project B (₹100 Cr outlay, 22% IRR, 10-year life). The hurdle rate is 12%. Which project should they choose?",
            "goodAnswer": "They should choose based on incremental NPV, not standalone IRR. While Project A boasts a 35% IRR, Project B deploys 5x more capital at an attractive 22% return (10 percentage points above the 12% WACC) over a full decade. If the incremental ₹80 Crore investment in Project B generates an incremental IRR higher than the 12% hurdle rate, Project B creates far greater absolute rupee wealth for shareholders. Only if the client faces severe capital rationing and can reinvest the ₹80 Crore surplus into other 35% IRR projects should Project A be preferred.",
            "commonPitfall": "Instantly picking Project A solely because 35% is higher than 22% without considering project scale and duration."
        },
        {
            "question": "Walk me through how you would evaluate an acquisition or greenfield capex proposal in a 3-minute executive summary.",
            "goodAnswer": "I structure the evaluation into four pillars. First, Strategic Rationale: does this capex strengthen our competitive moat, enter a high-growth market, or protect critical supply chains? Second, Project Economics: I establish the baseline NPV at the client's WACC, verify that IRR comfortably clears the hurdle rate, and check the payback horizon. Third, Risk and Break-Even Sensitivity: I run reverse stress-testing to pinpoint the exact capacity utilization or price threshold where NPV turns negative. Fourth, Execution Feasibility and Alternatives: I compare the greenfield build against contract manufacturing, leasing, or joint ventures. I close with an answer-first recommendation, identifying the single most sensitive assumption and proposing phased milestones to mitigate downside.",
            "commonPitfall": "Listing formulas (NPV = sum of discounted cash flows) instead of outlining a strategic business decision framework."
        },
        {
            "question": "Why might a company deliberately approve an investment with a negative standalone DCF NPV?",
            "goodAnswer": "A company may rationally approve a negative-NPV project if it holds significant Real Option Value or regulatory necessity. For example, a pilot plant in a new geographic market may lose ₹2 Crore on a standalone DCF basis, but it establishes local regulatory licenses, vendor relationships, and distribution infrastructure. This grants the firm an asymmetric call option to execute a ₹50 Crore expansion if demand surges, while retaining the right to abandon with minimal loss if it does not. Other valid reasons include mandatory ESG/safety compliance, or pre-empting a competitor from locking up a strategic supply bottleneck.",
            "commonPitfall": "Insisting that finance theory strictly forbids ever investing in a negative NPV project under any circumstances."
        },
        {
            "question": "How do you explain the difference between simple payback and discounted payback to a non-financial CEO?",
            "goodAnswer": "Simple payback tells you when you get your nominal rupee count back — if you spend ₹10 Crore and make ₹2.5 Crore a year, simple payback is 4 years. But that ignores the fact that ₹2.5 Crore received four years from now is worth far less than ₹2.5 Crore today due to inflation and your cost of capital. Discounted payback accounts for this: it discounts each future cash flow back to today's purchasing power before checking when the ₹10 Crore hole is filled. In reality, discounted payback might take 5.5 years, giving the CEO a realistic timeline of when the company's capital is truly back at breakeven.",
            "commonPitfall": "Using heavy jargon like 'discount factors' and 'annuity integrals' rather than simple rupee purchasing power intuition."
        }
    ]
    write_interview(mod, lesson_id, interview_data)

def build_m4_modelling_best_practice():
    lesson_id = "m4-modelling-best-practice"
    mod = "m4"
    
    mdx_content = """---
id: m4-modelling-best-practice
module: m4
title: "Modelling Best Practice"
priority: P0
estMinutes: 30
prerequisites: [m4-excel-core-functions]
days: [12]
jd: "Build robust, auditable financial and operational models adhering to FAST standards"
summary: Professional financial modelling standards: modular structure (Inputs, Calcs, Outputs), standard colour coding, zero hardcodes, dynamic corkscrews, balance and sanity checks, 10-minute model audit routine, and polite client feedback.
---

## TL;DR

<TLDR>

- A professional financial model must follow the **FAST** standard: **Flexible**, **Appropriate**, **Structured**, and **Transparent**.
- Model structure is strictly modular: **Inputs / Assumptions** (one sheet, blue text), **Calculations / Schedules** (black text, consistent timeline across columns), and **Outputs / Summaries** (charts, tables, KPIs).
- **Colour coding is non-negotiable:** Blue font for user inputs/hardcodes, Black font for formulas within the sheet, Green font for links to other sheets/tabs, and Red font for external data links or error flags.
- **Zero hardcodes inside formulas:** Never write `=B14 * 1.15 + 4.5`. The `15%` growth and `4.5` adjustment must live in labeled, blue-coded assumption cells.
- Build automated integrity checks into every sheet: Balance Sheet tie-out (`Total Assets - Total Liabilities - Equity == 0`), cash reconciliation, debt repayment caps (`MIN(Beginning_Debt, Available_Cash)`), and a master error flag `=IF(MAX(ABS(Checks))<0.01, "OK", "ERROR")`.
- Audit external models in 10 minutes using `F5 > Special > Constants / Formulas`, tracing precedents, and running stress tests with extreme zeros and negative inputs.

</TLDR>

## Learning objectives

- Design financial workbooks following the FAST modelling standard and strict modular tab architecture.
- Apply industry-standard colour coding conventions (Blue, Black, Green, Red) and named cell styles.
- Eliminate buried hardcodes, enforce one-formula-per-row consistency, and provide explicit unit/scale labels.
- Implement robust balance sheet checks, debt/PP&E corkscrews, and a master model error aggregation flag.
- Execute a structured 10-minute audit on third-party models to detect circularities, hardcodes, and broken links.
- Communicate fragile spreadsheet risks to clients and team members diplomatically without causing defensive pushback.

## Why this matters at PS

At Preferred Square, your financial models will be reviewed by Private Equity associates, corporate CFOs, and senior engagement managers. A model with hard-coded numbers buried in formulas or a balance sheet that fails to balance destroys consulting credibility instantly. Building models that are clean, transparent, and audit-ready in two minutes is the foundational hallmark of an elite Business Analyst.

## L0 Intuition

Think of building a financial model like assembling a commercial aircraft engine:

- **Inputs (The Control Panel):** Every knob, dial, and switch is gathered in one cockpit panel. If you need to increase cruising altitude (growth rate) or adjust fuel burn (operating margin), you turn a single labeled knob. You do not climb inside the engine turbine with a screwdriver to tweak an internal gear.
- **Calculations (The Turbines):** Internal components follow identical, predictable engineering patterns. Every row does one specific calculation across time without sudden formula changes halfway down the timeline.
- **Error Checks (The Warning System):** If engine pressure drops or oil leaks, a bright red warning light flashes on the pilot's dashboard immediately. You never wait for an engine failure mid-flight to realize the balance sheet did not tie.
- **Colour Coding (The Wiring Standard):** Electricians use red for live wires, black for neutral, and green for ground. In Excel, Blue is input, Black is formula, and Green is cross-sheet link.

## L1 Mechanics

### 1. The FAST Standard

```
   ┌─────────────────────────────────────────────────────────────────┐
   │                  THE FAST MODELLING STANDARD                    │
   ├─────────────────┬───────────────────────────────────────────────┤
   │ F = Flexible    │ Handles scenarios, new years, and revisions   │
   │ A = Appropriate │ Fits the decision purpose without over-detail │
   │ S = Structured  │ Inputs -> Schedules -> Financial Statements   │
   │ T = Transparent │ Simple, readable formulas; no hidden logic    │
   └─────────────────┴───────────────────────────────────────────────┘
```

### 2. Standard Tab Architecture

Every professional workbook should be split into distinct functional tabs:
1. `Cover & Index`: Model title, author, version history, color legend, and table of contents.
2. `Assumptions (Inputs)`: Blue font cells containing macro drivers, operational rates, tax rates, and scenario toggles.
3. `Schedules (Calculations)`: Revenue drivers, Working Capital, PP&E roll-forward, Debt corkscrew, and Tax depreciation.
4. `Statements (Financials)`: Income Statement, Balance Sheet, and Cash Flow Statement.
5. `Output & Summary`: Executive dashboards, sensitivity tables, valuation summaries, and football fields.
6. `Checks`: Centralized audit sheet consolidating all error flags across the model.

### 3. Non-Negotiable Formatting Conventions

- **Blue Text (`#0000FF`):** All manual inputs, historical numbers, and assumption percentages.
- **Black Text (`#000000`):** Formulas referencing cells on the current sheet.
- **Green Text (`#008000`):** Formulas linking to other sheets or workbooks.
- **Red Text / Fill (`#FF0000`):** Error flags, warning alerts, or broken links.
- **Light Yellow Fill (`#FFF2CC`):** Editable user input cells in template workbooks.
- **Scale and Currency Labels:** Every row header must state units explicitly: `Revenue (₹ Crore)`, `Headcount (Nos.)`, `DSO (Days)`.

### 4. Corkscrews and Bounded Logic

Never subtract debt repayment without bounding:
$$\text{Repayment} = \text{MIN}(\text{Beginning Debt Balance}, \text{Available Cash Flow})$$
$$\text{Ending Debt} = \text{Beginning Debt} + \text{Drawdowns} - \text{Repayment}$$

Never allow ending inventory or cash to become negative without an overdraft facility:
$$\text{Ending Inventory} = \text{MAX}(0, \text{Beginning Inventory} + \text{Purchases} - \text{COGS})$$

### 5. The Master Integrity Check

Consolidate all model checks into a master boolean on row 1 of every tab:
```excel
=IF(MAX(ABS(Checks!B4:B20)) < 0.01, "OK", "MODEL ERROR: CHECK BALANCES")
```

## L2 Worked examples

### Example 1: Eliminating Buried Hardcodes

An analyst authored this formula for FY25 SG&A expenses:
`=C12 * 1.18 + 5.2`
(Where `C12` is FY24 SG&A of ₹40.0 Cr, `1.18` represents 18% inflation, and `5.2` represents new office lease rent).

Refactor this formula according to FAST modeling standards.

**Remediation Steps:**
1. Extract assumptions to the `Assumptions` sheet:
   - Cell `Assumptions!B8`: Inflation Rate = `18.0%` (Blue font, formatted as `0.0%`).
   - Cell `Assumptions!B9`: New Lease Expense = `₹5.20 Cr` (Blue font, formatted as `#,##0.00`).
2. Rewrite the formula in cell `Forecast!D12` (FY25 SG&A):
   `=C12 * (1 + Assumptions!$B$8) + Assumptions!$B$9`
3. Result calculation:
   $$\text{SG&A}_{\text{FY25}} = 40.0 \times (1 + 0.18) + 5.20 = 47.20 + 5.20 = 52.40\text{ Crore}$$
<Result expr="round(40.0 * 1.18 + 5.2, 2)" value={52.4} />

### Example 2: Bounded Debt Corkscrew Schedule

A company starts FY25 with ₹35 Crore of Term Debt. Scheduled contractual amortization is ₹10 Crore/year. Cash available for debt service (CFADS) before debt repayment is ₹6 Crore.

Calculate the actual debt principal repaid and the ending debt balance.

**Step 1: Determine Repayment Constraint**
$$\text{Repayment} = \text{MIN}(\text{Scheduled Amortization}, \text{Available CFADS}) = \text{MIN}(10.0, 6.0) = ₹6.0\text{ Crore}$$
<Result expr="min(10.0, 6.0)" value={6.0} />

**Step 2: Ending Debt Corkscrew Balance**
$$\text{Ending Debt} = \text{Beginning Debt} - \text{Principal Repaid} = 35.0 - 6.0 = 29.0\text{ Crore}$$
<Result expr="35.0 - min(10.0, 6.0)" value={29.0} />

### Example 3: Master Error Flag Consolidation

A model has three critical integrity checks across three sheets:
- Check 1 (Balance Sheet tie-out): Assets ₹500.0 Cr vs Liab + Equity ₹500.0 Cr (Difference = ₹0.00 Cr).
- Check 2 (Cash Flow tie-out): CFS Ending Cash ₹45.2 Cr vs BS Cash ₹45.2 Cr (Difference = ₹0.00 Cr).
- Check 3 (Depreciation roll-forward): Schedule Depr ₹18.0 Cr vs P&L Depr ₹18.0 Cr (Difference = ₹0.00 Cr).

Express the master audit check formula and evaluate its output.

```excel
=IF(MAX(ABS(Check1), ABS(Check2), ABS(Check3)) < 0.01, 1, 0)
```
Since $\text{MAX}(|0.00|, |0.00|, |0.00|) = 0.00 < 0.01$, the flag evaluates to `1` ("OK").
<Result expr="int(max(abs(0.0), abs(0.0), abs(0.0)) < 0.01)" value={1} />

### Example 4: PP&E Roll-Forward Corkscrew

Apex Manufacturing has Gross PP&E of ₹200 Crore and Accumulated Depreciation of ₹60 Crore at the start of the year (Net PP&E = ₹140 Cr).
- Current year Capex: ₹25 Crore.
- Straight-line depreciation rate: 10% on opening Gross PP&E.
- Equipment disposal: Gross PP&E ₹10 Crore with accumulated depreciation of ₹8 Crore sold for ₹2 Crore cash (zero gain/loss).

Calculate ending Net PP&E.

**Step 1: Depreciation Expense**
$$\text{Depreciation} = 200 \times 10\% = ₹20.0\text{ Crore}$$
<Result expr="200 * 0.10" value={20.0} />

**Step 2: Ending Gross PP&E**
$$\text{Gross PP&E}_{\text{end}} = 200 + 25 (\text{Capex}) - 10 (\text{Disposal}) = ₹215.0\text{ Crore}$$
<Result expr="200 + 25 - 10" value={215.0} />

**Step 3: Ending Accumulated Depreciation**
$$\text{Acc Depr}_{\text{end}} = 60 + 20 (\text{Expense}) - 8 (\text{Disposal}) = ₹72.0\text{ Crore}$$
<Result expr="60 + 20 - 8" value={72.0} />

**Step 4: Ending Net PP&E**
$$\text{Net PP&E}_{\text{end}} = 215.0 - 72.0 = ₹143.0\text{ Crore}$$
<Result expr="(200 + 25 - 10) - (60 + 20 - 8)" value={143.0} />

### Example 5: Resolving Interest Expense Circularity

A model calculates Interest Expense based on the average debt balance:
$$\text{Interest Expense} = \text{Average Debt} \times \text{Interest Rate}$$
$$\text{Average Debt} = \frac{\text{Beginning Debt} + \text{Ending Debt}}{2}$$
However, Ending Debt depends on Ending Cash, which depends on Net Income, which depends on Interest Expense.

How should this circular reference be resolved cleanly without turning on Excel's fragile 'Iterative Calculation'?

**Solution Architecture:**
1. Insert a boolean toggle on the `Assumptions` sheet: `Circularity_Toggle` (1 = Average Balance, 0 = Beginning Balance).
2. Write the interest formula:
   ```excel
   =IF(Assumptions!$B$15=1, AVERAGE(Beg_Debt, End_Debt) * Rate, Beg_Debt * Rate)
   ```
3. When debugging or auditing the model, switch the toggle to `0`. If Beginning Debt is ₹100 Crore, Ending Debt is ₹80 Crore, and Rate is 9%:
   - With Toggle = 0: $\text{Interest} = 100 \times 9\% = ₹9.0\text{ Crore}$.
   - With Toggle = 1: $\text{Interest} = \frac{100 + 80}{2} \times 9\% = 90 \times 9\% = ₹8.10\text{ Crore}$.
<Result expr="round(((100 + 80) / 2) * 0.09, 2)" value={8.1} />

### Example 6: 10-Minute Model Audit Diagnostic Score

During due diligence, an analyst audits a 12-tab target company model using a 5-point diagnostic scorecard:
1. Hardcoded formula check (`F5 > Special > Constants` in calc rows): 0 points if hardcodes exist, 20 points if clean.
2. Balance sheet tie-out: 0 points if off by > ₹0.01 Cr, 25 points if exact tie.
3. Row consistency: 0 points if formulas change across columns, 20 points if uniform.
4. Circular reference count: 0 points if iterative calculation required, 20 points if clean corkscrews.
5. Error check presence: 0 points if no checks tab, 15 points if master alert exists.

The target model has 0 hardcodes (+20), ties out exactly (+25), but changes formulas in Year 3 (+0), requires iterative calculation (+0), and has no checks tab (+0).
Calculate the model audit score out of 100.

$$\text{Score} = 20 + 25 + 0 + 0 + 0 = 45 / 100\text{ (High Risk)}$$
<Result expr="20 + 25 + 0 + 0 + 0" value={45} />

## Common mistakes

- **Hiding Rows and Columns:** Hiding rows or columns to make a sheet look cleaner. Hidden cells frequently contain old broken formulas that create silent errors. Use Excel's Group feature (`Shift + Alt + Right Arrow`) instead.
- **Inconsistent Timeline Columns:** Starting Year 1 in Column D on the P&L, but Column E on the Balance Sheet. Every tab must use the exact same column for the same calendar/fiscal period.
- **Buried Numbers in SUM Functions:** Writing `=SUM(B4:B10) + 1500000`. The ₹15 Lakh number is completely invisible unless someone double-clicks into the formula bar.
- **Turning on Iterative Calculation to Fix Errors:** Enabling Excel's iterative calculation option to silence a circular reference caused by a genuine formula linkage mistake.
- **Mixing Current and Historical Dollars without Scale:** Forgetting to label whether figures are in ₹ Lakh, ₹ Crore, or Millions.

## Practice questions

Test your knowledge of financial modeling standards, FAST architecture, error checking, and audit techniques.

## Mini quiz

Quick conceptual questions on color codes, formula hygiene, corkscrews, and circularity.

## L3 Interview angle

In modeling rounds or technical interviews at Preferred Square, interviewers test your spreadsheet maturity and client diplomacy. When asked: *"How do you tell a client or senior director that their model is broken?"*

Use this professional response structure:
1. **Praise the Commercial Intent First:** *"The commercial logic and revenue driver architecture you've outlined here captures the market dynamics very clearly."*
2. **Frame the Fix as Executive Risk Protection:** *"To ensure this model stands up to scrutiny from lenders and the investment committee, I noticed a few structural elements — such as buried hardcodes and iterative circular loops — that make scenario analysis fragile."*
3. **Offer the Solution with Zero Finger-Pointing:** *"With your permission, I can refactor the workbook into a standard FAST layout with a centralized assumptions sheet and an automated balance tie-out tonight so we can stress-test valuation scenarios with complete confidence."*

## Further reading

- Review <L id="m4-excel-core-functions">Excel Core Functions</L> for INDEX/MATCH, XLOOKUP, and dynamic ranges.
- Study <L id="m4-excel-three-statement-build">Guided Excel Build: Three-Statement Model</L> for complete statement integration.
- Refer to <L id="m1-statement-linkages">Three Statements and Linkages</L> to master accounting balance mechanics.
"""
    write_lesson(mod, lesson_id, mdx_content)
    
    # Questions (P0 requires >=15 practice, 10 quiz)
    questions_data = {
        "practice": [
            {
                "id": "m4-modelling-best-practice-q01",
                "module": "m4",
                "topic": "colour coding",
                "priority": "P0",
                "difficulty": "easy",
                "type": "mcq",
                "question": "According to standard investment banking and consulting modeling conventions, what color should font be for manual inputs and historical numbers?",
                "options": ["Blue", "Black", "Green", "Red"],
                "hint": "Blue for inputs, black for local formulas, green for external links.",
                "solutionSteps": [
                    "Standard financial modeling convention dictates: Blue font for manual inputs and hardcodes.",
                    "Black font for internal formulas within the same sheet.",
                    "Green font for cross-sheet links."
                ],
                "commonMistake": "Thinking black is for inputs and blue is for links.",
                "answer": "Blue"
            },
            {
                "id": "m4-modelling-best-practice-q02",
                "module": "m4",
                "topic": "no hardcodes",
                "priority": "P0",
                "difficulty": "medium",
                "type": "numeric",
                "question": "An analyst extracts a hardcoded formula `=C10 * 1.12 + 8` into dynamic cells. If base revenue C10 is ₹50 Crore, growth rate is 12%, and new contract addition is ₹8 Crore, what is the resulting projected revenue in ₹ Crore?",
                "hint": "Calculate 50 * 1.12 + 8.",
                "solutionSteps": [
                    "Base revenue = ₹50 Cr.",
                    "Growth factor = 1 + 0.12 = 1.12.",
                    "Base organic growth = 50 * 1.12 = ₹56 Cr.",
                    "Adding new contract = 56 + 8 = ₹64 Crore."
                ],
                "commonMistake": "Applying growth rate to the new contract addition as well: (50 + 8) * 1.12.",
                "answer": 64.0,
                "check": "abs(answer - 64.0) < 0.01"
            },
            {
                "id": "m4-modelling-best-practice-q03",
                "module": "m4",
                "topic": "checks",
                "priority": "P0",
                "difficulty": "easy",
                "type": "numeric",
                "question": "A balance sheet check cell evaluates `=Total_Assets - (Total_Liabilities + Equity)`. If Total Assets are ₹824.50 Crore, Total Liabilities are ₹412.30 Crore, and Equity is ₹412.20 Crore, what is the absolute imbalance in ₹ Crore?",
                "hint": "Subtract liabilities and equity from assets.",
                "solutionSteps": [
                    "Total Liabilities + Equity = 412.30 + 412.20 = ₹824.50 Cr.",
                    "Total Assets = ₹824.50 Cr.",
                    "Difference = 824.50 - 824.50 = ₹0.00 Cr."
                ],
                "commonMistake": "Adding liabilities and assets together.",
                "answer": 0.0,
                "check": "abs(answer - 0.0) < 0.001"
            },
            {
                "id": "m4-modelling-best-practice-q04",
                "module": "m4",
                "topic": "model structure",
                "priority": "P0",
                "difficulty": "medium",
                "type": "mcq",
                "question": "In the FAST modelling standard, what does the acronym 'FAST' stand for?",
                "options": [
                    "Flexible, Appropriate, Structured, Transparent",
                    "Fast, Accurate, Simple, Timely",
                    "Financial, Analytical, Strategic, Technical",
                    "Formulaic, Automated, Scalable, Tested"
                ],
                "hint": "Focus on the four core architectural qualities of professional spreadsheets.",
                "solutionSteps": [
                    "FAST stands for Flexible, Appropriate, Structured, Transparent.",
                    "It is the globally recognized financial modeling standard championed by modeling institutes."
                ],
                "commonMistake": "Thinking 'Fast' refers to speed of typing formulas.",
                "answer": "Flexible, Appropriate, Structured, Transparent"
            },
            {
                "id": "m4-modelling-best-practice-q05",
                "module": "m4",
                "topic": "audit",
                "priority": "P0",
                "difficulty": "easy",
                "type": "mcq",
                "question": "Which Excel keyboard shortcut opens the 'Go To Special' dialog to immediately highlight all hardcoded constants or formulas across a sheet?",
                "options": ["F5 then Alt+S", "Ctrl + F", "Alt + H + O + I", "F9"],
                "hint": "F5 opens Go To, then Special allows selecting Constants or Formulas.",
                "solutionSteps": [
                    "Press F5 (or Ctrl+G) to open the Go To dialog.",
                    "Click Special (Alt+S) to select Constants, Formulas, Blanks, or Precedents."
                ],
                "commonMistake": "Using Ctrl+F which only searches for specific text strings.",
                "answer": "F5 then Alt+S"
            },
            {
                "id": "m4-modelling-best-practice-q06",
                "module": "m4",
                "topic": "checks",
                "priority": "P0",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A revolving credit facility has an opening balance of ₹15 Crore. During the year, the business generates ₹22 Crore in free cash flow before debt service. The facility has an agreement to sweep 100% of available cash towards debt repayment. What is the debt repayment amount in ₹ Crore?",
                "hint": "Repayment is bounded by MIN(Beginning Balance, Available Cash).",
                "solutionSteps": [
                    "Beginning debt balance = ₹15 Cr.",
                    "Available cash = ₹22 Cr.",
                    "Repayment = MIN(15, 22) = ₹15 Crore.",
                    "The business cannot repay more debt than it currently owes."
                ],
                "commonMistake": "Repaying the entire ₹22 Crore, creating a negative debt balance of -₹7 Cr.",
                "answer": 15.0,
                "check": "abs(answer - 15.0) < 0.01"
            },
            {
                "id": "m4-modelling-best-practice-q07",
                "module": "m4",
                "topic": "model structure",
                "priority": "P0",
                "difficulty": "medium",
                "type": "mcq",
                "question": "What is the recommended best practice for formatting timeline columns across multiple sheets in a 3-statement model?",
                "options": [
                    "Place the timeline in whichever column has space on each sheet.",
                    "Ensure identical columns represent identical time periods across every single tab (e.g., Column D is always FY24A, Column E is always FY25E).",
                    "Alternate historical and forecast columns horizontally.",
                    "Stack balance sheet years vertically in rows rather than columns."
                ],
                "hint": "Consistency allows copy-pasting formulas across sheets without column misalignment.",
                "solutionSteps": [
                    "Consistent timeline alignment is a cornerstone of professional modeling.",
                    "If Column E represents FY25E on the Income Statement, it must represent FY25E on the Balance Sheet, Cash Flow, and Debt schedules."
                ],
                "commonMistake": "Aligning columns haphazardly, forcing complex offset formulas.",
                "answer": "Ensure identical columns represent identical time periods across every single tab (e.g., Column D is always FY24A, Column E is always FY25E)."
            },
            {
                "id": "m4-modelling-best-practice-q08",
                "module": "m4",
                "topic": "no hardcodes",
                "priority": "P0",
                "difficulty": "medium",
                "type": "mcq",
                "question": "Why is the practice of 'one formula per row' strictly enforced in institutional financial models?",
                "options": [
                    "Because Excel crashes if a row has more than one formula.",
                    "Because users should be able to copy a formula across an entire forecast row without having to check for hidden modifications in specific years.",
                    "Because auditors charge fees per unique formula.",
                    "Because it reduces file size by 90%."
                ],
                "hint": "If Year 3 has a different formula than Year 2 and Year 4, copy-pasting causes silent corruption.",
                "solutionSteps": [
                    "One formula per row ensures that anyone auditing or updating the model can drag row formulas across new years reliably.",
                    "Year-specific logic must be handled through dynamic flags or inputs, not by hardcoding a custom formula in a single column."
                ],
                "commonMistake": "Modifying Year 3 formula manually to account for a one-time acquisition.",
                "answer": "Because users should be able to copy a formula across an entire forecast row without having to check for hidden modifications in specific years."
            },
            {
                "id": "m4-modelling-best-practice-q09",
                "module": "m4",
                "topic": "checks",
                "priority": "P0",
                "difficulty": "hard",
                "type": "numeric",
                "question": "A model has four balance checks. Their deviations are: Check 1 = 0.002, Check 2 = -0.008, Check 3 = 0.005, Check 4 = -0.001. If the tolerance threshold is 0.010, what is the maximum absolute deviation across all checks (round to 3 decimal places)?",
                "hint": "Find the maximum of the absolute values of the four numbers.",
                "solutionSteps": [
                    "Absolute values: |0.002| = 0.002, |-0.008| = 0.008, |0.005| = 0.005, |-0.001| = 0.001.",
                    "Max absolute deviation = 0.008.",
                    "Since 0.008 < 0.010, the master error check passes."
                ],
                "commonMistake": "Taking the maximum of signed numbers without absolute value, which would pick 0.005 and miss -0.008.",
                "answer": 0.008,
                "check": "abs(answer - 0.008) < 0.001"
            },
            {
                "id": "m4-modelling-best-practice-q10",
                "module": "m4",
                "topic": "audit",
                "priority": "P0",
                "difficulty": "medium",
                "type": "mcq",
                "question": "Instead of hiding sensitive or intermediate rows/columns, what Excel feature should be used to allow collapsible clean presentation?",
                "options": [
                    "Data Grouping (Shift + Alt + Right Arrow)",
                    "Changing text color to white",
                    "Deleting the row and storing data on another sheet",
                    "Setting column width to 0.1"
                ],
                "hint": "Grouping creates +/- outlines in the sheet margin that can be expanded or collapsed safely.",
                "solutionSteps": [
                    "Data Grouping (Shift + Alt + Right Arrow) creates structured collapsible brackets.",
                    "Unlike hidden rows, grouped rows are clearly visible on screen margins with outline numbers 1 and 2, preventing accidental overwrite."
                ],
                "commonMistake": "Right-clicking and selecting 'Hide', which obscures formulas from reviewers.",
                "answer": "Data Grouping (Shift + Alt + Right Arrow)"
            },
            {
                "id": "m4-modelling-best-practice-q11",
                "module": "m4",
                "topic": "model structure",
                "priority": "P0",
                "difficulty": "easy",
                "type": "numeric",
                "question": "A company has Gross PP&E of ₹120 Crore at the start of the year. Capex during the year is ₹30 Crore and Depreciation expense is ₹15 Crore. What is the ending Net PP&E if accumulated depreciation was ₹40 Crore at the start of the year in ₹ Crore?",
                "hint": "Ending Net PP&E = Beg Net PP&E + Capex - Depreciation.",
                "solutionSteps": [
                    "Beginning Net PP&E = 120 - 40 = ₹80 Crore.",
                    "Add Capex = +₹30 Crore.",
                    "Less Depreciation = -₹15 Crore.",
                    "Ending Net PP&E = 80 + 30 - 15 = ₹95 Crore."
                ],
                "commonMistake": "Adding depreciation instead of subtracting it from Net PP&E.",
                "answer": 95.0,
                "check": "abs(answer - 95.0) < 0.01"
            },
            {
                "id": "m4-modelling-best-practice-q12",
                "module": "m4",
                "topic": "colour coding",
                "priority": "P0",
                "difficulty": "easy",
                "type": "mcq",
                "question": "When linking cell D15 on the 'Forecast' sheet to cell B6 on the 'Assumptions' sheet, what font color should the formula in D15 ideally be formatted with under strict standards?",
                "options": ["Green", "Blue", "Black", "Orange"],
                "hint": "Cross-sheet links are colored green in standard Wall Street and consulting models.",
                "solutionSteps": [
                    "Standard convention: Green font indicates an off-sheet link (referencing a different worksheet).",
                    "Black font indicates an internal link (referencing cells on the same worksheet)."
                ],
                "commonMistake": "Using black for everything or confusing green with external workbook files.",
                "answer": "Green"
            },
            {
                "id": "m4-modelling-best-practice-q13",
                "module": "m4",
                "topic": "no hardcodes",
                "priority": "P0",
                "difficulty": "medium",
                "type": "numeric",
                "question": "An operating lease schedule calculates rental payments using an inflation escalator. Year 1 lease is ₹10.0 Crore. The escalator is 5.0% annually. What is the lease expense in Year 3 in ₹ Crore (round to 2 decimal places)?",
                "hint": "Year 3 = Year 1 * (1 + g)^2.",
                "solutionSteps": [
                    "Year 1 = ₹10.00 Cr.",
                    "Year 2 = 10.00 * 1.05 = ₹10.50 Cr.",
                    "Year 3 = 10.50 * 1.05 = ₹11.025 Cr.",
                    "Rounded to 2 decimal places = ₹11.03 Crore."
                ],
                "commonMistake": "Multiplying by 1.15 (simple 3*5%) instead of compounding: 10 * 1.15 = 11.50.",
                "answer": 11.03,
                "check": "abs(answer - 11.03) < 0.02"
            },
            {
                "id": "m4-modelling-best-practice-q14",
                "module": "m4",
                "topic": "checks",
                "priority": "P0",
                "difficulty": "hard",
                "type": "mcq",
                "question": "How should an interest circularity reference between the Cash Flow Statement, Debt schedule, and Income Statement be handled without turning on iterative calculation?",
                "options": [
                    "Base interest expense on the beginning debt balance, or provide an assumption toggle that switches between average and beginning balance during audit.",
                    "Delete the interest line from the Income Statement.",
                    "Hardcode the interest expense number in black font.",
                    "Use the solver add-in on every sheet calculation."
                ],
                "hint": "Beginning balance interest avoids circularity entirely because it does not depend on current year ending cash.",
                "solutionSteps": [
                    "Circularity arises because ending debt depends on ending cash, which depends on net income, which depends on interest.",
                    "Calculating interest on beginning debt (or using a toggle to break the loop) eliminates circularity completely while keeping the model stable."
                ],
                "commonMistake": "Relying on Excel's 'Enable iterative calculation' checkbox, which hides real circular errors.",
                "answer": "Base interest expense on the beginning debt balance, or provide an assumption toggle that switches between average and beginning balance during audit."
            },
            {
                "id": "m4-modelling-best-practice-q15",
                "module": "m4",
                "topic": "audit",
                "priority": "P0",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A model review checklist assesses 5 categories worth 20 points each: Structure, Formatting, Checks, Formula Integrity, and Documentation. A model scores 18 in Structure, 14 in Formatting, 20 in Checks, 16 in Formula Integrity, and 12 in Documentation. What is the total audit percentage score?",
                "hint": "Sum the scores across all five categories.",
                "solutionSteps": [
                    "Total score = 18 + 14 + 20 + 16 + 12 = 80.",
                    "Total possible = 100.",
                    "Score percentage = 80%."
                ],
                "commonMistake": "Miscalculating the sum of five 2-digit numbers.",
                "answer": 80.0,
                "check": "abs(answer - 80.0) < 0.01"
            },
            {
                "id": "m4-modelling-best-practice-q16",
                "module": "m4",
                "topic": "model structure",
                "priority": "P0",
                "difficulty": "easy",
                "type": "mcq",
                "question": "Why is it dangerous to link an active financial model to external workbooks located on someone else's personal computer drive?",
                "options": [
                    "External links break with `#REF!` errors the moment the file is emailed to a client or opened on another laptop.",
                    "External links automatically erase all local formulas.",
                    "Excel limits workbooks to exactly one external link.",
                    "External links are blocked by Windows Defender."
                ],
                "hint": "C:\\Users\\John\\Documents\\Budget.xlsx will not exist on the client's laptop.",
                "solutionSteps": [
                    "External workbook links create fragile file-path dependencies.",
                    "When the model is shared, copied, or uploaded to a shared drive, the external paths break, filling the model with `#REF!` or `#VALUE!` errors."
                ],
                "commonMistake": "Assuming external links update automatically over email.",
                "answer": "External links break with `#REF!` errors the moment the file is emailed to a client or opened on another laptop."
            }
        ],
        "quiz": [
            {
                "id": "m4-modelling-best-practice-q17",
                "module": "m4",
                "topic": "colour coding",
                "priority": "P0",
                "difficulty": "easy",
                "type": "mcq",
                "question": "In financial modeling standards, what does a red cell fill or red text typically indicate?",
                "options": [
                    "An error alert, balance sheet mismatch, or out-of-bounds warning.",
                    "A cell that contains revenue data.",
                    "A cell that has been audited by a partner.",
                    "A cell containing foreign currency."
                ],
                "hint": "Red represents an alert or error requiring immediate attention.",
                "solutionSteps": [
                    "Red is universally reserved for error flags, broken balance checks, and critical warnings."
                ],
                "commonMistake": "Using red for normal expenses like COGS or taxes.",
                "answer": "An error alert, balance sheet mismatch, or out-of-bounds warning."
            },
            {
                "id": "m4-modelling-best-practice-q18",
                "module": "m4",
                "topic": "no hardcodes",
                "priority": "P0",
                "difficulty": "medium",
                "type": "mcq",
                "question": "Which of the following formulas represents the best modeling practice?",
                "options": [
                    "`=C14 * (1 + Assumptions!$B$5)` where B5 is labeled 'Revenue Growth Rate' and formatted as `15.0%` in blue font.",
                    "`=C14 * 1.15` where 1.15 represents the 15% growth rate.",
                    "`=C14 * 1.15 + 2.5` where 2.5 is an unrecorded adjustment.",
                    "`=SUM(C14:C20) * 1.085`"
                ],
                "hint": "No hardcodes inside formulas; all drivers live in labeled assumption cells.",
                "solutionSteps": [
                    "Option A separates inputs from calculation logic, allowing transparent audit and dynamic sensitivity analysis."
                ],
                "commonMistake": "Accepting Option B as 'close enough' for a quick model.",
                "answer": "`=C14 * (1 + Assumptions!$B$5)` where B5 is labeled 'Revenue Growth Rate' and formatted as `15.0%` in blue font."
            },
            {
                "id": "m4-modelling-best-practice-q19",
                "module": "m4",
                "topic": "checks",
                "priority": "P0",
                "difficulty": "easy",
                "type": "mcq",
                "question": "What is the primary purpose of a 'Checks' tab in a multi-sheet financial model?",
                "options": [
                    "To consolidate all balance, cash, and schedule tie-outs in one central place with automated error alerts.",
                    "To print out physical bank checks for company vendors.",
                    "To store employee salary details.",
                    "To hold draft notes before copying them to PowerPoint."
                ],
                "hint": "A centralized dashboard for model integrity.",
                "solutionSteps": [
                    "The Checks tab acts as the central diagnostic hub, gathering every mathematical balance check from across the model into a single master pass/fail flag."
                ],
                "commonMistake": "Scattering check cells randomly across 10 different tabs without consolidation.",
                "answer": "To consolidate all balance, cash, and schedule tie-outs in one central place with automated error alerts."
            },
            {
                "id": "m4-modelling-best-practice-q20",
                "module": "m4",
                "topic": "model structure",
                "priority": "P0",
                "difficulty": "medium",
                "type": "mcq",
                "question": "What does a 'corkscrew' structure refer to in financial modeling schedules?",
                "options": [
                    "A roll-forward mechanism: Beginning Balance + Additions - Deductions = Ending Balance, where Ending Balance links to next period's Beginning Balance.",
                    "A spiral 3D chart used in client decks.",
                    "A circular reference that crashes Excel.",
                    "A formula that calculates compound interest in reverse."
                ],
                "hint": "Think of roll-forward schedules for PP&E, Debt, or Retained Earnings.",
                "solutionSteps": [
                    "Corkscrew schedules roll forward balance sheet items cleanly across periods: Beg + Inflows - Outflows = End, with End becoming next year's Beg."
                ],
                "commonMistake": "Thinking corkscrews refer to circular formulas.",
                "answer": "A roll-forward mechanism: Beginning Balance + Additions - Deductions = Ending Balance, where Ending Balance links to next period's Beginning Balance."
            },
            {
                "id": "m4-modelling-best-practice-q21",
                "module": "m4",
                "topic": "audit",
                "priority": "P0",
                "difficulty": "medium",
                "type": "mcq",
                "question": "When reviewing a third-party Excel model, what is the fastest way to trace which cells feed into a complex formula?",
                "options": [
                    "Formulas > Trace Precedents (or keyboard shortcut `Ctrl + [`).",
                    "Print out the spreadsheet and use a ruler.",
                    "Re-type the formula from memory.",
                    "Delete the sheet and check which other sheets show `#REF!`."
                ],
                "hint": "Trace Precedents draws audit arrows directly on the sheet.",
                "solutionSteps": [
                    "Trace Precedents (`Ctrl + [` or Alt+M+P) draws blue arrows pointing from all precedent input cells directly to the active formula cell."
                ],
                "commonMistake": "Using Trace Dependents instead of Trace Precedents.",
                "answer": "Formulas > Trace Precedents (or keyboard shortcut `Ctrl + [`)."
            },
            {
                "id": "m4-modelling-best-practice-q22",
                "module": "m4",
                "topic": "checks",
                "priority": "P0",
                "difficulty": "easy",
                "type": "numeric",
                "question": "A model check tests if Retained Earnings rolls forward correctly: `=Beg_RE + Net_Income - Dividends - End_RE`. If Beg RE is ₹100 Cr, Net Income is ₹45 Cr, Dividends are ₹15 Cr, and End RE is recorded as ₹130 Cr, what is the check variance in ₹ Crore?",
                "hint": "100 + 45 - 15 - 130.",
                "solutionSteps": [
                    "Expected End RE = 100 + 45 - 15 = ₹130 Cr.",
                    "Recorded End RE = ₹130 Cr.",
                    "Check variance = 130 - 130 = ₹0.00 Crore."
                ],
                "commonMistake": "Adding dividends to retained earnings instead of subtracting them.",
                "answer": 0.0,
                "check": "abs(answer - 0.0) < 0.001"
            },
            {
                "id": "m4-modelling-best-practice-q23",
                "module": "m4",
                "topic": "model structure",
                "priority": "P0",
                "difficulty": "medium",
                "type": "mcq",
                "question": "Why should historical periods and forecast periods be clearly visually separated on a financial model?",
                "options": [
                    "To prevent users from mistakenly editing audited historical data and to clarify where predictive drivers begin.",
                    "Because tax authorities only allow 3 columns per worksheet.",
                    "To make the sheet printable on black-and-white printers.",
                    "Because historical data must be stored in uppercase text."
                ],
                "hint": "Audited actuals are immutable; forecasts are scenario-driven.",
                "solutionSteps": [
                    "Visual separation (distinct column borders, headers like FY24A vs FY25E, and color shading) protects historical actuals from accidental edits and highlights forecast assumptions."
                ],
                "commonMistake": "Assuming historical and forecast numbers can be mixed freely in the same row.",
                "answer": "To prevent users from mistakenly editing audited historical data and to clarify where predictive drivers begin."
            },
            {
                "id": "m4-modelling-best-practice-q24",
                "module": "m4",
                "topic": "no hardcodes",
                "priority": "P0",
                "difficulty": "hard",
                "type": "numeric",
                "question": "An analyst models working capital accounts receivable using DSO: `=Revenue * (DSO / 365)`. If projected revenue is ₹730 Crore and DSO is 45 days, what is the projected Accounts Receivable in ₹ Crore?",
                "hint": "730 * (45 / 365). Note 730 / 365 = 2.0.",
                "solutionSteps": [
                    "Daily revenue = 730 / 365 = ₹2.0 Crore/day.",
                    "Accounts Receivable = 2.0 * 45 = ₹90.0 Crore."
                ],
                "commonMistake": "Dividing by 360 instead of 365 or multiplying DSO by 365.",
                "answer": 90.0,
                "check": "abs(answer - 90.0) < 0.01"
            },
            {
                "id": "m4-modelling-best-practice-q25",
                "module": "m4",
                "topic": "audit",
                "priority": "P0",
                "difficulty": "medium",
                "type": "mcq",
                "question": "When stress-testing a financial model with extreme inputs to verify robustness, what happens in a well-built model when Revenue Growth is set to -50%?",
                "options": [
                    "The model displays `#DIV/0!` errors across all operating schedules.",
                    "The model recalculates smoothly, shows reduced profits or losses, sweeps cash, draws revolver if needed, and balance checks remain zero.",
                    "The balance sheet immediately goes out of balance by 50%.",
                    "Excel crashes due to circular logic."
                ],
                "hint": "A robust model handles extreme downside without breaking mathematical integrity.",
                "solutionSteps": [
                    "A resilient model uses bounds (MAX/MIN) on corkscrews and cash balances, ensuring that even under severe distress, the balance sheet balances and no `#DIV/0!` errors occur."
                ],
                "commonMistake": "Believing negative revenue growth naturally causes balance sheets to unbalance.",
                "answer": "The model recalculates smoothly, shows reduced profits or losses, sweeps cash, draws revolver if needed, and balance checks remain zero."
            },
            {
                "id": "m4-modelling-best-practice-q26",
                "module": "m4",
                "topic": "model structure",
                "priority": "P0",
                "difficulty": "easy",
                "type": "mcq",
                "question": "What is the recommended file naming convention for financial model version control?",
                "options": [
                    "`ProjectName_Model_v1.0_2026-11-28.xlsx` with explicit version numbers and dates.",
                    "`Model_Final_final_v2_FINAL_USETHISONE.xlsx`",
                    "`New Microsoft Excel Worksheet.xlsx`",
                    "`Sheet1.xlsx`"
                ],
                "hint": "Professional version control includes project name, version tag, and ISO date.",
                "solutionSteps": [
                    "Clear file naming conventions with semantic versioning (v1.0, v1.1) and dates prevent team members and clients from working on obsolete versions."
                ],
                "commonMistake": "Using ambiguous names like 'Final_v2_final'.",
                "answer": "`ProjectName_Model_v1.0_2026-11-28.xlsx` with explicit version numbers and dates."
            }
        ]
    }
    write_questions(mod, lesson_id, questions_data)
    
    # Flashcards (P0 requires 10 flashcards)
    flashcards_data = [
        {"front": "What does the FAST modeling standard stand for?", "back": "Flexible (handles new scenarios and periods), Appropriate (fits decision purpose without needless complexity), Structured (Inputs -> Schedules -> Outputs), Transparent (readable, simple formulas)."},
        {"front": "What is the universal color coding standard in institutional financial modeling?", "back": "Blue font = User inputs, historical numbers, hardcodes.\nBlack font = Formulas referencing cells on the current sheet.\nGreen font = Off-sheet links referencing other tabs.\nRed font/fill = Error flags and balance alerts."},
        {"front": "What is the 'Zero Hardcodes' rule?", "back": "Never embed raw numbers inside formulas (e.g., `=B14*1.15+4.5`). Every growth rate, inflation figure, or expense adjustment must sit in a labeled, blue-coded cell on the Assumptions sheet."},
        {"front": "What is a 'Corkscrew' schedule and where is it used?", "back": "A roll-forward schedule: Beginning Balance + Additions - Deductions = Ending Balance (with Ending Balance becoming next year's Beginning). Used for PP&E, Debt, Retained Earnings, and Tax Losses."},
        {"front": "How do you prevent negative balances on debt or cash schedules?", "back": "Use bounded logic:\nRepayment = MIN(Beginning Debt, Available Cash Flow).\nEnding Balance = MAX(0, Beg + Inflows - Outflows)."},
        {"front": "How do you resolve interest expense circularity without iterative calculations?", "back": "Calculate interest on beginning-of-period debt, or implement an assumption toggle (1 = Average Balance, 0 = Beginning Balance) that can be switched to 0 during debugging."},
        {"front": "What is the 'one formula per row' rule?", "back": "Every cell in a forecast row must share the exact same formula syntax across timeline columns so that copying across years introduces zero silent logic errors."},
        {"front": "What is the Master Integrity Check formula structure?", "back": "`=IF(MAX(ABS(Checks_Range)) < 0.01, \"OK\", \"ERROR\")`. Consolidates all balance sheet, cash tie-out, and roll-forward checks into a single master dashboard alert."},
        {"front": "What are the 3 steps of a 10-Minute Model Audit?", "back": "1. F5 > Special > Constants to spot rogue hardcodes in calc rows.\n2. Verify Balance Sheet check row is zero across all columns.\n3. Run stress-test with extreme 0% and -50% growth inputs to verify bounds and error flags."},
        {"front": "How should you diplomatically tell a client their financial model is fragile?", "back": "Praise the strategic intent first, explain that structural fragility (buried hardcodes, circular loops) creates risks with lenders/investors, and offer to refactor into FAST layout with automated tie-outs."}
    ]
    write_flashcards(mod, lesson_id, flashcards_data)
    
    # Interview (P0 requires >=3 questions)
    interview_data = [
        {
            "question": "What is your approach to reviewing someone else's complex financial model in 10 minutes?",
            "goodAnswer": "I follow a structured 4-step diagnostic. First, I check the structural integrity: does the Balance Sheet tie out across every single historical and forecast year (`Assets - Liab - Equity == 0`), and is there an automated Checks tab? Second, I scan for rogue hardcodes by hitting `F5 > Special > Constants` on calculation rows to spot numbers buried inside formulas. Third, I check timeline and formula consistency across columns to verify that row formulas don't randomly mutate halfway across the sheet. Fourth, I test dynamic sensitivity: I change a blue assumption cell — such as revenue growth or tax rate — and confirm that the change flows seamlessly through EBITDA, Net Income, Cash Flow, and Balance Sheet without triggering circularity or `#REF!` errors.",
            "commonPitfall": "Saying you would read every single formula one cell at a time from top to bottom."
        },
        {
            "question": "Why do institutional investors and private equity firms care so much about colour coding in Excel?",
            "goodAnswer": "Colour coding is not aesthetic decoration; it is a vital risk control protocol. When an associate or partner opens a 15-tab model during a live multi-million-dollar deal, they need to know within two seconds which cells are safe to edit (Blue inputs) and which cells are core mathematical infrastructure (Black formulas). If hardcodes are disguised in black font or formulas are overwritten, the model becomes an un-auditable black box. Green font tells the reviewer that a cell links to another sheet, drastically speeding up precedent tracing during due diligence.",
            "commonPitfall": "Treating color coding as optional or subjective personal preference."
        },
        {
            "question": "How do you handle interest expense circularity in a three-statement model without turning on iterative calculation?",
            "goodAnswer": "Iterative calculation is dangerous because it masks genuine accidental circular errors and can freeze Excel during large model recalculations. I avoid it by introducing a dedicated Circularity Toggle on the Assumptions tab. In production mode, interest is calculated on beginning debt balance (`Beg_Debt * Rate`), which has zero circularity because beginning debt is completely known from the prior period. Alternatively, if average debt is strictly requested, I write the formula with a toggle: `=IF(Toggle=1, AVERAGE(Beg_Debt, End_Debt)*Rate, Beg_Debt*Rate)`. If the model ever shows an error or gets stuck, switching the toggle to 0 instantly breaks the loop and stabilizes the workbook.",
            "commonPitfall": "Recommending that the user simply check the 'Enable iterative calculation' box in Excel settings."
        },
        {
            "question": "How would you handle a situation where a client insists their model is ready, but your checks show the balance sheet is out of balance by ₹50 Lakh in Year 3?",
            "goodAnswer": "I never confront a client with 'your model is broken'. Instead, I isolate the exact root cause first — usually an omitted non-cash item or working capital mismatch on the cash flow statement. Then I schedule a brief working call and say: 'Your commercial projections and operating drivers are compelling. While reviewing the cash flow mechanics for Year 3, I noticed that our cash reconciliation shows a minor ₹50 Lakh variance against the balance sheet, likely due to an unlinked depreciation or inventory movement. Let me plug that linkage so the balance sheet balances to the exact rupee, ensuring the investment committee has 100% confidence in your presentation.'",
            "commonPitfall": "Blaming the client, embarrassing them in an email, or silently hiding the variance in an 'Other Assets' plug."
        }
    ]
    write_interview(mod, lesson_id, interview_data)

def build_m4_excel_three_statement_build():
    lesson_id = "m4-excel-three-statement-build"
    mod = "m4"
    
    mdx_content = """---
id: m4-excel-three-statement-build
module: m4
title: "Guided Excel Build: Three-Statement Model"
priority: P1
estMinutes: 50
prerequisites: [m1-statement-linkages, m4-modelling-best-practice]
days: []
jd: "Construct integrated three-statement financial forecasting models with dynamic debt and PP&E schedules"
summary: Step-by-step architecture of an integrated 3-statement financial model: drivers, working capital schedule, PP&E corkscrew, debt schedule, cash sweep, interest circularity resolution, and balance sheet tie-out checks.
---

## TL;DR

<TLDR>

- A 3-statement model links the **Income Statement**, **Balance Sheet**, and **Cash Flow Statement** into a single dynamically balancing financial engine.
- Download the starter and solved workbooks: [`m4-excel-three-statement-build-starter.xlsx`](/downloads/m4-excel-three-statement-build-starter.xlsx) and [`m4-excel-three-statement-build-solved.xlsx`](/downloads/m4-excel-three-statement-build-solved.xlsx).
- **The golden order of build:** Assumptions $\rightarrow$ Revenue & Operating Expenses $\rightarrow$ Working Capital Schedule $\rightarrow$ PP&E Corkscrew $\rightarrow$ Debt Schedule $\rightarrow$ Income Statement $\rightarrow$ Cash Flow Statement $\rightarrow$ Balance Sheet.
- **The Balance Sheet is never plugged:** Cash on the Balance Sheet is driven directly by Ending Cash from the Cash Flow Statement. Retained Earnings is driven by `Beg RE + Net Income - Dividends`.
- Non-Cash Working Capital uses operational drivers: Accounts Receivable ($\text{Revenue} \times \frac{\text{DSO}}{365}$), Inventory ($\text{COGS} \times \frac{\text{DIO}}{365}$), and Accounts Payable ($\text{COGS} \times \frac{\text{DPO}}{365}$).
- Master balance check: row 51 verifies `=ROUND(Total_Assets - Total_Liabilities_Equity, 4) == 0`.

</TLDR>

## Learning objectives

- Build an integrated 3-year projection model for an Indian mid-market corporate following professional FAST standards.
- Forecast driver-based operating schedules: Revenue, COGS, SG&A, Working Capital (DSO, DIO, DPO), and PP&E.
- Implement dynamic corkscrew schedules for Gross PP&E, Accumulated Depreciation, and Term Loan debt repayment.
- Construct the Cash Flow Statement from operations, investing, and financing cash flows, ensuring ending cash feeds the Balance Sheet.
- Resolve interest expense circularities using beginning balances or dynamic toggles without iterative calculation errors.
- Troubleshoot and isolate balance sheet imbalances using systematic linkage diagnostics.

## Why this matters at PS

At Preferred Square, whether you are analyzing an Indian retail brand, an IT services exporter, or an industrial parts manufacturer, financial modeling always comes back to the integrated three statements. Valuations, debt capacity, covenant compliance, and liquidity headroom cannot be evaluated on an Income Statement alone. An analyst who can construct, link, and audit a 3-statement model without balance sheet leaks is indispensable across every engagement.

## L0 Intuition

Think of an integrated three-statement model as a closed-loop plumbing system in an apartment building:

- **Income Statement (The Boiler):** Burns fuel (Revenue) to generate heat (Net Income), releasing steam (operating expenses and taxes).
- **Cash Flow Statement (The Water Meter & Pumps):** Tracks every drop of liquid cash entering or leaving the building. It converts accounting profit into actual cash by adding back non-cash depreciation, measuring water stored in pipes (Working Capital buffer), and paying down the building's mortgage (Debt principal).
- **Balance Sheet (The Storage Tank & Foundation):** At any given midnight, the storage tank holds a specific amount of water (Cash) and physical steel (PP&E). On the other side, the building was financed by bank loans (Liabilities) and the owner's original deposit plus accumulated surplus (Equity).

If even one drop of water leaks out of the pipe without being recorded on the Cash Flow Statement, the water level in the storage tank will not match the foundation meters, and the Balance Sheet will not balance!

## L1 Mechanics

### 1. Statement Integration Architecture

```
                    ┌───────────────────────────────────────────────┐
                    │               Operating Drivers               │
                    │   Growth %, Margin %, DSO, DIO, DPO, Capex %  │
                    └───────────────────────┬───────────────────────┘
                                            │
               ┌────────────────────────────┼───────────────────────────┐
               ▼                            ▼                           ▼
      ┌─────────────────┐          ┌─────────────────┐         ┌─────────────────┐
      │ Working Capital │          │  PP&E Schedule  │         │  Debt Schedule  │
      │  AR, Inv, AP    │          │ Capex, Deprec   │         │ Repay, Interest │
      └────────┬────────┘          └────────┬────────┘         └────────┬────────┘
               │                            │                           │
               ├────────────────────────────┼───────────────────────────┤
               │                            │                           │
               ▼                            ▼                           ▼
      ┌──────────────────────────────────────────────────────────────────────────┐
      │                      1. Income Statement (P&L)                           │
      │    Revenue -> EBITDA -> Deprec (from PP&E) -> EBIT -> Interest -> NI     │
      └─────────────────────────────────────┬────────────────────────────────────┘
                                            │
                                            ▼ Net Income & Non-Cash Depr
      ┌──────────────────────────────────────────────────────────────────────────┐
      │                   2. Cash Flow Statement (CFS)                           │
      │   CFO: NI + D&A - ΔAR - ΔInv + ΔAP                                       │
      │   CFI: - Capex (from PP&E)                                               │
      │   CFF: - Debt Repayment - Dividends Paid                                 │
      │   Net Change in Cash + Beg Cash = Ending Cash Balance                    │
      └─────────────────────────────────────┬────────────────────────────────────┘
                                            │
                                            ▼ Ending Cash Drives BS
      ┌──────────────────────────────────────────────────────────────────────────┐
      │                       3. Balance Sheet (BS)                              │
      │   Assets: Cash (from CFS) + AR + Inv + Net PP&E (from PP&E)              │
      │   Liab:   AP + Term Debt (from Debt Schedule)                            │
      │   Equity: Share Capital + Retained Earnings (Beg RE + NI - Div)          │
      │   CHECK:  Total Assets - Total Liabilities & Equity == 0                 │
      └──────────────────────────────────────────────────────────────────────────┘
```

### 2. Schedule Mechanics

#### Working Capital Schedule
- **Accounts Receivable:** $\text{Revenue}_t \times \frac{\text{DSO}_t}{365}$
- **Inventory:** $\text{COGS}_t \times \frac{\text{DIO}_t}{365}$
- **Accounts Payable:** $\text{COGS}_t \times \frac{\text{DPO}_t}{365}$
- **Operating Working Capital (NWC):** $\text{AR}_t + \text{Inv}_t - \text{AP}_t$
- **Cash Flow Impact:**
  $$\Delta\text{AR} = \text{AR}_t - \text{AR}_{t-1} \implies \text{Cash outflow if positive}$$
  $$\Delta\text{Inv} = \text{Inv}_t - \text{Inv}_{t-1} \implies \text{Cash outflow if positive}$$
  $$\Delta\text{AP} = \text{AP}_t - \text{AP}_{t-1} \implies \text{Cash inflow if positive}$$

#### PP&E Corkscrew Schedule
$$\text{Gross PP&E}_t = \text{Gross PP&E}_{t-1} + \text{Capex}_t - \text{Disposals}_t$$
$$\text{Accumulated Depreciation}_t = \text{Accumulated Depreciation}_{t-1} + \text{Depreciation Expense}_t - \text{Disposal Acc Depr}_t$$
$$\text{Net PP&E}_t = \text{Gross PP&E}_t - \text{Accumulated Depreciation}_t$$

#### Debt Corkscrew Schedule
$$\text{Ending Debt}_t = \text{Beginning Debt}_t + \text{New Borrowings}_t - \text{Principal Repayment}_t$$
$$\text{Interest Expense}_t = \text{Beginning Debt}_t \times \text{Interest Rate}\quad\text{(or Average Debt if toggle is 1)}$$

## L2 Worked examples

### Example 1: Working Capital Driver Build

Apex Consumer Products Ltd reports FY24 actuals and FY25 assumptions:
- FY24 Actuals: Revenue = ₹500.0 Cr, COGS = ₹275.0 Cr, AR = ₹61.64 Cr, Inv = ₹45.21 Cr, AP = ₹37.67 Cr.
- FY25 Assumptions: Revenue grows 15% to ₹575.0 Cr. COGS is 54% of revenue (₹310.50 Cr).
- Working Capital Days: DSO = 45 days, DIO = 60 days, DPO = 50 days (using 365 days).

Calculate FY25 AR, Inventory, AP, Non-Cash Working Capital, and the cash flow drag ($\Delta\text{NWC}$).

**Step 1: Compute FY25 Operating Balances**
- $\text{AR}_{\text{FY25}} = 575.0 \times \frac{45}{365} = ₹70.89\text{ Crore}$
<Result expr="round(575.0 * 45 / 365, 2)" value={70.89} />
- $\text{Inv}_{\text{FY25}} = 310.50 \times \frac{60}{365} = ₹51.04\text{ Crore}$
<Result expr="round(310.50 * 60 / 365, 2)" value={51.04} />
- $\text{AP}_{\text{FY25}} = 310.50 \times \frac{50}{365} = ₹42.53\text{ Crore}$
<Result expr="round(310.50 * 50 / 365, 2)" value={42.53} />

**Step 2: Compute NWC and Delta**
- $\text{NWC}_{\text{FY24}} = 61.64 + 45.21 - 37.67 = ₹69.18\text{ Crore}$
- $\text{NWC}_{\text{FY25}} = 70.89 + 51.04 - 42.53 = ₹79.40\text{ Crore}$
<Result expr="round(70.89 + 51.04 - 42.53, 2)" value={79.4} />
- $\Delta\text{NWC} = 79.40 - 69.18 = ₹10.22\text{ Crore cash outflow}$
<Result expr="round(79.40 - 69.18, 2)" value={10.22} />

### Example 2: PP&E Corkscrew Roll-Forward

At the start of FY25, Apex Consumer Products has Net PP&E of ₹200.0 Crore (Gross PP&E ₹250.0 Cr, Accumulated Depreciation ₹50.0 Cr).
- FY25 Capex: 6.0% of FY25 Revenue (₹575.0 Cr) = ₹34.50 Crore.
- FY25 Depreciation: 10% on beginning Net PP&E (₹200.0 Cr) = ₹20.0 Crore.
- Zero asset disposals.

Calculate ending Gross PP&E, ending Accumulated Depreciation, and ending Net PP&E.

**Step 1: Gross PP&E**
$$\text{Gross PP&E}_{\text{FY25}} = 250.0 + 34.50 = ₹284.50\text{ Crore}$$
<Result expr="round(250.0 + 34.5, 2)" value={284.5} />

**Step 2: Accumulated Depreciation**
$$\text{Acc Depr}_{\text{FY25}} = 50.0 + 20.0 = ₹70.0\text{ Crore}$$
<Result expr="round(50.0 + 20.0, 2)" value={70.0} />

**Step 3: Ending Net PP&E**
$$\text{Net PP&E}_{\text{FY25}} = 284.50 - 70.00 = 200.0 + 34.50 - 20.00 = ₹214.50\text{ Crore}$$
<Result expr="round(200.0 + 34.50 - 20.00, 2)" value={214.5} />

### Example 3: Cash Flow to Balance Sheet Cash Tie-Out

For FY25, Apex generates:
- Net Income: ₹87.68 Crore
- D&A added back: ₹20.00 Crore
- Change in Working Capital: $\Delta\text{AR} = -₹9.25$ Cr, $\Delta\text{Inv} = -₹5.83$ Cr, $\Delta\text{AP} = +₹4.86$ Cr (Net CFO impact = $87.68 + 20.00 - 9.25 - 5.83 + 4.86 = ₹97.46$ Cr).
- Capex (CFI): -₹34.50 Crore.
- Debt Repayment (CFF): -₹15.00 Crore.
- Dividend Paid (CFF): 20% of Net Income = $0.20 \times 87.68 = -₹17.54$ Crore.
- Beginning Cash Balance (FY24): ₹40.0 Crore.

Calculate Net Change in Cash, Ending Cash, and Retained Earnings.

**Step 1: Net Change in Cash**
$$\text{Net Change in Cash} = 97.46 - 34.50 - 15.00 - 17.54 = ₹30.42\text{ Crore}$$
<Result expr="round(97.46 - 34.50 - 15.00 - 17.54, 2)" value={30.42} />

**Step 2: Ending Cash on Balance Sheet**
$$\text{Ending Cash} = 40.0 + 30.42 = ₹70.42\text{ Crore}$$
<Result expr="round(40.0 + 30.42, 2)" value={70.42} />

**Step 3: Ending Retained Earnings**
Beginning Retained Earnings was ₹109.18 Crore.
$$\text{Ending RE} = 109.18 + 87.68 (\text{Net Income}) - 17.54 (\text{Dividends}) = ₹179.32\text{ Crore}$$
<Result expr="round(109.18 + 87.68 - 17.54, 2)" value={179.32} />

### Example 4: Diagnosing Balance Sheet Imbalance

An analyst builds the model and discovers that in FY25, Total Assets are ₹396.81 Crore, but Total Liabilities & Equity are ₹376.81 Crore. The balance sheet is out of balance by exactly ₹20.00 Crore.

Diagnose the error using the 5-step checklist.

**Diagnostic Routine:**
1. Check difference: $\text{Assets} - \text{Liabilities} - \text{Equity} = 396.81 - 376.81 = +₹20.00$ Crore.
2. Scan the P&L and Cash Flow for a ₹20.00 Crore line item:
   - Depreciation Expense is exactly ₹20.00 Crore!
3. Check the linkages:
   - Depreciation is subtracted on the Income Statement (lowering Net Income and Retained Earnings by ₹20 Cr before tax).
   - Depreciation is subtracted from Net PP&E on the Balance Sheet (lowering Assets by ₹20 Cr).
   - BUT the analyst forgot to add Depreciation back in Cash Flow from Operations!
4. Correction: Adding ₹20.00 Cr D&A back to CFO increases Net Cash Flow by ₹20.00 Cr, raising Ending Cash on the Balance Sheet by ₹20.00 Cr.
$$\text{Corrected Assets} = 396.81 + 0 = 396.81\quad\text{vs}\quad\text{Corrected Liab & Equity} = 376.81 + 20.00 = 396.81$$
$$\text{Variance} = ₹0.00\text{ Crore (Balanced!)}$$
<Result expr="round(396.81 - 396.81, 2)" value={0.0} />

## Common mistakes

- **Plugging Cash on the Balance Sheet:** Calculating Cash as `Total Liabilities + Equity - Non-Cash Assets` instead of linking it directly to the Cash Flow Statement. This hides modeling errors and destroys integrity.
- **Forgetting D&A Add-Back in CFO:** Leaving Depreciation out of CFO causes Assets to decrease by D&A while Equity decreases by D&A, but cash is understated by the exact same amount.
- **Inverting Working Capital Cash Flows:** Adding an increase in Inventory to CFO instead of subtracting it. Buying inventory consumes cash; it is a cash drain!
- **Double-Counting Debt Repayment:** Deducting debt repayment on the Income Statement as an expense AND on the Cash Flow Statement as financing cash flow. Debt principal repayment is NOT an expense; only interest is expensed.
- **Mismatching Retained Earnings Dividends:** Deducting declared dividends on the Cash Flow Statement but forgetting to deduct them from the Retained Earnings roll-forward on the Balance Sheet.

## Practice questions

Test your ability to link financial statements, model debt and working capital corkscrews, and debug balance sheet variances.

## Mini quiz

Quick conceptual questions on cash flow mechanics, corkscrew dependencies, and circular reference toggles.

## L3 Interview angle

In technical interviews at Preferred Square, interviewers will ask: *"How would you adjust your three-statement model for a company with severe quarterly seasonality (e.g., an Indian air conditioner or fireworks manufacturer)?"*

Use this structured 3-point answer:
1. **Move from Annual to Monthly or Quarterly Granularity:** *"An annual model completely obscures seasonal liquidity troughs. A fireworks manufacturer may generate 80% of annual revenue in Q3 (Diwali), but must build inventory throughout Q1 and Q2."*
2. **Dynamic Working Capital Days:** *"Rather than assuming flat 45 DSO and 60 DIO across the year, model DIO peaking ahead of festival season and receivables spiking immediately post-festive before cash collections normalize."*
3. **Revolving Credit Facility (Revolver) with Cash Sweep:** *"Because working capital surges in off-peak months, cash will turn negative without short-term liquidity. I would implement an automated Revolver line that draws short-term debt whenever minimum cash balance falls below ₹10 Crore, and automatically repays the revolver during peak cash collection quarters."*

## Further reading

- Review <L id="m1-statement-linkages">Three Statements and Linkages</L> for detailed cross-statement debit/credit mechanics.
- Study <L id="m4-modelling-best-practice">Modelling Best Practice</L> for FAST standards and formula audit techniques.
- Explore <L id="m2-dcf-step-by-step">DCF Step by Step</L> to see how 3-statement forecasts feed into Unlevered Free Cash Flow.
"""
    write_lesson(mod, lesson_id, mdx_content)
    
    # Questions
    questions_data = {
        "practice": [
            {
                "id": "m4-excel-three-statement-build-q01",
                "module": "m4",
                "topic": "three-statement model",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A retail company has FY25 projected Revenue of ₹730 Crore and COGS of ₹438 Crore. Working capital assumptions are DSO = 40 days, DIO = 60 days, and DPO = 45 days (using 365 days). What is the projected Accounts Receivable at year-end in ₹ Crore?",
                "hint": "AR = Revenue * (DSO / 365).",
                "solutionSteps": [
                    "Revenue = ₹730 Cr, DSO = 40 days.",
                    "AR = 730 * (40 / 365).",
                    "730 / 365 = 2.0.",
                    "AR = 2.0 * 40 = ₹80.0 Crore."
                ],
                "commonMistake": "Using COGS instead of Revenue to calculate Accounts Receivable.",
                "answer": 80.0,
                "check": "abs(answer - 80.0) < 0.01"
            },
            {
                "id": "m4-excel-three-statement-build-q02",
                "module": "m4",
                "topic": "working capital schedule",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "Using the data from question 1 (COGS = ₹438 Crore, DIO = 60 days, DPO = 45 days, 365 days/year), what is the projected Inventory at year-end in ₹ Crore (round to 2 decimal places)?",
                "hint": "Inventory = COGS * (DIO / 365).",
                "solutionSteps": [
                    "COGS = ₹438 Cr, DIO = 60 days.",
                    "Inventory = 438 * (60 / 365).",
                    "438 * 60 = 26,280.",
                    "26,280 / 365 = ₹72.0 Crore."
                ],
                "commonMistake": "Using Revenue instead of COGS to calculate Inventory.",
                "answer": 72.0,
                "check": "abs(answer - 72.0) < 0.01"
            },
            {
                "id": "m4-excel-three-statement-build-q03",
                "module": "m4",
                "topic": "working capital schedule",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "Using the data from question 1 (COGS = ₹438 Crore, DPO = 45 days, 365 days/year), what is the projected Accounts Payable at year-end in ₹ Crore?",
                "hint": "AP = COGS * (DPO / 365).",
                "solutionSteps": [
                    "COGS = ₹438 Cr, DPO = 45 days.",
                    "AP = 438 * (45 / 365).",
                    "438 * 45 = 19,710.",
                    "19,710 / 365 = ₹54.0 Crore."
                ],
                "commonMistake": "Using Revenue to calculate Accounts Payable.",
                "answer": 54.0,
                "check": "abs(answer - 54.0) < 0.01"
            },
            {
                "id": "m4-excel-three-statement-build-q04",
                "module": "m4",
                "topic": "PP&E schedule",
                "priority": "P1",
                "difficulty": "easy",
                "type": "numeric",
                "question": "Apex Corp starts the year with Net PP&E of ₹150 Crore. Current year capital expenditures are ₹45 Crore and depreciation expense is ₹25 Crore. There were no asset sales. What is ending Net PP&E in ₹ Crore?",
                "hint": "Ending Net PP&E = Beginning Net PP&E + Capex - Depreciation.",
                "solutionSteps": [
                    "Beginning Net PP&E = ₹150 Cr.",
                    "Add Capex = +₹45 Cr.",
                    "Less Depreciation = -₹25 Cr.",
                    "Ending Net PP&E = 150 + 45 - 25 = ₹170 Crore."
                ],
                "commonMistake": "Adding depreciation expense to Net PP&E instead of deducting it.",
                "answer": 170.0,
                "check": "abs(answer - 170.0) < 0.01"
            },
            {
                "id": "m4-excel-three-statement-build-q05",
                "module": "m4",
                "topic": "debt schedule",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A term loan has an opening balance of ₹80 Crore. Scheduled principal repayment is ₹15 Crore per year. Interest is 10% per annum, calculated on the AVERAGE debt balance. What is the interest expense for the year in ₹ Crore?",
                "hint": "Ending debt = 80 - 15 = 65. Average debt = (80 + 65) / 2. Interest = Avg Debt * 10%.",
                "solutionSteps": [
                    "Beginning Debt = ₹80 Cr.",
                    "Scheduled Repayment = ₹15 Cr.",
                    "Ending Debt = 80 - 15 = ₹65 Cr.",
                    "Average Debt = (80 + 65) / 2 = ₹72.50 Cr.",
                    "Interest Expense = 72.50 * 10% = ₹7.25 Crore."
                ],
                "commonMistake": "Calculating interest on beginning debt (80 * 10% = 8.0) or ending debt (65 * 10% = 6.5).",
                "answer": 7.25,
                "check": "abs(answer - 7.25) < 0.01"
            },
            {
                "id": "m4-excel-three-statement-build-q06",
                "module": "m4",
                "topic": "cash sweep",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A company has beginning cash of ₹25 Crore. Cash flow from operations is ₹60 Crore, cash flow from investing is -₹30 Crore, and cash flow from financing is -₹20 Crore. What is the ending cash balance on the Balance Sheet in ₹ Crore?",
                "hint": "Net change in cash = CFO + CFI + CFF. Ending cash = Beg cash + Net change.",
                "solutionSteps": [
                    "Net change in cash = 60 + (-30) + (-20) = ₹10 Crore.",
                    "Beginning cash = ₹25 Crore.",
                    "Ending cash = 25 + 10 = ₹35 Crore."
                ],
                "commonMistake": "Forgetting to add beginning cash balance.",
                "answer": 35.0,
                "check": "abs(answer - 35.0) < 0.01"
            },
            {
                "id": "m4-excel-three-statement-build-q07",
                "module": "m4",
                "topic": "three-statement model",
                "priority": "P1",
                "difficulty": "easy",
                "type": "numeric",
                "question": "Beginning Retained Earnings is ₹85 Crore. During the year, the firm earns Net Income of ₹30 Crore and pays out ₹10 Crore in dividends. What is the ending Retained Earnings in ₹ Crore?",
                "hint": "Ending RE = Beg RE + Net Income - Dividends.",
                "solutionSteps": [
                    "Beginning RE = ₹85 Cr.",
                    "Add Net Income = +₹30 Cr.",
                    "Less Dividends = -₹10 Cr.",
                    "Ending RE = 85 + 30 - 10 = ₹105 Crore."
                ],
                "commonMistake": "Adding dividends to Retained Earnings.",
                "answer": 105.0,
                "check": "abs(answer - 105.0) < 0.01"
            },
            {
                "id": "m4-excel-three-statement-build-q08",
                "module": "m4",
                "topic": "three-statement model",
                "priority": "P1",
                "difficulty": "hard",
                "type": "mcq",
                "question": "If an analyst accidentally records capital expenditure as an operational expense on the Income Statement rather than capitalizing it on the Balance Sheet, what happens to the model?",
                "options": [
                    "The Balance Sheet will still balance, but Net Income and operating cash flow will be understated while investing cash flow will be overstated.",
                    "The Balance Sheet check will immediately show an imbalance equal to the Capex amount.",
                    "Gross profit will turn negative automatically.",
                    "Excel will display a circular reference warning."
                ],
                "hint": "Expensing reduces net income and cash flow from operations by the exact same amount as investing cash flow increases.",
                "solutionSteps": [
                    "Expensing capex reduces Net Income (and Retained Earnings) and reduces CFO by the exact same amount.",
                    "Cash is reduced, Equity is reduced by the same amount, so the Balance Sheet still balances mathematically, but statement classifications and EBITDA are severely distorted."
                ],
                "commonMistake": "Assuming any accounting misclassification naturally causes the balance sheet to unbalance.",
                "answer": "The Balance Sheet will still balance, but Net Income and operating cash flow will be understated while investing cash flow will be overstated."
            },
            {
                "id": "m4-excel-three-statement-build-q09",
                "module": "m4",
                "topic": "debt schedule",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "In a 3-statement model with an automated cash sweep, what formula should determine debt repayment from surplus cash?",
                "options": [
                    "`=MIN(Beginning_Debt_Balance, MAX(0, Cash_Available_For_Debt_Service))`",
                    "`=Cash_Available_For_Debt_Service`",
                    "`=Beginning_Debt_Balance * 0.50`",
                    "`=Total_Revenue - Total_Expenses`"
                ],
                "hint": "Repayment cannot exceed the beginning debt balance and cannot be negative if cash flow is negative.",
                "solutionSteps": [
                    "Debt repayment must be bounded: you cannot repay more than the outstanding debt, and you cannot repay negative amounts if cash is negative.",
                    "`=MIN(Beg_Debt, MAX(0, CFADS))` safely bounds the repayment between 0 and outstanding debt."
                ],
                "commonMistake": "Sweeping all cash available even when it exceeds the total debt owed.",
                "answer": "`=MIN(Beginning_Debt_Balance, MAX(0, Cash_Available_For_Debt_Service))`"
            },
            {
                "id": "m4-excel-three-statement-build-q10",
                "module": "m4",
                "topic": "three-statement model",
                "priority": "P1",
                "difficulty": "hard",
                "type": "numeric",
                "question": "A model's balance sheet check shows Total Assets = ₹520 Cr and Total Liabilities + Equity = ₹495 Cr (Difference = ₹25 Cr). The analyst discovers that ₹25 Cr of raw material inventory purchased on 60-day supplier credit was added to Inventory on the Balance Sheet, but omitted from Accounts Payable. Once Accounts Payable is updated to include the ₹25 Cr, what is the new balance sheet variance in ₹ Crore?",
                "hint": "Adding 25 Cr to Accounts Payable increases Liabilities by 25 Cr.",
                "solutionSteps": [
                    "Original Liabilities & Equity = ₹495 Cr.",
                    "Adding ₹25 Cr to Accounts Payable increases Liabilities & Equity to 495 + 25 = ₹520 Cr.",
                    "Total Assets = ₹520 Cr.",
                    "New variance = 520 - 520 = ₹0.00 Crore."
                ],
                "commonMistake": "Subtracting 25 Cr from assets instead of adding to liabilities.",
                "answer": 0.0,
                "check": "abs(answer - 0.0) < 0.001"
            },
            {
                "id": "m4-excel-three-statement-build-q11",
                "module": "m4",
                "topic": "PP&E schedule",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A company sells a machine that originally cost ₹40 Crore with accumulated depreciation of ₹30 Crore for ₹15 Crore cash. What is the accounting gain on sale of asset to be recorded on the Income Statement in ₹ Crore?",
                "hint": "Gain = Sale Price - Net Book Value. NBV = Gross Cost - Accumulated Depreciation.",
                "solutionSteps": [
                    "Gross cost = ₹40 Cr, Acc Depr = ₹30 Cr.",
                    "Net Book Value (NBV) = 40 - 30 = ₹10 Crore.",
                    "Cash Sale Proceeds = ₹15 Crore.",
                    "Gain on sale = 15 - 10 = ₹5.0 Crore."
                ],
                "commonMistake": "Treating the entire ₹15 Crore cash sale as accounting profit.",
                "answer": 5.0,
                "check": "abs(answer - 5.0) < 0.01"
            },
            {
                "id": "m4-excel-three-statement-build-q12",
                "module": "m4",
                "topic": "three-statement model",
                "priority": "P1",
                "difficulty": "easy",
                "type": "mcq",
                "question": "How is the Cash line item on the Balance Sheet linked in a properly integrated 3-statement model?",
                "options": [
                    "It is dynamically linked directly to the Ending Cash Balance line on the Cash Flow Statement.",
                    "It is calculated as a plug formula: `Total Liabilities + Equity - All Other Assets`.",
                    "It is hardcoded from management's cash target.",
                    "It equals Net Income multiplied by the tax rate."
                ],
                "hint": "Cash flow drives balance sheet cash; never plug cash.",
                "solutionSteps": [
                    "In institutional financial modeling, Balance Sheet Cash is strictly an output linked directly from the bottom of the Cash Flow Statement (`=CFS!Ending_Cash`)."
                ],
                "commonMistake": "Plugging cash to force the balance sheet to balance.",
                "answer": "It is dynamically linked directly to the Ending Cash Balance line on the Cash Flow Statement."
            }
        ],
        "quiz": [
            {
                "id": "m4-excel-three-statement-build-q13",
                "module": "m4",
                "topic": "three-statement model",
                "priority": "P1",
                "difficulty": "easy",
                "type": "mcq",
                "question": "What is the very first step in constructing an integrated 3-statement model from scratch?",
                "options": [
                    "Set up the Assumptions sheet with all historical numbers and forward-looking operational drivers (growth, margins, working capital days).",
                    "Type the Balance Sheet line items.",
                    "Write the terminal value formula.",
                    "Create a PowerPoint summary slide."
                ],
                "hint": "The model engine cannot run without its inputs and drivers.",
                "solutionSteps": [
                    "Step 1 is always setting up the Assumptions and historical inputs sheet, establishing the timeline and driver foundation."
                ],
                "commonMistake": "Jumping straight into typing statement formulas without drivers.",
                "answer": "Set up the Assumptions sheet with all historical numbers and forward-looking operational drivers (growth, margins, working capital days)."
            },
            {
                "id": "m4-excel-three-statement-build-q14",
                "module": "m4",
                "topic": "working capital schedule",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "When Accounts Receivable increases by ₹15 Crore from FY24 to FY25, how does this affect the Cash Flow Statement?",
                "options": [
                    "It is recorded as a ₹15 Crore cash outflow (deduction) under Cash Flow from Operations.",
                    "It is recorded as a ₹15 Crore cash inflow under Cash Flow from Financing.",
                    "It has no impact on cash because revenue was already recognized.",
                    "It increases investing cash flow by ₹15 Crore."
                ],
                "hint": "Higher receivables means revenue was recognized but cash has not yet been collected.",
                "solutionSteps": [
                    "An increase in an operating asset consumes cash.",
                    "Because revenue recognized on the P&L exceeds cash collected, the increase in AR must be deducted from Net Income in CFO."
                ],
                "commonMistake": "Adding the increase in AR to cash flow because receivables are assets.",
                "answer": "It is recorded as a ₹15 Crore cash outflow (deduction) under Cash Flow from Operations."
            },
            {
                "id": "m4-excel-three-statement-build-q15",
                "module": "m4",
                "topic": "debt schedule",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "Why does calculating interest expense on average debt balance create a circular reference in a 3-statement model?",
                "options": [
                    "Average debt depends on ending debt, which depends on ending cash, which depends on Net Income, which depends on interest expense.",
                    "Because Excel does not support the AVERAGE formula in financial sheets.",
                    "Because debt is tax-deductible in India.",
                    "Because banks only charge interest on round numbers."
                ],
                "hint": "Follow the loop: Interest -> Net Income -> Cash Flow -> Ending Debt -> Average Debt -> Interest.",
                "solutionSteps": [
                    "The classic circularity loop: Interest affects Net Income, which affects Cash, which affects Debt repayment and Ending Debt, which feeds back into Average Debt and Interest."
                ],
                "commonMistake": "Thinking circularity is a bug in Excel rather than a genuine mathematical dependency.",
                "answer": "Average debt depends on ending debt, which depends on ending cash, which depends on Net Income, which depends on interest expense."
            },
            {
                "id": "m4-excel-three-statement-build-q16",
                "module": "m4",
                "topic": "three-statement model",
                "priority": "P1",
                "difficulty": "easy",
                "type": "numeric",
                "question": "If Total Assets are ₹650.0 Crore, Total Liabilities are ₹250.0 Crore, and Total Equity is ₹400.0 Crore, what is the value of the balance check formula `=Total_Assets - Total_Liabilities - Total_Equity` in ₹ Crore?",
                "hint": "650 - 250 - 400.",
                "solutionSteps": [
                    "650 - 250 - 400 = 0.0 Crore.",
                    "The balance sheet balances perfectly."
                ],
                "commonMistake": "Adding liabilities and equity together and subtracting assets in reverse.",
                "answer": 0.0,
                "check": "abs(answer - 0.0) < 0.001"
            },
            {
                "id": "m4-excel-three-statement-build-q17",
                "module": "m4",
                "topic": "PP&E schedule",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "Where does Capital Expenditure (Capex) appear on the three financial statements?",
                "options": [
                    "As a cash outflow in Cash Flow from Investing (CFI) and as an addition to Gross PP&E on the Balance Sheet; it does NOT appear on the Income Statement.",
                    "As an operating expense on the Income Statement.",
                    "As a financing cash outflow on the Cash Flow Statement.",
                    "Directly in Retained Earnings."
                ],
                "hint": "Capex is capitalized, not expensed immediately.",
                "solutionSteps": [
                    "Capex is capitalized: it flows to CFI on the cash flow statement and increases Gross PP&E on the balance sheet.",
                    "Only the gradual depreciation of the asset touches the Income Statement over time."
                ],
                "commonMistake": "Looking for Capex as an expense line item on the Income Statement.",
                "answer": "As a cash outflow in Cash Flow from Investing (CFI) and as an addition to Gross PP&E on the Balance Sheet; it does NOT appear on the Income Statement."
            },
            {
                "id": "m4-excel-three-statement-build-q18",
                "module": "m4",
                "topic": "cash sweep",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A company has cash flow from operations of ₹80 Crore and Capex of ₹30 Crore. Minimum cash buffer required is ₹10 Crore. Beginning cash is already at the ₹10 Crore buffer. What is Free Cash Flow available for debt service / dividends in ₹ Crore?",
                "hint": "FCF = CFO - Capex.",
                "solutionSteps": [
                    "CFO = ₹80 Cr.",
                    "Capex = ₹30 Cr.",
                    "Free cash flow = 80 - 30 = ₹50 Crore.",
                    "Since beginning cash is already at minimum buffer, all ₹50 Cr is available for debt service or distribution."
                ],
                "commonMistake": "Deducting the ₹10 Cr cash buffer again even though it was already funded at the beginning of the period.",
                "answer": 50.0,
                "check": "abs(answer - 50.0) < 0.01"
            },
            {
                "id": "m4-excel-three-statement-build-q19",
                "module": "m4",
                "topic": "three-statement model",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "When debugging a balance sheet that is out of balance by exactly ₹14.0 Crore, which of the following is the most probable cause?",
                "options": [
                    "A specific line item of ₹14.0 Crore (or two items offsetting to ₹14 Cr) was entered on the P&L or CFS but omitted from the Balance Sheet.",
                    "The analyst used Arial font instead of Calibri.",
                    "Excel's auto-save feature corrupted the file.",
                    "The company changed auditors."
                ],
                "hint": "Imbalances always map directly to broken statement linkages.",
                "solutionSteps": [
                    "A discrete imbalance of ₹14 Cr almost always corresponds to a specific ₹14 Cr cash flow or P&L line item (e.g., dividend, tax payment, or capex) that was not linked to its balance sheet counterpart."
                ],
                "commonMistake": "Re-building the entire model from scratch without checking individual line item magnitudes.",
                "answer": "A specific line item of ₹14.0 Crore (or two items offsetting to ₹14 Cr) was entered on the P&L or CFS but omitted from the Balance Sheet."
            },
            {
                "id": "m4-excel-three-statement-build-q20",
                "module": "m4",
                "topic": "working capital schedule",
                "priority": "P1",
                "difficulty": "hard",
                "type": "numeric",
                "question": "In FY25, a firm reports COGS of ₹365 Crore and Accounts Payable increases from ₹40 Crore in FY24 to ₹50 Crore in FY25. How does this ₹10 Crore change in Accounts Payable affect Cash Flow from Operations in ₹ Crore?",
                "hint": "Suppliers provided more trade credit, preserving cash.",
                "solutionSteps": [
                    "An increase in Accounts Payable represents cash preserved because the firm has delayed paying its suppliers.",
                    "Increase in AP = 50 - 40 = +₹10 Crore.",
                    "It is added back as a positive cash inflow of ₹10.0 Crore in CFO."
                ],
                "commonMistake": "Treating increased payables as a cash outflow.",
                "answer": 10.0,
                "check": "abs(answer - 10.0) < 0.01"
            }
        ]
    }
    write_questions(mod, lesson_id, questions_data)
    
    # Flashcards
    flashcards_data = [
        {"front": "What is the golden order of building a 3-statement financial model?", "back": "1. Assumptions & historical data\n2. Operating schedules (Revenue, Working Capital, PP&E, Debt)\n3. Income Statement\n4. Cash Flow Statement\n5. Balance Sheet (with Cash driven by CFS ending cash)."},
        {"front": "Why should you NEVER plug Cash on the Balance Sheet?", "back": "Plugging cash masks fundamental modeling and linkage errors. In a sound model, Cash is driven strictly by CFS ending cash, and the Balance Sheet balances naturally via the accounting identity."},
        {"front": "How do changes in Working Capital affect Cash Flow from Operations?", "back": "Increase in Current Assets (AR, Inv) = Cash Outflow (-).\nIncrease in Current Liabilities (AP) = Cash Inflow (+).\nFormula: CFO ΔNWC = -ΔAR - ΔInv + ΔAP."},
        {"front": "What is the PP&E roll-forward corkscrew equation?", "back": "Ending Net PP&E = Beginning Net PP&E + Capex - Depreciation Expense - Net Book Value of Disposals."},
        {"front": "How does Retained Earnings link between the statements?", "back": "Ending Retained Earnings = Beginning Retained Earnings + Net Income (from P&L) - Dividends Paid (from CFS Financing)."},
        {"front": "Why does interest on average debt cause circularity and how is it resolved?", "back": "Interest affects Net Income -> Cash Flow -> Ending Debt -> Average Debt -> Interest. Resolved by basing interest on beginning debt or using a circularity toggle (1=Avg, 0=Beg)."},
        {"front": "What is the formula for Accounts Receivable based on DSO?", "back": "AR = Revenue * (DSO / 365). (Uses Revenue because receivables arise from credit sales)."},
        {"front": "What is the formula for Inventory and Accounts Payable based on DIO and DPO?", "back": "Inventory = COGS * (DIO / 365).\nAccounts Payable = COGS * (DPO / 365).\n(Both use COGS because inventory is valued at cost and payables reflect inventory purchases)."}
    ]
    write_flashcards(mod, lesson_id, flashcards_data)
    
    # Interview
    interview_data = [
        {
            "question": "If you build a 3-statement model and the balance sheet is out of balance by ₹10 Crore, how do you debug it in under 2 minutes?",
            "goodAnswer": "I follow a rapid 4-step diagnostic. First, I check if the imbalance is constant across all forecast years or appears in a single year. If it's constant, it's likely a balance sheet opening balance or historical equity typo. Second, I check the magnitude of the difference: is ₹10 Crore exactly equal to Capex, Depreciation, or Dividends? If so, that line item was entered on the P&L or CFS but omitted from the Balance Sheet. Third, I verify the Cash Flow sign conventions: was an increase in inventory accidentally added instead of subtracted in CFO? Fourth, I inspect the Retained Earnings roll-forward to confirm Net Income and Dividends tied out exactly. In 95% of cases, the error is an unlinked non-cash item or an inverted working capital sign.",
            "commonPitfall": "Saying you would randomly click around cells or plug the ₹10 Crore into 'Other Current Assets'."
        },
        {
            "question": "How do you model an automated cash sweep with a revolving credit line (revolver)?",
            "goodAnswer": "An automated cash sweep manages liquidity dynamically. I define a minimum operating cash buffer (e.g., ₹10 Crore). In any year where cash flow before financing would leave cash below ₹10 Crore, the model automatically draws on the Revolver: `Drawdown = MAX(0, Min_Cash - Projected_Cash)`. Conversely, if cash exceeds ₹10 Crore and there is an outstanding balance on the revolver or term debt, the surplus cash is swept to prepay principal: `Repayment = MIN(Outstanding_Debt, MAX(0, Projected_Cash - Min_Cash))`. This ensures the company never runs out of cash and surplus cash automatically deleverages the balance sheet.",
            "commonPitfall": "Allowing debt repayment to exceed outstanding debt, resulting in negative debt balances."
        },
        {
            "question": "Why do Inventory and Accounts Payable link to COGS rather than Revenue?",
            "goodAnswer": "Because of matching and valuation accounting principles. Inventory is held on the Balance Sheet at cost (raw materials, direct labor, and manufacturing overhead), not at retail selling price; hence it must be driven by Cost of Goods Sold. Accounts Payable represents trade credit owed to suppliers for raw materials and component purchases, which directly feed into the cost of production (COGS). Linking them to Revenue would artificially distort working capital requirements by baking in the company's gross profit markup.",
            "commonPitfall": "Assuming all working capital accounts are driven by Revenue."
        },
        {
            "question": "Walk me through how a ₹100 Crore capital expenditure financed with ₹80 Crore debt and ₹20 Crore cash flows through the three statements.",
            "goodAnswer": "On the Income Statement, there is zero immediate impact on operating profit or net income because capex is capitalized, though interest and depreciation will begin in subsequent periods. On the Cash Flow Statement: in CFI, there is a ₹100 Crore cash outflow for Capex; in CFF, there is an ₹80 Crore cash inflow from debt issuance. Net change in cash is negative ₹20 Crore (-100 + 80). On the Balance Sheet: Cash drops by ₹20 Crore, Net PP&E increases by ₹100 Crore, so Total Assets increase by net ₹80 Crore. On the liabilities side, Long-Term Debt increases by ₹80 Crore. Total Liabilities and Equity increase by ₹80 Crore, perfectly balancing the ₹80 Crore net asset increase.",
            "commonPitfall": "Recording the ₹100 Crore capex as an operating expense on the Income Statement."
        }
    ]
    write_interview(mod, lesson_id, interview_data)

def build_m4_ppt_worked_storylines():
    lesson_id = "m4-ppt-worked-storylines"
    mod = "m4"
    
    mdx_content = """---
id: m4-ppt-worked-storylines
module: m4
title: "Three Worked Storylines"
priority: P1
estMinutes: 40
prerequisites: [m4-ppt-pyramid-storyline]
days: []
jd: "Translate complex valuation and strategic analyses into client-ready executive storylines"
summary: End-to-end slide-by-slide storylines for three classic advisory engagements: mid-cap valuation recommendation, consumer brand market entry, and lender due diligence red-flag summary, featuring action titles and chart rationale.
---

## TL;DR

<TLDR>

- A slide deck is not a dump of analysis; it is a **structured executive storyline** governed by the Pyramid Principle: Situation $\rightarrow$ Complication $\rightarrow$ Question $\rightarrow$ Answer.
- Every slide header must be an **Action Title** (a complete sentence asserting a conclusion), never a passive topic label. Compare *"Valuation Overview"* (bad) with *"Target is fairly valued at ₹420–₹460 per share, offering a 15% margin of safety at the current market price"* (good).
- **Storyline 1 (Mid-Cap Valuation):** 8-slide board deck recommending an acquisition price, centered on a DCF/Comps football field chart and synergy bridge.
- **Storyline 2 (Consumer Brand Market Entry):** 8-slide ghost deck recommending an asset-light D2C-first entry into Tier-2 Indian cities, anchored by a unit economics waterfall.
- **Storyline 3 (Lender Due Diligence Red Flags):** 8-slide credit committee memo highlighting customer concentration, EBITDA quality-of-earnings hair-cuts, and DSCR covenant headroom.
- In interviews, master sketching a 5-slide ghost deck on a whiteboard in 5 minutes using the **Headline + Chart Wireframe + 'So What?'** structure.

</TLDR>

## Learning objectives

- Structure complete 8-slide presentation storylines for three core consulting engagements: M&A Valuation, Market Entry, and Lender Due Diligence.
- Transform descriptive, passive slide titles into persuasive, executive action titles with quantified takeaways.
- Select the exact visual chart type (Football Field, Waterfall, Bridge, 2x2 Matrix) that proves each slide's core assertion.
- Build a ghost deck framework before conducting quantitative modeling to guide research efficiently.
- Sketch and narrate a 5-slide executive presentation on a whiteboard under a 5-minute interview constraint.

## Why this matters at PS

At Preferred Square, you will rarely present raw Excel files to clients. Managing Directors and Private Equity investment committees read executive slide presentations. Even the most rigorous financial model is useless if its findings cannot be communicated clearly in an 8-slide executive deck. Analysts who master storyline architecture, action titles, and deliberate chart selection command the room and accelerate client decision-making.

## L0 Intuition

Imagine you are a detective presenting a murder case to a jury:

- **The Amateur Way:** You dump 500 forensic photos, ballistic tables, phone records, and autopsy reports onto the jury table in chronological order, saying: *"Here is our forensic data overview."* The jury gets overwhelmed, confused, and bored.
- **The Consultant Way:** You stand up and present a clear, compelling storyline:
  1. *The Crime:* The victim was poisoned between 9:00 PM and 10:00 PM (Situation).
  2. *The Twist:* The butler had the only key to the medicine cabinet and forged the victim's will that morning (Complication).
  3. *The Proof:* Toxicological analysis confirms the poison matches the butler's garden pesticide (Evidence / Chart).
  4. *The Verdict:* The jury should convict the butler of first-degree murder (Action / Recommendation).

Every slide deck you create at Preferred Square must tell a purposeful story that drives an unambiguous client action.

## L1 Mechanics

### 1. The Pyramid Principle Slide Architecture

```
                       ┌──────────────────────────────────────────────┐
                       │               Executive Action               │
                       │    (Headline recommendation on Slide 1)      │
                       └──────────────────────┬───────────────────────┘
                                              │
               ┌──────────────────────────────┼──────────────────────────────┐
               ▼                              ▼                              ▼
      ┌─────────────────┐            ┌─────────────────┐            ┌─────────────────┐
      │  Why Now? (SCQ) │            │ Financial Proof │            │ Implementation  │
      │ Market & Threat │            │ DCF & Economics │            │ Roadmap & Risks │
      └─────────────────┘            └─────────────────┘            └─────────────────┘
```

### 2. Action Titles vs Topic Labels

| Slide Content | Weak Topic Label (Rejected) | Strong Action Title (Accepted) |
| :--- | :--- | :--- |
| DCF and Comps Valuation | *Valuation Summary* | **Target is fairly valued at ₹420–₹460/share; current market price of ₹380 offers an attractive 15% margin of safety.** |
| Market Entry Strategy | *Market Entry Options* | **An asset-light contract manufacturing model minimizes upfront capex to ₹12 Cr while achieving break-even in 18 months.** |
| Customer Concentration Risk | *Customer Breakdown* | **Top 2 customers generate 64% of FY24 revenue, creating severe revenue vulnerability if contract renewals stall.** |
| EBITDA Quality of Earnings | *EBITDA Adjustments* | **Reported EBITDA of ₹85 Cr must be adjusted down to ₹62 Cr after stripping out one-time land sales and capitalized R&D.** |

### 3. Chart Selection Rules

- **Football Field:** Displaying valuation ranges across methodologies (DCF, Trading Comps, Precedents, 52-week high/low).
- **Waterfall / Bridge:** Showing step-by-step walk from Reported EBITDA to Adjusted EBITDA, or Enterprise Value to Equity Value.
- **Bar / Column with CAGR:** Demonstrating market growth or competitor revenue trajectories over 3–5 years.
- **2x2 Matrix:** Segmenting strategic options (e.g., Market Attractiveness vs Ability to Win).

## L2 Worked examples

### Example 1: Storyline 1 — Mid-Cap Valuation Recommendation Deck

A private equity client is considering acquiring a 60% stake in **Kavach Specialty Chemicals Ltd** (a fictional Gujarat-based specialty chemical maker). 
Deliver an 8-slide executive deck outline with action titles and visual chart choices.

**Slide-by-Slide Deck Architecture:**
1. **Executive Summary:** *We recommend acquiring Kavach at an offer price of ₹440 per share, delivering an expected 22% IRR backed by margin expansion in agrochem intermediates.*
   - *Visual:* Executive KPI callout boxes (Offer Price, Implied EV/EBITDA, Target IRR, Moat Summary).
2. **Industry Tailwinds:** *Indian specialty chemicals market is expanding at 14% CAGR, driven by global supply chain diversification away from China.*
   - *Visual:* Stacked column chart of Indian specialty chemicals market size (2020–2028E) with China+1 export share callout.
3. **Company Positioning:** *Kavach commands a 38% domestic share in fluorochemicals with 6-year multi-client take-or-pay contracts.*
   - *Visual:* Competitor landscape matrix (Product Complexity vs Client Switching Costs).
4. **Historical Financial Performance:** *Revenue grew at 18% CAGR from FY21–FY24, while EBITDA margins expanded from 16% to 21% on higher export realization.*
   - *Visual:* Combined column and line chart (Revenue bars, EBITDA margin line).
5. **Quality of Earnings Adjustments:** *Reported FY24 EBITDA of ₹95 Cr must be normalized to ₹82 Cr after eliminating ₹13 Cr of non-recurring export subsidies.*
   - *Visual:* EBITDA bridge chart walking from Reported ₹95 Cr to Adjusted ₹82 Cr.
6. **Valuation Range (Football Field):** *Valuation methodologies converge on ₹410–₹465 per share; our proposed ₹440 bid sits at the median of DCF and trading comps.*
   - *Visual:* Horizontal Football Field chart comparing DCF (₹420–₹480), Trading Comps (₹390–₹440), and Precedent Transactions (₹430–₹470).
7. **Value Creation & Synergy Roadmap:** *Operational debottlenecking and cross-selling into European agrochem clients unlock ₹18 Cr in annual run-rate EBITDA synergies by Year 2.*
   - *Visual:* Value creation bridge chart (Organic EBITDA + Capacity Expansion + Procurement Synergies = Exit EBITDA).
8. **Recommendation & Bidding Strategy:** *Submit an initial non-binding offer at ₹430/share with flexibility to move to ₹440/share contingent on Phase 2 environmental due diligence.*
   - *Visual:* Deal roadmap timeline with stage-gate governance and risk mitigation checklist.

**Quantitative Tie-Out:**
- Target Adjusted EBITDA = ₹82 Crore.
- Proposed Offer EV/EBITDA multiple = 9.5x.
- Implied Enterprise Value:
  $$\text{EV} = 82.0 \times 9.5 = ₹779.0\text{ Crore}$$
<Result expr="round(82.0 * 9.5, 2)" value={779.0} />

### Example 2: Storyline 2 — Consumer Brand Market Entry Deck

A global healthy snacking brand wants to enter the Indian urban market.
Outline an 8-slide ghost deck guiding their go-to-market decision.

**Slide-by-Slide Deck Architecture:**
1. **Strategic Recommendation:** *Enter India's ₹4,500 Cr premium snacking category via an omnichannel model: launch on Quick-Commerce in top 6 metros before expanding to modern trade.*
   - *Visual:* Go-to-market strategic roadmap (Phase 1: Blinkit/Zepto/Instamart, Phase 2: Nature's Basket/Modern Trade).
2. **Category Growth & White Space:** *Urban healthy snacking is growing at 24% CAGR, but 70% of current offerings are high-calorie roasted chips with zero protein differentiation.*
   - *Visual:* 2x2 Category positioning matrix (Health & Nutrition Score vs Price Point).
3. **Target Consumer Persona:** *The primary buyer is an urban professional aged 25–40 seeking guilt-free 4 PM desk snacks with clean-label ingredients.*
   - *Visual:* Consumer persona infobox with basket size, reorder frequency (2.4x/month), and willingness-to-pay data.
4. **Unit Economics & Margin Waterfall:** *Each ₹100 retail pack generates ₹28 in contribution margin after accounting for 35% channel margins and ₹18 logistics costs.*
   - *Visual:* Waterfall chart walking from MRP ₹100 down to Contribution Margin ₹28.
5. **Manufacturing Strategy (Asset-Light):** *Contract manufacturing in Baddi saves ₹35 Cr in upfront capex while achieving FSSAI compliance within 4 months.*
   - *Visual:* Capex vs Opex comparison table (Own Plant vs Co-packer).
6. **Financial Projections & Break-Even:** *Achieving 1.2% market share generates ₹54 Cr in Year 3 revenue, reaching EBITDA break-even at Month 18.*
   - *Visual:* 3-year P&L projection bar chart with cumulative cash flow trajectory.
7. **Distribution & Channel Economics:** *Quick-commerce offers 4x faster trial velocity and lower CAC compared to traditional distributor networks.*
   - *Visual:* Channel economics comparison bar chart (Quick Commerce vs D2C Website vs Supermarkets).
8. **Phase 1 Pilot Launch Plan:** *Launch 4 SKUs in Mumbai and Bengaluru in Q1 FY26 with a ₹5 Cr marketing spend focused on digital sampling and micro-influencers.*
   - *Visual:* 90-day milestone Gantt chart with decision gates.

**Unit Economics Quantification:**
$$\text{Gross Margin} = ₹100\text{ (MRP)} - ₹35\text{ (Retail Margin)} - ₹25\text{ (COGS)} = ₹40.00$$
$$\text{Contribution Margin} = ₹40 - ₹12\text{ (Freight/Logistics)} = ₹28.00\text{ per pack (28% CM)}$$
<Result expr="100 - 35 - 25 - 12" value={28} />

### Example 3: Storyline 3 — Lender Due Diligence Red-Flag Summary

A private credit fund is evaluating a ₹120 Crore senior secured loan to an EPC infrastructure contractor.
Prepare an 8-slide credit committee red-flag summary.

**Slide-by-Slide Deck Architecture:**
1. **Credit Verdict:** *Recommend rejecting the ₹120 Cr debt facility in its current structure due to severe customer concentration and negative operating cash flow.*
   - *Visual:* Credit summary scorecards (Leverage: 4.8x, DSCR: 1.05x, Concentration: 72%, Verdict: REJECT).
2. **Business & Contract Overview:** *Company executes civil contracts for state government highway projects with an unbilled order book of ₹650 Cr.*
   - *Visual:* Order book breakdown by client and geography.
3. **Red Flag 1 — Severe Customer Concentration:** *Top 2 state state-owned entities account for 72% of revenues, exposing the company to prolonged bureaucratic payment delays.*
   - *Visual:* Customer concentration donut chart with aging receivables highlight.
4. **Red Flag 2 — Working Capital Cash Burn:** *DSO stretched from 85 days in FY22 to 142 days in FY24, turning CFO negative (-₹34 Cr) despite reported accounting profits.*
   - *Visual:* Side-by-side bar chart showing Reported Net Income (+₹22 Cr) vs Cash from Operations (-₹34 Cr).
5. **Red Flag 3 — Quality of Earnings Haircut:** *₹18 Cr of reported EBITDA consists of disputed milestone claims that have not been certified by independent project engineers.*
   - *Visual:* EBITDA haircut bridge chart (Reported ₹48 Cr $\rightarrow$ Certified ₹30 Cr).
6. **Debt Service Coverage Ratio (DSCR) Stress Test:** *Under a 15% revenue delay scenario, minimum DSCR falls to 0.82x, creating immediate default risk on senior debt.*
   - *Visual:* DSCR sensitivity table across revenue growth and collection days.
7. **Collateral & Recovery Analysis:** *Pledged machinery and project receivables provide only 0.85x security cover after applying standard liquidation haircuts.*
   - *Visual:* Asset liquidation recovery waterfall (Gross Asset Value vs Haircut vs Net Recovery).
8. **Conditional Restructuring Terms:** *Proceed only if promoters inject ₹30 Cr subordinated equity and provide an escrow account (TRA) with personal guarantees.*
   - *Visual:* Structural credit enhancement diagram (Escrow waterfall and collateral package).

**DSCR Quantification:**
- Available Cash Flow for Debt Service (CFADS): ₹25.2 Crore.
- Annual Principal Repayment + Interest: ₹24.0 Crore.
- Base DSCR:
  $$\text{DSCR} = \frac{25.2}{24.0} = 1.05\text{x (Extremely fragile, below 1.25x standard covenant)}$$
<Result expr="round(25.2 / 24.0, 2)" value={1.05} />

### Example 4: Action Title Transformation Drill

Transform passive slide labels into executive action titles:

1. **Before:** *Competitor Analysis*
   - **After:** *Three dominant competitors control 78% of the market, but none offer automated cloud integration, leaving a clear enterprise white space.*
2. **Before:** *Valuation Results*
   - **After:** *DCF valuation yields an intrinsic value of ₹520 per share, implying the stock is currently undervalued by 18% in the public markets.*
3. **Before:** *Financial Highlights*
   - **After:** *Operating margins expanded 420 bps to 22.4% in FY24 due to direct sourcing of active ingredients, outpacing peer averages.*
4. **Before:** *Risk Factors*
   - **After:** *Depreciation of the Indian Rupee against the US Dollar represents the primary gross margin threat, requiring a 50% FX hedging program.*

## Common mistakes

- **Using Topic Labels as Titles:** Writing *"Market Overview"* or *"Financial Analysis"* at the top of a slide. The title should be the main takeaway sentence of the slide.
- **The Data Graveyard:** Cramming four complex data tables and 10 bullet points onto a single slide. If a slide tries to make three points, make three slides.
- **Choosing the Wrong Chart:** Using a pie chart with 10 tiny slices, or using a line chart for discrete unrelated categories. Use column charts for time series, bars for categorical comparisons, and waterfalls for step-by-step bridges.
- **Burying the Recommendation at the End:** Waiting until Slide 20 to tell the client what they should do. State the recommendation on Slide 1, then spend the remaining slides proving why.
- **Inconsistent Visual Hierarchy:** Mixing different fonts, colors, and box alignments across slides, making the deck look like a patchwork of different analysts' work.

## Practice questions

Test your ability to formulate executive action titles, select visual chart structures, and build convincing business storylines.

## Mini quiz

Quick conceptual questions on Pyramid Principle, chart selection, and ghost deck architecture.

## L3 Interview angle

In case rounds or behavioral presentations at Preferred Square, you may be handed a market analysis or valuation spreadsheet and told: *"You have 5 minutes to sketch a 5-slide presentation on the whiteboard for the CEO."*

Structure your 5 slides using the **1-1-1 Rule** (1 slide, 1 message, 1 visual):
1. **Slide 1 (Recommendation):** *Acquire Target for ₹250 Cr to secure domestic market leadership and achieve ₹20 Cr in run-rate synergies by Year 2.* (KPI dashboard box).
2. **Slide 2 (Market Strategic Fit):** *Target fills our client's portfolio gap in premium tier-2 markets growing at 20% CAGR.* (2x2 positioning matrix).
3. **Slide 3 (Financial Valuation):** *Valuation football field establishes fair value at ₹240–₹270 Cr; proposed ₹250 Cr bid yields an attractive 19% IRR.* (Football field chart).
4. **Slide 4 (Synergies & Upside):** *Consolidating manufacturing and distribution saves ₹15 Cr in annual SG&A.* (Synergy bridge waterfall).
5. **Slide 5 (Execution & Next Steps):** *Execute 60-day confirmatory legal/tax due diligence with key milestone gates.* (Phase timeline).

## Further reading

- Review <L id="m4-ppt-pyramid-storyline">PowerPoint Storylines & The Pyramid Principle</L> for Minto pyramid logic.
- Study <L id="m4-ppt-consulting-slides">Consulting Slide Design</L> for slide layout, typography, and visual hygiene.
- Explore <L id="m2-sensitivity-football-field">Valuation Football Field & Sensitivity</L> for valuation chart formatting.
"""
    write_lesson(mod, lesson_id, mdx_content)
    
    # Questions
    questions_data = {
        "practice": [
            {
                "id": "m4-ppt-worked-storylines-q01",
                "module": "m4",
                "topic": "action titles",
                "priority": "P1",
                "difficulty": "easy",
                "type": "mcq",
                "question": "Which of the following represents an executive Action Title according to consulting presentation standards?",
                "options": [
                    "Valuation Analysis and Comps Overview",
                    "Target is fairly valued at ₹420–₹460 per share, offering a 15% margin of safety at current market prices.",
                    "Summary of Competitor Landscape in India",
                    "Cost Reduction Initiatives"
                ],
                "hint": "An action title is a full declarative sentence stating an actionable conclusion, not a topic label.",
                "solutionSteps": [
                    "Option B is an Action Title: it asserts a complete, quantified conclusion that the reader can absorb in 3 seconds.",
                    "Options A, C, and D are passive topic labels that provide zero insight without reading the rest of the slide."
                ],
                "commonMistake": "Selecting short noun phrases because they look like traditional chapter titles.",
                "answer": "Target is fairly valued at ₹420–₹460 per share, offering a 15% margin of safety at current market prices."
            },
            {
                "id": "m4-ppt-worked-storylines-q02",
                "module": "m4",
                "topic": "chart choice",
                "priority": "P1",
                "difficulty": "easy",
                "type": "mcq",
                "question": "Which chart type is standard for presenting the step-by-step walk from Reported EBITDA to Normalized Adjusted EBITDA during due diligence?",
                "options": [
                    "Waterfall / Bridge Chart",
                    "Pie Chart",
                    "Scatter Plot",
                    "Radar Chart"
                ],
                "hint": "A bridge chart shows positive and negative adjustments connecting a starting number to an ending number.",
                "solutionSteps": [
                    "A Waterfall (or Bridge) chart visually displays starting reported EBITDA, sequential positive/negative adjustments (one-offs, owner perqs, FX), and final adjusted EBITDA."
                ],
                "commonMistake": "Using a pie chart or stacked bar chart which cannot show subtractions cleanly.",
                "answer": "Waterfall / Bridge Chart"
            },
            {
                "id": "m4-ppt-worked-storylines-q03",
                "module": "m4",
                "topic": "valuation deck",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "In a valuation storyline, an analyst presents a normalized EBITDA of ₹60 Crore and recommends an acquisition multiple of 8.5x EV/EBITDA. If the target company has ₹110 Crore of debt and ₹20 Crore of cash, what is the implied Equity Value in ₹ Crore?",
                "hint": "EV = EBITDA * Multiple. Equity Value = EV - Debt + Cash.",
                "solutionSteps": [
                    "Enterprise Value (EV) = 60 * 8.5 = ₹510 Crore.",
                    "Net Debt = 110 - 20 = ₹90 Crore.",
                    "Equity Value = EV - Net Debt = 510 - 90 = ₹420 Crore."
                ],
                "commonMistake": "Adding debt and subtracting cash when bridging from EV to Equity Value.",
                "answer": 420.0,
                "check": "abs(answer - 420.0) < 0.01"
            },
            {
                "id": "m4-ppt-worked-storylines-q04",
                "module": "m4",
                "topic": "market entry deck",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A consumer brand market entry deck models unit economics per SKU: Retail price (MRP) is ₹200. Retailer margin is 30% of MRP, COGS is ₹60, and freight/logistics is ₹25. What is the contribution margin per unit in ₹?",
                "hint": "Retailer margin = 200 * 0.30 = 60. Net realized revenue = 200 - 60 = 140. Contribution = 140 - 60 - 25.",
                "solutionSteps": [
                    "Retailer Margin = 200 * 30% = ₹60.",
                    "Net Realized Revenue to brand = 200 - 60 = ₹140.",
                    "Variable costs = ₹60 (COGS) + ₹25 (Freight) = ₹85.",
                    "Contribution Margin = 140 - 85 = ₹55 per unit."
                ],
                "commonMistake": "Subtracting retailer margin from COGS instead of revenue.",
                "answer": 55.0,
                "check": "abs(answer - 55.0) < 0.01"
            },
            {
                "id": "m4-ppt-worked-storylines-q05",
                "module": "m4",
                "topic": "DD summary",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A lender due diligence slide calculates Debt Service Coverage Ratio (DSCR). If Cash Flow Available for Debt Service (CFADS) is ₹45 Crore and annual debt service (principal repayment + interest) is ₹30 Crore, what is the DSCR ratio (round to 2 decimal places)?",
                "hint": "DSCR = CFADS / Debt Service.",
                "solutionSteps": [
                    "CFADS = ₹45 Crore.",
                    "Debt Service = ₹30 Crore.",
                    "DSCR = 45 / 30 = 1.50x."
                ],
                "commonMistake": "Dividing debt service by CFADS.",
                "answer": 1.5,
                "check": "abs(answer - 1.5) < 0.01"
            },
            {
                "id": "m4-ppt-worked-storylines-q06",
                "module": "m4",
                "topic": "storyline",
                "priority": "P1",
                "difficulty": "easy",
                "type": "mcq",
                "question": "What is a 'Ghost Deck' in management consulting workflow?",
                "options": [
                    "A draft slide deck created with empty chart placeholders and action titles before conducting deep financial modeling, used to align the team on the required narrative.",
                    "A slide deck that has been deleted from the company server.",
                    "An anonymous presentation sent to competitors.",
                    "A presentation used strictly for Halloween team events."
                ],
                "hint": "A storyboard created upfront to define what data needs to be gathered.",
                "solutionSteps": [
                    "A ghost deck outlines the entire slide-by-slide storyline with hypotheses and empty chart frames before running models, ensuring analysis is targeted and efficient."
                ],
                "commonMistake": "Thinking ghost decks are completed presentations with hidden slides.",
                "answer": "A draft slide deck created with empty chart placeholders and action titles before conducting deep financial modeling, used to align the team on the required narrative."
            },
            {
                "id": "m4-ppt-worked-storylines-q07",
                "module": "m4",
                "topic": "valuation deck",
                "priority": "P1",
                "difficulty": "easy",
                "type": "mcq",
                "question": "Which chart type is universally expected by Private Equity investment committees to summarize multiple valuation methodology ranges side-by-side?",
                "options": [
                    "Football Field Chart (horizontal floating bars)",
                    "Doughnut Chart",
                    "Area Chart",
                    "Candlestick Chart"
                ],
                "hint": "Horizontal floating bars showing min and max per share values across DCF, Comps, Precedents, and 52-week range.",
                "solutionSteps": [
                    "The Football Field chart displays valuation ranges (DCF, Trading Comps, Precedent Transactions, 52-week trading) as horizontal floating bars, allowing instant comparison."
                ],
                "commonMistake": "Using a standard vertical bar chart which cannot show floating ranges.",
                "answer": "Football Field Chart (horizontal floating bars)"
            },
            {
                "id": "m4-ppt-worked-storylines-q08",
                "module": "m4",
                "topic": "DD summary",
                "priority": "P1",
                "difficulty": "hard",
                "type": "numeric",
                "question": "During quality of earnings due diligence, an analyst reviews a target company with reported EBITDA of ₹50 Crore. The audit uncovers: ₹8 Cr of non-recurring insurance claim gains, ₹3 Cr of personal family travel expensed to the company, and ₹5 Cr of capitalized software R&D that should have been expensed. What is the normalized Adjusted EBITDA in ₹ Crore?",
                "hint": "Adjusted EBITDA = Reported EBITDA - Non-recurring gains + Personal expenses added back - R&D expensed.",
                "solutionSteps": [
                    "Reported EBITDA = ₹50 Cr.",
                    "Less: Non-recurring insurance gain = -₹8 Cr.",
                    "Plus: Owner personal travel add-back = +₹3 Cr.",
                    "Less: Capitalized R&D that must be expensed = -₹5 Cr.",
                    "Adjusted EBITDA = 50 - 8 + 3 - 5 = ₹40.0 Crore."
                ],
                "commonMistake": "Adding the insurance gain or subtracting personal travel.",
                "answer": 40.0,
                "check": "abs(answer - 40.0) < 0.01"
            },
            {
                "id": "m4-ppt-worked-storylines-q09",
                "module": "m4",
                "topic": "action titles",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "How should an analyst rewrite the passive slide header: 'Customer Concentration Analysis'?",
                "options": [
                    "Top 3 clients account for 68% of total revenue, creating significant renewal vulnerability if key contracts are renegotiated.",
                    "Analysis of Customer Concentration Across Segments",
                    "Customer Concentration: Chart 1 and Table 2",
                    "Why Customer Concentration Matters to Lenders"
                ],
                "hint": "Provide a complete declarative sentence with quantified takeaway.",
                "solutionSteps": [
                    "Option A is an Action Title: it quantifies the concentration (68%) and states the strategic business implication (renewal vulnerability)."
                ],
                "commonMistake": "Choosing Option B because it adds more words without asserting a conclusion.",
                "answer": "Top 3 clients account for 68% of total revenue, creating significant renewal vulnerability if key contracts are renegotiated."
            },
            {
                "id": "m4-ppt-worked-storylines-q10",
                "module": "m4",
                "topic": "market entry deck",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A market entry presentation shows that the total addressable market in India is ₹6,000 Crore. The client aims for a 2.5% market share by Year 3, yielding a 16% EBITDA margin. What is the projected Year 3 EBITDA in ₹ Crore?",
                "hint": "Year 3 Revenue = 6000 * 2.5%. Year 3 EBITDA = Revenue * 16%.",
                "solutionSteps": [
                    "Year 3 Revenue = 6,000 * 2.5% = ₹150 Crore.",
                    "Year 3 EBITDA = 150 * 16% = ₹24.0 Crore."
                ],
                "commonMistake": "Multiplying 6000 directly by 16% without factoring in market share.",
                "answer": 24.0,
                "check": "abs(answer - 24.0) < 0.01"
            },
            {
                "id": "m4-ppt-worked-storylines-q11",
                "module": "m4",
                "topic": "storyline",
                "priority": "P1",
                "difficulty": "easy",
                "type": "mcq",
                "question": "Under the SCQA framework popularized by Barbara Minto, in what order should an executive storyline unfold?",
                "options": [
                    "Situation -> Complication -> Question -> Answer",
                    "Answer -> Question -> Situation -> Complication",
                    "Complication -> Data -> Analysis -> Solution",
                    "Methodology -> Equations -> Results -> Conclusion"
                ],
                "hint": "Start with agreed baseline context, introduce the disruption, frame the core dilemma, and provide the answer.",
                "solutionSteps": [
                    "Minto SCQA sequence: Situation (uncontroversial baseline), Complication (the catalyst or problem), Question (the strategic dilemma), Answer (the core recommendation)."
                ],
                "commonMistake": "Starting with methodology and technical equations.",
                "answer": "Situation -> Complication -> Question -> Answer"
            },
            {
                "id": "m4-ppt-worked-storylines-q12",
                "module": "m4",
                "topic": "deck outline",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "What is the primary objective of Slide 1 in a modern management consulting presentation deck?",
                "options": [
                    "Deliver the headline recommendation and key findings immediately so busy executives understand the verdict in the first 30 seconds.",
                    "List the names of all junior analysts who worked on the model.",
                    "Show the corporate logo and legal disclaimers in 14-point font.",
                    "Explain the history of the consulting firm."
                ],
                "hint": "Answer-first communication ensures the audience grasps the core verdict immediately.",
                "solutionSteps": [
                    "Executive communication is Answer-First. Slide 1 must deliver the complete recommendation and core quantitative support upfront, allowing executives to follow the subsequent evidence with context."
                ],
                "commonMistake": "Treating Slide 1 as a table of contents or firm credential dump.",
                "answer": "Deliver the headline recommendation and key findings immediately so busy executives understand the verdict in the first 30 seconds."
            }
        ],
        "quiz": [
            {
                "id": "m4-ppt-worked-storylines-q13",
                "module": "m4",
                "topic": "action titles",
                "priority": "P1",
                "difficulty": "easy",
                "type": "mcq",
                "question": "What is the key grammatical characteristic of an effective action title?",
                "options": [
                    "It is a complete declarative sentence containing a subject, an active verb, and a clear takeaway.",
                    "It must be exactly two words long.",
                    "It must be phrased as a question.",
                    "It must contain Latin words."
                ],
                "hint": "Subject + verb + quantified finding.",
                "solutionSteps": [
                    "An effective action title is a complete grammatical sentence that asserts an insight rather than just naming a topic."
                ],
                "commonMistake": "Writing fragments like 'Market Overview and Observations'.",
                "answer": "It is a complete declarative sentence containing a subject, an active verb, and a clear takeaway."
            },
            {
                "id": "m4-ppt-worked-storylines-q14",
                "module": "m4",
                "topic": "chart choice",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "When presenting a comparison of 5 competitors across two independent continuous metrics (e.g., EBITDA Margin % vs Revenue Growth %), which chart format is best?",
                "options": [
                    "2x2 Bubble / Scatter Matrix",
                    "Pie Chart",
                    "Waterfall Chart",
                    "Area Chart"
                ],
                "hint": "X-axis = Margin, Y-axis = Growth, bubble size = revenue.",
                "solutionSteps": [
                    "A 2x2 Bubble / Scatter plot maps competitors across two independent quantitative dimensions (e.g., Growth vs Profitability), allowing instant quadrant benchmarking."
                ],
                "commonMistake": "Trying to show two continuous metrics on a pie chart.",
                "answer": "2x2 Bubble / Scatter Matrix"
            },
            {
                "id": "m4-ppt-worked-storylines-q15",
                "module": "m4",
                "topic": "valuation deck",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "In an M&A valuation deck, the standalone equity value is ₹500 Crore. Operational synergies have an estimated net present value of ₹80 Crore. If the buyer pays a purchase price of ₹540 Crore, what is the net value created for the buyer in ₹ Crore?",
                "hint": "Net Value Created = Total Value (Standalone + Synergies) - Purchase Price.",
                "solutionSteps": [
                    "Total value to buyer = Standalone (500) + Synergies (80) = ₹580 Crore.",
                    "Purchase price paid = ₹540 Crore.",
                    "Net value created = 580 - 540 = ₹40.0 Crore."
                ],
                "commonMistake": "Subtracting synergies from the purchase price.",
                "answer": 40.0,
                "check": "abs(answer - 40.0) < 0.01"
            },
            {
                "id": "m4-ppt-worked-storylines-q16",
                "module": "m4",
                "topic": "deck outline",
                "priority": "P1",
                "difficulty": "easy",
                "type": "mcq",
                "question": "In an 8-slide executive deck, how many primary messages should a single slide attempt to convey?",
                "options": [
                    "Exactly one primary message supported by relevant visual evidence.",
                    "At least five distinct messages to maximize slide space.",
                    "None; slides should only display raw data tables.",
                    "Ten messages in bullet points."
                ],
                "hint": "The 1-1-1 rule: One slide, one message, one clear takeaway.",
                "solutionSteps": [
                    "Consulting decks follow the 1-1-1 rule: 1 slide = 1 central takeaway message supported by 1 primary chart or structured visual."
                ],
                "commonMistake": "Packing multiple unrelated messages onto one crowded slide.",
                "answer": "Exactly one primary message supported by relevant visual evidence."
            },
            {
                "id": "m4-ppt-worked-storylines-q17",
                "module": "m4",
                "topic": "DD summary",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "In a lender credit due diligence deck, why is it critical to compare Reported Net Income with Cash Flow from Operations (CFO) side by side?",
                "options": [
                    "To expose aggressive revenue recognition and uncollected receivables: if Net Income is high but CFO is negative, the company is not generating real cash.",
                    "To satisfy Indian corporate filing colors.",
                    "Because lenders are legally forbidden from reading balance sheets.",
                    "To prove the company paid its taxes early."
                ],
                "hint": "Accounting profit does not pay debt service; cash does.",
                "solutionSteps": [
                    "A classic due diligence red flag is positive accounting Net Income accompanied by negative operating cash flow, indicating that revenue is locked in uncollected receivables or inventory build-up."
                ],
                "commonMistake": "Assuming that high reported net income guarantees debt repayment capacity.",
                "answer": "To expose aggressive revenue recognition and uncollected receivables: if Net Income is high but CFO is negative, the company is not generating real cash."
            },
            {
                "id": "m4-ppt-worked-storylines-q18",
                "module": "m4",
                "topic": "market entry deck",
                "priority": "P1",
                "difficulty": "medium",
                "type": "numeric",
                "question": "A consumer brand market entry pilot requires ₹6 Crore in marketing spend and ₹2 Crore in working capital setup. If the pilot generates ₹3 Crore in contribution margin in Year 1 and ₹7 Crore in Year 2, what is the net cumulative 2-year profit/loss before tax in ₹ Crore?",
                "hint": "Total Outlay = 6 + 2 = 8 Cr. Total Inflows = 3 + 7 = 10 Cr.",
                "solutionSteps": [
                    "Total pilot investment = ₹6 Cr (marketing) + ₹2 Cr (setup) = ₹8.0 Crore.",
                    "Cumulative contribution = 3 + 7 = ₹10.0 Crore.",
                    "Cumulative net profit = 10.0 - 8.0 = ₹2.0 Crore."
                ],
                "commonMistake": "Ignoring the Year 1 marketing outlay.",
                "answer": 2.0,
                "check": "abs(answer - 2.0) < 0.01"
            },
            {
                "id": "m4-ppt-worked-storylines-q19",
                "module": "m4",
                "topic": "storyline",
                "priority": "P1",
                "difficulty": "easy",
                "type": "mcq",
                "question": "What is the 'Horizontal Logic' (or Action Title run) of a presentation deck?",
                "options": [
                    "Reading only the action titles of all slides in order forms a coherent, logical 60-second executive narrative.",
                    "The alignment of chart axis labels from left to right.",
                    "Printing the slides in landscape orientation.",
                    "The width of text boxes across the slide canvas."
                ],
                "hint": "If a CEO only reads the slide headers, the entire story should be clear.",
                "solutionSteps": [
                    "Horizontal logic means that reading just the action titles across slides 1 through 8 tells a complete, compelling story from problem to recommendation without looking at the body."
                ],
                "commonMistake": "Thinking horizontal logic refers to landscape page orientation.",
                "answer": "Reading only the action titles of all slides in order forms a coherent, logical 60-second executive narrative."
            },
            {
                "id": "m4-ppt-worked-storylines-q20",
                "module": "m4",
                "topic": "chart choice",
                "priority": "P1",
                "difficulty": "medium",
                "type": "mcq",
                "question": "Why are pie charts strongly discouraged in professional consulting presentations when showing more than 3-4 categories?",
                "options": [
                    "Human perception is poor at comparing radial angles, making it difficult to distinguish relative slice sizes compared to horizontal bar charts.",
                    "Excel does not support 3D pie charts in modern versions.",
                    "Pie charts take up 4x more disk space.",
                    "Clients prefer square shapes over circles."
                ],
                "hint": "The human eye easily compares bar lengths along a common baseline, but struggles with angles.",
                "solutionSteps": [
                    "Data visualization research proves that human perception judges linear lengths far more accurately than radial angles or slice areas.",
                    "Horizontal bar charts sorted by size communicate categorical comparisons with much higher clarity."
                ],
                "commonMistake": "Believing pie charts are the best way to show any percentage data.",
                "answer": "Human perception is poor at comparing radial angles, making it difficult to distinguish relative slice sizes compared to horizontal bar charts."
            }
        ]
    }
    write_questions(mod, lesson_id, questions_data)
    
    # Flashcards
    flashcards_data = [
        {"front": "What is an Action Title and why is it mandatory?", "back": "A complete sentence at the top of a slide that states the key takeaway (e.g., 'Target is fairly valued at ₹420/share, offering a 15% safety margin'). Replaces passive topic labels so executives grasp the core point instantly."},
        {"front": "What is 'Horizontal Logic' across a presentation deck?", "back": "When you read only the action titles of all slides sequentially, they form a cohesive, persuasive narrative that makes sense without reading the body content."},
        {"front": "What is a 'Ghost Deck'?", "back": "A storyboard created before data analysis: empty slide layouts with draft action titles and placeholder chart types, used to align the team on the narrative and direct analytical work efficiently."},
        {"front": "What is a Valuation Football Field chart?", "back": "A horizontal floating-bar chart comparing valuation ranges across multiple methodologies (DCF, Trading Comps, Precedents, 52-week trading range) against current share price."},
        {"front": "When should you use a Waterfall (Bridge) chart?", "back": "When explaining step-by-step additions and deductions connecting two metrics, such as Reported EBITDA to Adjusted EBITDA, or Enterprise Value to Equity Value."},
        {"front": "What is the '1-1-1 Rule' for slide design?", "back": "1 Slide = 1 Core Message = 1 Supporting Chart / Visual. Prevents cluttered 'data graveyard' slides and maintains clear audience focus."},
        {"front": "What are the core components of a Lender Due Diligence Red-Flag deck?", "back": "1. Credit verdict (Leverage & DSCR)\n2. Customer concentration risks\n3. Working capital cash burn (CFO vs Net Income)\n4. Quality of earnings EBITDA haircuts\n5. Collateral recovery and covenant package."},
        {"front": "How do you sketch a 5-slide deck on a whiteboard in 5 minutes?", "back": "Draw 5 rectangles. In each: write the Action Title across the top, sketch a simple chart wireframe (KPI box, 2x2 matrix, Football field, Waterfall, or Gantt), and write a 1-line 'So What?' at the bottom."}
    ]
    write_flashcards(mod, lesson_id, flashcards_data)
    
    # Interview
    interview_data = [
        {
            "question": "How do you convert a complex, 50-tab financial model into an 8-slide presentation for a board of directors?",
            "goodAnswer": "I never present the model's inner mechanics; I present the strategic decision that the model enables. I structure the 8 slides using the Pyramid Principle. Slide 1 states the headline recommendation and valuation range upfront. Slides 2 and 3 establish the market context and competitive moat. Slides 4 and 5 present the financial bridge and quality-of-earnings adjustments. Slide 6 features the valuation football field, showing where our proposed offer price sits relative to DCF and trading comps. Slide 7 breaks down the operational synergy roadmap, and Slide 8 outlines immediate execution risks and stage-gate milestones. Every slide has an action title, and all supporting technical sensitivities are relegated to an appendix.",
            "commonPitfall": "Attempting to paste Excel screenshots of balance sheets or formula tables into PowerPoint slides."
        },
        {
            "question": "What is the difference between a weak slide title and an executive action title? Give an example.",
            "goodAnswer": "A weak title is a passive topic label that tells the reader what the slide is about, but forces them to study the chart to figure out why it matters. For example: 'Working Capital Overview'. An executive action title is an active, complete sentence that delivers the conclusion directly. For example: 'DSO expanded from 65 to 110 days in FY24, locking ₹45 Crore of operational cash in uncollected government receivables.' An executive reading only the action title immediately understands the problem, the magnitude, and the business risk without reading further.",
            "commonPitfall": "Giving an example that is still just a noun phrase with adjectives rather than a complete declarative sentence."
        },
        {
            "question": "When presenting to a private equity investment committee, how do you defend an acquisition price that sits near the high end of the valuation range?",
            "goodAnswer": "I defend it by anchoring on cash flow certainty and tangible operational synergies rather than aggressive multiple expansion. First, I demonstrate through the football field that while our offer is at the upper end of trading comps, it reflects a conservative DCF with an unlevered hurdle rate of 14% and a defensible terminal growth rate. Second, I walk through the EBITDA synergy bridge: we have identified ₹18 Crore of concrete cost synergies in procurement and logistics that de-risk the effective entry multiple from 11x to 8.2x by Year 2. Third, I present reverse sensitivity: even if revenue growth slows by 300 basis points, the investment still clears our 18% target IRR, proving the margin of safety.",
            "commonPitfall": "Saying 'we have to pay whatever the seller demands to win the deal' without quantitative synergy backing."
        },
        {
            "question": "Why is a Waterfall chart superior to a table when presenting due diligence EBITDA adjustments to a credit committee?",
            "goodAnswer": "A credit committee reviews dozens of loan memos and needs to see the risk profile instantly. A table with 10 rows of numbers forces members to do mental arithmetic to grasp the cumulative damage. A Waterfall chart visually shows the tall pillar of Reported EBITDA, followed by red downward blocks for non-recurring gains, capitalized R&D, and uncollectible receivables, ending in a much shorter green pillar of Certified Cash EBITDA. The visual drop-off immediately communicates the severity of the quality-of-earnings haircut, anchoring the committee on actual debt-servicing capacity.",
            "commonPitfall": "Saying tables are better because they show exact decimals, missing the power of cognitive visual communication."
        }
    ]
    write_interview(mod, lesson_id, interview_data)

def write_lesson(mod, lesson_id, content):
    path = f"src/content/lessons/{mod}/{lesson_id}.mdx"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Wrote lesson: {path}")

def write_questions(mod, lesson_id, data):
    path = f"src/content/questions/{mod}/{lesson_id}.json"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Wrote questions: {path}")

def write_flashcards(mod, lesson_id, data):
    path = f"src/content/flashcards/{mod}/{lesson_id}.json"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Wrote flashcards: {path}")

def write_interview(mod, lesson_id, data):
    path = f"src/content/interview/{mod}/{lesson_id}.json"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Wrote interview: {path}")

if __name__ == "__main__":
    build_batch5()
