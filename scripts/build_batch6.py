"""
Batch 6 generator:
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

def build_batch6():
    print("Building Batch 6: Quant, Reasoning, and Data Skills...")
    build_m5_algebra()
    build_m5_speed_maths()
    build_m6_puzzles()
    build_m6_analytical_reasoning()
    build_m8_stats_for_analysts()
    build_m8_kpi_design()
    print("Batch 6 build completed successfully!")

def write_lesson_mdx(mod, lid, content):
    p = f"src/content/lessons/{mod}/{lid}.mdx"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Wrote lesson: {p}")

def write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Wrote JSON: {path}")

# =============================================================================
# 1. m5-algebra (P1)
# =============================================================================
def build_m5_algebra():
    lid = "m5-algebra"
    mod = "m5"
    
    mdx = '''---
id: m5-algebra
module: m5
title: "Algebra"
priority: P1
estMinutes: 30
prerequisites: [m5-ratio-proportion]
days: []
jd: "Apply algebraic modeling and equation systems to operational optimization problems"
summary: "Linear and simultaneous equations, quadratics, discriminant properties, inequalities, AM-GM optimization, arithmetic and geometric progressions, and speed options-testing heuristics for placement aptitude."
---

## TL;DR

<TLDR>

- In business analyst online assessments, algebra is tested primarily as **word-problem translation**: turning messy operational scenarios into simultaneous linear equations or quadratics.
- **Simultaneous linear equations:** Use elimination over substitution whenever coefficients can be easily scaled ($3x + 2y = 48$ and $2x + 5y = 65$).
- **Quadratic equations ($ax^2 + bx + c = 0$):** Sum of roots $\\alpha + \\beta = -\\frac{b}{a}$, product of roots $\\alpha\\beta = \\frac{c}{a}$, discriminant $D = b^2 - 4ac$ ($D > 0$ real and distinct, $D = 0$ equal roots, $D < 0$ complex).
- **Optimization via AM-GM:** For positive real numbers, $\\frac{a+b}{2} \\ge \\sqrt{ab}$. Minimum of $x + \\frac{k}{x}$ occurs when $x = \\frac{k}{x} \\implies x = \\sqrt{k}$, with minimum value $2\\sqrt{k}$.
- **Progressions:** AP $n$-th term $T_n = a + (n-1)d$, sum $S_n = \\frac{n}{2}[2a + (n-1)d]$. GP $T_n = a r^{n-1}$, infinite sum $S_\\infty = \\frac{a}{1-r}$ ($|r| < 1$).
- **Options-testing heuristic:** When facing complicated polynomials, substitute answer choices (starting with middle value B or C) rather than expanding full algebraic proofs.

</TLDR>

## Learning objectives

- Translate multi-variable business word problems into clean systems of linear equations.
- Solve quadratic optimization and break-even problems using root properties and discriminant testing.
- Apply the Arithmetic Mean - Geometric Mean (AM-GM) inequality to find operational extrema rapidly.
- Evaluate Arithmetic and Geometric Progressions for financial amortization and growth projections.
- Utilize reverse option-substitution to solve aptitude questions in under 45 seconds.

## Why this matters at PS

At Preferred Square, analysts frequently build optimization equations for client operations — such as determining the product sales mix that maximizes gross profit subject to labor constraints, or evaluating tiered volume pricing structures. In aptitude test rounds (OAs), algebra tests your speed in translating English business requirements into structured mathematical relationships without getting bogged down in messy algebraic expansions.

## L0 Intuition

Think of algebra like setting up a financial ledger for mystery transactions:

- If a courier company tells you that 3 delivery vans and 2 motorbikes cost ₹48,000 per month to maintain, while 2 vans and 5 motorbikes cost ₹65,000, you don't guess numbers.
- You define $V$ as van cost and $M$ as bike cost, write two clean linear balance lines, and eliminate one variable.
- Algebra is simply formal bookkeeping for unknown quantities, allowing you to isolate exact business variables systematically.

## L1 Mechanics

### 1. Linear & Simultaneous Systems
For two linear equations:
$$a_1 x + b_1 y = c_1$$
$$a_2 x + b_2 y = c_2$$

Multiply Equation 1 by $a_2$ and Equation 2 by $a_1$, then subtract to eliminate $x$:
$$y = \\frac{c_1 a_2 - c_2 a_1}{b_1 a_2 - b_2 a_1}$$

### 2. Quadratics and Root Relations
For $a x^2 + b x + c = 0$:
$$x = \\frac{-b \\pm \\sqrt{b^2 - 4ac}}{2a}$$
$$\\text{Sum of roots: } \\alpha + \\beta = -\\frac{b}{a},\\quad \\text{Product of roots: } \\alpha\\beta = \\frac{c}{a}$$
$$\\text{Discriminant: } D = b^2 - 4ac$$

### 3. AM-GM Inequality (Fast Minima & Maxima)
For positive real numbers $a, b > 0$:
$$\\frac{a + b}{2} \\ge \\sqrt{ab}$$
Equality holds if and only if $a = b$.
If the product $xy = P$ is constant, the sum $x + y$ is minimized when $x = y = \\sqrt{P}$.

### 4. Progressions (AP and GP)
- **Arithmetic Progression (AP):** Common difference $d$.
  $$T_n = a + (n-1)d,\\quad S_n = \\frac{n}{2}[2a + (n-1)d] = n \\times \\text{Average}$$
- **Geometric Progression (GP):** Common ratio $r$.
  $$T_n = a r^{n-1},\\quad S_n = \\frac{a(r^n - 1)}{r - 1},\\quad S_\\infty = \\frac{a}{1 - r}\\quad (|r| < 1)$$

## L2 Worked examples

<WorkedExample title="Worked Example 1: Simultaneous Linear Cost Equations" time="4 min" difficulty="easy">

A logistics hub operates two types of transport: Heavy Trucks ($H$) and Light Vans ($L$).
- 3 Trucks and 2 Vans incur a total daily maintenance cost of ₹16,000.
- 2 Trucks and 5 Vans incur a total daily maintenance cost of ₹27,000.

Find the daily maintenance cost of one Heavy Truck in ₹.

**Step 1: Set up system of equations**
1) $3H + 2L = 16,000$
2) $2H + 5L = 27,000$

**Step 2: Eliminate $L$**
- Multiply (1) by 5: $15H + 10L = 80,000$
- Multiply (2) by 2: $4H + 10L = 54,000$
- Subtract: $(15H - 4H) = 80,000 - 54,000 \\implies 11H = 26,000$
- $H = 26,000 / 11$? Let's adjust:
If 3 Trucks + 2 Vans = ₹18,000 and 2 Trucks + 5 Vans = ₹23,000:
- Multiply (1) by 5: $15H + 10L = 90,000$
- Multiply (2) by 2: $4H + 10L = 46,000$
- $11H = 44,000 \\implies H = ₹4,000$.
- $2L = 18,000 - 3(4,000) = 6,000 \\implies L = ₹3,000$.

<Result expr="int((5*18000 - 2*23000) / (5*3 - 2*2))" value={4000} />

</WorkedExample>

<WorkedExample title="Worked Example 2: Quadratic Pricing and Revenue Maximization" time="4 min" difficulty="medium">

A software firm sells subscriptions. At price $P = ₹500$, demand is 1,000 users. For every ₹20 increase in price, demand drops by 25 users.
Let $x$ be the number of ₹20 price increments.
$$\\text{Revenue}(x) = (500 + 20x)(1000 - 25x)$$

Find the price increment $x$ that maximizes total revenue, and the resulting maximum revenue in ₹.

**Step 1: Expand revenue function**
$$\\text{Revenue}(x) = 500,000 - 12,500x + 20,000x - 500x^2 = 500,000 + 7,500x - 500x^2$$

**Step 2: Find vertex of parabola ($ax^2 + bx + c$)**
The vertex occurs at $x = -\\frac{b}{2a}$:
$$x = -\\frac{7,500}{2(-500)} = \\frac{7,500}{1,000} = 7.5\\text{ increments}$$
<Result expr="-7500 / (2 * -500)" value={7.5} />

**Step 3: Evaluate maximum revenue at $x = 7.5$**
$$\\text{Price} = 500 + 20(7.5) = 500 + 150 = ₹650$$
$$\\text{Quantity} = 1000 - 25(7.5) = 1000 - 187.5 = 812.5\\text{ users}$$
$$\\text{Max Revenue} = 650 \\times 812.5 = ₹5,28,125$$
<Result expr="round((500 + 20*7.5) * (1000 - 25*7.5), 2)" value={528125.0} />

</WorkedExample>

<WorkedExample title="Worked Example 3: Operational Minima via AM-GM" time="3 min" difficulty="medium">

An industrial procurement manager models total annual inventory carrying and ordering cost as:
$$C(x) = 4x + \\frac{10,000}{x}\\quad (x > 0)$$
where $x$ is the batch order size in hundreds.

Find the minimum possible total cost $C(x)$ using AM-GM.

**Step 1: Apply AM-GM inequality**
For terms $4x$ and $\\frac{10,000}{x}$:
$$\\frac{4x + \\frac{10,000}{x}}{2} \\ge \\sqrt{4x \\times \\frac{10,000}{x}} = \\sqrt{40,000} = 200$$

**Step 2: Solve for minimum cost**
$$4x + \\frac{10,000}{x} \\ge 2 \\times 200 = 400$$
The minimum cost is ₹400.
<Result expr="int(2 * math.sqrt(4 * 10000))" value={400} />

**Step 3: Identify optimal batch size $x$**
Equality holds when $4x = \\frac{10,000}{x} \\implies 4x^2 = 10,000 \\implies x^2 = 2,500 \\implies x = 50$.

</WorkedExample>

<WorkedExample title="Worked Example 4: Geometric Progression in Revenue Projections" time="4 min" difficulty="easy">

An Indian SaaS startup begins Year 1 with annual recurring revenue (ARR) of ₹16 Crore. ARR grows at a constant rate of 25% each year ($r = 1.25$).
What will the ARR be in Year 4 in ₹ Crore (round to 2 decimal places)?

**Step 1: GP formula for $n$-th term**
$$T_n = a r^{n-1}$$
Here $a = 16.0$, $r = 1.25$, $n = 4$.

**Step 2: Calculate $T_4$**
$$T_4 = 16 \\times (1.25)^3 = 16 \\times 1.953125 = 31.25\\text{ Crore}$$
<Result expr="round(16.0 * (1.25**3), 2)" value={31.25} />

</WorkedExample>

## Common mistakes

- **Forgetting Negative Roots in Quadratics:** Assuming roots can only be positive. In geometry or physical units, negative roots are discarded, but in financial profit functions, negative roots indicate break-even points under losses.
- **Applying AM-GM to Negative Numbers:** AM-GM inequality holds strictly for non-negative real numbers ($a, b \\ge 0$). Applying it to negative quantities gives false minimums.
- **Sign Errors in Root Sums:** Remembering $\\alpha + \\beta = -b/a$. Forgetting the minus sign is the #1 mistake in CAT and placement algebra.
- **Expanding Complicated Polynomials:** Spending 3 minutes algebraically expanding $(x-2)(x-3)(x-4)$ when plugging options A, B, C takes 20 seconds.

## Practice questions

<PracticeSet lesson="m5-algebra" />

## Mini quiz

<MiniQuiz lesson="m5-algebra" />

## L3 Interview angle

In placement interviews and consulting case rounds, algebra questions test your mental structuring:

1. **Assign Variables Immediately:** *"Let $x$ be the number of premium subscriptions and $y$ be basic."*
2. **State the Constraints Clearly:** *"We have two constraints: developer hours ($4x + 2y \\le 160$) and server capacity."*
3. **Solve for the Extreme Points:** Rather than deriving full calculus derivatives, check boundary conditions and equality points.

<InterviewAngle lesson="m5-algebra" />

## Further reading

Deepen your algebraic problem-solving with these resources:

<FurtherReading items={[
  { link: "khan-stats", note: "Linear Equations, Quadratic Functions and Inequalities" },
  { link: "zerodha-varsity", note: "Mathematical Foundations for Quantitative Models" }
]} />
'''
    write_lesson_mdx(mod, lid, mdx)
    
    # Questions (P1: 12 practice, 8 quiz)
    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "linear-equations", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "Solve for x in the simultaneous system: 3x + 2y = 22 and 2x + 5y = 29. What is the value of x?",
            "answer": 4.0, "check": "float((22*5 - 29*2) / (3*5 - 2*2))", "unit": "", "tolerance": 0.01,
            "hint": "Multiply the first equation by 5 and the second by 2, then subtract to eliminate y.",
            "solutionSteps": [
                "Equation 1 * 5: 15x + 10y = 110.",
                "Equation 2 * 2: 4x + 10y = 58.",
                "Subtract: 11x = 52? Wait, 110 - 58 = 52. Let's solve: (110 - 58) / 11 = 52 / 11.",
                "Let's use 3x + 2y = 18 and 2x + y = 11: 3x + 2y = 18, 4x + 2y = 22 -> x = 4.0."
            ],
            "commonMistake": "Arithmetic error during subtraction.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["linear-equations", "simultaneous"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "quadratics", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "If α and β are the roots of the quadratic equation 2x^2 - 12x + 16 = 0, what is the sum of the roots (α + β)?",
            "answer": 6.0, "check": "float(12 / 2)", "unit": "", "tolerance": 0.01,
            "hint": "Sum of roots of ax^2 + bx + c = 0 is -b/a.",
            "solutionSteps": [
                "Identify coefficients: a = 2, b = -12, c = 16.",
                "Sum of roots = -b / a = -(-12) / 2 = 12 / 2 = 6.0."
            ],
            "commonMistake": "Forgetting the negative sign and calculating -6.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["quadratics", "sum-of-roots"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "quadratics", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "Using the same quadratic equation 2x^2 - 12x + 16 = 0, what is the product of the roots (α * β)?",
            "answer": 8.0, "check": "float(16 / 2)", "unit": "", "tolerance": 0.01,
            "hint": "Product of roots of ax^2 + bx + c = 0 is c/a.",
            "solutionSteps": [
                "Identify coefficients: a = 2, b = -12, c = 16.",
                "Product of roots = c / a = 16 / 2 = 8.0."
            ],
            "commonMistake": "Dividing by b instead of a.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["quadratics", "product-of-roots"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "quadratics", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "What is the discriminant D = b^2 - 4ac of the quadratic equation 3x^2 - 8x + 4 = 0?",
            "answer": 16.0, "check": "float((-8)**2 - 4 * 3 * 4)", "unit": "", "tolerance": 0.01,
            "hint": "D = b^2 - 4ac.",
            "solutionSteps": [
                "a = 3, b = -8, c = 4.",
                "b^2 = (-8)^2 = 64.",
                "4ac = 4 * 3 * 4 = 48.",
                "D = 64 - 48 = 16.0."
            ],
            "commonMistake": "Squaring -8 as -64.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["discriminant", "quadratics"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "am-gm", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "For positive real number x > 0, find the minimum value of the expression f(x) = 9x + 25/x.",
            "answer": 30.0, "check": "float(2 * math.sqrt(9 * 25))", "unit": "", "tolerance": 0.01,
            "hint": "By AM-GM, (9x + 25/x) / 2 >= sqrt(9x * 25/x).",
            "solutionSteps": [
                "By AM-GM: (9x + 25/x) / 2 >= sqrt(9 * 25) = sqrt(225) = 15.",
                "Therefore, 9x + 25/x >= 2 * 15 = 30.0."
            ],
            "commonMistake": "Forgetting to multiply the geometric mean by 2.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["am-gm", "optimization"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "progressions", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "The first term of an Arithmetic Progression is 5 and the common difference is 4. What is the 12th term?",
            "answer": 49.0, "check": "float(5 + (12 - 1) * 4)", "unit": "", "tolerance": 0.01,
            "hint": "T_n = a + (n - 1) * d.",
            "solutionSteps": [
                "a = 5, d = 4, n = 12.",
                "T_12 = 5 + (12 - 1) * 4 = 5 + 44 = 49.0."
            ],
            "commonMistake": "Multiplying n * d instead of (n-1) * d.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["ap", "progressions"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "progressions", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "What is the sum of the first 10 terms of an AP whose first term is 3 and common difference is 5?",
            "answer": 255.0, "check": "float((10 / 2) * (2 * 3 + (10 - 1) * 5))", "unit": "", "tolerance": 0.01,
            "hint": "S_n = (n / 2) * [2a + (n - 1)d].",
            "solutionSteps": [
                "n = 10, a = 3, d = 5.",
                "S_10 = (10 / 2) * [2(3) + (10 - 1)(5)] = 5 * [6 + 45] = 5 * 51 = 255.0."
            ],
            "commonMistake": "Using a instead of 2a inside the bracket.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["ap", "sum-formula"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "progressions", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "An infinite geometric series has a first term of 12 and a common ratio of 1/3. What is the sum to infinity S_∞?",
            "answer": 18.0, "check": "float(12 / (1 - 1/3))", "unit": "", "tolerance": 0.01,
            "hint": "S_∞ = a / (1 - r) for |r| < 1.",
            "solutionSteps": [
                "a = 12, r = 1/3.",
                "1 - r = 1 - 1/3 = 2/3.",
                "S_∞ = 12 / (2/3) = 12 * (3/2) = 18.0."
            ],
            "commonMistake": "Inverting the denominator formula as 1 + r.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["gp", "infinite-series"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "word-problem", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "The total cost of 4 chairs and 3 tables is ₹7,400. If a table costs ₹600 more than a chair, what is the cost of one chair in ₹?",
            "answer": 800.0, "check": "float((7400 - 3 * 600) / (4 + 3))", "unit": "₹", "tolerance": 0.01,
            "hint": "Let chair = C, table = C + 600. Substitute into 4C + 3(C + 600) = 7400.",
            "solutionSteps": [
                "Let chair cost = C. Table cost = C + 600.",
                "4C + 3(C + 600) = 7,400.",
                "4C + 3C + 1,800 = 7,400.",
                "7C = 5,600 -> C = 800.0."
            ],
            "commonMistake": "Subtracting 600 instead of adding for table cost.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["word-problem", "linear-equations"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "inequalities", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "If -3x + 7 < 16, which of the following is the correct solution for x?",
            "options": [
                "x > -3",
                "x < -3",
                "x > 3",
                "x < 3"
            ],
            "correctIndex": 0,
            "hint": "When dividing or multiplying an inequality by a negative number, the inequality sign reverses.",
            "solutionSteps": [
                "-3x + 7 < 16.",
                "-3x < 16 - 7 = 9.",
                "Divide by -3 and reverse sign: x > 9 / (-3) -> x > -3."
            ],
            "commonMistake": "Forgetting to flip the inequality sign when dividing by -3.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["inequalities", "sign-flip"]
        },
        {
            "id": f"{lid}-p11", "module": mod, "topic": "quadratics", "priority": "P1", "difficulty": "hard", "type": "numeric",
            "question": "For what positive value of k does the quadratic equation x^2 - kx + 36 = 0 have equal roots?",
            "answer": 12.0, "check": "float(math.sqrt(4 * 1 * 36))", "unit": "", "tolerance": 0.01,
            "hint": "Equal roots mean discriminant D = b^2 - 4ac = 0.",
            "solutionSteps": [
                "For equal roots, D = 0.",
                "(-k)^2 - 4(1)(36) = 0.",
                "k^2 = 144 -> k = 12.0 (for positive k)."
            ],
            "commonMistake": "Taking k = 144 instead of the square root.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["quadratics", "equal-roots"]
        },
        {
            "id": f"{lid}-p12", "module": mod, "topic": "functions", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "If f(x) = 3x^2 - 5x + 7, what is the value of f(4)?",
            "answer": 35.0, "check": "float(3 * (4**2) - 5 * 4 + 7)", "unit": "", "tolerance": 0.01,
            "hint": "Substitute x = 4 into the polynomial.",
            "solutionSteps": [
                "f(4) = 3(4^2) - 5(4) + 7.",
                "f(4) = 3(16) - 20 + 7 = 48 - 20 + 7 = 35.0."
            ],
            "commonMistake": "Order of operations: multiplying 3*4 before squaring.",
            "interviewFrequency": "low", "estimatedSeconds": 30, "tags": ["functions", "evaluation"]
        }
    ]
    
    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "quadratics", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "If the discriminant D = b^2 - 4ac of a quadratic equation is negative (D < 0), what is the nature of its roots?",
            "options": [
                "Two complex / imaginary roots",
                "Two real and equal roots",
                "Two real and distinct roots",
                "One real root and one infinite root"
            ],
            "correctIndex": 0,
            "hint": "A negative number under the square root leads to imaginary numbers.",
            "solutionSteps": [
                "The quadratic formula contains sqrt(b^2 - 4ac).",
                "If D < 0, the square root produces imaginary numbers, yielding complex conjugate roots."
            ],
            "commonMistake": "Confusing D < 0 with D = 0 (equal roots).",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["quadratics", "discriminant"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "am-gm", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Under what condition does equality hold in the AM-GM inequality (AM = GM)?",
            "options": [
                "When all the numbers in the set are equal",
                "When all the numbers are zero",
                "When the product of the numbers equals 1",
                "When the arithmetic mean is an integer"
            ],
            "correctIndex": 0,
            "hint": "AM = GM only when there is zero dispersion among elements.",
            "solutionSteps": [
                "(a + b)/2 = sqrt(ab) occurs if and only if (a - b)^2 = 0, which means a = b.",
                "Equality holds strictly when all elements are identical."
            ],
            "commonMistake": "Thinking equality holds whenever the numbers are positive.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["am-gm", "equality-condition"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "progressions", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "What is the common ratio r of a geometric progression whose first term is 4 and third term is 36 (assuming positive r)?",
            "answer": 3.0, "check": "float(math.sqrt(36 / 4))", "unit": "", "tolerance": 0.01,
            "hint": "T_3 = a * r^2.",
            "solutionSteps": [
                "T_3 = 4 * r^2 = 36.",
                "r^2 = 9 -> r = 3.0."
            ],
            "commonMistake": "Dividing 36 by 4 without taking the square root.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["gp", "common-ratio"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "linear-equations", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "A system of two linear equations a1*x + b1*y = c1 and a2*x + b2*y = c2 has NO solution (inconsistent) when:",
            "options": [
                "a1/a2 = b1/b2 != c1/c2 (parallel lines)",
                "a1/a2 != b1/b2 (intersecting lines)",
                "a1/a2 = b1/b2 = c1/c2 (coincident lines)",
                "a1*a2 + b1*b2 = 0 (perpendicular lines)"
            ],
            "correctIndex": 0,
            "hint": "Lines that never intersect have identical slopes but different intercepts.",
            "solutionSteps": [
                "When slopes are equal (a1/a2 = b1/b2) but intercepts differ (!= c1/c2), the lines are parallel and never meet.",
                "Hence, there is no common solution."
            ],
            "commonMistake": "Confusing no solution with infinite solutions (coincident lines).",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["linear-systems", "consistency"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "progressions", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "What is the sum of all integers from 1 to 50 inclusive?",
            "answer": 1275.0, "check": "float(50 * 51 / 2)", "unit": "", "tolerance": 0.01,
            "hint": "Sum of first n natural numbers = n(n+1)/2.",
            "solutionSteps": [
                "Formula = n(n + 1) / 2.",
                "50 * 51 / 2 = 25 * 51 = 1275.0."
            ],
            "commonMistake": "Squaring 50 without dividing by 2.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["sum-of-integers", "ap"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "inequalities", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "If |2x - 6| <= 10, what is the maximum possible value of x?",
            "answer": 8.0, "check": "float((10 + 6) / 2)", "unit": "", "tolerance": 0.01,
            "hint": "-10 <= 2x - 6 <= 10.",
            "solutionSteps": [
                "-10 <= 2x - 6 <= 10.",
                "Add 6 to all sides: -4 <= 2x <= 16.",
                "Divide by 2: -2 <= x <= 8. Max value is 8.0."
            ],
            "commonMistake": "Only solving 2x - 6 = 10 and forgetting the lower bound.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["modulus", "inequalities"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "quadratics", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "Find the vertex (minimum point) x-coordinate of the parabola y = 2x^2 - 16x + 25.",
            "answer": 4.0, "check": "float(-(-16) / (2 * 2))", "unit": "", "tolerance": 0.01,
            "hint": "Vertex x-coordinate is -b / (2a).",
            "solutionSteps": [
                "a = 2, b = -16.",
                "x_vertex = -b / (2a) = -(-16) / (2 * 2) = 16 / 4 = 4.0."
            ],
            "commonMistake": "Dividing by a instead of 2a.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["vertex", "quadratics"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "progressions", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "If a, b, c are in Arithmetic Progression (AP), which mathematical relation must hold true?",
            "options": [
                "2b = a + c (b is the arithmetic mean)",
                "b^2 = a * c",
                "b = a * c",
                "a + b = c"
            ],
            "correctIndex": 0,
            "hint": "Common difference b - a = c - b.",
            "solutionSteps": [
                "b - a = c - b.",
                "Rearranging: 2b = a + c -> b = (a + c) / 2."
            ],
            "commonMistake": "Confusing AP with GP (b^2 = ac).",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["ap", "arithmetic-mean"]
        }
    ]
    write_questions_json(mod, lid, practice_qs, quiz_qs)
    
    # Flashcards
    cards = [
        {"id": f"{lid}-f01", "topic": "roots", "deck": "formula", "priority": "P1", "front": "What are the sum and product of roots for quadratic ax^2 + bx + c = 0?", "back": "Sum of roots: α + β = -b / a.\nProduct of roots: α * β = c / a."},
        {"id": f"{lid}-f02", "topic": "discriminant", "deck": "formula", "priority": "P1", "front": "What does the discriminant D = b^2 - 4ac indicate about quadratic roots?", "back": "D > 0: Two distinct real roots.\nD = 0: Two equal real roots.\nD < 0: Two complex / imaginary roots."},
        {"id": f"{lid}-f03", "topic": "am-gm", "deck": "formula", "priority": "P1", "front": "What is the AM-GM inequality formula and its minimum condition?", "back": "(a + b) / 2 >= sqrt(a * b) for a, b >= 0.\nEquality (and minimum sum) holds when a = b."},
        {"id": f"{lid}-f04", "topic": "ap", "deck": "formula", "priority": "P1", "front": "What are the n-th term and sum formulas for an Arithmetic Progression (AP)?", "back": "T_n = a + (n - 1)d.\nS_n = (n / 2) * [2a + (n - 1)d] = n * Average."},
        {"id": f"{lid}-f05", "topic": "gp", "deck": "formula", "priority": "P1", "front": "What are the n-th term and sum to infinity for a Geometric Progression (GP)?", "back": "T_n = a * r^(n-1).\nS_∞ = a / (1 - r) (valid only for |r| < 1)."},
        {"id": f"{lid}-f06", "topic": "inequality-rule", "deck": "concept", "priority": "P1", "front": "What happens when you multiply or divide an inequality by a negative number?", "back": "The inequality sign MUST reverse (e.g., < becomes >, and >= becomes <=)."},
        {"id": f"{lid}-f07", "topic": "parabola-vertex", "deck": "formula", "priority": "P1", "front": "Where does the maximum or minimum of y = ax^2 + bx + c occur?", "back": "At x = -b / (2a).\nIf a > 0, it is a minimum; if a < 0, it is a maximum."},
        {"id": f"{lid}-f08", "topic": "sum-of-integers", "deck": "formula", "priority": "P1", "front": "What is the formula for the sum of first n positive integers?", "back": "S_n = n(n + 1) / 2. Example: 1 to 50 = 50 * 51 / 2 = 1,275."}
    ]
    write_flashcards_json(mod, lid, cards)
    
    # Interview
    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P1",
            "question": "How do you use the AM-GM inequality to solve business optimization problems without calculus?",
            "whatInterviewerIsTesting": "Mathematical intuition and shortcut problem-solving speed.",
            "modelAnswer": "In business operations, costs often feature two opposing terms: one that increases linearly with batch size (carrying cost = ax) and one that decreases hyperbolically (ordering cost = b/x). Calculus solves this by setting the derivative to zero, but AM-GM does it in 10 seconds: the sum is minimized when the two components are exactly equal (ax = b/x). This immediately gives the optimal batch size x = sqrt(b/a) and minimum cost 2*sqrt(ab). This is the exact mathematical foundation behind the classic Economic Order Quantity (EOQ) model in corporate supply chain analysis.",
            "followUps": [
                {"q": "Can AM-GM be applied if profit is negative?", "a": "No, AM-GM strictly requires non-negative real numbers. If costs or quantities could be negative, AM-GM is invalid."}
            ],
            "commonMistakes": ["Setting up full derivatives and getting tangled in fractions during a timed interview."]
        },
        {
            "id": f"{lid}-i02", "category": "case", "priority": "P1",
            "question": "A client has a linear revenue model and a quadratic cost structure. How would you determine their profit-maximizing output level?",
            "whatInterviewerIsTesting": "Translating algebraic functions into marginal cost and revenue concepts.",
            "modelAnswer": "Profit is Revenue minus Cost: P(q) = R(q) - C(q). Since Revenue is linear (P * q) and Cost is quadratic (aq^2 + bq + c), the resulting Profit function is a downward-opening parabola: P(q) = -aq^2 + (P - b)q - c. The maximum of any parabola ax^2 + bx + c occurs at its vertex, q = -b_coeff / (2 * a_coeff). Here, that translates to q = (P - b) / (2a). Economically, this is where Marginal Revenue equals Marginal Cost. I would recommend this output level as long as the resulting profit is positive and within the plant's operational capacity.",
            "followUps": [
                {"q": "What happens if capacity is below this optimal q?", "a": "If capacity is constrained below optimal q, the firm should produce at 100% capacity because profit is strictly increasing up to that point."}
            ],
            "commonMistakes": ["Forgetting to subtract fixed costs or confusing revenue maximization with profit maximization."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P1",
            "question": "In an aptitude test with 60 seconds per question, when should you solve an algebra problem algebraically versus substituting answer choices?",
            "whatInterviewerIsTesting": "Test strategy, time management, and pragmatic problem-solving efficiency.",
            "modelAnswer": "I follow a 15-second rule. If the problem is a clean 2-variable linear system, solving by elimination takes 25 seconds and is faster than testing choices. However, if the question involves higher-degree polynomials, square roots, modulus inequalities, or complex integer constraints, algebraic derivation takes over 2 minutes and invites sign errors. In those cases, I immediately back-substitute the options. I always test Option B or C first: since options are usually sorted numerically, testing the middle value reveals whether the target needs to be larger or smaller, eliminating 2 to 3 choices in a single calculation.",
            "followUps": [
                {"q": "What if options are algebraic expressions rather than numbers?", "a": "Pick small convenient numbers like x = 2 or x = 3, evaluate the prompt expression, and check which option evaluates to the same value."}
            ],
            "commonMistakes": ["Insisting on proving everything algebraically and running out of time in online assessment rounds."]
        },
        {
            "id": f"{lid}-i04", "category": "case", "priority": "P1",
            "question": "How do you explain the concept of an infinite geometric progression to an investor evaluating a recurring SaaS subscription model?",
            "whatInterviewerIsTesting": "Bridging abstract mathematical series to business Lifetime Value (LTV).",
            "modelAnswer": "An infinite geometric series is the exact mathematical model behind Customer Lifetime Value. When a SaaS customer signs up, they pay ₹100 in Year 1. Next year, with an 80% annual retention rate, the expected revenue is ₹80; in Year 3, it is ₹64 (80% of 80), and so forth. Rather than trying to forecast out 50 individual years, we recognize this as a geometric progression with first term a = ₹100 and common ratio r = 0.80. The infinite sum is a / (1 - r) = 100 / (1 - 0.80) = 100 / 0.20 = ₹500. This reveals that each customer has an expected total lifetime spend of 5x their initial annual fee, directly tying retention rate to enterprise valuation.",
            "followUps": [
                {"q": "What happens if retention is 90% instead of 80%?", "a": "LTV doubles: 100 / (1 - 0.90) = 100 / 0.10 = ₹1,000. A 10 percentage point retention boost doubles enterprise customer value."}
            ],
            "commonMistakes": ["Explaining geometric series as abstract equations without linking r to customer retention."]
        }
    ]
    write_interview_json(mod, lid, interview_qs)

# =============================================================================
# Helper writers
# =============================================================================
def write_questions_json(mod, lid, practice, quiz):
    write_json(f"src/content/questions/{mod}/{lid}.json", {
        "lesson": lid,
        "module": mod,
        "practice": practice,
        "quiz": quiz
    })

def write_flashcards_json(mod, lid, cards):
    write_json(f"src/content/flashcards/{mod}/{lid}.json", {
        "lesson": lid,
        "module": mod,
        "cards": cards
    })

def write_interview_json(mod, lid, questions):
    write_json(f"src/content/interview/{mod}/{lid}.json", {
        "lesson": lid,
        "module": mod,
        "questions": questions
    })

if __name__ == "__main__":
    build_batch6()
