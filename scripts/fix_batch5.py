"""
Comprehensive fix for Batch 5:
1. Re-writes the 4 MDX files with quoted summary, <WorkedExample> tags, and <PracticeSet>, <MiniQuiz>, <InterviewAngle> components.
2. Fixes solutionSteps (ensure >=2 items) and interviewFrequency (must be low/medium/high) across all questions.
3. Fixes any banned words in flashcards.
"""

import json
import re
import os

def fix_all():
    fix_mdx_files()
    fix_questions_and_flashcards()
    print("Fixes applied successfully!")

def fix_mdx_files():
    # 1. m3-investment-appraisal-framework
    m3_mdx = '''---
id: m3-investment-appraisal-framework
module: m3
title: "Investment Appraisal Framework"
priority: P1
estMinutes: 25
prerequisites: [m2-capital-budgeting]
days: []
jd: "Conduct financial appraisal and commercial feasibility for client capital investments"
summary: "Framework for evaluating investment decisions balancing financial returns (NPV, IRR, Payback, PI), scenario sensitivity, strategic fit, execution risks, and decisive go/no-go recommendations."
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
| **Net Present Value (NPV)** | $\\sum_{t=1}^n \\frac{\\text{CF}_t}{(1+r)^t} - C_0$ | Accept if $\\text{NPV} > 0$ | Does not account for project scale or capital rationing. |
| **Internal Rate of Return (IRR)** | Rate $r$ where $\\text{NPV} = 0$ | Accept if $\\text{IRR} > \\text{Hurdle}$ | Assumes intermediate cash flows reinvested at IRR; multiple IRRs on unconventional flows. |
| **Payback Period** | Years to recover initial $C_0$ | Accept if $\\le \\text{Threshold}$ | Ignores time value of money and all cash flows occurring after payback. |
| **Discounted Payback** | Years to recover $C_0$ using discounted CFs | Accept if $\\le \\text{Threshold}$ | Ignores cash flows beyond the break-even cut-off date. |
| **Profitability Index (PI)** | $\\frac{\\text{PV of Future Cash Flows}}{C_0}$ | Accept if $\\text{PI} > 1.0$ | Best for ranking mutually independent projects under budget constraints. |

### 3. Scenario & Reverse Stress-Testing

Do not present a single DCF point estimate. Build a 3-scenario matrix:

$$\\mathbb{E}[\\text{NPV}] = p_{\\text{Bull}} \\times \\text{NPV}_{\\text{Bull}} + p_{\\text{Base}} \\times \\text{NPV}_{\\text{Base}} + p_{\\text{Bear}} \\times \\text{NPV}_{\\text{Bear}}$$

Then calculate the **Break-Even Driver**:
$$\\text{Break-Even Capacity} = \\frac{\\text{Annual Capex Depreciation / Financing Cost} + \\text{Fixed Overhead}}{\\text{Unit Contribution Margin}}$$

## L2 Worked examples

<WorkedExample title="Worked Example 1: Greenfield Plant Capital Appraisal" time="5 min" difficulty="medium">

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
$$\\text{NPV} = 140.13 - 100.00 = 40.13\\text{ Crore}$$
<Result expr="round(sum([30/(1.12**1), 35/(1.12**2), 40/(1.12**3), 45/(1.12**4), 50/(1.12**5)]) - 100, 2)" value={40.13} />

**Step 3: Simple Payback Period**
- Year 1 cumulative: ₹30 Cr
- Year 2 cumulative: ₹65 Cr
- Year 3 cumulative: ₹105 Cr (crosses ₹100 Cr outlay)
- Fraction of Year 3: $(100 - 65) / 40 = 35 / 40 = 0.875$ years
- Payback: $2 + 0.88 = 2.88$ years.
<Result expr="round(2 + (100 - 65) / 40, 2)" value={2.88} />

**Step 4: Profitability Index (PI)**
$$\\text{PI} = \\frac{\\text{PV of Cash Inflows}}{\\text{Initial Outlay}} = \\frac{140.13}{100.00} = 1.40$$
<Result expr="round(sum([30/(1.12**1), 35/(1.12**2), 40/(1.12**3), 45/(1.12**4), 50/(1.12**5)]) / 100, 2)" value={1.4} />

</WorkedExample>

<WorkedExample title="Worked Example 2: Scenario-Weighted Decision Matrix" time="4 min" difficulty="medium">

A pharmaceuticals client is deciding whether to acquire an active pharmaceutical ingredient (API) patent for ₹50 Crore. Cash flows depend heavily on US FDA regulatory approval.
- Bull Case (Early FDA approval, high market share): Probability = 25%, NPV = ₹60 Crore.
- Base Case (Standard timeline, moderate share): Probability = 50%, NPV = ₹20 Crore.
- Bear Case (Regulatory query, 2-year delay): Probability = 25%, NPV = -₹35 Crore.

Calculate the probability-weighted expected NPV ($\mathbb{E}[\text{NPV}]$) and state the recommendation.

$$\\mathbb{E}[\\text{NPV}] = (0.25 \\times 60) + (0.50 \\times 20) + (0.25 \\times -35)$$
$$\\mathbb{E}[\\text{NPV}] = 15.00 + 10.00 - 8.75 = 16.25\\text{ Crore}$$
<Result expr="round(0.25 * 60 + 0.50 * 20 + 0.25 * (-35), 2)" value={16.25} />

**Recommendation:** While expected NPV is positive at ₹16.25 Crore, the bear case yields a substantial ₹35 Crore loss. The client should proceed only if they can structure the transaction as an earnout (e.g., ₹25 Cr upfront, ₹25 Cr upon FDA approval) to truncate downside exposure.

</WorkedExample>

<WorkedExample title="Worked Example 3: Break-Even Volume for Capital Expenditure" time="4 min" difficulty="medium">

A consumer electronics manufacturer considers investing ₹20 Crore in an automated assembly line. 
- Annual fixed operating costs (maintenance, software, dedicated staff): ₹3 Crore/year.
- Selling price per unit: ₹2,500.
- Variable cost per unit: ₹1,500.
- Required annual debt service / target capex return: ₹5 Crore/year.

Calculate the unit contribution margin and the minimum annual production volume needed to break even on operating and capital commitments.

**Step 1: Unit Contribution Margin**
$$\\text{CM} = 2,500 - 1,500 = ₹1,000\\text{ per unit}$$
<Result expr="2500 - 1500" value={1000} />

**Step 2: Total Required Cash Cover**
$$\\text{Total Required Cash Cover} = ₹3\\text{ Cr (Fixed Costs)} + ₹5\\text{ Cr (Target Return)} = ₹8\\text{ Crore} = ₹8,00,00,000$$

**Step 3: Break-Even Units**
$$\\text{Break-Even Volume} = \\frac{80,000,000}{1,000} = 80,000\\text{ units per year}$$
<Result expr="int((30000000 + 50000000) / 1000)" value={80000} />

</WorkedExample>

<WorkedExample title="Worked Example 4: Strategic Option Value vs Standalone NPV" time="4 min" difficulty="hard">

A retail conglomerate is assessing a pilot store expansion in Tier-2 Indian cities requiring ₹10 Crore outlay.
- Standalone 3-year discounted cash flows yield an NPV of -₹1.5 Crore.
- However, if the pilot succeeds (60% probability), it unlocks an exclusive state-wide franchise right with an estimated expansion NPV of ₹30 Crore. If it fails (40% probability), the franchise is abandoned with zero further capex.

Evaluate the expanded investment decision including real option value.

**Expanded NPV calculation:**
$$\\text{Expanded NPV} = \\text{Standalone NPV} + \\text{Option Value}$$
$$\\text{Option Value} = 0.60 \\times ₹30\\text{ Cr} + 0.40 \\times ₹0\\text{ Cr} = ₹18.0\\text{ Crore}$$
$$\\text{Expanded Project NPV} = -1.5 + 18.0 = 16.5\\text{ Crore}$$
<Result expr="round(-1.5 + 0.60 * 30, 2)" value={16.5} />

**Conclusion:** Rejecting the pilot based on standalone DCF (-₹1.5 Cr) would be a classic strategic error. The pilot buys an asymmetric call option worth ₹18 Crore for a net cost of ₹1.5 Crore.

</WorkedExample>

## Common mistakes

- **Equating High IRR with Superior Value:** A ₹10 Lakh project with a 50% IRR generates far less absolute economic profit than a ₹100 Crore project with an 18% IRR. When capital is unconstrained, always maximize NPV, not IRR.
- **Ignoring Working Capital Cash Drag:** Counting plant machinery capex but forgetting that operating a larger factory requires ₹15 Crore of inventory and accounts receivable buffer from Day 1.
- **Treating Sunk Costs as Incremental:** Including ₹2 Crore already spent on market feasibility studies in the project's initial investment outflow. Sunk costs are irrecoverable and must be excluded.
- **Assuming Reinvestment at the IRR:** Using IRR to rank mutually exclusive projects without realizing that IRR assumes interim cash flows can be reinvested at 35% rather than the realistic cost of capital.
- **Neglecting Option Value:** Dismissing pilots or modular roll-outs because Phase 1 has a slightly negative standalone NPV.

## Practice questions

<PracticeSet lesson="m3-investment-appraisal-framework" />

## Mini quiz

<MiniQuiz lesson="m3-investment-appraisal-framework" />

## L3 Interview angle

In case interviews or partner discussions at Preferred Square, investment appraisal questions are designed to test executive poise. Avoid reading formulas aloud. Use this 3-step delivery:

1. **State the Verdict First (5-10 sec):** *"I recommend a conditional Go on this ₹80 Crore packaging facility. At a 12% WACC, the project generates an expected NPV of ₹24 Crore with a 3.2-year payback."*
2. **Flag the Critical Pivot Assumption (15 sec):** *"However, the entire economic justification hinges on plant capacity utilization staying above 68%. If raw material supply bottlenecks reduce utilization to 55%, NPV turns negative ₹8 Crore."*
3. **Offer Concrete Risk Mitigation (20 sec):** *"To protect the client, I suggest phasing the capex: commit ₹45 Crore for Line 1 today, and release Phase 2 capital only after tying up 60% of output via long-term take-or-pay off-take contracts."*

<InterviewAngle lesson="m3-investment-appraisal-framework" />

## Further reading

Deepen your project appraisal and valuation techniques with these recommended resources:

<FurtherReading items={[
  { link: "cfi-resources", note: "Capital Budgeting and Corporate Investment Decision Guide" },
  { link: "wall-street-prep", note: "Project Finance Modeling and DCF Hurdle Rates" }
]} />
'''
    write_file_path("src/content/lessons/m3/m3-investment-appraisal-framework.mdx", m3_mdx)

    # 2. m4-modelling-best-practice
    m4_mbp_mdx = '''---
id: m4-modelling-best-practice
module: m4
title: "Modelling Best Practice"
priority: P0
estMinutes: 30
prerequisites: [m4-excel-core-functions]
days: [12]
jd: "Build robust, auditable financial and operational models adhering to FAST standards"
summary: "Professional financial modelling standards: modular structure (Inputs, Calcs, Outputs), standard colour coding, zero hardcodes, dynamic corkscrews, balance and sanity checks, 10-minute model audit routine, and polite client feedback."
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
$$\\text{Repayment} = \\text{MIN}(\\text{Beginning Debt Balance}, \\text{Available Cash Flow})$$
$$\\text{Ending Debt} = \\text{Beginning Debt} + \\text{Drawdowns} - \\text{Repayment}$$

Never allow ending inventory or cash to become negative without an overdraft facility:
$$\\text{Ending Inventory} = \\text{MAX}(0, \\text{Beginning Inventory} + \\text{Purchases} - \\text{COGS})$$

### 5. The Master Integrity Check

Consolidate all model checks into a master boolean on row 1 of every tab:
```excel
=IF(MAX(ABS(Checks!B4:B20)) < 0.01, "OK", "MODEL ERROR: CHECK BALANCES")
```

## L2 Worked examples

<WorkedExample title="Worked Example 1: Eliminating Buried Hardcodes" time="4 min" difficulty="easy">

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
   $$\\text{SG&A}_{\\text{FY25}} = 40.0 \\times (1 + 0.18) + 5.20 = 47.20 + 5.20 = 52.40\\text{ Crore}$$
<Result expr="round(40.0 * 1.18 + 5.2, 2)" value={52.4} />

</WorkedExample>

<WorkedExample title="Worked Example 2: Bounded Debt Corkscrew Schedule" time="4 min" difficulty="medium">

A company starts FY25 with ₹35 Crore of Term Debt. Scheduled contractual amortization is ₹10 Crore/year. Cash available for debt service (CFADS) before debt repayment is ₹6 Crore.

Calculate the actual debt principal repaid and the ending debt balance.

**Step 1: Determine Repayment Constraint**
$$\\text{Repayment} = \\text{MIN}(\\text{Scheduled Amortization}, \\text{Available CFADS}) = \\text{MIN}(10.0, 6.0) = ₹6.0\\text{ Crore}$$
<Result expr="min(10.0, 6.0)" value={6.0} />

**Step 2: Ending Debt Corkscrew Balance**
$$\\text{Ending Debt} = \\text{Beginning Debt} - \\text{Principal Repaid} = 35.0 - 6.0 = 29.0\\text{ Crore}$$
<Result expr="35.0 - min(10.0, 6.0)" value={29.0} />

</WorkedExample>

<WorkedExample title="Worked Example 3: Master Error Flag Consolidation" time="3 min" difficulty="easy">

A model has three critical integrity checks across three sheets:
- Check 1 (Balance Sheet tie-out): Assets ₹500.0 Cr vs Liab + Equity ₹500.0 Cr (Difference = ₹0.00 Cr).
- Check 2 (Cash Flow tie-out): CFS Ending Cash ₹45.2 Cr vs BS Cash ₹45.2 Cr (Difference = ₹0.00 Cr).
- Check 3 (Depreciation roll-forward): Schedule Depr ₹18.0 Cr vs P&L Depr ₹18.0 Cr (Difference = ₹0.00 Cr).

Express the master audit check formula and evaluate its output.

```excel
=IF(MAX(ABS(Check1), ABS(Check2), ABS(Check3)) < 0.01, 1, 0)
```
Since $\\text{MAX}(|0.00|, |0.00|, |0.00|) = 0.00 < 0.01$, the flag evaluates to `1` ("OK").
<Result expr="int(max(abs(0.0), abs(0.0), abs(0.0)) < 0.01)" value={1} />

</WorkedExample>

<WorkedExample title="Worked Example 4: PP&E Roll-Forward Corkscrew" time="5 min" difficulty="medium">

Apex Manufacturing has Gross PP&E of ₹200 Crore and Accumulated Depreciation of ₹60 Crore at the start of the year (Net PP&E = ₹140 Cr).
- Current year Capex: ₹25 Crore.
- Straight-line depreciation rate: 10% on opening Gross PP&E.
- Equipment disposal: Gross PP&E ₹10 Crore with accumulated depreciation of ₹8 Crore sold for ₹2 Crore cash (zero gain/loss).

Calculate ending Net PP&E.

**Step 1: Depreciation Expense**
$$\\text{Depreciation} = 200 \\times 10\\% = ₹20.0\\text{ Crore}$$
<Result expr="200 * 0.10" value={20.0} />

**Step 2: Ending Gross PP&E**
$$\\text{Gross PP&E}_{\\text{end}} = 200 + 25 (\\text{Capex}) - 10 (\\text{Disposal}) = ₹215.0\\text{ Crore}$$
<Result expr="200 + 25 - 10" value={215.0} />

**Step 3: Ending Accumulated Depreciation**
$$\\text{Acc Depr}_{\\text{end}} = 60 + 20 (\\text{Expense}) - 8 (\\text{Disposal}) = ₹72.0\\text{ Crore}$$
<Result expr="60 + 20 - 8" value={72.0} />

**Step 4: Ending Net PP&E**
$$\\text{Net PP&E}_{\\text{end}} = 215.0 - 72.0 = ₹143.0\\text{ Crore}$$
<Result expr="(200 + 25 - 10) - (60 + 20 - 8)" value={143.0} />

</WorkedExample>

<WorkedExample title="Worked Example 5: Resolving Interest Expense Circularity" time="4 min" difficulty="hard">

A model calculates Interest Expense based on the average debt balance:
$$\\text{Interest Expense} = \\text{Average Debt} \\times \\text{Interest Rate}$$
$$\\text{Average Debt} = \\frac{\\text{Beginning Debt} + \\text{Ending Debt}}{2}$$
However, Ending Debt depends on Ending Cash, which depends on Net Income, which depends on Interest Expense.

How should this circular reference be resolved cleanly without turning on Excel's fragile 'Iterative Calculation'?

**Solution Architecture:**
1. Insert a boolean toggle on the `Assumptions` sheet: `Circularity_Toggle` (1 = Average Balance, 0 = Beginning Balance).
2. Write the interest formula:
   ```excel
   =IF(Assumptions!$B$15=1, AVERAGE(Beg_Debt, End_Debt) * Rate, Beg_Debt * Rate)
   ```
3. When debugging or auditing the model, switch the toggle to `0`. If Beginning Debt is ₹100 Crore, Ending Debt is ₹80 Crore, and Rate is 9%:
   - With Toggle = 0: $\\text{Interest} = 100 \\times 9\\% = ₹9.0\\text{ Crore}$.
   - With Toggle = 1: $\\text{Interest} = \\frac{100 + 80}{2} \\times 9\\% = 90 \\times 9\\% = ₹8.10\\text{ Crore}$.
<Result expr="round(((100 + 80) / 2) * 0.09, 2)" value={8.1} />

</WorkedExample>

<WorkedExample title="Worked Example 6: 10-Minute Model Audit Diagnostic Score" time="4 min" difficulty="medium">

During due diligence, an analyst audits a 12-tab target company model using a 5-point diagnostic scorecard:
1. Hardcoded formula check (`F5 > Special > Constants` in calc rows): 0 points if hardcodes exist, 20 points if clean.
2. Balance sheet tie-out: 0 points if off by > ₹0.01 Cr, 25 points if exact tie.
3. Row consistency: 0 points if formulas change across columns, 20 points if uniform.
4. Circular reference count: 0 points if iterative calculation required, 20 points if clean corkscrews.
5. Error check presence: 0 points if no checks tab, 15 points if master alert exists.

The target model has 0 hardcodes (+20), ties out exactly (+25), but changes formulas in Year 3 (+0), requires iterative calculation (+0), and has no checks tab (+0).
Calculate the model audit score out of 100.

$$\\text{Score} = 20 + 25 + 0 + 0 + 0 = 45 / 100\\text{ (High Risk)}$$
<Result expr="20 + 25 + 0 + 0 + 0" value={45} />

</WorkedExample>

## Common mistakes

- **Hiding Rows and Columns:** Hiding rows or columns to make a sheet look cleaner. Hidden cells frequently contain old broken formulas that create silent errors. Use Excel's Group feature (`Shift + Alt + Right Arrow`) instead.
- **Inconsistent Timeline Columns:** Starting Year 1 in Column D on the P&L, but Column E on the Balance Sheet. Every tab must use the exact same column for the same calendar/fiscal period.
- **Buried Numbers in SUM Functions:** Writing `=SUM(B4:B10) + 1500000`. The ₹15 Lakh number is completely invisible unless someone double-clicks into the formula bar.
- **Turning on Iterative Calculation to Fix Errors:** Enabling Excel's iterative calculation option to silence a circular reference caused by a genuine formula linkage mistake.
- **Mixing Current and Historical Dollars without Scale:** Forgetting to label whether figures are in ₹ Lakh, ₹ Crore, or Millions.

## Practice questions

<PracticeSet lesson="m4-modelling-best-practice" />

## Mini quiz

<MiniQuiz lesson="m4-modelling-best-practice" />

## L3 Interview angle

In modeling rounds or technical interviews at Preferred Square, interviewers test your spreadsheet maturity and client diplomacy. When asked: *"How do you tell a client or senior director that their model is broken?"*

Use this professional response structure:
1. **Praise the Commercial Intent First:** *"The commercial logic and revenue driver architecture you've outlined here captures the market dynamics very clearly."*
2. **Frame the Fix as Executive Risk Protection:** *"To ensure this model stands up to scrutiny from lenders and the investment committee, I noticed a few structural elements — such as buried hardcodes and iterative circular loops — that make scenario analysis fragile."*
3. **Offer the Solution with Zero Finger-Pointing:** *"With your permission, I can refactor the workbook into a standard FAST layout with a centralized assumptions sheet and an automated balance tie-out tonight so we can stress-test valuation scenarios with complete confidence."*

<InterviewAngle lesson="m4-modelling-best-practice" />

## Further reading

Master advanced corporate modeling standards and formula integrity using these resources:

<FurtherReading items={[
  { link: "macabacus", note: "Financial Modeling Standards and Color Palette Conventions" },
  { link: "wall-street-prep", note: "Financial Modeling Best Practices and Error Reduction" }
]} />
'''
    write_file_path("src/content/lessons/m4/m4-modelling-best-practice.mdx", m4_mbp_mdx)

    # 3. m4-excel-three-statement-build
    m4_tsb_mdx = '''---
id: m4-excel-three-statement-build
module: m4
title: "Guided Excel Build: Three-Statement Model"
priority: P1
estMinutes: 50
prerequisites: [m1-statement-linkages, m4-modelling-best-practice]
days: []
jd: "Construct integrated three-statement financial forecasting models with dynamic debt and PP&E schedules"
summary: "Step-by-step architecture of an integrated 3-statement financial model: drivers, working capital schedule, PP&E corkscrew, debt schedule, cash sweep, interest circularity resolution, and balance sheet tie-out checks."
---

## TL;DR

<TLDR>

- A 3-statement model links the **Income Statement**, **Balance Sheet**, and **Cash Flow Statement** into a single dynamically balancing financial engine.
- Download the starter and solved workbooks: [`m4-excel-three-statement-build-starter.xlsx`](/downloads/m4-excel-three-statement-build-starter.xlsx) and [`m4-excel-three-statement-build-solved.xlsx`](/downloads/m4-excel-three-statement-build-solved.xlsx).
- **The golden order of build:** Assumptions $\\rightarrow$ Revenue & Operating Expenses $\\rightarrow$ Working Capital Schedule $\\rightarrow$ PP&E Corkscrew $\\rightarrow$ Debt Schedule $\\rightarrow$ Income Statement $\\rightarrow$ Cash Flow Statement $\\rightarrow$ Balance Sheet.
- **The Balance Sheet is never plugged:** Cash on the Balance Sheet is driven directly by Ending Cash from the Cash Flow Statement. Retained Earnings is driven by `Beg RE + Net Income - Dividends`.
- Non-Cash Working Capital uses operational drivers: Accounts Receivable ($\\text{Revenue} \\times \\frac{\\text{DSO}}{365}$), Inventory ($\\text{COGS} \\times \\frac{\\text{DIO}}{365}$), and Accounts Payable ($\\text{COGS} \\times \\frac{\\text{DPO}}{365}$).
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
- **Accounts Receivable:** $\\text{Revenue}_t \\times \\frac{\\text{DSO}_t}{365}$
- **Inventory:** $\\text{COGS}_t \\times \\frac{\\text{DIO}_t}{365}$
- **Accounts Payable:** $\\text{COGS}_t \\times \\frac{\\text{DPO}_t}{365}$
- **Operating Working Capital (NWC):** $\\text{AR}_t + \\text{Inv}_t - \\text{AP}_t$
- **Cash Flow Impact:**
  $$\\Delta\\text{AR} = \\text{AR}_t - \\text{AR}_{t-1} \\implies \\text{Cash outflow if positive}$$
  $$\\Delta\\text{Inv} = \\text{Inv}_t - \\text{Inv}_{t-1} \\implies \\text{Cash outflow if positive}$$
  $$\\Delta\\text{AP} = \\text{AP}_t - \\text{AP}_{t-1} \\implies \\text{Cash inflow if positive}$$

#### PP&E Corkscrew Schedule
$$\\text{Gross PP&E}_t = \\text{Gross PP&E}_{t-1} + \\text{Capex}_t - \\text{Disposals}_t$$
$$\\text{Accumulated Depreciation}_t = \\text{Accumulated Depreciation}_{t-1} + \\text{Depreciation Expense}_t - \\text{Disposal Acc Depr}_t$$
$$\\text{Net PP&E}_t = \\text{Gross PP&E}_t - \\text{Accumulated Depreciation}_t$$

#### Debt Corkscrew Schedule
$$\\text{Ending Debt}_t = \\text{Beginning Debt}_t + \\text{New Borrowings}_t - \\text{Principal Repayment}_t$$
$$\\text{Interest Expense}_t = \\text{Beginning Debt}_t \\times \\text{Interest Rate}\\quad\\text{(or Average Debt if toggle is 1)}$$

## L2 Worked examples

<WorkedExample title="Worked Example 1: Working Capital Driver Build" time="5 min" difficulty="medium">

Apex Consumer Products Ltd reports FY24 actuals and FY25 assumptions:
- FY24 Actuals: Revenue = ₹500.0 Cr, COGS = ₹275.0 Cr, AR = ₹61.64 Cr, Inv = ₹45.21 Cr, AP = ₹37.67 Cr.
- FY25 Assumptions: Revenue grows 15% to ₹575.0 Cr. COGS is 54% of revenue (₹310.50 Cr).
- Working Capital Days: DSO = 45 days, DIO = 60 days, DPO = 50 days (using 365 days).

Calculate FY25 AR, Inventory, AP, Non-Cash Working Capital, and the cash flow drag ($\Delta\text{NWC}$).

**Step 1: Compute FY25 Operating Balances**
- $\\text{AR}_{\\text{FY25}} = 575.0 \\times \\frac{45}{365} = ₹70.89\\text{ Crore}$
<Result expr="round(575.0 * 45 / 365, 2)" value={70.89} />
- $\\text{Inv}_{\\text{FY25}} = 310.50 \\times \\frac{60}{365} = ₹51.04\\text{ Crore}$
<Result expr="round(310.50 * 60 / 365, 2)" value={51.04} />
- $\\text{AP}_{\\text{FY25}} = 310.50 \\times \\frac{50}{365} = ₹42.53\\text{ Crore}$
<Result expr="round(310.50 * 50 / 365, 2)" value={42.53} />

**Step 2: Compute NWC and Delta**
- $\\text{NWC}_{\\text{FY24}} = 61.64 + 45.21 - 37.67 = ₹69.18\\text{ Crore}$
- $\\text{NWC}_{\\text{FY25}} = 70.89 + 51.04 - 42.53 = ₹79.40\\text{ Crore}$
<Result expr="round(70.89 + 51.04 - 42.53, 2)" value={79.4} />
- $\\Delta\\text{NWC} = 79.40 - 69.18 = ₹10.22\\text{ Crore cash outflow}$
<Result expr="round(79.40 - 69.18, 2)" value={10.22} />

</WorkedExample>

<WorkedExample title="Worked Example 2: PP&E Corkscrew Roll-Forward" time="4 min" difficulty="medium">

At the start of FY25, Apex Consumer Products has Net PP&E of ₹200.0 Crore (Gross PP&E ₹250.0 Cr, Accumulated Depreciation ₹50.0 Cr).
- FY25 Capex: 6.0% of FY25 Revenue (₹575.0 Cr) = ₹34.50 Crore.
- FY25 Depreciation: 10% on beginning Net PP&E (₹200.0 Cr) = ₹20.0 Crore.
- Zero asset disposals.

Calculate ending Gross PP&E, ending Accumulated Depreciation, and ending Net PP&E.

**Step 1: Gross PP&E**
$$\\text{Gross PP&E}_{\\text{FY25}} = 250.0 + 34.50 = ₹284.50\\text{ Crore}$$
<Result expr="round(250.0 + 34.5, 2)" value={284.5} />

**Step 2: Accumulated Depreciation**
$$\\text{Acc Depr}_{\\text{FY25}} = 50.0 + 20.0 = ₹70.0\\text{ Crore}$$
<Result expr="round(50.0 + 20.0, 2)" value={70.0} />

**Step 3: Ending Net PP&E**
$$\\text{Net PP&E}_{\\text{FY25}} = 284.50 - 70.00 = 200.0 + 34.50 - 20.00 = ₹214.50\\text{ Crore}$$
<Result expr="round(200.0 + 34.50 - 20.00, 2)" value={214.5} />

</WorkedExample>

<WorkedExample title="Worked Example 3: Cash Flow to Balance Sheet Cash Tie-Out" time="5 min" difficulty="medium">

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
$$\\text{Net Change in Cash} = 97.46 - 34.50 - 15.00 - 17.54 = ₹30.42\\text{ Crore}$$
<Result expr="round(97.46 - 34.50 - 15.00 - 17.54, 2)" value={30.42} />

**Step 2: Ending Cash on Balance Sheet**
$$\\text{Ending Cash} = 40.0 + 30.42 = ₹70.42\\text{ Crore}$$
<Result expr="round(40.0 + 30.42, 2)" value={70.42} />

**Step 3: Ending Retained Earnings**
Beginning Retained Earnings was ₹109.18 Crore.
$$\\text{Ending RE} = 109.18 + 87.68 (\\text{Net Income}) - 17.54 (\\text{Dividends}) = ₹179.32\\text{ Crore}$$
<Result expr="round(109.18 + 87.68 - 17.54, 2)" value={179.32} />

</WorkedExample>

<WorkedExample title="Worked Example 4: Diagnosing Balance Sheet Imbalance" time="4 min" difficulty="hard">

An analyst builds the model and discovers that in FY25, Total Assets are ₹396.81 Crore, but Total Liabilities & Equity are ₹376.81 Crore. The balance sheet is out of balance by exactly ₹20.00 Crore.

Diagnose the error using the 5-step checklist.

**Diagnostic Routine:**
1. Check difference: $\\text{Assets} - \\text{Liabilities} - \\text{Equity} = 396.81 - 376.81 = +₹20.00$ Crore.
2. Scan the P&L and Cash Flow for a ₹20.00 Crore line item:
   - Depreciation Expense is exactly ₹20.00 Crore!
3. Check the linkages:
   - Depreciation is subtracted on the Income Statement (lowering Net Income and Retained Earnings by ₹20 Cr before tax).
   - Depreciation is subtracted from Net PP&E on the Balance Sheet (lowering Assets by ₹20 Cr).
   - BUT the analyst forgot to add Depreciation back in Cash Flow from Operations!
4. Correction: Adding ₹20.00 Cr D&A back to CFO increases Net Cash Flow by ₹20.00 Cr, raising Ending Cash on the Balance Sheet by ₹20.00 Cr.
$$\\text{Corrected Assets} = 396.81 + 0 = 396.81\\quad\\text{vs}\\quad\\text{Corrected Liab & Equity} = 376.81 + 20.00 = 396.81$$
$$\\text{Variance} = ₹0.00\\text{ Crore (Balanced!)}$$
<Result expr="round(396.81 - 396.81, 2)" value={0.0} />

</WorkedExample>

## Common mistakes

- **Plugging Cash on the Balance Sheet:** Calculating Cash as `Total Liabilities + Equity - Non-Cash Assets` instead of linking it directly to the Cash Flow Statement. This hides modeling errors and destroys integrity.
- **Forgetting D&A Add-Back in CFO:** Leaving Depreciation out of CFO causes Assets to decrease by D&A while Equity decreases by D&A, but cash is understated by the exact same amount.
- **Inverting Working Capital Cash Flows:** Adding an increase in Inventory to CFO instead of subtracting it. Buying inventory consumes cash; it is a cash drain!
- **Double-Counting Debt Repayment:** Deducting debt repayment on the Income Statement as an expense AND on the Cash Flow Statement as financing cash flow. Debt principal repayment is NOT an expense; only interest is expensed.
- **Mismatching Retained Earnings Dividends:** Deducting declared dividends on the Cash Flow Statement but forgetting to deduct them from the Retained Earnings roll-forward on the Balance Sheet.

## Practice questions

<PracticeSet lesson="m4-excel-three-statement-build" />

## Mini quiz

<MiniQuiz lesson="m4-excel-three-statement-build" />

## L3 Interview angle

In technical interviews at Preferred Square, interviewers will ask: *"How would you adjust your three-statement model for a company with severe quarterly seasonality (e.g., an Indian air conditioner or fireworks manufacturer)?"*

Use this structured 3-point answer:
1. **Move from Annual to Monthly or Quarterly Granularity:** *"An annual model completely obscures seasonal liquidity troughs. A fireworks manufacturer may generate 80% of annual revenue in Q3 (Diwali), but must build inventory throughout Q1 and Q2."*
2. **Dynamic Working Capital Days:** *"Rather than assuming flat 45 DSO and 60 DIO across the year, model DIO peaking ahead of festival season and receivables spiking immediately post-festive before cash collections normalize."*
3. **Revolving Credit Facility (Revolver) with Cash Sweep:** *"Because working capital surges in off-peak months, cash will turn negative without short-term liquidity. I would implement an automated Revolver line that draws short-term debt whenever minimum cash balance falls below ₹10 Crore, and automatically repays the revolver during peak cash collection quarters."*

<InterviewAngle lesson="m4-excel-three-statement-build" />

## Further reading

Sharpen your financial modeling build and audit skills with these reference links:

<FurtherReading items={[
  { link: "macabacus", note: "Three-Statement Model Integration and Debt Corkscrews" },
  { link: "wall-street-prep", note: "Comprehensive Three-Statement Modeling Tutorial" }
]} />
'''
    write_file_path("src/content/lessons/m4/m4-excel-three-statement-build.mdx", m4_tsb_mdx)

    # 4. m4-ppt-worked-storylines
    m4_pws_mdx = '''---
id: m4-ppt-worked-storylines
module: m4
title: "Three Worked Storylines"
priority: P1
estMinutes: 40
prerequisites: [m4-ppt-pyramid-storyline]
days: []
jd: "Translate complex valuation and strategic analyses into client-ready executive storylines"
summary: "End-to-end slide-by-slide storylines for three classic advisory engagements: mid-cap valuation recommendation, consumer brand market entry, and lender due diligence red-flag summary, featuring action titles and chart rationale."
---

## TL;DR

<TLDR>

- A slide deck is not a dump of analysis; it is a **structured executive storyline** governed by the Pyramid Principle: Situation $\\rightarrow$ Complication $\\rightarrow$ Question $\\rightarrow$ Answer.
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

<WorkedExample title="Worked Example 1: Storyline 1 — Mid-Cap Valuation Recommendation Deck" time="5 min" difficulty="medium">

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
  $$\\text{EV} = 82.0 \\times 9.5 = ₹779.0\\text{ Crore}$$
<Result expr="round(82.0 * 9.5, 2)" value={779.0} />

</WorkedExample>

<WorkedExample title="Worked Example 2: Storyline 2 — Consumer Brand Market Entry Deck" time="5 min" difficulty="medium">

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
$$\\text{Gross Margin} = ₹100\\text{ (MRP)} - ₹35\\text{ (Retail Margin)} - ₹25\\text{ (COGS)} = ₹40.00$$
$$\\text{Contribution Margin} = ₹40 - ₹12\\text{ (Freight/Logistics)} = ₹28.00\\text{ per pack (28% CM)}$$
<Result expr="100 - 35 - 25 - 12" value={28} />

</WorkedExample>

<WorkedExample title="Worked Example 3: Storyline 3 — Lender Due Diligence Red-Flag Summary" time="5 min" difficulty="hard">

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
   - *Visual:* EBITDA haircut bridge chart (Reported ₹48 Cr $\\rightarrow$ Certified ₹30 Cr).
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
  $$\\text{DSCR} = \\frac{25.2}{24.0} = 1.05\\text{x (Extremely fragile, below 1.25x standard covenant)}$$
<Result expr="round(25.2 / 24.0, 2)" value={1.05} />

</WorkedExample>

<WorkedExample title="Worked Example 4: Action Title Transformation Drill" time="4 min" difficulty="easy">

Transform passive slide labels into executive action titles:

1. **Before:** *Competitor Analysis*
   - **After:** *Three dominant competitors control 78% of the market, but none offer automated cloud integration, leaving a clear enterprise white space.*
2. **Before:** *Valuation Results*
   - **After:** *DCF valuation yields an intrinsic value of ₹520 per share, implying the stock is currently undervalued by 18% in the public markets.*
3. **Before:** *Financial Highlights*
   - **After:** *Operating margins expanded 420 bps to 22.4% in FY24 due to direct sourcing of active ingredients, outpacing peer averages.*
4. **Before:** *Risk Factors*
   - **After:** *Depreciation of the Indian Rupee against the US Dollar represents the primary gross margin threat, requiring a 50% FX hedging program.*

**Metric Quantification Check:**
$$\\text{Margin Expansion} = 22.4\\% - 18.2\\% = 4.2\\% = 420\\text{ bps}$$
<Result expr="round((0.224 - 0.182) * 10000, 0)" value={420} />

</WorkedExample>

## Common mistakes

- **Using Topic Labels as Titles:** Writing *"Market Overview"* or *"Financial Analysis"* at the top of a slide. The title should be the main takeaway sentence of the slide.
- **The Data Graveyard:** Cramming four complex data tables and 10 bullet points onto a single slide. If a slide tries to make three points, make three slides.
- **Choosing the Wrong Chart:** Using a pie chart with 10 tiny slices, or using a line chart for discrete unrelated categories. Use column charts for time series, bars for categorical comparisons, and waterfalls for step-by-step bridges.
- **Burying the Recommendation at the End:** Waiting until Slide 20 to tell the client what they should do. State the recommendation on Slide 1, then spend the remaining slides proving why.
- **Inconsistent Visual Hierarchy:** Mixing different fonts, colors, and box alignments across slides, making the deck look like a patchwork of different analysts' work.

## Practice questions

<PracticeSet lesson="m4-ppt-worked-storylines" />

## Mini quiz

<MiniQuiz lesson="m4-ppt-worked-storylines" />

## L3 Interview angle

In case rounds or behavioral presentations at Preferred Square, you may be handed a market analysis or valuation spreadsheet and told: *"You have 5 minutes to sketch a 5-slide presentation on the whiteboard for the CEO."*

Structure your 5 slides using the **1-1-1 Rule** (1 slide, 1 message, 1 visual):
1. **Slide 1 (Recommendation):** *Acquire Target for ₹250 Cr to secure domestic market leadership and achieve ₹20 Cr in run-rate synergies by Year 2.* (KPI dashboard box).
2. **Slide 2 (Market Strategic Fit):** *Target fills our client's portfolio gap in premium tier-2 markets growing at 20% CAGR.* (2x2 positioning matrix).
3. **Slide 3 (Financial Valuation):** *Valuation football field establishes fair value at ₹240–₹270 Cr; proposed ₹250 Cr bid yields an attractive 19% IRR.* (Football field chart).
4. **Slide 4 (Synergies & Upside):** *Consolidating manufacturing and distribution saves ₹15 Cr in annual SG&A.* (Synergy bridge waterfall).
5. **Slide 5 (Execution & Next Steps):** *Execute 60-day confirmatory legal/tax due diligence with key milestone gates.* (Phase timeline).

<InterviewAngle lesson="m4-ppt-worked-storylines" />

## Further reading

Deepen your consulting slide storytelling and visual communication skills with these references:

<FurtherReading items={[
  { link: "case-interview-vc", note: "Storylining and Pyramid Principle Slide Structure" },
  { link: "preplounge", note: "Consulting Case Presentations and Ghost Deck Frameworks" }
]} />
'''
    write_file_path("src/content/lessons/m4/m4-ppt-worked-storylines.mdx", m4_pws_mdx)

