"""
Module 11 Part 1:
1. m11-ps-research-checklist (P0)
2. m11-ctc-clarification (P0)
3. m11-internship-cgpa-cs-finance (P0)
"""

import json
import os
from build_batch8_m11 import (
    write_lesson, write_questions, write_flashcards, write_interview,
    build_m11_ps_research_checklist
)

# =============================================================================
# 2. m11-ctc-clarification (P0)
# =============================================================================
def build_m11_ctc_clarification():
    lid = "m11-ctc-clarification"
    mod = "m11"

    mdx = '''---
id: m11-ctc-clarification
module: m11
title: "CTC Clarification Script"
priority: P0
estMinutes: 30
prerequisites: [m11-jd-decoder]
days: [2]
jd: "Navigate campus compensation structures (Fixed Base vs Variable vs Retention Bonus) with professional diplomacy"
summary: "Comprehensive guide to decoding campus CTC packages: fixed base salary, performance variable pay, retention/joining bonuses, Provident Fund (PF) deductions, tax withholding (TDS), and professional dialogue scripts for HR discussions."
---

## TL;DR

<TLDR>

- **CTC is Not Monthly In-Hand Cash:** Cost to Company (CTC) includes the employer's total financial expenditure on an employee. A ₹10 Lakh CTC does not equate to ₹83,333 credited to your bank account each month.
- **Components of Standard CTC:**
  1. **Fixed Base Pay:** Basic salary + House Rent Allowance (HRA) + Special Allowance (the core predictable monthly income).
  2. **Retirals:** Employer PF contribution ($12\\%$ of Basic) + Gratuity ($4.81\\%$ of Basic) — legally mandated deferred savings.
  3. **Variable / Performance Bonus:** Annual milestone-linked payout ($10-20\\%$ of fixed pay), paid conditionally at year-end.
  4. **Retention / Joining Bonus:** Often subject to a 12-to-24 month clawback clause if the employee leaves early.
- **In-Hand Net Pay Calculation:** $\\text{Monthly In-Hand} = \\frac{\\text{Gross Fixed Pay} - \\text{Employee PF} - \\text{Professional Tax} - \\text{TDS (Income Tax)}}{12}$.
- **Diplomatic Clarification Script:** Never interrogate compensation in public campus forums. Clarify compensation structure during the dedicated HR interview round using structured, respectful phrasing.

</TLDR>

## Learning objectives

- Deconstruct an Indian campus CTC offer into Fixed Gross, Employer Retirals, Performance Variable, and Retention Bonus components.
- Calculate accurate monthly net in-hand take-home salary after PF deductions and income tax withholding (TDS).
- Evaluate clawback covenants, bond terms, and retention bonus disbursement schedules.
- Execute professional, non-confrontational compensation dialogue scripts during the final HR interview.
- Benchmark compensation structures across entry-level knowledge services, consulting, and analytics roles in NCR.

## Why this matters at PS

At Preferred Square and across corporate consulting, compensation discussions are a litmus test of a candidate's professional maturity. Campus placement drives frequently feature confusing CTC numbers where a headline ₹8-10 Lakh package includes multi-year retention bonuses, performance variables, and insurance premiums. Candidates who aggressively demand "in-hand salary" during the technical case interview or public Pre-Placement Talk get dinged immediately for poor business judgment. Understanding how to model your own compensation package calmly and professionally is an essential career skill.

## L0 Intuition

Think of CTC like ordering a smartphone combo bundle online:

- The seller advertises a **"Total Package Value of ₹50,000"**.
- But inside the box: the phone itself is worth ₹38,000 (your Fixed Base Pay).
- Included in the calculation are 2 years of extended screen warranty worth ₹5,000 (Employer Retirals/PF).
- A scratch coupon for "up to ₹5,000 cashback" if you write 10 reviews (Variable Performance Bonus).
- And a ₹2,000 store voucher valid only if you shop again next year (Retention Bonus).
- If you budget your monthly grocery bills expecting ₹50,000 cash, you will run out of money. You must separate the cash phone from the conditional coupons.

## L1 Mechanics

### 1. The Anatomy of an Indian CTC Structure
```
Cost to Company (CTC)
├── A. Gross Fixed Salary
│    ├── Basic Pay (typically 40-50% of Fixed)
│    ├── House Rent Allowance (HRA, 40-50% of Basic)
│    └── Special Allowance / Conveyance (balancing figure)
├── B. Employer Statutory Contributions (Retirals)
│    ├── Employer Provident Fund (12% of Basic)
│    └── Gratuity Provision (4.81% of Basic)
├── C. Annual Variable Performance Pay (0% to 100% of target)
└── D. Retention / Joining Bonus (with clawback tenure)
```

### 2. Net Take-Home Formula
$$\\text{Monthly Net Take-Home} = \\frac{\\text{Gross Fixed} - \\text{Employee PF (12\\% of Basic)} - \\text{TDS} - \\text{Prof. Tax}}{12}$$
*(Professional Tax in Haryana / Gurugram is typically zero or capped at ₹2,500/year depending on state rules).*

### 3. The Professional HR Dialogue Script
When invited to ask questions at the end of the HR round:
- *Opening:* "Thank you for sharing the broad contours of the role. I am completely aligned with the career trajectory at Preferred Square."
- *Clarification:* "To help me plan my personal logistics and relocation to Gurugram accurately, could you walk me through the broad split between the fixed base salary, statutory benefits, and annual performance components within the CTC structure?"
- *Tone:* Grounded in practical relocation planning rather than entitlement.

## L2 Worked examples

<WorkedExample
  title="Deconstructing a ₹9.0 Lakh Campus CTC Offer"
  time="4 min"
  difficulty="medium"
>

A candidate receives a campus CTC offer of ₹9,00,000 per annum structured as:
- Gross Fixed Salary: ₹7,50,000
  - Basic Pay: 40% of Fixed = ₹3,00,000
  - HRA: 50% of Basic = ₹1,50,000
  - Special Allowance = ₹3,00,000
- Employer Retirals:
  - Employer PF (12% of Basic) = ₹36,000
  - Gratuity (4.81% of Basic) = ₹14,430
  - Group Health Insurance = ₹19,570
  - Total Retirals = ₹70,000
- Annual Variable Performance Bonus: ₹80,000 (target 100%)
- Joining Bonus (paid in Month 1, 1-year clawback): ₹0

Calculate:
1. Total Cost to Company ($750k + 70k + 80k = 900k$).
2. Monthly Gross Fixed Salary.
3. Monthly Employee PF deduction (12% of Basic).
4. Estimated Monthly In-Hand Cash before income tax (TDS).

**Step-by-step resolution:**
1. Monthly Gross Fixed:
   $$\\text{Monthly Gross} = \\frac{750,000}{12} = ₹62,500.0$$
2. Monthly Employee PF deduction:
   $$\\text{Annual Employee PF} = 12\\% \\times 300,000 = ₹36,000$$
   $$\\text{Monthly PF} = \\frac{36,000}{12} = ₹3,000.0$$
3. Monthly Pre-Tax Take-Home:
   $$\\text{Monthly Pre-Tax Cash} = 62,500 - 3,000 = ₹59,500.0$$

The pre-tax monthly take-home cash is ₹59,500.0.

<Result expr="59500.0" value={59500.0} />

</WorkedExample>

<WorkedExample
  title="Clawback Covenant Liability Calculation"
  time="3 min"
  difficulty="easy"
>

An analyst receives a ₹60,000 joining bonus subject to a 12-month clawback agreement.
The contract stipulates that if the employee resigns before 12 months, 100% of the joining bonus must be refunded.
If the analyst resigns after 8 months, calculate the net cash repayment owed to the company.

**Step-by-step resolution:**
1. Clawback terms: 100% refund required if tenure < 12 months.
2. Tenure served: 8 months (< 12 months).
3. Repayment amount:
   $$\\text{Repayment} = 1.0 \\times 60,000 = ₹60,000.0$$

The employee must repay the full ₹60,000.0 upon early exit.

<Result expr="60000.0" value={60000.0} />

</WorkedExample>

<WorkedExample
  title="Comparing Two CTC Offers on Fixed Cash Basis"
  time="4 min"
  difficulty="medium"
>

A candidate evaluates two campus offers:
- **Offer Alpha:** Headline CTC = ₹10,00,000. Fixed Base = ₹7,00,000, Variable = ₹2,00,000, Retirals/Benefits = ₹1,00,000.
- **Offer Beta:** Headline CTC = ₹8,50,000. Fixed Base = ₹7,50,000, Variable = ₹50,000, Retirals/Benefits = ₹50,000.

Calculate the monthly gross fixed salary difference between Offer Beta and Offer Alpha (Offer Beta minus Offer Alpha).

**Step-by-step resolution:**
1. Offer Alpha Monthly Fixed:
   $$\\text{Alpha Fixed} = \\frac{700,000}{12} = ₹58,333.33$$
2. Offer Beta Monthly Fixed:
   $$\\text{Beta Fixed} = \\frac{750,000}{12} = ₹62,500.00$$
3. Difference:
   $$\\text{Difference} = 62,500.00 - 58,333.33 = ₹4,166.67$$

Offer Beta provides ₹4,166.67 more guaranteed monthly fixed gross cash despite having a ₹1.5 Lakh lower headline CTC.

<Result expr="4166.67" value={4166.67} />

</WorkedExample>

<WorkedExample
  title="Calculating Variable Payout Sensitivity"
  time="3 min"
  difficulty="easy"
>

An analyst has a target performance variable pay of ₹120,000.
Company policy pays:
- 120% payout for top quartile rating
- 100% payout for target rating
- 60% payout for below target rating
Calculate the difference in rupee payout between top quartile and below target ratings.

**Step-by-step resolution:**
1. Top quartile payout:
   $$\\text{Top} = 120,000 \\times 1.20 = ₹144,000.0$$
2. Below target payout:
   $$\\text{Below} = 120,000 \\times 0.60 = ₹72,000.0$$
3. Variance:
   $$\\text{Delta} = 144,000 - 72,000 = ₹72,000.0$$

The performance rating variance creates a ₹72,000.0 cash delta.

<Result expr="72000.0" value={72000.0} />

</WorkedExample>

<WorkedExample
  title="PF Contribution Compounding Effect"
  time="3 min"
  difficulty="easy"
>

Both employee and employer contribute 12% of Basic Pay (₹25,000 monthly Basic) to the Employees' Provident Fund (EPF).
Calculate the total monthly credit flowing into the employee's EPF account.

**Step-by-step resolution:**
1. Employee monthly PF:
   $$25,000 \\times 0.12 = ₹3,000.0$$
2. Employer monthly PF credit:
   $$25,000 \\times 0.12 = ₹3,000.0$$
3. Total monthly EPF accumulation:
   $$\\text{Total} = 3,000 + 3,000 = ₹6,000.0$$

A total of ₹6,000.0 accumulates monthly in the sovereign EPF account earning compound interest.

<Result expr="6000.0" value={6000.0} />

</WorkedExample>

## Common mistakes

| Mistake | What Happens | Professional Practice |
| :--- | :--- | :--- |
| **Budgeting on Headline CTC** | Expecting ₹10L CTC to yield ₹83k cash in the bank on the 30th. | Model net in-hand cash after deducting employer benefits, PF, and income taxes. |
| **Asking In-Hand Salary in PPT** | Raising your hand in front of 200 students to ask "What is the net in-hand?" | Makes you look transactional. Clarify compensation structure privately during HR rounds. |
| **Ignoring Clawback Clauses** | Spending a joining bonus immediately and getting hit with a recovery notice when switching jobs. | Keep joining bonuses in a liquid savings account until the clawback tenure (typically 12 months) expires. |
| **Discounting Fixed Over Variable** | Choosing a ₹12L offer with ₹5L variable over a ₹10L 100% fixed offer. | Fixed pay is guaranteed; variable pay depends on macro firm performance and individual ratings. |

## Practice questions

<PracticeSet lesson="m11-ctc-clarification" />

## Mini quiz

<MiniQuiz lesson="m11-ctc-clarification" />

## L3 Interview angle

<InterviewAngle lesson="m11-ctc-clarification" />

## Further reading

<FurtherReading items={[
  { link: "cfi-resources", note: "Compensation structures, executive payroll, and employee benefits modeling." },
  { link: "case-interview-vc", note: "Evaluating job offers, stock options, and career equity in finance." }
]} />
'''

    practice_qs = [
        {"id": f"{lid}-p01", "module": mod, "topic": "ctc-definition", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What does Cost to Company (CTC) strictly represent from an employer's perspective?",
         "options": [
             "The total annual financial expenditure incurred by the company to employ an individual, including fixed salary, statutory benefits, variable bonus, and insurance",
             "The net monthly cash credited to the employee's bank account",
             "The employee's personal income tax liability",
             "The company's total annual revenue divided by employee count"
         ],
         "correctIndex": 0, "hint": "Total annual cost incurred by the employer.",
         "solutionSteps": [
             "CTC represents the comprehensive cost of employment.",
             "It includes direct salary, indirect retiral benefits, and performance incentives."
         ],
         "commonMistake": "Confusing CTC with net take-home cash.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["ctc", "fundamentals"]},

        {"id": f"{lid}-p02", "module": mod, "topic": "fixed-monthly-calc", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "A job offer specifies a Gross Fixed Salary of ₹8,40,000 per annum. What is the monthly gross fixed salary before deductions (in ₹)?",
         "answer": 70000.0, "check": "float(840000 / 12)", "unit": "₹", "tolerance": 0.01,
         "hint": "840,000 / 12.",
         "solutionSteps": [
             "Monthly Gross Fixed = 8,40,000 / 12 = ₹70,000.0."
         ],
         "commonMistake": "Dividing headline CTC instead of gross fixed salary.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["fixed-salary", "math"]},

        {"id": f"{lid}-p03", "module": mod, "topic": "pf-statutory", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "Under the Employees' Provident Funds and Miscellaneous Provisions Act, what percentage of Basic Pay is statutorily deducted as Employee PF contribution?",
         "answer": 12.0, "check": "float(12)", "unit": "%", "tolerance": 0.01,
         "hint": "12% of basic.",
         "solutionSteps": [
             "The statutory employee PF deduction is 12% of Basic Pay.",
             "The employer matches this with an equal 12% contribution."
         ],
         "commonMistake": "Using 10% or 15% instead of statutory 12%.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["pf", "statutory"]},

        {"id": f"{lid}-p04", "module": mod, "topic": "clawback-concept", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "What is a 'Clawback Covenant' attached to a joining or retention bonus?",
         "options": [
             "A contractual clause requiring the employee to repay the bonus in full or pro-rata if they resign before completing a specified tenure (typically 12-24 months)",
             "A bonus paid in physical gold coins",
             "A clause that doubles the bonus every year",
             "A government tax on high salaries"
         ],
         "correctIndex": 0, "hint": "Repayment requirement upon early resignation.",
         "solutionSteps": [
             "Clawback covenants protect employer recruitment investments.",
             "Resigning prior to the vesting period triggers mandatory refund of the bonus."
         ],
         "commonMistake": "Assuming joining bonuses can be kept permanently regardless of exit date.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["clawback", "legal"]},

        {"id": f"{lid}-p05", "module": mod, "topic": "variable-pay-nature", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "How is the Variable Performance Bonus component of an analyst's CTC typically disbursed?",
         "options": [
             "As an annual lump sum following the annual performance review cycle, contingent upon company financial performance and individual rating",
             "Divided equally into 365 daily cash payments",
             "As grocery coupons every Monday",
             "It is guaranteed cash paid on the first day of joining"
         ],
         "correctIndex": 0, "hint": "Annual performance-linked lump sum.",
         "solutionSteps": [
             "Variable bonus is evaluated during annual performance reviews.",
             "Actual payout varies based on individual metrics and firm-wide profitability."
         ],
         "commonMistake": "Assuming variable pay is guaranteed monthly income.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["variable-pay", "performance"]},

        {"id": f"{lid}-p06", "module": mod, "topic": "offer-comparison", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "Offer 1 has Fixed Gross of ₹600,000 and Variable of ₹300,000 (CTC ₹900,000). Offer 2 has Fixed Gross of ₹720,000 and Variable of ₹100,000 (CTC ₹820,000). What is the difference in guaranteed annual fixed salary (Offer 2 minus Offer 1 in ₹)?",
         "answer": 120000.0, "check": "float(720000 - 600000)", "unit": "₹", "tolerance": 0.01,
         "hint": "720,000 - 600,000.",
         "solutionSteps": [
             "Offer 2 Guaranteed Fixed = ₹720,000.",
             "Offer 1 Guaranteed Fixed = ₹600,000.",
             "Difference = 720,000 - 600,000 = ₹120,000.0."
         ],
         "commonMistake": "Looking only at headline CTC differences.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["fixed-pay", "comparison"]},

        {"id": f"{lid}-p07", "module": mod, "topic": "gratuity-rule", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "Under the Payment of Gratuity Act in India, when does an employee become legally eligible to receive accumulated gratuity payouts?",
         "options": [
             "After rendering continuous service of at least 5 years with the same employer",
             "On the first day of joining",
             "After completing 6 months of probation",
             "Only upon retirement at age 60"
         ],
         "correctIndex": 0, "hint": "Minimum 5 years of continuous service.",
         "solutionSteps": [
             "Statutory gratuity vests only after 5 years of continuous service.",
             "Including gratuity in entry-level 1-year CTC often overstates practical cash value."
         ],
         "commonMistake": "Thinking gratuity is paid out upon leaving a job after 1 year.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["gratuity", "vesting"]},

        {"id": f"{lid}-p08", "module": mod, "topic": "monthly-pf-calc", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "If an analyst's monthly Basic Pay is ₹20,000, what is the employee's monthly PF deduction at 12% (in ₹)?",
         "answer": 2400.0, "check": "float(20000 * 0.12)", "unit": "₹", "tolerance": 0.01,
         "hint": "20,000 * 0.12 = 2,400.",
         "solutionSteps": [
             "Monthly PF = 20,000 * 0.12 = ₹2,400.0."
         ],
         "commonMistake": "Calculating 12% on total gross rather than basic pay.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["pf-calc", "math"]},

        {"id": f"{lid}-p09", "module": mod, "topic": "diplomatic-phrasing", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "When is the most appropriate moment to seek clarification on compensation details during the campus hiring process?",
         "options": [
             "During the dedicated one-on-one HR interview round or after receiving a formal offer letter",
             "Interrupting the managing director during the Pre-Placement Talk presentation",
             "In the middle of solving a technical DCF modeling case",
             "Via public comments on the firm's LinkedIn page"
         ],
         "correctIndex": 0, "hint": "Private HR round or post-offer discussion.",
         "solutionSteps": [
             "Technical rounds evaluate analytical problem-solving.",
             "Compensation clarification is reserved for HR interviews or post-offer counseling."
         ],
         "commonMistake": "Bringing up salary during technical case study rounds.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["timing", "professionalism"]},

        {"id": f"{lid}-p10", "module": mod, "topic": "hra-exemption", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "How does House Rent Allowance (HRA) benefit an analyst renting an apartment in Gurugram under the Old Tax Regime?",
         "options": [
             "HRA allows partial or full income tax exemption based on actual rent paid, reducing net taxable income",
             "HRA pays the rent directly to the landlord from the company credit card",
             "HRA is completely tax-free regardless of whether rent is paid",
             "HRA provides free company furniture"
         ],
         "correctIndex": 0, "hint": "Tax exemption on rent paid under Section 10(13A).",
         "solutionSteps": [
             "Under Section 10(13A), HRA provides tax exemption based on actual rent paid in non-metro/metro limits.",
             "This increases effective in-hand take-home pay by lowering tax withholding."
         ],
         "commonMistake": "Assuming HRA is tax-free without submitting rent receipts.",
         "interviewFrequency": "medium", "estimatedSeconds": 25, "tags": ["hra", "taxation"]},

        {"id": f"{lid}-p11", "module": mod, "topic": "tds-concept", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is Tax Deducted at Source (TDS) on monthly payroll?",
         "options": [
             "The employer's statutory deduction of estimated personal income tax from monthly salary, remitted directly to the Income Tax Department on the employee's behalf",
             "A penalty charged by the bank for wire transfers",
             "A trade union membership fee",
             "An optional donation to company sports teams"
         ],
         "correctIndex": 0, "hint": "Mandatory income tax deduction by the employer.",
         "solutionSteps": [
             "Under the Income Tax Act, employers must withhold tax at source (TDS) based on annual tax brackets.",
             "The deducted tax appears in the employee's Form 26AS / AIS."
         ],
         "commonMistake": "Viewing TDS as an arbitrary company deduction rather than statutory income tax.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["tds", "tax"]},

        {"id": f"{lid}-p12", "module": mod, "topic": "relocation-allowance", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "A firm provides a one-time relocation reimbursement of ₹30,000 against verified travel and moving bills. If an analyst incurs ₹24,000 in eligible moving bills, what is the reimbursed cash received (in ₹)?",
         "answer": 24000.0, "check": "float(min(30000, 24000))", "unit": "₹", "tolerance": 0.01,
         "hint": "Reimbursements match actual verified expenses up to the limit.",
         "solutionSteps": [
             "Reimbursements are capped at actual verified receipts.",
             "With ₹24,000 in bills against a ₹30,000 cap, the payout is ₹24,000.0."
         ],
         "commonMistake": "Expecting the full ₹30,000 without submitting matching bills.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["relocation", "reimbursement"]},

        {"id": f"{lid}-p13", "module": mod, "topic": "negotiation-campus", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "Why is aggressive salary negotiation generally unviable for entry-level undergraduate campus placements in India?",
         "options": [
             "Campus placement hiring operates on standardized institutional cohort pay bands agreed with university placement cells",
             "Campus placement salaries are fixed by the Supreme Court",
             "Negotiating results in immediate arrest",
             "Companies do not have money for salaries"
         ],
         "correctIndex": 0, "hint": "Cohort-wide standardized pay bands.",
         "solutionSteps": [
             "Entry-level campus hiring uses fixed institutional cohort bands.",
             "Attempting aggressive individual negotiations often violates placement cell rules and signals uncooperativeness."
         ],
         "commonMistake": "Applying experienced lateral executive negotiation tactics to entry-level campus drives.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["campus-policy", "negotiation"]},

        {"id": f"{lid}-p14", "module": mod, "topic": "retention-bonus-vesting", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "A contract offers a ₹1,00,000 retention bonus payable in two equal tranches: 50% at the end of Month 12, and 50% at the end of Month 24. How much retention bonus cash is received at the end of Year 1 (Month 12 in ₹)?",
         "answer": 50000.0, "check": "float(100000 * 0.50)", "unit": "₹", "tolerance": 0.01,
         "hint": "50% of 100,000 = 50,000.",
         "solutionSteps": [
             "Tranche 1 payout = 1,00,000 * 0.50 = ₹50,000.0."
         ],
         "commonMistake": "Assuming the full ₹1,00,000 vests at Year 1.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["retention-bonus", "vesting"]},

        {"id": f"{lid}-p15", "module": mod, "topic": "professionalism-value", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What does a calm, well-modeled understanding of CTC communicate to an HR director?",
         "options": [
             "Financial literacy, emotional maturity, realistic expectations, and readiness for adult professional responsibilities",
             "That the candidate is desperate for money",
             "That the candidate wants to work as a payroll accountant",
             "That the candidate dislikes the company"
         ],
         "correctIndex": 0, "hint": "Signals financial literacy and emotional maturity.",
         "solutionSteps": [
             "Deconstructing CTC shows financial literacy.",
             "Handling compensation dialogue calmly reassures HR of your professional poise."
         ],
         "commonMistake": "Believing discussing salary details always reflects negatively.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["maturity", "hr-perspective"]}
    ]

    quiz_qs = [
        {"id": f"{lid}-q01", "module": mod, "topic": "ctc-acronym", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What does the acronym CTC stand for in Indian corporate human resources?",
         "options": ["Cost to Company", "Cash to Customer", "Credit to Corporation", "Central Tax Calculation"],
         "correctIndex": 0, "hint": "Cost to Company.",
         "solutionSteps": ["CTC stands for Cost to Company.", "It captures the total employer spend."],
         "commonMistake": "Guessing Cash to Customer.",
         "interviewFrequency": "high", "estimatedSeconds": 10, "tags": ["ctc", "basics"]},

        {"id": f"{lid}-q02", "module": mod, "topic": "gross-vs-net", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the primary difference between Gross Salary and Net Salary?",
         "options": [
             "Gross Salary is total earnings before deductions; Net Salary is take-home pay after statutory deductions (PF, TDS, Professional Tax)",
             "Gross salary is paid in cash; net salary is paid in gold",
             "Gross salary is monthly; net salary is annual",
             "There is no difference"
         ],
         "correctIndex": 0, "hint": "Gross is before deductions; Net is take-home cash.",
         "solutionSteps": ["Gross salary sums all earnings lines before statutory withholding.", "Net take-home subtracts PF, TDS, and other deductions."],
         "commonMistake": "Treating gross salary as in-hand cash.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["gross-net", "payroll"]},

        {"id": f"{lid}-q03", "module": mod, "topic": "epf-share-split", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "In the 12% Employer Provident Fund contribution, which two statutory funds receive allocations?",
         "options": [
             "Employees' Provident Fund (EPF - 3.67%) and Employees' Pension Scheme (EPS - 8.33%)",
             "Stock market mutual funds and cryptocurrency",
             "Public healthcare lottery and road tax",
             "Life insurance and gratuity"
         ],
         "correctIndex": 0, "hint": "EPF (3.67%) and EPS (8.33%).",
         "solutionSteps": [
             "Employer 12% contribution splits into 8.33% to Employees' Pension Scheme (EPS) and 3.67% to EPF.",
             "Employee 12% contribution flows 100% into EPF."
         ],
         "commonMistake": "Thinking the entire 12% employer share goes to pure liquid EPF.",
         "interviewFrequency": "medium", "estimatedSeconds": 25, "tags": ["epf", "eps"]},

        {"id": f"{lid}-q04", "module": mod, "topic": "clawback-trigger", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Which event typically triggers a joining bonus clawback repayment?",
         "options": [
             "The employee voluntarily resigns or is terminated for cause before completing the stipulated lock-in period (e.g., 12 months)",
             "The employee gets promoted to Senior Analyst",
             "The company stock price increases by 20%",
             "The employee takes a weekend vacation"
         ],
         "correctIndex": 0, "hint": "Voluntary exit or termination before vesting tenure.",
         "solutionSteps": [
             "Clawbacks activate upon premature resignation before the agreed tenure.",
             "Completing the full tenure eliminates the clawback liability permanently."
         ],
         "commonMistake": "Thinking clawback applies even after completing 2 years.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["clawback", "triggers"]},

        {"id": f"{lid}-q05", "module": mod, "topic": "fixed-base-percentage", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "If an offer has a fixed salary of ₹6,00,000 within a total CTC of ₹8,00,000, what percentage of the CTC is guaranteed fixed pay?",
         "answer": 75.0, "check": "float(600000 / 800000 * 100)", "unit": "%", "tolerance": 0.01,
         "hint": "600,000 / 800,000 * 100.",
         "solutionSteps": [
             "Fixed Percentage = 600,000 / 800,000 = 0.75 -> 75.0%."
         ],
         "commonMistake": "Calculating 800k / 600k.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["fixed-ratio", "math"]},

        {"id": f"{lid}-q06", "module": mod, "topic": "variable-risk", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is a high-variable, low-fixed CTC structure riskier for an entry-level analyst?",
         "options": [
             "Variable pay is non-guaranteed and subject to firm profitability and subjective ratings; fixed monthly living expenses must be paid from guaranteed base pay",
             "Variable pay is taxed at 90%",
             "Variable pay is paid in foreign currency",
             "Fixed pay can be cancelled at any time"
         ],
         "correctIndex": 0, "hint": "Monthly living expenses require predictable guaranteed cash flow.",
         "solutionSteps": [
             "Rent, food, and student loans require guaranteed monthly liquidity.",
             "Relying on large variable bonuses leaves analysts vulnerable if deal volume drops."
         ],
         "commonMistake": "Treating target variable pay as guaranteed monthly income.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["risk", "cash-flow"]},

        {"id": f"{lid}-q07", "module": mod, "topic": "in-hand-formula", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Which deduction is NOT subtracted when calculating monthly net take-home salary?",
         "options": [
             "The employer's corporate office rent",
             "Employee Provident Fund (12% of Basic)",
             "Tax Deducted at Source (TDS)",
             "Professional Tax"
         ],
         "correctIndex": 0, "hint": "Employer operational rent is not an employee deduction.",
         "solutionSteps": [
             "Employee take-home reflects gross earnings minus personal statutory withholdings.",
             "Corporate office rent is a general company operating expense, never an employee deduction."
         ],
         "commonMistake": "Confusing corporate operating expenses with payroll deductions.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["deductions", "take-home"]},

        {"id": f"{lid}-q08", "module": mod, "topic": "basic-pay-weight", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "In standard Indian compensation structuring, Basic Pay is typically designed to constitute what percentage of Gross Fixed Salary (standard benchmark)?",
         "answer": 40.0, "check": "float(40)", "unit": "%", "tolerance": 10.0,
         "hint": "Typically 40% to 50% of Fixed Pay.",
         "solutionSteps": [
             "Indian payroll norms typically anchor Basic Pay around 40% to 50% of Gross Fixed Salary.",
             "This balances statutory PF/gratuity liabilities with take-home cash."
         ],
         "commonMistake": "Assuming Basic Pay is 100% of Fixed Pay.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["basic-pay", "benchmark"]},

        {"id": f"{lid}-q09", "module": mod, "topic": "form-16", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is Form 16 in Indian corporate payroll?",
         "options": [
             "An employer-issued certificate detailing total salary paid and income tax (TDS) deducted during the financial year, used to file Income Tax Returns",
             "A job application form for campus placement",
             "A resignation letter template",
             "A certificate of athletic achievement"
         ],
         "correctIndex": 0, "hint": "Annual certificate of salary and tax deducted at source.",
         "solutionSteps": [
             "Form 16 summarizes annual salary components and TDS deducted under Section 203.",
             "It is mandatory documentation for filing annual income tax returns (ITR)."
         ],
         "commonMistake": "Confusing Form 16 with a job offer contract.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["form-16", "tax"]},

        {"id": f"{lid}-q010", "module": mod, "topic": "diplomatic-tone", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is framing CTC questions around 'relocation planning to Gurugram' highly effective in HR rounds?",
         "options": [
             "It demonstrates pragmatic foresight and commitment to relocating while politely asking for the necessary financial parameters",
             "It forces HR to pay for luxury hotel suites",
             "It proves the candidate owns multiple cars",
             "It allows the candidate to avoid answering technical questions"
         ],
         "correctIndex": 0, "hint": "Frames compensation as practical logistics rather than greedy entitlement.",
         "solutionSteps": [
             "Grounding queries in Gurugram rental and living logistics shows maturity.",
             "It allows transparent compensation review without sounding adversarial."
         ],
         "commonMistake": "Demanding salary figures aggressively without professional context.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["diplomacy", "communication"]}
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "ctc-definition", "deck": "concept", "priority": "P0", "front": "What does Cost to Company (CTC) include?", "back": "Gross Fixed Salary + Employer Retirals (PF & Gratuity) + Target Variable Bonus + Joining/Retention Incentives."},
        {"id": f"{lid}-f02", "topic": "take-home-formula", "deck": "formula", "priority": "P0", "front": "How is Monthly Net In-Hand Salary calculated?", "back": "(Gross Fixed - Employee PF - Professional Tax - Income Tax TDS) / 12."},
        {"id": f"{lid}-f03", "topic": "pf-rate", "deck": "numbers", "priority": "P0", "front": "What is the statutory Employee PF deduction rate in India?", "back": "12% of Basic Pay (matched by an equal 12% employer contribution)."},
        {"id": f"{lid}-f04", "topic": "clawback-covenant", "deck": "concept", "priority": "P0", "front": "What is a bonus clawback clause?", "back": "A contractual requirement to refund joining/retention bonuses if the employee resigns before a set tenure (e.g., 12 months)."},
        {"id": f"{lid}-f05", "topic": "fixed-vs-variable", "deck": "concept", "priority": "P0", "front": "Why prefer Fixed Salary over Variable Bonus?", "back": "Fixed pay is guaranteed cash flow; variable pay is conditional on firm profitability and annual individual performance ratings."},
        {"id": f"{lid}-f06", "topic": "gratuity-vesting", "deck": "numbers", "priority": "P0", "front": "When does Gratuity legally vest in India?", "back": "Only after 5 years of continuous service with the same employer."},
        {"id": f"{lid}-f07", "topic": "timing-hr-query", "deck": "concept", "priority": "P0", "front": "When should you clarify compensation details?", "back": "Privately during the final HR interview round or post-offer discussion—never during technical case rounds or open PPTs."},
        {"id": f"{lid}-f08", "topic": "form-16-purpose", "deck": "concept", "priority": "P0", "front": "What is Form 16?", "back": "Annual certificate issued by the employer summarizing salary paid and tax deducted at source (TDS) for ITR filing."},
        {"id": f"{lid}-f09", "topic": "hra-benefit", "deck": "concept", "priority": "P0", "front": "What is House Rent Allowance (HRA)?", "back": "Salary component providing income tax exemption on actual rent paid under Section 10(13A)."},
        {"id": f"{lid}-f10", "topic": "diplomatic-script", "deck": "concept", "priority": "P0", "front": "How do you politely ask HR about CTC split?", "back": "'To help me plan my personal relocation logistics to Gurugram accurately, could you clarify the broad split between fixed base, statutory benefits, and variable pay?'"}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "hr", "priority": "P0",
            "question": "What are your salary expectations for this Business Analyst role at Preferred Square?",
            "whatInterviewerIsTesting": "Realism, awareness of campus placement policy, and professional poise.",
            "modelAnswer": "As an entry-level campus candidate, I understand that Preferred Square operates on structured, standardized compensation bands established with our university placement cell. My primary priority is securing a position that offers steep operational learning in financial modeling, valuation, and commercial due diligence alongside experienced consultants. I am completely confident that the firm's campus compensation package reflects competitive market standards for analytics and consulting in Gurugram, and I am fully aligned with the approved campus band.",
            "followUps": [
                {"q": "Are you comfortable with the cost of living in Gurugram?", "a": "Yes, absolutely. I have already researched rental and living expenses in Gurugram (Sector 48 and surrounding areas) and have budgeted my living costs comfortably within standard campus entry-level packages."}
            ],
            "commonMistakes": ["Giving an arbitrary personal demand like 'I need at least 15 LPA' or aggressively trying to negotiate campus bands."]
        },
        {
            "id": f"{lid}-i02", "category": "hr", "priority": "P0",
            "question": "Do you have any questions regarding the offer structure or employment terms?",
            "whatInterviewerIsTesting": "Ability to clarify business terms politely and effectively without sounding entitled.",
            "modelAnswer": "Thank you for asking. I am very excited about the role and the analytical responsibilities. To help me plan my relocation and living arrangements in Gurugram accurately, could you provide high-level clarity on two points: First, what is the broad proportion between the guaranteed fixed gross salary and the annual performance variable within the CTC structure? Second, does the firm offer initial transit accommodation or relocation support for outstation candidates during the first week of joining?",
            "followUps": [
                {"q": "Why is the fixed versus variable split important to you?", "a": "Because fixed salary determines guaranteed monthly cash flow for rent and living logistics, while variable pay is a performance incentive I look forward to earning through strong deal delivery."}
            ],
            "commonMistakes": ["Demanding exact post-tax bank credit numbers aggressively or showing ignorance of basic tax concepts."]
        },
        {
            "id": f"{lid}-i03", "category": "fit", "priority": "P0",
            "question": "If you receive an offer with a 1-year service agreement or clawback on joining bonus, would you be comfortable signing it?",
            "whatInterviewerIsTesting": "Long-term commitment, reliability, and maturity regarding institutional investments.",
            "modelAnswer": "Yes, absolutely. I view joining Preferred Square as a multi-year investment in my professional development as a financial analyst. The firm invests substantial time and resources into onboarding and mentoring junior hires in financial modeling best practices. A standard 12-month tenure commitment or joining bonus clawback is completely fair and customary to protect that training investment. My intention is to spend multiple years building a strong track record supporting client mandates here.",
            "followUps": [
                {"q": "What if you get an offer from a tech firm 6 months into the job?", "a": "My decision to join PS is driven by a deliberate choice to build a career in finance and strategy consulting; I have zero intention of switching tracks prematurely."}
            ],
            "commonMistakes": ["Reacting defensively or claiming that standard 1-year retention covenants are unfair."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

# =============================================================================
# 3. m11-internship-cgpa-cs-finance (P0)
# =============================================================================
def build_m11_internship_cgpa_cs_finance():
    lid = "m11-internship-cgpa-cs-finance"
    mod = "m11"

    mdx = '''---
id: m11-internship-cgpa-cs-finance
module: m11
title: "Internship, CGPA & Why CS to Finance"
priority: P0
estMinutes: 45
prerequisites: [m11-fit-story-gap-plan]
days: [3]
jd: "Articulate the transition from Computer Science/Engineering to Business Analytics and defend academic credentials with confidence"
summary: "Strategic positioning guide for technical candidates transitioning to corporate finance and consulting: articulating the 'Why CS to Finance' narrative, framing software internships as quantitative leverage, addressing CGPA gaps transparently, and positioning programming rigor as an edge in financial modeling."
---

## TL;DR

<TLDR>

- **The Core Transition Thesis:** Moving from Computer Science / Engineering to Business Analytics is not an abandonment of your degree; it is **upgrading your technical stack into commercial decision-making**.
- **The Modern Advantage:** Financial modeling is algorithmic thinking in a spreadsheet. An engineering background gives you a massive advantage in structural logic, data manipulation (SQL/Python), edge-case handling, and automation.
- **Defending CGPA Context:** If your CGPA is high ($> 8.5$), frame it as proof of discipline and fast learning. If your CGPA has a dip, address it transparently using the **Acknowledge-Contextualize-Pivot** framework: acknowledge the dip, explain the technical or project cause, and pivot immediately to demonstrable strengths (finance self-study, valuation projects, high aptitude scores).
- **Framing Technical Internships:** Don't talk about writing CSS or basic frontend code; talk about **data pipelines, latency reduction, automation impact, and business value generated**.

</TLDR>

## Learning objectives

- Articulate a compelling, authentic 90-second "Why Computer Science to Corporate Finance" transition narrative.
- Translate software engineering and programming internships into commercial and financial consulting competencies.
- Apply the Acknowledge-Contextualize-Pivot framework to defend CGPA gaps and academic performance.
- Demonstrate how algorithmic thinking, SQL, and Python enhance financial modeling precision and deal speed.
- Overcome interviewer skepticism regarding commitment to long-term finance and consulting careers.

## Why this matters at PS

At Preferred Square, many top-performing analysts hold engineering and technical backgrounds. Modern commercial due diligence and portfolio monitoring require wrangling messy ERP extracts, analyzing multi-gigabyte cohort tables, and automating reporting pipelines in Power BI and Excel. However, interviewers will vigorously probe whether an engineering candidate is genuinely passionate about corporate finance or merely treating PS as an emergency backup because software campus placements were slow. Having an airtight, passionate transition story is your primary ticket past the partner round.

## L0 Intuition

Think of your engineering degree like learning how to build high-performance jet engines:

- You spent four years mastering thermodynamics, tolerances, circuit logic, and stress testing (engineering rigor).
- Some people want to spend their whole lives inside the factory tinkering with turbine blades (pure software development).
- But you realized you want to be inside the cockpit of the aircraft, using those engines to fly strategic missions and navigate global weather systems (finance and business strategy).
- You are not throwing away your engine training; you understand the mechanics deeper than a traditional pilot, making you a far more capable navigator when dealing with complex turbulence.

## L1 Mechanics

### 1. The 3-Part "Why CS to Finance" Narrative Arc
1. **The Foundation:** "My engineering degree gave me rigorous quantitative modeling, algorithmic thinking, and comfort with complex systems."
2. **The Catalyst:** "During my coursework and internship projects, I realized that while I enjoyed building algorithms, what fascinated me most was the commercial layer: how capital allocation, unit economics, and corporate strategy drive business value."
3. **The Destination:** "Preferred Square offers the ideal convergence: a role where my technical data skills (Excel, SQL, Python) provide immediate operational leverage on live private equity and M&A due diligence mandates."

### 2. Defending Academic CGPA (The A-C-P Framework)
- **Acknowledge:** "My cumulative CGPA is 7.2, which is below my personal aspiration."
- **Contextualize:** "In my sophomore year, I overcommitted across competitive programming hackathons and university technical leadership, which created a temporary dip in semester examinations."
- **Pivot:** "I restructured my workload in subsequent semesters, raising my core technical grades. More importantly, over the last 6 months, I channeled that discipline into mastering corporate finance: building three-statement DCF models, passing CFA Level 1 modules, and mastering Excel shortcuts."

### 3. Translating Tech Internships to Consulting Value
- *Poor Framing:* "I wrote JavaScript code for a college delivery app."
- *Consulting Framing:* "I architected the database schema and order dispatch logic for a campus logistics platform, analyzing user cohort drop-offs to improve order completion velocity by 24%."

## L2 Worked examples

<WorkedExample
  title="Reframing a Machine Learning Project for Finance Diligence"
  time="4 min"
  difficulty="medium"
>

A candidate built a Python customer churn prediction model during a college internship.
Translate this engineering project into a Commercial Due Diligence (CDD) capability for a PS interviewer.

**Reframed Narrative:**
"In my internship, I analyzed 50,000 customer transaction logs using Python pandas and scikit-learn to predict monthly subscription churn.
Rather than treating it as pure coding, I focused on the unit economics:
- Identified that customers with $< 3$ logins in Month 1 had an 80% annual churn probability.
- Calculated that reducing Month-1 drop-off by 5 percentage points improved Customer Lifetime Value (LTV) by ₹1,200 per user.
At Preferred Square, I apply this exact analytical mindset to analyze cohort retention tables and unit economics during commercial due diligence on target companies."

Count of consulting concepts integrated (churn, cohort retention, LTV, unit economics): exactly 4.

<Result expr="4" value={4} />

</WorkedExample>

<WorkedExample
  title="Calculating CGPA Recovery Trajectory"
  time="3 min"
  difficulty="easy"
>

A candidate's semester GPAs across 6 semesters are:
`[7.8, 7.5, 6.2, 6.4, 8.2, 8.5]`
Calculate:
1. Overall cumulative average CGPA across 6 semesters.
2. The GPA improvement between Year 2 (Semesters 3 & 4 average) and Year 3 (Semesters 5 & 6 average).

**Step-by-step resolution:**
1. Cumulative CGPA:
   $$\\text{Sum} = 7.8 + 7.5 + 6.2 + 6.4 + 8.2 + 8.5 = 44.6$$
   $$\\text{CGPA} = \\frac{44.6}{6} = 7.4333 \\approx 7.43$$
2. Year 2 average (Semesters 3 & 4):
   $$\\text{Year 2} = \\frac{6.2 + 6.4}{2} = 6.30$$
3. Year 3 average (Semesters 5 & 6):
   $$\\text{Year 3} = \\frac{8.2 + 8.5}{2} = 8.35$$
4. Trajectory improvement:
   $$\\text{Uplift} = 8.35 - 6.30 = +2.05 \\text{ grade points}$$

The candidate articulates a strong upward recovery of +2.05 grade points.

<Result expr="2.05" value={2.05} />

</WorkedExample>

<WorkedExample
  title="Quantifying Automation Impact in Financial Deliverables"
  time="3 min"
  difficulty="easy"
>

An analyst uses Python to automate pulling financial data from 20 peer companies' XBRL filings.
Manual extraction takes 15 minutes per company.
The Python script executes the extraction in 3 minutes total.
Calculate total time saved across the 20 companies (in minutes).

**Step-by-step resolution:**
1. Manual time:
   $$20 \\times 15 = 300.0 \\text{ minutes (5.0 hours)}$$
2. Automated time:
   $$3.0 \\text{ minutes}$$
3. Time saved:
   $$\\text{Time Saved} = 300.0 - 3.0 = 297.0 \\text{ minutes}$$

The analyst saves 297.0 minutes (4.95 hours) on a single data collection sprint.

<Result expr="297.0" value={297.0} />

</WorkedExample>

<WorkedExample
  title="Benchmarking Technical vs Business Coursework Ratio"
  time="3 min"
  difficulty="easy"
>

An engineering student completed 36 total academic semester courses:
- 24 Core Computer Science & Math courses
- 4 Economics & Finance electives
- 8 Independent project / lab credits
Calculate the percentage of coursework dedicated to Core CS & Math.

**Step-by-step resolution:**
$$\\text{Percentage} = \\frac{24}{36} \\times 100 = 66.67\\%$$

Core CS & Math constitutes 66.67% of academic credits.

<Result expr="66.67" value={66.67} />

</WorkedExample>

<WorkedExample
  title="Demonstrating DCF Financial Modeling Fluency"
  time="3 min"
  difficulty="easy"
>

In an interview, an engineering candidate demonstrates financial self-study by calculating Unlevered Free Cash Flow (FCFF):
- EBIT: ₹100 Crore
- Tax Rate: 25% (NOPAT = ₹75 Crore)
- D&A: ₹15 Crore
- Capex: ₹20 Crore
- Change in Working Capital: ₹5 Crore
Calculate FCFF in ₹ Crore ($75 + 15 - 20 - 5$).

**Step-by-step resolution:**
$$\\text{NOPAT} = 100 \\times (1 - 0.25) = ₹75.0 \\text{ Crore}$$
$$\\text{FCFF} = 75.0 + 15.0 - 20.0 - 5.0 = ₹65.0 \\text{ Crore}$$

The candidate computes FCFF cleanly as ₹65.0 Crore.

<Result expr="65.0" value={65.0} />

</WorkedExample>

## Common mistakes

| Mistake | What Happens | Professional Practice |
| :--- | :--- | :--- |
| **Saying 'I Hate Coding'** | Answering 'Why Finance' by complaining about programming. | Discredits your 4-year degree. Frame technical skills as an asset for financial modeling. |
| **Defensiveness on Low CGPA** | Blaming professors, unfair exams, or campus politics for poor grades. | Acknowledge the dip maturely, provide context, and demonstrate subsequent upward trajectory. |
| **Jargon Dumping** | Using obscure software frameworks (e.g., Kubernetes, React hooks) in a finance interview. | Speak the language of the interviewer: datasets, cash flows, unit economics, and pipeline automation. |
| **Claiming Finance is Easy** | Saying 'Finance is just basic plus and minus arithmetic.' | Offends finance professionals. Acknowledge the strategic nuance, accounting conventions, and judgment required. |

## Practice questions

<PracticeSet lesson="m11-internship-cgpa-cs-finance" />

## Mini quiz

<MiniQuiz lesson="m11-internship-cgpa-cs-finance" />

## L3 Interview angle

<InterviewAngle lesson="m11-internship-cgpa-cs-finance" />

## Further reading

<FurtherReading items={[
  { link: "case-interview-vc", note: "Positioning non-traditional backgrounds in finance and management consulting." },
  { link: "khan-finance", note: "Bridging mathematical logic into corporate finance fundamentals." }
]} />
'''

    practice_qs = [
        {"id": f"{lid}-p01", "module": mod, "topic": "transition-pitch", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the most compelling way for a Computer Science graduate to answer 'Why do you want to switch from CS to Corporate Finance?'",
         "options": [
             "Explain that engineering provided strong quantitative modeling and algorithmic discipline, but your true interest lies in applying analytical rigor to commercial strategy, capital allocation, and business valuation",
             "State that software engineering jobs are too difficult and you want an easier career",
             "Say that your parents forced you to apply to finance companies",
             "Claim that you have completely forgotten all computer programming"
         ],
         "correctIndex": 0, "hint": "Highlight quantitative discipline applied to commercial decision-making.",
         "solutionSteps": [
             "Frame your engineering background as a competitive advantage.",
             "Highlight how algorithmic thinking directly accelerates financial modeling and due diligence."
         ],
         "commonMistake": "Disparaging software engineering or sounding uncommitted.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["pitch", "why-finance"]},

        {"id": f"{lid}-p02", "module": mod, "topic": "acp-framework", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "In the A-C-P framework for defending an academic CGPA gap, what does the 'P' stand for?",
         "options": [
             "Pivot (directing attention to demonstrable recent achievements, self-study, and practical finance models)",
             "Panic (apologizing repeatedly)",
             "Prosecute (blaming the university professors)",
             "Postpone (refusing to answer)"
         ],
         "correctIndex": 0, "hint": "Pivot to current strengths and finance self-study.",
         "solutionSteps": [
             "A-C-P = Acknowledge, Contextualize, Pivot.",
             "Pivot bridges the conversation from past academic grades to active financial competence."
         ],
         "commonMistake": "Getting stuck in endless explanations of past low grades.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["acp", "interview-technique"]},

        {"id": f"{lid}-p03", "module": mod, "topic": "technical-leverage", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "How does proficiency in SQL and Python directly benefit an analyst at Preferred Square?",
         "options": [
             "It allows the analyst to clean, transform, and analyze massive customer transaction datasets during commercial due diligence much faster than manual Excel",
             "It allows the analyst to repair office computer printers",
             "It eliminates the need to build any PowerPoint slides",
             "It automatically guarantees higher stock returns"
         ],
         "correctIndex": 0, "hint": "High-speed data transformation of large deal datasets.",
         "solutionSteps": [
             "M&A due diligence often involves millions of raw sales transaction records.",
             "SQL and Python extract cohort retention and margin trends in minutes."
         ],
         "commonMistake": "Viewing programming as unrelated to financial consulting.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["sql", "python-finance"]},

        {"id": f"{lid}-p04", "module": mod, "topic": "cgpa-math", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "A student had a CGPA of 6.5 across the first 4 semesters (total 80 credits). In the final 2 semesters (40 credits), they scored a 9.0 GPA. What is their final cumulative CGPA across all 120 credits (rounded to 2 decimal places)?",
         "answer": 7.33, "check": "round(float((6.5 * 80 + 9.0 * 40) / 120), 2)", "unit": "CGPA", "tolerance": 0.01,
         "hint": "Weighted average: (6.5*80 + 9.0*40) / 120.",
         "solutionSteps": [
             "Total grade points = (6.5 * 80) + (9.0 * 40) = 520 + 360 = 880.",
             "Weighted CGPA = 880 / 120 = 7.333... approx 7.33."
         ],
         "commonMistake": "Taking simple average of 6.5 and 9.0 without weighting by credits.",
         "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["cgpa-calc", "math"]},

        {"id": f"{lid}-p05", "module": mod, "topic": "internship-reframing", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "How should an engineering candidate describe a database internship on a consulting resume?",
         "options": [
             "Focus on the business outcomes: data volume handled, latency reduction, user retention insights, and decision support generated",
             "List every single line of syntax written in C++",
             "Complain about how boring database maintenance was",
             "Delete the internship completely because it wasn't in an investment bank"
         ],
         "correctIndex": 0, "hint": "Highlight commercial impact and data scale.",
         "solutionSteps": [
             "Consulting interviewers care about business impact and data scale.",
             "Describing technical projects in terms of throughput, efficiency, and metrics resonates strongly."
         ],
         "commonMistake": "Focusing purely on programming syntax rather than business impact.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["resume", "reframing"]},

        {"id": f"{lid}-p06", "module": mod, "topic": "finance-proof", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the single best proof an engineering student can provide to show genuine commitment to corporate finance?",
         "options": [
             "Walking the interviewer through an independently built, dynamic three-statement DCF model of an actual listed Indian company",
             "Saying that they watch business news on television every evening",
             "Showing a certificate of attendance from a 1-hour free webinar",
             "Claiming they have read the entire Wall Street Journal"
         ],
         "correctIndex": 0, "hint": "A tangible, self-built financial model is irrefutable proof.",
         "solutionSteps": [
             "Building a functional three-statement DCF model demonstrates active self-study.",
             "It proves you understand accounting mechanics, balance sheet balancing, and valuation."
         ],
         "commonMistake": "Relying on passive claims like 'I follow the stock market' without modeling proof.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["proof-of-work", "modeling"]},

        {"id": f"{lid}-p07", "module": mod, "topic": "nopat-calc", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "An operating company has EBIT of ₹200 Crore and a corporate tax rate of 25%. What is its Net Operating Profit After Tax (NOPAT in ₹ Crore)?",
         "answer": 150.0, "check": "float(200 * (1 - 0.25))", "unit": "₹ Crore", "tolerance": 0.01,
         "hint": "NOPAT = EBIT * (1 - t).",
         "solutionSteps": [
             "NOPAT = EBIT * (1 - Tax Rate).",
             "NOPAT = 200 * (1 - 0.25) = 200 * 0.75 = ₹150.0 Crore."
         ],
         "commonMistake": "Adding tax instead of subtracting.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["nopat", "dcf-math"]},

        {"id": f"{lid}-p08", "module": mod, "topic": "skepticism-handling", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "If an interviewer asks: 'Won't you leave us as soon as an IT services or big tech software role opens up?', how should you respond?",
         "options": [
             "Emphasize that you deliberately chose not to apply to pure coding roles because your career goal is corporate strategy and financial advisory, backed by your targeted finance coursework and modeling preparation",
             "Say that tech companies pay too much so you might leave",
             "Get offended and demand to speak to the managing partner",
             "Promise that you will sign a 10-year legal bond on the spot"
         ],
         "correctIndex": 0, "hint": "Reiterate deliberate, proactive career alignment backed by evidence.",
         "solutionSteps": [
             "The interviewer tests your commitment to the advisory profession.",
             "Citing your proactive choice to prepare for finance over software proves long-term intent."
         ],
         "commonMistake": "Treating the question as a personal insult rather than a standard due diligence check.",
         "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["retention", "commitment"]},

        {"id": f"{lid}-p09", "module": mod, "topic": "excel-engineering", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "How does an engineering background help in building error-free financial spreadsheets?",
         "options": [
             "Engineers are trained in modular architecture, edge-case testing, avoiding circular references, and strict input-calculation-output separation",
             "Engineers can solder broken computer wires",
             "Engineers are exempt from checking spreadsheet math",
             "Excel was programmed exclusively for civil engineers"
         ],
         "correctIndex": 0, "hint": "Modular architecture and rigorous edge-case testing.",
         "solutionSteps": [
             "Software engineering principles (modularity, DRY, unit testing) map directly to financial modeling.",
             "It results in cleaner formula design, dynamic switches, and fewer hardcoded errors."
         ],
         "commonMistake": "Viewing financial modeling as completely disconnected from software architecture.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["modularity", "excel-design"]},

        {"id": f"{lid}-p10", "module": mod, "topic": "automation-time-calc", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "An analyst automates a weekly reporting task using a Python script. Manual execution took 4.0 hours every week. The automated script runs in 0.5 hours. Over 50 working weeks in a year, how many hours of analyst time are saved?",
         "answer": 175.0, "check": "float((4.0 - 0.5) * 50)", "unit": "hours", "tolerance": 0.01,
         "hint": "(4.0 - 0.5) * 50 = 3.5 * 50.",
         "solutionSteps": [
             "Hours saved per week = 4.0 - 0.5 = 3.5 hours.",
             "Total annual savings = 3.5 * 50 = 175.0 hours."
         ],
         "commonMistake": "Multiplying 4.0 by 50 without subtracting the script run time.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["automation", "efficiency"]},

        {"id": f"{lid}-p11", "module": mod, "topic": "cfa-positioning", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "If an engineering student has prepared for CFA Level 1, how should this be highlighted in an interview?",
         "options": [
             "As evidence of disciplined self-directed mastery of financial reporting, corporate finance, equity valuation, and fixed income concepts",
             "As proof that they are smarter than all chartered accountants",
             "As a demand for a higher entry-level salary",
             "It should be hidden because it is not an engineering subject"
         ],
         "correctIndex": 0, "hint": "Demonstrates self-directed discipline and formal finance literacy.",
         "solutionSteps": [
             "CFA preparation proves serious commitment and mastery of institutional terminology.",
             "It bridges the academic credential gap between engineering and finance degrees."
         ],
         "commonMistake": "Boasting arrogantly about certifications rather than highlighting knowledge gained.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["cfa", "credentials"]},

        {"id": f"{lid}-p12", "module": mod, "topic": "fcff-calc", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "Calculate Free Cash Flow to Firm (FCFF in ₹ Crore): NOPAT = ₹120 Cr, Depreciation = ₹30 Cr, Capital Expenditures = ₹45 Cr, Increase in Net Working Capital = ₹15 Cr.",
         "answer": 90.0, "check": "float(120 + 30 - 45 - 15)", "unit": "₹ Crore", "tolerance": 0.01,
         "hint": "FCFF = NOPAT + D&A - Capex - Delta NWC.",
         "solutionSteps": [
             "FCFF = 120 + 30 - 45 - 15.",
             "FCFF = 150 - 60 = ₹90.0 Crore."
         ],
         "commonMistake": "Adding Capex and subtracting Depreciation.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["fcff", "valuation-math"]},

        {"id": f"{lid}-p13", "module": mod, "topic": "academic-honesty", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What happens if a candidate lies about their CGPA or past backlogs during an interview?",
         "options": [
             "Background verification (BGV) will uncover the discrepancy from university transcripts, resulting in immediate offer rescission and placement blacklisting",
             "The company will forgive the lie if the candidate models well in Excel",
             "Nothing, CGPA is never verified after hiring",
             "The candidate is given an extra bonus"
         ],
         "correctIndex": 0, "hint": "Background verification checks transcripts with 100% precision.",
         "solutionSteps": [
             "Institutional employers conduct rigorous third-party background checks.",
             "Falsifying academic records leads to immediate termination and permanent blacklisting."
         ],
         "commonMistake": "Thinking academic records are not verified against official university transcripts.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["bgv", "integrity"]},

        {"id": f"{lid}-p14", "module": mod, "topic": "coding-value-prop", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Which statement best summarizes the true value of an engineering analyst in a consulting team?",
         "options": [
             "They bridge the gap between technical data engineering and commercial strategic insight, executing complex quantitative models with speed and precision",
             "They replace all other consultants and work alone",
             "They only format PowerPoint slides",
             "They manage the office cafeteria"
         ],
         "correctIndex": 0, "hint": "Bridging technical data rigor with strategic commercial insight.",
         "solutionSteps": [
             "Engineering analysts excel at data manipulation, edge-case analysis, and structured problem solving.",
             "They translate technical data into actionable boardroom recommendations."
         ],
         "commonMistake": "Viewing engineering skills as purely administrative or unrelated to strategy.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["value-proposition", "analyst-role"]},

        {"id": f"{lid}-p15", "module": mod, "topic": "learning-curve", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "How can an engineering graduate prove they can master accounting terminology quickly?",
         "options": [
             "By accurately explaining core three-statement linkage mechanisms (e.g., how a ₹10 depreciation hike flows through P&L, Cash Flow, and Balance Sheet)",
             "By claiming they have a photographic memory",
             "By stating that accounting is just common sense",
             "By showing high school mathematics awards"
         ],
         "correctIndex": 0, "hint": "Demonstrating three-statement financial statement integration.",
         "solutionSteps": [
             "Walking through three-statement accounting mechanics proves practical financial literacy.",
             "It shows you have already mastered the foundational language of business."
         ],
         "commonMistake": "Dismissing accounting as trivial without knowing how three statements link.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["accounting-linkage", "fluency"]}
    ]

    quiz_qs = [
        {"id": f"{lid}-q01", "module": mod, "topic": "transition-core", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the primary narrative anchor when transitioning from engineering to corporate finance?",
         "options": ["Leveraging quantitative modeling and algorithmic problem-solving to drive strategic business decisions", "Fleeing from difficult software programming", "Looking for shorter working hours", "Applying randomly to all campus companies"],
         "correctIndex": 0, "hint": "Quantitative problem-solving applied to business strategy.",
         "solutionSteps": ["Position technical training as a foundational strength.", "Demonstrate deliberate intent to apply math to commercial valuation."],
         "commonMistake": "Framing the transition as running away from software.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["transition", "core-concept"]},

        {"id": f"{lid}-q02", "module": mod, "topic": "acp-meaning", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What does the 'A' in the ACP framework stand for?",
         "options": ["Acknowledge the gap or dip with complete honesty and maturity", "Argue with the interviewer", "Avoid the topic entirely", "Ask for a higher salary"],
         "correctIndex": 0, "hint": "Acknowledge the gap with maturity.",
         "solutionSteps": ["Acknowledge: take ownership of your academic record without making excuses.", "Contextualize and Pivot follow immediately."],
         "commonMistake": "Denying that a 6.2 GPA is a dip.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["acp", "integrity"]},

        {"id": f"{lid}-q03", "module": mod, "topic": "nopat-formula", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the formula for Net Operating Profit After Tax (NOPAT)?",
         "options": ["EBIT * (1 - Tax Rate)", "EBITDA + Interest Expense", "Revenue - Dividends", "Gross Profit / Total Debt"],
         "correctIndex": 0, "hint": "EBIT * (1 - t).",
         "solutionSteps": ["NOPAT measures unlevered operating profit after tax.", "Formula: EBIT * (1 - Tax Rate)."],
         "commonMistake": "Using EBITDA instead of EBIT.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["nopat", "formula"]},

        {"id": f"{lid}-q04", "module": mod, "topic": "python-usecase", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "In commercial due diligence, when is Python superior to Excel?",
         "options": ["When handling millions of raw transaction rows, scraping regulatory filings, or performing complex cohort analysis that crashes spreadsheets", "For printing paper contracts", "For typing business emails", "When calculating 2 + 2"],
         "correctIndex": 0, "hint": "Handling large-scale datasets beyond Excel's 1-million-row limit.",
         "solutionSteps": ["Excel struggles with datasets exceeding several hundred thousand rows.", "Python handles multi-gigabyte transaction logs effortlessly."],
         "commonMistake": "Using Python for simple 10-line models where Excel is faster.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["python", "scale"]},

        {"id": f"{lid}-q05", "module": mod, "topic": "bgv-process", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What documentation do institutional consulting firms inspect during background verification (BGV)?",
         "options": ["Official consolidated university transcripts, degree certificates, government ID, and past employer verification letters", "Personal social media posts only", "High school art drawings", "Photographs of personal pets"],
         "correctIndex": 0, "hint": "Official transcripts, degree certificates, and employment records.",
         "solutionSteps": ["BGV verifies educational and employment authenticity directly with institutions.", "Honesty on your resume is mandatory."],
         "commonMistake": "Believing BGV is only a quick glance at a resume PDF.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["bgv", "verification"]},

        {"id": f"{lid}-q06", "module": mod, "topic": "fcff-formula", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "Which of the following represents the correct formula for Free Cash Flow to Firm (FCFF)?",
         "options": ["NOPAT + Depreciation - Capex - Change in Non-Cash Working Capital", "Net Income + Dividends - Total Debt", "Revenue - Cost of Goods Sold", "Operating Cash Flow + Cash from Financing"],
         "correctIndex": 0, "hint": "NOPAT + D&A - Capex - Delta NWC.",
         "solutionSteps": ["FCFF represents cash available to all capital providers.", "Formula = NOPAT + D&A - Capex - Delta NWC."],
         "commonMistake": "Adding Capex and subtracting D&A.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["fcff", "formula"]},

        {"id": f"{lid}-q07", "module": mod, "topic": "cgpa-narrative", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What does an upward GPA trajectory (e.g., Year 1: 6.8 -> Year 4: 8.6) indicate to an employer?",
         "options": ["Resilience, increasing maturity, disciplined work ethic, and ability to overcome initial setbacks", "That university exams became easier", "That the student stopped studying", "That the student bribed professors"],
         "correctIndex": 0, "hint": "Shows resilience and compounding maturity.",
         "solutionSteps": ["Upward academic trajectories demonstrate growth mindset and discipline.", "Employers value candidates who improve under pressure."],
         "commonMistake": "Assuming an initial low GPA ruins your entire career permanently.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["trajectory", "growth-mindset"]},

        {"id": f"{lid}-q08", "module": mod, "topic": "commercial-mindset", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the primary danger when an engineer describes an internship project in a consulting interview?",
         "options": ["Getting lost in technical programming architecture while failing to explain the business problem, commercial impact, and metrics improved", "Speaking too politely", "Using accurate numbers", "Mentioning that they worked in a team"],
         "correctIndex": 0, "hint": "Over-focusing on code syntax while ignoring business outcomes.",
         "solutionSteps": ["Consultants care about business outcomes and decision support.", "Always link code and data engineering to commercial impact."],
         "commonMistake": "Describing internal code loops rather than customer metrics.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["communication", "commercial-focus"]},

        {"id": f"{lid}-q09", "module": mod, "topic": "three-statement-link", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "If depreciation increases by ₹10 (assuming a 20% tax rate), what is the immediate net impact on Cash Flow at the bottom of the Cash Flow Statement?",
         "options": ["Cash increases by ₹2.0 (due to ₹2.0 tax shield: -₹10 pre-tax, +₹8 net income, +₹10 non-cash add-back)", "Cash decreases by ₹10.0", "Cash increases by ₹100.0", "Zero impact on cash"],
         "correctIndex": 0, "hint": "Depreciation provides a tax shield: Delta Cash = Delta Dep * Tax Rate.",
         "solutionSteps": [
             "Operating profit drops by ₹10 -> Tax drops by ₹10 * 0.20 = ₹2 -> Net income drops by ₹8.",
             "In Cash Flow Statement, add back non-cash depreciation: -₹8 + ₹10 = +₹2.0 cash increase."
         ],
         "commonMistake": "Thinking depreciation reduces cash flow because it is an expense.",
         "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["depreciation", "tax-shield"]},

        {"id": f"{lid}-q10", "module": mod, "topic": "curiosity-drive", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why do consulting firms actively seek out candidates with non-traditional engineering backgrounds?",
         "options": ["Because complex client business problems require diverse analytical perspectives, structured quantitative rigor, and technical adaptability", "Because business majors refuse to use computers", "Because engineering graduates are cheaper to hire", "To fulfill mandatory engineering quotas"],
         "correctIndex": 0, "hint": "Diverse analytical perspectives and quantitative rigor.",
         "solutionSteps": ["Engineering training provides structured problem-solving and technical comfort.", "Combined with commercial acumen, it produces exceptionally productive analysts."],
         "commonMistake": "Thinking consulting firms only hire traditional commerce graduates.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["diversity", "consulting-talent"]}
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "transition-pitch", "deck": "concept", "priority": "P0", "front": "What is the 3-part 'Why CS to Finance' narrative arc?", "back": "1. Foundation: Quantitative rigor and algorithmic thinking from engineering.\n2. Catalyst: Fascination with commercial strategy and capital allocation.\n3. Destination: PS role where data skills leverage live M&A diligence."},
        {"id": f"{lid}-f02", "topic": "acp-framework", "deck": "concept", "priority": "P0", "front": "What is the ACP framework for addressing GPA dips?", "back": "Acknowledge (own the grade honestly), Contextualize (explain the cause maturely), Pivot (highlight recent finance models and recovery)."},
        {"id": f"{lid}-f03", "topic": "nopat-formula", "deck": "formula", "priority": "P0", "front": "What is the formula for NOPAT?", "back": "NOPAT = EBIT * (1 - Tax Rate). Measures unlevered after-tax operating profit."},
        {"id": f"{lid}-f04", "topic": "fcff-formula", "deck": "formula", "priority": "P0", "front": "What is the formula for FCFF?", "back": "FCFF = NOPAT + D&A - Capex - Delta Net Working Capital."},
        {"id": f"{lid}-f05", "topic": "tech-reframing", "deck": "concept", "priority": "P0", "front": "How do you frame tech projects for finance?", "back": "Highlight business outcomes: data volume handled, latency reduction, user churn reduction, and unit economics generated."},
        {"id": f"{lid}-f06", "topic": "depreciation-tax-shield", "deck": "formula", "priority": "P0", "front": "What is the cash impact of an increase in depreciation?", "back": "Delta Cash = Delta Depreciation * Tax Rate (cash increases due to the non-cash tax shield)."},
        {"id": f"{lid}-f07", "topic": "python-finance-advantage", "deck": "concept", "priority": "P0", "front": "Why is Python valuable in commercial due diligence?", "back": "Wrangling millions of transaction records, scraping filings, and running cohort retention tables beyond Excel's 1M row limit."},
        {"id": f"{lid}-f08", "topic": "proof-of-commitment", "deck": "concept", "priority": "P0", "front": "What is the strongest proof of commitment to finance?", "back": "An independently built, fully linked three-statement DCF model of an actual public company."},
        {"id": f"{lid}-f09", "topic": "bgv-verification", "deck": "concept", "priority": "P0", "front": "What does BGV check?", "back": "Direct verification of official university transcripts, degree certificates, and employment history with issuing bodies."},
        {"id": f"{lid}-f10", "topic": "engineering-edge", "deck": "concept", "priority": "P0", "front": "What is an engineer's true edge in financial modeling?", "back": "Algorithmic thinking, modular spreadsheet design, strict input-formula separation, and edge-case error testing."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "fit", "priority": "P0",
            "question": "You have a Computer Science engineering degree. Why aren't you applying for software development roles, and why corporate finance at Preferred Square?",
            "whatInterviewerIsTesting": "Genuine career motivation, clarity of thought, and authenticity of the transition.",
            "modelAnswer": "My Computer Science degree gave me a phenomenal foundation: it taught me how to break complex problems into algorithms, build modular structures, and wrangle large datasets. However, during my academic projects and technical internships, I realized that while I enjoyed building algorithms, what genuinely energized me was the commercial layer: how businesses allocate capital, how unit economics dictate survival, and how mergers and acquisitions create shareholder value. A financial analyst at Preferred Square is essentially an algorithmic problem-solver operating in the language of business: building dynamic DCF models in Excel, analyzing customer cohorts in SQL, and synthesizing market data in PowerPoint for private equity clients. I chose not to apply to pure coding roles because my long-term ambition is to build a career in financial advisory and strategy consulting, where my technical skills give me a distinct edge in modeling speed and analytical depth.",
            "followUps": [
                {"q": "What financial modeling work have you done to prepare for this transition?", "a": "Over the past six months, I have built complete three-statement integrated models from scratch, including a 5-year DCF valuation of an Indian manufacturing firm, where I linked NOPAT, working capital schedules, and debt roll-forwards with zero balance sheet circularity."}
            ],
            "commonMistakes": ["Saying 'Software engineering is too saturated' or 'I don't like coding anymore.'"]
        },
        {
            "id": f"{lid}-i02", "category": "resume", "priority": "P0",
            "question": "I see your CGPA dipped in your third semester to 6.4 before recovering. What happened there?",
            "whatInterviewerIsTesting": "Honesty, accountability, emotional resilience, and ability to recover from setbacks.",
            "modelAnswer": "I appreciate you asking about that. In my third semester, I overextended myself across multiple commitments: I took on the lead coordination role for our university technical fest while simultaneously competing in two regional hackathons. I misjudged my bandwidth and failed to allocate sufficient revision time for end-semester examinations, which led to a clear academic dip. It was a humbling learning experience that taught me a vital lesson in prioritization and capacity planning. In the subsequent semesters, I instituted a disciplined weekly study schedule, focused on core fundamentals, and consistently achieved GPAs above 8.2, raising my cumulative trajectory. More importantly, that discipline is what enabled me to self-study corporate finance and master financial modeling alongside my final-year engineering curriculum.",
            "followUps": [
                {"q": "How do you manage competing deadlines today?", "a": "I use an Eisenhower priority matrix: categorizing tasks by urgency and importance, breaking complex modeling sprints into daily milestones, and communicating early with team leads whenever capacity risks emerge."}
            ],
            "commonMistakes": ["Blaming harsh grading curves, bad professors, or illness without taking personal responsibility."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P0",
            "question": "How can your programming experience help you build a better DCF valuation model in Excel?",
            "whatInterviewerIsTesting": "Ability to connect software engineering principles directly to financial spreadsheet architecture.",
            "modelAnswer": "Software engineering instills three architectural principles that directly produce superior financial models: First, Modular Architecture (Separation of Concerns): in software, you never mix business logic with data storage. In Excel, this translates to strict separation: raw historical inputs on one tab, dynamic operating schedules (depreciation, debt, working capital) on calculation tabs, and executive financial statements on output tabs, with zero hardcoding in formulas. Second, Edge-Case and Error Handling: as an engineer, you always test boundary conditions (e.g., negative revenues, zero tax rates, debt division-by-zero). I build dynamic checks (like balance sheet balancing flags and WACC sensitivity ceilings) to ensure the model never breaks under extreme stress scenarios. Third, Automation and Scale: when conducting commercial due diligence across 20 peer companies, I use Python to scrape and standardize multi-year filings in minutes, allowing our team to spend more time analyzing valuation multiples rather than manually keying in numbers.",
            "followUps": [
                {"q": "What is the biggest spreadsheet mistake you frequently see beginners make?", "a": "Embedding hardcoded numbers inside formulas (e.g., '=C14 * 1.15') instead of referencing an explicit, labeled assumption cell that can be flexed in sensitivity tables."}
            ],
            "commonMistakes": ["Talking about programming languages without connecting them to spreadsheet modeling best practices."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

if __name__ == "__main__":
    print("Building Module 11 Part 1...")
    build_m11_ps_research_checklist()
    build_m11_ctc_clarification()
    build_m11_internship_cgpa_cs_finance()
    print("Part 1 Complete!")
