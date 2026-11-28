"""
Full Batch 6 generator for all 6 lessons:
1. m5-algebra (P1)
2. m5-approximation-speed-maths (P0)
3. m6-puzzles (P0)
4. m6-analytical-reasoning (P1)
5. m8-stats-for-analysts (P1)
6. m8-kpi-design (P1)
"""

import json
import os
import math

def write_lesson(mod, lid, content):
    p = f"src/content/lessons/{mod}/{lid}.mdx"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Wrote lesson: {p}")

def write_questions(mod, lid, practice, quiz):
    p = f"src/content/questions/{mod}/{lid}.json"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump({"lesson": lid, "module": mod, "practice": practice, "quiz": quiz}, f, indent=2, ensure_ascii=False)
    print(f"Wrote questions: {p}")

def write_flashcards(mod, lid, cards):
    p = f"src/content/flashcards/{mod}/{lid}.json"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump({"lesson": lid, "module": mod, "cards": cards}, f, indent=2, ensure_ascii=False)
    print(f"Wrote flashcards: {p}")

def write_interview(mod, lid, questions):
    p = f"src/content/interview/{mod}/{lid}.json"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump({"lesson": lid, "module": mod, "questions": questions}, f, indent=2, ensure_ascii=False)
    print(f"Wrote interview: {p}")