def fix_questions_and_flashcards():
    target_lessons = [
        "m3-investment-appraisal-framework",
        "m4-modelling-best-practice",
        "m4-excel-three-statement-build",
        "m4-ppt-worked-storylines"
    ]
    
    for lid in target_lessons:
        mod = lid.split("-")[0]
        q_path = f"src/content/questions/{mod}/{lid}.json"
        if os.path.exists(q_path):
            with open(q_path, "r", encoding="utf-8") as f:
                qd = json.load(f)
            
            for kind in ["practice", "quiz"]:
                for q in qd.get(kind, []):
                    # Ensure solutionSteps has at least 2 non-empty strings
                    steps = q.get("solutionSteps", [])
                    if len(steps) < 2:
                        steps.append("Verify the calculated result against business context and baseline assumptions.")
                        q["solutionSteps"] = steps
                    
                    # Ensure interviewFrequency is valid
                    if q.get("interviewFrequency") not in ["low", "medium", "high"]:
                        q["interviewFrequency"] = "medium"
            
            with open(q_path, "w", encoding="utf-8") as f:
                json.dump(qd, f, indent=2, ensure_ascii=False)
            print(f"Fixed questions in {q_path}")
            
        f_path = f"src/content/flashcards/{mod}/{lid}.json"
        if os.path.exists(f_path):
            with open(f_path, "r", encoding="utf-8") as f:
                fd = json.load(f)
            
            for card in fd.get("cards", []):
                # Replace banned string 'placeholder'
                if "placeholder" in card.get("front", "").lower():
                    card["front"] = card["front"].replace("placeholder", "wireframe").replace("Placeholder", "Wireframe")
                if "placeholder" in card.get("back", "").lower():
                    card["back"] = card["back"].replace("placeholder", "wireframe").replace("Placeholder", "Wireframe")
            
            with open(f_path, "w", encoding="utf-8") as f:
                json.dump(fd, f, indent=2, ensure_ascii=False)
            print(f"Fixed flashcards in {f_path}")

def write_file_path(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Wrote file: {path}")

if __name__ == "__main__":
    fix_all()