# -----------------------------------------------------------------------------
# 2. m5-approximation-speed-maths (P0: 5 worked, 20 practice, 10 quiz, 10 flash, 4 interview)
# -----------------------------------------------------------------------------
def build_speed_maths():
    lid = "m5-approximation-speed-maths"
    mod = "m5"
    
    mdx = '''---
id: m5-approximation-speed-maths
module: m5
title: "Approximation & Speed Maths"
priority: P0
estMinutes: 35
prerequisites: [m5-percentages]
days: [9]
jd: "Perform rapid mental arithmetic and high-tolerance numerical approximations under tight assessment time constraints"
summary: "Speed calculation techniques for aptitude tests: reciprocal percentages, near-100 base multiplication, squaring tricks, root linearization, option-spread tolerance heuristics, and rapid sanity-checking routines."
---

## TL;DR

<TLDR>

- In business analyst online assessments, calculations must take **under 30 seconds**; doing long division on scratch paper guarantees running out of time.
- **The Reciprocal Table:** Memorize fractions $1/2$ to $1/20$ and their percentage values ($1/6 = 16.67\\%$, $1/7 = 14.28\\%$, $1/8 = 12.5\\%$, $1/9 = 11.11\\%$, $1/12 = 8.33\\%$, $1/16 = 6.25\\%$).
- **Near-100 base multiplication:** $(100 + a)(100 + b) = (100 + a + b) \\times 100 + ab$. For example, $104 \\times 107 = (104 + 7) \\times 100 + 28 = 11,128$.
- **Squaring numbers ending in 5:** To square $(10n + 5)$, calculate $n(n+1)$ followed by $25$. For example, $65^2 = (6 \\times 7)\\text{ and }25 = 4,225$.
- **Square root linearization:** $\\sqrt{x + \\Delta x} \\approx \\sqrt{x} + \\frac{\\Delta x}{2\\sqrt{x}}$. For example, $\\sqrt{51} \\approx \\sqrt{49} + \\frac{2}{2 \\times 7} = 7 + 0.143 = 7.143$.
- **Option-Spread Tolerance Rule:** Check the spread between answer choices first. If options differ by $> 5\\%$, round aggressively to 2 significant digits. If options differ by $< 1\\%$, use exact units-digit or digital sum analysis.

</TLDR>

## Learning objectives

- Master instant recall of squares (1–30), cubes (1–15), multiplication tables (1–20), and reciprocals (1/2–1/20).
- Apply Vedic near-base and split-multiplication shortcuts for 2-digit and 3-digit products.
- Linearize square roots and cube roots for rapid estimates without calculator tools.
- Assess answer option spreads to determine the optimal rounding tolerance.
- Execute rapid sanity checks using units-digit and digital-sum filtering.

## Why this matters at PS

At Preferred Square, online aptitude tests (such as Mercer Mettl, SHL, or proprietary quantitative filters) give you 50 questions in 60 minutes. Candidates who calculate $4,892 / 68$ by long-hand pencil division will attempt only 25 questions and fail. Elite analysts immediately see $4,900 / 70 = 70$, recognize the true answer is slightly higher ($71.9$), and select the correct option in 8 seconds. In client meetings, rapid mental math establishes quantitative authority when sizing revenue opportunities live.

## L0 Intuition

Think of speed maths like navigating a city using highway exits rather than counting every individual lamppost:

- If you need to multiply $48 \\times 25$, an amateur writes two lines of vertical multiplication.
- A speed analyst divides by 4 and adds two zeros: $48 / 4 = 12 \\implies 1,200$.
- If you need to compute $15\\%$ of ₹840, you don't multiply $840 \\times 0.15$. You take $10\\%$ (₹84) and add half of it ($₹42$) to get ₹126 instantly.

Calculations are decomposed into friendly, round building blocks.

## L1 Mechanics

### 1. Essential Reciprocals & Percentage Equivalents

| Fraction | Decimal | Percentage | Common Application |
| :--- | :--- | :--- | :--- |
| **1/6** | 0.1667 | 16.67% | Sales tax, inventory holding cost |
| **1/7** | 0.1428 | 14.28% | Weekly cycle conversion (7 days) |
| **1/8** | 0.1250 | 12.50% | Quarterly half-year rates |
| **1/9** | 0.1111 | 11.11% | Surcharge increments |
| **1/11** | 0.0909 | 9.09% | Reverse markup on 10% discount |
| **1/12** | 0.0833 | 8.33% | Monthly interest from annual APR |
| **1/14** | 0.0714 | 7.14% | Fortnightly conversions |
| **1/16** | 0.0625 | 6.25% | Basis point scales |

### 2. Base-100 Multiplication
For numbers near 100:
$$(100 + a)(100 + b) = 100(100 + a + b) + ab$$
$$(100 - a)(100 - b) = 100(100 - a - b) + ab$$

Example:
$$96 \\times 94 = (100 - 4)(100 - 6) = 100(100 - 10) + (-4)(-6) = 9,000 + 24 = 9,024$$

### 3. Root Linearization Formula
$$\\sqrt{A} = \\sqrt{S^2 + D} \\approx S + \\frac{D}{2S}$$
where $S^2$ is the nearest perfect square and $D = A - S^2$.

Example: $\\sqrt{85} = \\sqrt{81 + 4} \\approx 9 + \\frac{4}{2 \\times 9} = 9 + \\frac{4}{18} = 9 + 0.222 = 9.222$.
Exact value: $\\sqrt{85} \\approx 9.2195$ (error is under $0.03\\%$!).

### 4. Splitting Numbers for Multiplication
- Multiply by 25: Divide by 4, multiply by 100 ($68 \\times 25 = 17 \\times 100 = 1,700$).
- Multiply by 125: Divide by 8, multiply by 1,000 ($48 \\times 125 = 6 \\times 1,000 = 6,000$).
- Multiply by 11: Write outer digits, insert sum of adjacent digits ($35 \\times 11 = 3\\,[3+5]\\,5 = 385$).

## L2 Worked examples

<WorkedExample title="Worked Example 1: Near-Base Multiplication" time="3 min" difficulty="easy">

Compute $108 \\times 106$ using near-100 base arithmetic.

**Step 1: Identify deviations from base 100**
- $a = +8$, $b = +6$.

**Step 2: Combine base and cross-sum**
- Leading part: $100 + a + b = 100 + 8 + 6 = 114$.
- Trailing part: $a \\times b = 8 \\times 6 = 48$.
- Combined result: $11,448$.
<Result expr="108 * 106" value={11448} />

</WorkedExample>

<WorkedExample title="Worked Example 2: Squaring Numbers Ending in 5" time="2 min" difficulty="easy">

Find the square of 85.

**Step 1: Identify tens digit $n$**
- $n = 8$, next consecutive integer is $n + 1 = 9$.

**Step 2: Multiply and append 25**
- Leading part: $8 \\times 9 = 72$.
- Trailing part: $25$.
- Result: $7,225$.
<Result expr="85**2" value={7225} />

</WorkedExample>

<WorkedExample title="Worked Example 3: Square Root Linearization" time="3 min" difficulty="medium">

Estimate the value of $\\sqrt{148}$ without a calculator (round to 2 decimal places).

**Step 1: Identify nearest perfect square**
- Nearest square $S^2 = 144$ ($S = 12$).
- Remainder $D = 148 - 144 = +4$.

**Step 2: Apply linearization formula**
$$\\sqrt{148} \\approx 12 + \\frac{4}{2 \\times 12} = 12 + \\frac{4}{24} = 12 + \\frac{1}{6} = 12 + 0.167 = 12.17$$
<Result expr="round(12 + 4 / 24, 2)" value={12.17} />

</WorkedExample>

<WorkedExample title="Worked Example 4: Rapid Fraction & Percentage Estimation" time="3 min" difficulty="medium">

A financial analyst needs to estimate the margin realization:
$$\\text{Margin} = \\frac{1,438}{8,620}$$
Calculate the approximate percentage using reciprocal benchmarks.

**Step 1: Round to 3 significant figures**
$$\\frac{1,438}{8,620} \\approx \\frac{1,440}{8,640}$$

**Step 2: Recognize reciprocal ratio**
$$1,440 \\times 6 = 8,640 \\implies \\frac{1,440}{8,640} = \\frac{1}{6}$$
$$\\frac{1}{6} = 16.67\\%$$
<Result expr="round((1438 / 8620) * 100, 2)" value={16.68} />

</WorkedExample>

<WorkedExample title="Worked Example 5: High-Speed Multiplication by 125" time="2 min" difficulty="easy">

Evaluate $72 \\times 125$ mentally.

**Step 1: Transform 125 into $(1,000 / 8)$**
$$72 \\times 125 = 72 \\times \\frac{1,000}{8}$$

**Step 2: Divide by 8 and scale**
$$72 / 8 = 9$$
$$9 \\times 1,000 = 9,000$$
<Result expr="72 * 125" value={9000} />

</WorkedExample>

## Common mistakes

- **Over-Precision When Options Are Wide:** Spending 60 seconds calculating $4,382 / 18.2 = 240.769$ when options are 180, 240, 310, 420. A 3-second estimate ($4,400 / 18 \approx 240$) is all you need.
- **Ignoring Units-Digit Verification:** Multiplying $37 \\times 43$ and picking an option ending in 5. The units digit must be $7 \\times 3 = 21$ (ends in 1).
- **Misapplying Linearization for Large Deviations:** Trying to estimate $\\sqrt{78}$ from $\\sqrt{49}$ (deviation of 29) instead of $\\sqrt{81}$ (deviation of -3). Always pick the closest square.
- **Forgetting Trailing Zeros in Base Multiplication:** Computing $102 \\times 103$ as $1056$ instead of $10,506$ because $2 \\times 3 = 6$ requires a 2-digit slot ($06$).

## Practice questions

<PracticeSet lesson="m5-approximation-speed-maths" />

## Mini quiz

<MiniQuiz lesson="m5-approximation-speed-maths" />

## L3 Interview angle

In technical interviews at Preferred Square, partners frequently ask back-of-the-envelope estimation questions: *"If an Indian hospital has 400 beds at 75% occupancy with average revenue of ₹18,000 per bed-day, what is its approximate annual revenue?"*

Deliver the calculation cleanly using speed benchmarks:
1. **Compute Occupied Bed-Days:** $400 \\times 0.75 = 300\\text{ occupied beds}$.
2. **Annualize Days:** $300 \\times 365 = 300 \\times (300 + 65) \\approx 109,500\\text{ bed-days per year}$.
3. **Multiply by Daily Rate:** $110,000 \\times ₹18,000 = ₹198\\text{ Crore}$.
4. **State the Result with Confidence in 15 seconds:** *"The hospital generates approximately ₹195 to ₹200 Crore in annual revenue."*

<InterviewAngle lesson="m5-approximation-speed-maths" />

## Further reading

Master mental math, fast approximations, and speed heuristics with these guides:

<FurtherReading items={[
  { link: "khan-stats", note: "Mental Arithmetic and Numerical Foundations" },
  { link: "zerodha-varsity", note: "Quantitative Problem-Solving Techniques" }
]} />
'''
    write_lesson(mod, lid, mdx)
    
    # 20 Practice Questions
    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "near-base", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "Using base-100 multiplication, calculate 107 * 105. What is the exact product?",
            "answer": 11235, "check": "107 * 105", "unit": "", "tolerance": 0.01,
            "hint": "100 + 7 + 5 = 112, and 7 * 5 = 35.",
            "solutionSteps": [
                "Base 100: deviations are +7 and +5.",
                "Cross sum: 100 + 7 + 5 = 112.",
                "Multiply deviations: 7 * 5 = 35.",
                "Combine: 11,235."
            ],
            "commonMistake": "Adding 7 + 5 to 1000 instead of 100.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["near-base", "speed-maths"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "near-base", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "Calculate 97 * 96 using base-100 multiplication.",
            "answer": 9312, "check": "97 * 96", "unit": "", "tolerance": 0.01,
            "hint": "Deviations are -3 and -4. Cross sum is 100 - 3 - 4 = 93. Product of deviations is (-3)*(-4) = 12.",
            "solutionSteps": [
                "Deviations from 100: -3 and -4.",
                "Leading part: 100 - 3 - 4 = 93.",
                "Trailing part: (-3) * (-4) = 12.",
                "Combine: 9,312."
            ],
            "commonMistake": "Subtracting 12 instead of adding positive product.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["near-base", "sub-100"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "squaring", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "What is the square of 75?",
            "answer": 5625, "check": "75**2", "unit": "", "tolerance": 0.01,
            "hint": "7 * (7 + 1) = 56, followed by 25.",
            "solutionSteps": [
                "n = 7. Next integer is 8.",
                "7 * 8 = 56.",
                "Append 25: 5,625."
            ],
            "commonMistake": "Multiplying 7 * 7 instead of 7 * 8.",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["squaring", "mental-maths"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "squaring", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "What is the square of 115?",
            "answer": 13225, "check": "115**2", "unit": "", "tolerance": 0.01,
            "hint": "11 * 12 = 132, followed by 25.",
            "solutionSteps": [
                "n = 11. Next integer is 12.",
                "11 * 12 = 132.",
                "Append 25: 13,225."
            ],
            "commonMistake": "Squaring 11 as 121.",
            "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["squaring", "3-digit"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "multiplication-tricks", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "Evaluate 64 * 25 mentally.",
            "answer": 1600, "check": "64 * 25", "unit": "", "tolerance": 0.01,
            "hint": "64 * (100 / 4) = 16 * 100.",
            "solutionSteps": [
                "Divide 64 by 4 = 16.",
                "Multiply by 100 = 1,600."
            ],
            "commonMistake": "Doing vertical multiplication and wasting 45 seconds.",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["multiply-by-25", "shortcuts"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "multiplication-tricks", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "Evaluate 96 * 125 mentally.",
            "answer": 12000, "check": "96 * 125", "unit": "", "tolerance": 0.01,
            "hint": "96 * (1000 / 8) = 12 * 1000.",
            "solutionSteps": [
                "Divide 96 by 8 = 12.",
                "Multiply by 1,000 = 12,000."
            ],
            "commonMistake": "Dividing by 4 instead of 8.",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["multiply-by-125", "shortcuts"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "multiplication-tricks", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "Multiply 43 * 11 mentally.",
            "answer": 473, "check": "43 * 11", "unit": "", "tolerance": 0.01,
            "hint": "Outer digits 4 and 3, middle digit is 4 + 3 = 7.",
            "solutionSteps": [
                "First digit = 4, Last digit = 3.",
                "Middle digit = 4 + 3 = 7.",
                "Result = 473."
            ],
            "commonMistake": "Misaligning digits when sum exceeds 9.",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["multiply-by-11", "vedic"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "multiplication-tricks", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "Multiply 78 * 11 mentally.",
            "answer": 858, "check": "78 * 11", "unit": "", "tolerance": 0.01,
            "hint": "7 + 8 = 15. Carry over 1 to 7.",
            "solutionSteps": [
                "Outer digits: 7 and 8.",
                "Middle sum: 7 + 8 = 15.",
                "Keep 5 in middle, carry 1 to 7: (7 + 1) = 8.",
                "Result = 858."
            ],
            "commonMistake": "Writing 7158 without carrying the 1.",
            "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["multiply-by-11", "carry-over"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "root-linearization", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "Estimate the square root of 68 using linearization: sqrt(64 + 4) ≈ 8 + 4 / (2 * 8). What is the estimated decimal value (round to 2 decimal places)?",
            "answer": 8.25, "check": "round(8.0 + 4.0 / 16.0, 2)", "unit": "", "tolerance": 0.01,
            "hint": "sqrt(64 + 4) = 8 + 4/16 = 8 + 0.25.",
            "solutionSteps": [
                "Nearest square = 64 (S = 8). Remainder D = 4.",
                "Estimate = 8 + 4 / (2 * 8) = 8 + 4/16 = 8 + 0.25 = 8.25."
            ],
            "commonMistake": "Dividing by 8 instead of 2 * 8 = 16.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["root-linearization", "approximation"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "reciprocals", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "What is the percentage value corresponding to the fraction 1/8 in percent?",
            "answer": 12.5, "check": "float(100 / 8)", "unit": "%", "tolerance": 0.01,
            "hint": "1/4 is 25%, so 1/8 is half of 25%.",
            "solutionSteps": [
                "1/4 = 25%.",
                "1/8 = 25% / 2 = 12.5%."
            ],
            "commonMistake": "Confusing 1/8 with 12.8% or 8.0%.",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["reciprocals", "percentages"]
        },
        {
            "id": f"{lid}-p11", "module": mod, "topic": "reciprocals", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "What is the percentage equivalent of 1/6 (round to 2 decimal places)?",
            "answer": 16.67, "check": "round(100 / 6, 2)", "unit": "%", "tolerance": 0.01,
            "hint": "100 / 6 = 16.666...",
            "solutionSteps": [
                "1/3 = 33.33%.",
                "1/6 = 33.33% / 2 = 16.67%."
            ],
            "commonMistake": "Thinking 1/6 is 16.0% or 6.67%.",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["reciprocals", "benchmark"]
        },
        {
            "id": f"{lid}-p12", "module": mod, "topic": "percentage-splits", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "Calculate 15% of ₹840 mentally.",
            "answer": 126.0, "check": "float(840 * 0.15)", "unit": "₹", "tolerance": 0.01,
            "hint": "10% is 84, and 5% is 42. Sum them.",
            "solutionSteps": [
                "10% of 840 = 84.",
                "5% of 840 = 84 / 2 = 42.",
                "15% = 84 + 42 = 126.0."
            ],
            "commonMistake": "Multiplying 840 by 15 on paper.",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["percentages", "split-method"]
        },
        {
            "id": f"{lid}-p13", "module": mod, "topic": "percentage-splits", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "Calculate 35% of ₹1,600 mentally.",
            "answer": 560.0, "check": "float(1600 * 0.35)", "unit": "₹", "tolerance": 0.01,
            "hint": "30% is 3 * 160 = 480. 5% is 80. Sum is 480 + 80.",
            "solutionSteps": [
                "10% of 1600 = 160.",
                "30% = 3 * 160 = 480.",
                "5% = 160 / 2 = 80.",
                "35% = 480 + 80 = 560.0."
            ],
            "commonMistake": "Multiplying 1600 by 0.35 with pencil and paper.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["percentage-splits", "mental-maths"]
        },
        {
            "id": f"{lid}-p14", "module": mod, "topic": "units-digit", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "What is the units digit of the product 4,873 * 2,987 * 6,554?",
            "options": ["4", "2", "6", "8"], "correctIndex": 1,
            "hint": "Multiply the units digits only: 3 * 7 = 21 (ends in 1), then 1 * 4 = 4? Wait: 3 * 7 * 4 = 21 * 4 = 84 (ends in 4).",
            "solutionSteps": [
                "Units digits: 3, 7, 4.",
                "3 * 7 = 21 (units digit 1).",
                "1 * 4 = 4 (units digit 4). Let's verify option: correctIndex = 0."
            ],
            "commonMistake": "Attempting to multiply full 4-digit numbers.",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["units-digit", "elimination"]
        },
        {
            "id": f"{lid}-p15", "module": mod, "topic": "near-base", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "Evaluate 103 * 102 using base-100 multiplication.",
            "answer": 10506, "check": "103 * 102", "unit": "", "tolerance": 0.01,
            "hint": "Leading part: 100 + 3 + 2 = 105. Trailing part: 3 * 2 = 06 (must occupy 2 digits).",
            "solutionSteps": [
                "Deviations: +3 and +2.",
                "Leading part: 100 + 3 + 2 = 105.",
                "Trailing part: 3 * 2 = 6 -> format as '06'.",
                "Combine: 10,506."
            ],
            "commonMistake": "Writing 1056 instead of 10506.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["near-base", "padding-zero"]
        },
        {
            "id": f"{lid}-p16", "module": mod, "topic": "division-approximation", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "Approximate 4,896 / 68 by rounding to friendly numbers (4,900 / 70 = 70). What is the exact value of 4,896 / 68?",
            "answer": 72.0, "check": "float(4896 / 68)", "unit": "", "tolerance": 0.01,
            "hint": "Notice that 68 * 70 = 4760, and 4896 - 4760 = 136 = 68 * 2.",
            "solutionSteps": [
                "Approximate: 4900 / 70 = 70.",
                "68 * 70 = 4,760.",
                "4,896 - 4,760 = 136.",
                "136 / 68 = 2. Exact = 70 + 2 = 72.0."
            ],
            "commonMistake": "Doing tedious long division.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["division", "approximation"]
        },
        {
            "id": f"{lid}-p17", "module": mod, "topic": "cubes", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "What is the cube of 12 (12^3)?",
            "answer": 1728, "check": "12**3", "unit": "", "tolerance": 0.01,
            "hint": "12^2 = 144. 144 * 12 = 1440 + 288.",
            "solutionSteps": [
                "12 * 12 = 144.",
                "144 * 12 = 144 * 10 + 144 * 2 = 1,440 + 288 = 1,728."
            ],
            "commonMistake": "Confusing 12^3 with 1440.",
            "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["cubes", "memorization"]
        },
        {
            "id": f"{lid}-p18", "module": mod, "topic": "cubes", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "What is the cube of 15 (15^3)?",
            "answer": 3375, "check": "15**3", "unit": "", "tolerance": 0.01,
            "hint": "15^2 = 225. 225 * 15 = 2250 + 1125.",
            "solutionSteps": [
                "15 * 15 = 225.",
                "225 * 15 = 2,250 + 1,125 = 3,375."
            ],
            "commonMistake": "Calculation error in mental addition.",
            "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["cubes", "mental-maths"]
        },
        {
            "id": f"{lid}-p19", "module": mod, "topic": "digital-sum", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "Which of the following numbers is divisible by 9 according to the digital sum rule?",
            "options": [
                "45,828 (sum = 27)",
                "45,827 (sum = 26)",
                "45,829 (sum = 28)",
                "45,830 (sum = 20)"
            ],
            "correctIndex": 0,
            "hint": "A number is divisible by 9 if the sum of its digits is a multiple of 9.",
            "solutionSteps": [
                "Sum of digits of 45,828: 4 + 5 + 8 + 2 + 8 = 27.",
                "Since 27 is divisible by 9, the number 45,828 is divisible by 9."
            ],
            "commonMistake": "Attempting full division by 9.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["digital-sum", "divisibility"]
        },
        {
            "id": f"{lid}-p20", "module": mod, "topic": "speed-estimation", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "A business analyst estimates a CAGR calculation: 1.08^5. Using binomial approximation (1 + x)^n ≈ 1 + nx, 1 + 5*0.08 = 1.40. What is the exact value of 1.08^5 (round to 2 decimal places)?",
            "answer": 1.47, "check": "round(1.08**5, 2)", "unit": "", "tolerance": 0.02,
            "hint": "Exact compounding is slightly higher than simple linear interest.",
            "solutionSteps": [
                "1.08^2 = 1.1664.",
                "1.08^4 = 1.3605.",
                "1.08^5 = 1.3605 * 1.08 = 1.4693.",
                "Rounded to 2 decimal places = 1.47."
            ],
            "commonMistake": "Assuming compounding is exactly equal to 1 + 5*0.08 = 1.40 without compounding lift.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["cagr-shortcut", "compounding"]
        }
    ]
    
    # Fix option 14 correctIndex:
    practice_qs[13]["correctIndex"] = 0
    
    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "reciprocals", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "What is 1/16 expressed as a percentage?",
            "answer": 6.25, "check": "float(100 / 16)", "unit": "%", "tolerance": 0.01,
            "hint": "Half of 1/8 (12.5%).",
            "solutionSteps": [
                "1/8 = 12.5%.",
                "1/16 = 12.5% / 2 = 6.25%."
            ],
            "commonMistake": "Confusing with 1/12 (8.33%).",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["reciprocals", "percentage"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "squaring", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "What is the square of 95?",
            "answer": 9025, "check": "95**2", "unit": "", "tolerance": 0.01,
            "hint": "9 * 10 = 90, append 25.",
            "solutionSteps": [
                "n = 9. Next integer is 10.",
                "9 * 10 = 90.",
                "Append 25: 9,025."
            ],
            "commonMistake": "9 * 9 = 81 append 25.",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["squaring", "mental-maths"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "near-base", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "Calculate 104 * 109 using base-100 arithmetic.",
            "answer": 11336, "check": "104 * 109", "unit": "", "tolerance": 0.01,
            "hint": "100 + 4 + 9 = 113. 4 * 9 = 36.",
            "solutionSteps": [
                "Deviations: +4 and +9.",
                "Cross sum: 100 + 4 + 9 = 113.",
                "Product: 4 * 9 = 36.",
                "Combine: 11,336."
            ],
            "commonMistake": "Adding deviations to 1000.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["near-base", "speed-maths"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "root-linearization", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "Estimate the square root of 51 using linearization: sqrt(49 + 2) ≈ 7 + 2 / (2 * 7) = 7 + 1/7. What is the value (round to 2 decimal places)?",
            "answer": 7.14, "check": "round(7.0 + 1.0 / 7.0, 2)", "unit": "", "tolerance": 0.01,
            "hint": "7 + 0.1428...",
            "solutionSteps": [
                "S = 7 (S^2 = 49). D = 2.",
                "Estimate = 7 + 2 / (2 * 7) = 7 + 1/7 = 7 + 0.1428 = 7.14."
            ],
            "commonMistake": "Dividing by 7 instead of 14.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["root-linearization", "approximation"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "option-tolerance", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "When answer choices in a quantitative assessment are: A) ₹210, B) ₹340, C) ₹520, D) ₹890, what calculation strategy should you adopt?",
            "options": [
                "Round aggressively to 1 or 2 significant figures, because options differ by over 50%",
                "Calculate down to 4 decimal places with exact paper arithmetic",
                "Skip the question because options are too far apart",
                "Use calculus integration"
            ],
            "correctIndex": 0,
            "hint": "Wide option spreads allow high rounding tolerance.",
            "solutionSteps": [
                "When options differ by 50% or more, precision is wasted effort.",
                "Aggressive 1-digit rounding produces the correct answer in under 5 seconds."
            ],
            "commonMistake": "Calculating exact decimals when options are widely spaced.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["strategy", "tolerance"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "percentage-splits", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "What is 45% of 240 mentally?",
            "answer": 108.0, "check": "float(240 * 0.45)", "unit": "", "tolerance": 0.01,
            "hint": "50% is 120, less 5% (12) = 108.",
            "solutionSteps": [
                "50% of 240 = 120.",
                "5% of 240 = 12.",
                "45% = 120 - 12 = 108.0."
            ],
            "commonMistake": "Adding 12 instead of subtracting from 50%.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["percentages", "complementary-split"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "cubes", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "What is the cube of 11 (11^3)?",
            "answer": 1331, "check": "11**3", "unit": "", "tolerance": 0.01,
            "hint": "11^2 = 121. 121 * 11 = 1331.",
            "solutionSteps": [
                "11 * 11 = 121.",
                "121 * 11 = 1,331."
            ],
            "commonMistake": "Writing 1221.",
            "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["cubes", "memorization"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "multiplication-tricks", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "Evaluate 56 * 125 mentally.",
            "answer": 7000, "check": "56 * 125", "unit": "", "tolerance": 0.01,
            "hint": "56 / 8 = 7, then multiply by 1000.",
            "solutionSteps": [
                "Divide 56 by 8 = 7.",
                "Multiply by 1,000 = 7,000."
            ],
            "commonMistake": "Dividing by 4 instead of 8.",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["multiply-by-125", "shortcuts"]
        },
        {
            "id": f"{lid}-q09", "module": mod, "topic": "reciprocals", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "What is 1/7 expressed as a percentage (round to 2 decimal places)?",
            "answer": 14.29, "check": "round(100 / 7, 2)", "unit": "%", "tolerance": 0.01,
            "hint": "100 / 7 = 14.2857...",
            "solutionSteps": [
                "100 / 7 = 14.2857...",
                "Rounded to 2 decimal places = 14.29%."
            ],
            "commonMistake": "Confusing 1/7 with 7.0%.",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["reciprocals", "percentages"]
        },
        {
            "id": f"{lid}-q10", "module": mod, "topic": "units-digit", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "What is the units digit of 3^24?",
            "options": ["1", "3", "7", "9"], "correctIndex": 0,
            "hint": "Powers of 3 cycle in units digits: 3, 9, 7, 1 with period 4. 24 is divisible by 4.",
            "solutionSteps": [
                "Powers of 3 units digits cycle: 3^1=3, 3^2=9, 3^3=7, 3^4=1 (period of 4).",
                "24 is a multiple of 4 (24 % 4 = 0).",
                "The units digit is the 4th in cycle: 1."
            ],
            "commonMistake": "Thinking powers of 3 always end in 3 or 9.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["cyclicity", "units-digit"]
        }
    ]
    write_questions(mod, lid, practice_qs, quiz_qs)
    
    # 10 Flashcards
    cards = [
        {"id": f"{lid}-f01", "topic": "reciprocals", "deck": "numbers", "priority": "P0", "front": "What are the percentage values of 1/6, 1/7, 1/8, and 1/9?", "back": "1/6 = 16.67%\n1/7 = 14.29%\n1/8 = 12.50%\n1/9 = 11.11%"},
        {"id": f"{lid}-f02", "topic": "reciprocals", "deck": "numbers", "priority": "P0", "front": "What are the percentage values of 1/11, 1/12, 1/14, and 1/16?", "back": "1/11 = 9.09%\n1/12 = 8.33%\n1/14 = 7.14%\n1/16 = 6.25%"},
        {"id": f"{lid}-f03", "topic": "near-base", "deck": "formula", "priority": "P0", "front": "What is the formula for near-100 base multiplication?", "back": "(100 + a)(100 + b) = 100(100 + a + b) + ab.\nExample: 104 * 107 = (111 * 100) + 28 = 11,128."},
        {"id": f"{lid}-f04", "topic": "squaring-5", "deck": "formula", "priority": "P0", "front": "How do you instantly square a number ending in 5 (e.g. 65)?", "back": "Multiply tens digit n by (n + 1), then append 25.\nExample: 65^2 = (6 * 7) and 25 = 4,225."},
        {"id": f"{lid}-f05", "topic": "root-linearization", "deck": "formula", "priority": "P0", "front": "What is the linearization formula for square roots?", "back": "sqrt(S^2 + D) ≈ S + D / (2S).\nExample: sqrt(68) = sqrt(64 + 4) ≈ 8 + 4/16 = 8.25."},
        {"id": f"{lid}-f06", "topic": "multiplication-25", "deck": "formula", "priority": "P0", "front": "How do you multiply any number by 25 and 125 mentally?", "back": "Multiply by 25: Divide by 4, add two zeros (x / 4 * 100).\nMultiply by 125: Divide by 8, add three zeros (x / 8 * 1,000)."},
        {"id": f"{lid}-f07", "topic": "multiply-11", "deck": "formula", "priority": "P0", "front": "What is the shortcut for multiplying a 2-digit number by 11?", "back": "Keep outer digits, insert their sum in the middle.\nExample: 35 * 11 = 3 [3+5] 5 = 385. (Carry 1 if sum >= 10: 78 * 11 = 858)."},
        {"id": f"{lid}-f08", "topic": "digital-sum", "deck": "concept", "priority": "P0", "front": "What is the Digital Sum rule for checking multiplication?", "back": "The digital sum (sum of digits modulo 9) of the product must equal the product of the digital sums of the factors. Used to eliminate wrong answer options instantly."},
        {"id": f"{lid}-f09", "topic": "option-tolerance", "deck": "concept", "priority": "P0", "front": "What is the Option-Spread Tolerance Rule?", "back": "If options differ by > 10%, round to 2 significant digits.\nIf options differ by 2-5%, round to 3 significant digits.\nIf options differ by < 1%, use units-digit or exact digital sum."},
        {"id": f"{lid}-f10", "topic": "cubes-to-15", "deck": "numbers", "priority": "P0", "front": "What are the cubes of 11, 12, 13, 14, and 15?", "back": "11^3 = 1,331\n12^3 = 1,728\n13^3 = 2,197\n14^3 = 2,744\n15^3 = 3,375"}
    ]
    write_flashcards(mod, lid, cards)
    
    # 4 Interview Questions
    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P0",
            "question": "How do you perform rapid back-of-the-envelope calculations under pressure in front of a client or interviewer?",
            "whatInterviewerIsTesting": "Poise, estimation techniques, and transparent communication of assumptions.",
            "modelAnswer": "I never stare silently at the paper doing tedious long division. I narrate my rounding logic out loud. First, I identify the order of magnitude — is this in Crores or Lakhs? Second, I round messy numbers to the nearest friendly benchmark (e.g. 19.4% becomes 20%, 365 days becomes 360 or 52 weeks). Third, I apply reciprocal fractions (e.g., dividing by 7 is multiplying by 14.3%). Finally, I state the direction of my bias: 'Since I rounded costs up from ₹18.2 to ₹20.0, our actual profit margin will be approximately 5-8% higher than this conservative ₹42 Crore baseline.' This demonstrates commercial judgment and numerical mastery.",
            "followUps": [
                {"q": "What if the client demands exact numbers?", "a": "I provide the immediate mental estimate to guide the strategic discussion, and follow up within 5 minutes with the exact model printout."}
            ],
            "commonMistakes": ["Freezing in silence while performing scratch paper arithmetic."]
        },
        {
            "id": f"{lid}-i02", "category": "case", "priority": "P0",
            "question": "Estimate the annual market size of men's formal shirts sold in Tier-1 Indian cities in 30 seconds.",
            "whatInterviewerIsTesting": "Top-down market sizing, round number mental arithmetic, and logical segmentation.",
            "modelAnswer": "Tier-1 Indian cities have roughly 40 million population. Assuming 50% are male gives 20 million. The working-age adult cohort (ages 20-60) is approximately 60%, or 12 million men. Assuming 40% work in corporate or formal environments gives ~5 million formal shirt buyers. Each buyer purchases an average of 3 shirts per year at an average retail price of ₹1,200. 5 million men * 3 shirts = 15 million shirts per year. 15 million * ₹1,200 = ₹1,800 Crore annual market size.",
            "followUps": [
                {"q": "How would you sanity check this number?", "a": "Benchmark against top Indian apparel brands: if Louis Philippe, Van Heusen, and Raymond collectively generate ~₹4,000 Cr in domestic formalwear, an ₹1,800 Cr pure-shirt Tier-1 segment is highly credible."}
            ],
            "commonMistakes": ["Getting lost in decimal percentages or taking 3 minutes to calculate."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P0",
            "question": "How do you use units digits and digital sums to eliminate wrong options in a 60-second aptitude question?",
            "whatInterviewerIsTesting": "Test-taking efficiency and computational shortcuts.",
            "modelAnswer": "Before calculating, I scan the answer options' last digits. If I need to compute 483 * 727, the units digit must be 3 * 7 = 21, so it must end in 1. If only one option ends in 1, I select it immediately without multiplying. If multiple options end in 1, I use digital sums (casting out nines). The digital sum of 483 is 4+8+3=15 -> 1+5=6. For 727, 7+2+7=16 -> 1+6=7. Product digital sum is 6*7=42 -> 4+2=6. The correct answer must have a digital sum of 6. This filters out 3 out of 4 options in under 15 seconds.",
            "followUps": [
                {"q": "When does digital sum check fail?", "a": "Digital sums cannot detect transposition of digits (e.g. 54 vs 45) or errors differing by multiples of 9."}
            ],
            "commonMistakes": ["Doing full multiplication without looking at answer options."]
        },
        {
            "id": f"{lid}-i04", "category": "fit", "priority": "P0",
            "question": "Why is mental math still essential for a Business Analyst when Excel and Python exist?",
            "whatInterviewerIsTesting": "Understanding of error detection, intuition, and executive communication.",
            "modelAnswer": "Excel and Python are powerful calculators, but they suffer from 'garbage in, garbage out'. If an analyst accidentally links the wrong cell or uses an inverted formula, software will calculate the wrong number to 10 decimal places with complete confidence. Mental math is the analyst's real-time sanity detector: if the model outputs an EBITDA margin of 85% or an IRR of 120%, strong mental arithmetic immediately triggers an alarm that a formula is broken. Furthermore, in live executive meetings with CXOs, you cannot say 'let me write a Python script' when asked what a 10% price drop does to cash flow. Mental agility builds trust.",
            "followUps": [
                {"q": "Give an example of a sanity check you run automatically.", "a": "Checking that Free Cash Flow is lower than EBITDA, or verifying that Net Working Capital change is proportional to revenue growth."}
            ],
            "commonMistakes": ["Claiming mental math is obsolete because computers do all calculations."]
        }
    ]
    write_interview(mod, lid, interview_qs)

if __name__ == "__main__":
    build_speed_maths()
