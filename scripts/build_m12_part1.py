"""
Module 12 Part 1:
1. m12-oa-strategy (P0)
2. m12-mock-analysis-method (P0)
"""

import json
import os
from build_m12_helpers import write_lesson, write_questions, write_flashcards, write_interview

# =============================================================================
# 1. m12-oa-strategy (P0)
# =============================================================================
def build_m12_oa_strategy():
    lid = "m12-oa-strategy"
    mod = "m12"

    mdx = '''---
id: m12-oa-strategy
module: m12
title: "OA Strategy for an Unknown Format"
priority: P0
estMinutes: 30
prerequisites: [m12-diagnostic]
days: [9]
jd: "Master time pacing, two-pass triage, and expected-value guessing rules for unknown-format analytical assessments"
summary: "Strategic game plan for clearing online assessments under ambiguity: section pacing, the strict 90-second skip rule, expected value under negative marking, question palette discipline, and calculator vs mental math execution."
---

## TL;DR

<TLDR>

- **Expect Ambiguity:** Online Assessments (OAs) for boutique consulting and financial analytics roles frequently combine mixed sections without publishing advance sectional weightages (e.g., Quant, Data Interpretation, Financial Accounting, Excel formulas, Logical Reasoning, and basic Python/SQL queries).
- **The First 2 Minutes (Initial Reconnaissance):** Scan total question count, total duration, negative marking rules ($-\\frac{1}{4}$ vs $0$), and sectional lock policies before answering question 1.
- **The Strict 90-Second Skip Rule:** If an analytical question does not reveal a clear calculation setup within $60$ to $90$ seconds, immediately flag it and skip. Sinking 4 minutes into a complex probability puzzle sacrifices 3 easy accounting or Excel questions.
- **Expected Value Guessing Decision Rule:**
  - Zero negative marking: Answer every single question ($100\\%$ attempt rate in the final 30 seconds).
  - Negative marking ($-\\frac{1}{4}$ for wrong answer): Guess if and only if you can confidently eliminate at least one distractor option ($EV = \\frac{1}{3}(+1) - \\frac{2}{3}(0.25) = +0.167 > 0$).
- **The Two-Pass Method:** Pass 1 secures easy direct hits (target $65\\%$ of section time for $70\\%$ of marks); Pass 2 tackles multi-step calculations with remaining time.

</TLDR>

## Learning objectives

- Execute the Two-Pass triage framework across unknown assessment formats.
- Calculate mathematical expected value ($EV$) under varying negative marking schemes to decide when to guess versus skip.
- Apply the 90-second cutoff rule to maximize total score per minute.
- Leverage the question palette for disciplined mark-for-review management.
- Switch seamlessly between mental speed math and on-screen calculator workflows.

## Why this matters at PS

Preferred Square Analytics screens hundreds of analyst applicants through rigorous online assessments. Candidates who fail rarely fail because they lack financial or mathematical intellect—they fail due to **poor time triage and ego traps**. Spending 5 minutes refusing to abandon an algebraic puzzle forfeits straightforward Excel, ratio analysis, and EBITDA calculation marks waiting at the end of the test. Structured time management under pressure directly mirrors client sprint delivery.

## L0 Intuition

Imagine you have a 60-minute basket-filling challenge in a grocery store where every item is worth ₹100 regardless of size. Would you spend 15 minutes untangling a 20-kg sack of rice from the bottom shelf, or would you grab 10 boxes of cereal sitting at eye level? 

In an assessment where every question carries 1 mark, **difficulty is not rewarded**. An effortless question on gross profit margin is worth the exact same mark as an intricate 6-variable permutation problem. High scorers don't solve the hardest questions; they solve all the easy and medium questions first with near-zero error.

## L1 Mechanics

### 1. The Assessment Anatomy & Time Budgeting

A standard 60-minute, 45-question assessment requires an average speed of:
$$\\text{Target pace} = \\frac{60 \\times 60 \\text{ seconds}}{45 \\text{ questions}} = 80 \\text{ seconds/question}$$

$$\\begin{array}{lcccc}
\\hline
\\textbf{Section} & \\textbf{Questions} & \\textbf{Time (min)} & \\textbf{Sec/Question} & \\textbf{Pass 1 Target} \\\\
\\hline
\\text{Quantitative Aptitude} & 12 & 16 & 80\\text{ s} & 8\\text{ solved} \\\\
\\text{Data Interpretation (Tables/Pies)} & 9 & 14 & 93\\text{ s} & 6\\text{ solved} \\\\
\\text{Accounting, Finance & Excel} & 9 & 11 & 73\\text{ s} & 7\\text{ solved} \\\\
\\text{Logical Reasoning} & 8 & 10 & 75\\text{ s} & 6\\text{ solved} \\\\
\\text{Verbal & Analytical Tech} & 7 & 9 & 77\\text{ s} & 6\\text{ solved} \\\\
\\hline
\\textbf{Total} & \\mathbf{45} & \\mathbf{60} & \\mathbf{80\\text{ s}} & \\mathbf{33\\text{ solved}} \\\\
\\hline
\\end{array}$$

### 2. Mathematical Expected Value of Guessing

For a multiple-choice question with $n = 4$ choices where correct answer gives $+1$ mark and incorrect answer incurs penalty $-w$:

$$\\mathbb{E}[\\text{Guess}] = p \\cdot (+1) - (1-p) \\cdot w$$

- **Blind guessing ($p = 0.25, w = 0.25$):**
  $$\\mathbb{E}[\\text{Guess}] = 0.25(1) - 0.75(0.25) = 0.25 - 0.1875 = +0.0625$$
  *(Statistically neutral or marginally positive, but carries variance risk).*
- **Eliminating 1 option ($p = \\frac{1}{3} \\approx 0.333, w = 0.25$):**
  $$\\mathbb{E}[\\text{Guess}] = \\frac{1}{3}(1) - \\frac{2}{3}(0.25) = 0.333 - 0.167 = +0.166 \\text{ marks}$$
  **Decision: ALWAYS GUESS.**
- **Eliminating 2 options ($p = 0.50, w = 0.25$):**
  $$\\mathbb{E}[\\text{Guess}] = 0.50(1) - 0.50(0.25) = 0.50 - 0.125 = +0.375 \\text{ marks}$$
  **Decision: STRONG GUESS.**

## L2 Worked examples

<WorkedExample
  title="Example 1: Expected Value Calculation"
  time="3 min"
  difficulty="medium"
>

A candidate faces 6 unsolved questions in the final minute with a $-\\frac{1}{4}$ negative marking rule. For 4 questions, they successfully eliminate 1 distractor. For the remaining 2 questions, they have zero clue (pure random 4-choice guess). What is their expected net score if they guess on all 4 filtered questions and leave the 2 blind questions blank?

$$\\mathbb{E}[\\text{Total}] = 4 \\times \\left( \\frac{1}{3} \\times 1 - \\frac{2}{3} \\times 0.25 \\right) + 2 \\times 0 = 4 \\times (0.3333 - 0.1667) = 0.6667$$

<Result expr="round(4 * (1/3 - 2/3 * 0.25), 2)" value={0.67} />

</WorkedExample>

<WorkedExample
  title="Example 2: Time Allocation Triage"
  time="3 min"
  difficulty="medium"
>

An assessment contains 45 questions in 60 minutes. Candidate A spends 3.5 minutes on each of 10 difficult quant problems, getting 8 right, and rushes through the remaining 35 questions at 40 seconds each with 50% accuracy. Candidate B skips the 10 difficult problems after 30 seconds each, and spends 85 seconds each on the remaining 35 questions with 85% accuracy. How many more marks does Candidate B score?

$$\\text{Score}_A = 8 \\times 1 + 35 \\times 0.50 = 8 + 17.5 = 25.5$$
$$\\text{Score}_B = 0 + 35 \\times 0.85 = 29.75$$
$$\\text{Difference} = 29.75 - 25.5 = 4.25$$

<Result expr="round(35 * 0.85 - (8 + 35 * 0.50), 2)" value={4.25} />

</WorkedExample>

<WorkedExample
  title="Example 3: Two-Pass Triage Rate"
  time="3 min"
  difficulty="medium"
>

In Pass 1 (38 minutes), Candidate C answers 26 questions with 90% accuracy. In Pass 2 (22 minutes), they answer 12 flagged questions with 60% accuracy. Assuming no negative marking, what is Candidate C's total raw score?

$$\\text{Correct}_1 = 26 \\times 0.90 = 23.4$$
$$\\text{Correct}_2 = 12 \\times 0.60 = 7.2$$
$$\\text{Total Score} = 23.4 + 7.2 = 30.6$$

<Result expr="round(26 * 0.90 + 12 * 0.60, 1)" value={30.6} />

</WorkedExample>

<WorkedExample
  title="Example 4: Break-Even Accuracy for Negative Marking"
  time="3 min"
  difficulty="medium"
>

If an assessment has a negative marking penalty of $-0.33$ marks per incorrect answer and $+1.0$ for correct, what is the minimum probability of correctness required for guessing to have a positive expected value?

$$\\mathbb{E} = p(1) - (1-p)(0.33) = 0 \\implies 1.33p = 0.33 \\implies p = \\frac{0.33}{1.33} \\approx 24.81\\%$$

<Result expr="round(0.33 / 1.33 * 100, 2)" value={24.81} />

</WorkedExample>

<WorkedExample
  title="Example 5: Time Sunk Trap Analysis"
  time="3 min"
  difficulty="medium"
>

A candidate spends 240 seconds trying to solve a tough combinatorics question and gets it right (+1 mark). In the remaining time, they have to guess blindly on 3 basic questions they didn't reach. If the 3 questions had an 80% baseline accuracy rate if attempted with 60 seconds each, how many net expected marks did the candidate forfeit by sinking 240 seconds?

$$\\text{Score achieved} = 1.0$$
$$\\text{Score forfeited} = 3 \\times 0.80 = 2.40$$
$$\\text{Net loss} = 2.40 - 1.0 = 1.40 \\text{ marks}$$

<Result expr="round(3 * 0.80 - 1.0, 2)" value={1.4} />

</WorkedExample>
## Common mistakes

| Mistake | Why it happens | Better practice |
| :--- | :--- | :--- |
| **The Ego Trap** | "I studied engineering/math; I must solve this probability question!" | Hard problems reward the same 1 mark as easy ones. Drop ego, skip at 90s. |
| **Not Reading Instructions** | Blindly guessing under harsh $-0.50$ negative penalty or leaving blanks when penalty is 0. | Read the marking scheme in the initial 2-minute scan. |
| **Linear Progression** | Solving Q1, then Q2, then Q3 chronologically without scanning ahead. | Use the Question Palette to jump to your strongest domain first. |
| **Scratch Paper Chaos** | Scribbling calculations randomly across loose sheets and losing work. | Divide paper into 6 numbered quadrants; box intermediate answers clearly. |

## Practice questions

<PracticeSet lesson="m12-oa-strategy" />

## Mini quiz

<MiniQuiz lesson="m12-oa-strategy" />

## L3 Interview angle

<InterviewAngle lesson="m12-oa-strategy" />

In technical interview rounds at Preferred Square, interviewers frequently probe your self-regulation and analytical triage:
- *"Tell me about how you handled the Online Assessment—what was your time management strategy?"*
- *"If you are given 5 financial models due for client review tomorrow at 9 AM and only have bandwidth to audit 3 thoroughly, how do you decide which to prioritize?"*

Always highlight your **triage framework**: ranking deliverables by high-stakes sensitivity, eliminating operational bottlenecks first, and using disciplined heuristics under strict resource constraints.

## Further reading

<FurtherReading items={[
  { link: "case-interview-vc", note: "Case interview and behavioral execution guides." },
  { link: "khan-stats", note: "Probability and statistical decision frameworks." }
]} />
'''

    practice_qs = [
        {"id": f"{lid}-p01", "module": mod, "topic": "skip-rule-time", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the maximum recommended time in seconds you should spend on an unfamiliar question before skipping it if you haven't identified the formula setup?",
         "answer": 90.0, "check": "float(90)", "unit": "seconds", "tolerance": 15.0,
         "hint": "The standard rule is 60 to 90 seconds.",
         "solutionSteps": [
             "The 90-second skip rule prevents candidates from getting trapped in high-friction questions.",
             "Skipping preserves time for easier marks waiting downstream."
         ],
         "commonMistake": "Spending 4-5 minutes on a single puzzle.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["triage", "skip-rule"]},

        {"id": f"{lid}-p02", "module": mod, "topic": "ev-elimination-one", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "In a 4-choice question with +1 for correct and -0.25 for incorrect, what is the expected value of guessing after eliminating exactly 1 wrong option (round to 2 decimal places)?",
         "answer": 0.17, "check": "round(1/3 - 2/3 * 0.25, 2)", "unit": "marks", "tolerance": 0.02,
         "hint": "EV = (1/3)*1 - (2/3)*0.25.",
         "solutionSteps": [
             "Probability of picking correctly among 3 remaining choices is 1/3.",
             "Expected value = (1/3)(1) - (2/3)(0.25) = 0.333 - 0.167 = +0.167 marks."
         ],
         "commonMistake": "Thinking guessing with 1 option eliminated has negative expected value.",
         "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["probability", "guessing"]},

        {"id": f"{lid}-p03", "module": mod, "topic": "ev-elimination-two", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "In a 4-choice question with +1 for correct and -0.25 for incorrect, what is the expected value of guessing after eliminating exactly 2 wrong options?",
         "answer": 0.375, "check": "float(0.5 * 1 - 0.5 * 0.25)", "unit": "marks", "tolerance": 0.01,
         "hint": "EV = 0.5 * 1 - 0.5 * 0.25.",
         "solutionSteps": [
             "With 2 options remaining, probability of correct guess is 0.50.",
             "Expected value = 0.50 * 1 - 0.50 * 0.25 = 0.50 - 0.125 = +0.375 marks."
         ],
         "commonMistake": "Failing to guess when down to a 50-50 choice.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["probability", "guessing"]},

        {"id": f"{lid}-p04", "module": mod, "topic": "zero-penalty-rate", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the optimal percentage of questions you should attempt when an assessment has zero negative marking penalty?",
         "answer": 100.0, "check": "float(100)", "unit": "%", "tolerance": 0.0,
         "hint": "Never leave a blank if there is no penalty.",
         "solutionSteps": [
             "Without negative marking, any random guess has non-negative expected value (>= +0.25).",
             "Leaving blanks when penalty is zero throws away free marks."
         ],
         "commonMistake": "Leaving unanswered questions due to lack of time.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["strategy", "rules"]},

        {"id": f"{lid}-p05", "module": mod, "topic": "two-pass-allocation", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "In the Two-Pass assessment strategy, what should be the primary objective of Pass 1?",
         "options": [
             "Securing all low-hanging fruit and direct conceptual/formula questions across the entire test within 60-65% of the total time",
             "Solving the 5 hardest quantitative questions first to get them out of the way",
             "Writing down every question prompt on scratch paper",
             "Checking the code of the assessment webpage"
         ],
         "correctIndex": 0, "hint": "Pass 1 is for securing easy marks quickly.",
         "solutionSteps": [
             "Pass 1 locks in high-accuracy easy and medium questions across all sections.",
             "This prevents running out of time on easy questions at the end of the test."
         ],
         "commonMistake": "Getting stuck on hard questions during the first pass.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["two-pass", "triage"]},

        {"id": f"{lid}-p06", "module": mod, "topic": "scratch-paper-quadrants", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is dividing physical scratch paper into numbered quadrants recommended during analytical OAs?",
         "options": [
             "It enables quick verification of intermediate calculations when returning to marked questions in Pass 2 without restarting from scratch",
             "It makes the paper look prettier for webcam proctoring",
             "It improves the candidate's typing speed",
             "It is required by Indian corporate law"
         ],
         "correctIndex": 0, "hint": "Numbered quadrants preserve intermediate work for Pass 2 review.",
         "solutionSteps": [
             "Disorganized scratch notes force you to re-solve marked questions from scratch.",
             "Structured quadrants save 30-45 seconds on every reviewed question."
         ],
         "commonMistake": "Scribbling math all over the page without question numbers.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["logistics", "scratch-paper"]},

        {"id": f"{lid}-p07", "module": mod, "topic": "di-set-reading", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "When approaching a 3-question Data Interpretation set, how many seconds should you invest upfront reading axes, column units, and footnotes before looking at the first question?",
         "answer": 30.0, "check": "float(30)", "unit": "seconds", "tolerance": 10.0,
         "hint": "Invest 25-30 seconds upfront.",
         "solutionSteps": [
             "A clean 30-second investment to understand units (e.g. ₹ cr vs thousands) prevents misinterpretation.",
             "This setup amortizes across all 3 questions in the set."
         ],
         "commonMistake": "Immediately reading question 1 without checking table units.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["di", "strategy"]},

        {"id": f"{lid}-p08", "module": mod, "topic": "section-order-strength", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "If an assessment allows free navigation across sections, which section should a candidate attempt first?",
         "options": [
             "Their highest-accuracy, high-confidence domain (e.g., Financial Accounting or Excel) to build momentum and bank rapid marks",
             "Their weakest section to suffer early",
             "Always the quantitative section regardless of skill",
             "The longest reading comprehension passage"
         ],
         "correctIndex": 0, "hint": "Starting with your strongest domain builds confidence and banks easy marks.",
         "solutionSteps": [
             "Starting with your strongest section generates early momentum and psychological calm.",
             "Banking fast marks creates a time buffer for more difficult sections later."
         ],
         "commonMistake": "Starting with an intimidating, time-consuming weak area.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["section-order", "psychology"]},

        {"id": f"{lid}-p09", "module": mod, "topic": "calculator-mental-math", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "When an on-screen calculator is provided in an online assessment, when should you use it?",
         "options": [
             "Only for complex division, multi-year compounding, and 3+ digit multiplications, while using mental math for simple additions and ratio scaling",
             "For every single arithmetic operation including 5 + 7",
             "Never, because calculators are forbidden in consulting",
             "Only to check if 100 divided by 10 is 10"
         ],
         "correctIndex": 0, "hint": "Reserve on-screen calculator for high-friction arithmetic.",
         "solutionSteps": [
             "Clicking an on-screen calculator mouse interface adds 5-10 seconds per calculation.",
             "Use mental shortcuts for simple operations and save the calculator for intricate decimals."
         ],
         "commonMistake": "Mouse-clicking through simple two-digit additions.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["calculator", "speed"]},

        {"id": f"{lid}-p10", "module": mod, "topic": "palette-color-awareness", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the danger of marking too many questions (e.g., 20 out of 45) 'Mark for Review' on the palette?",
         "options": [
             "It destroys triage clarity; you cannot effectively prioritize which questions to tackle during the 10-minute return pass",
             "It automatically fails the assessment",
             "The proctor receives an alarm",
             "The test platform crashes"
         ],
         "correctIndex": 0, "hint": "Marking too many questions makes it impossible to prioritize the return pass.",
         "solutionSteps": [
             "Selective flagging (target 5-8 questions) ensures you focus on genuinely close problems in Pass 2.",
             "Marking half the test creates cognitive overwhelm during the final minutes."
         ],
         "commonMistake": "Flagging every question you feel slightly unsure about.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["palette", "review"]},

        {"id": f"{lid}-p11", "module": mod, "topic": "time-per-mark-calc", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "If an assessment has 50 questions in 75 minutes, what is the allocated time per question in seconds?",
         "answer": 90.0, "check": "float(75 * 60 / 50)", "unit": "seconds", "tolerance": 0.0,
         "hint": "(75 * 60) / 50.",
         "solutionSteps": [
             "Total seconds = 75 * 60 = 4,500 seconds.",
             "Time per question = 4,500 / 50 = 90 seconds."
         ],
         "commonMistake": "Calculating minutes divided by questions and misplacing decimal seconds.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["time-budget", "math"]},

        {"id": f"{lid}-p12", "module": mod, "topic": "proctoring-environmental", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Which of the following actions during an AI-proctored OA will most likely trigger an automated behavioral flag?",
         "options": [
             "Looking away from the screen repeatedly toward a second monitor or mobile phone",
             "Drinking water from a transparent glass",
             "Blinking your eyes normally",
             "Breathing deeply"
         ],
         "correctIndex": 0, "hint": "Gaze tracking algorithms flag sustained off-screen eye movements.",
         "solutionSteps": [
             "AI proctoring engines track eye pupil position, background audio, and window tab focus.",
             "Keep your gaze centered on the screen and do not switch browser tabs."
         ],
         "commonMistake": "Looking down at a phone on your lap.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["proctoring", "compliance"]},

        {"id": f"{lid}-p13", "module": mod, "topic": "net-score-simulation", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "A candidate attempts 40 questions in a test with +1 for correct and -0.25 for wrong. If they get 32 correct and 8 wrong, what is their net score?",
         "answer": 30.0, "check": "float(32 - 8 * 0.25)", "unit": "marks", "tolerance": 0.0,
         "hint": "32 - 8 * 0.25.",
         "solutionSteps": [
             "Gross score = 32 marks.",
             "Penalty = 8 * 0.25 = 2.0 marks.",
             "Net score = 32 - 2 = 30.0 marks."
         ],
         "commonMistake": "Forgetting to subtract negative marking penalty.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["scoring", "arithmetic"]},

        {"id": f"{lid}-p14", "module": mod, "topic": "last-minute-sweep", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "In the final 90 seconds of a test with zero negative marking, what should you do if 5 questions remain blank?",
         "options": [
             "Quickly click a consistent option (e.g., Option B or C) for all 5 blank questions before time expires",
             "Leave them blank to be polite",
             "Stare at question 41 and try to solve it fully",
             "Close the browser tab immediately"
         ],
         "correctIndex": 0, "hint": "In zero-penalty tests, never leave blanks.",
         "solutionSteps": [
             "Zero negative penalty means leaving blanks costs expected marks.",
             "A rapid sweep with a consistent choice yields approximately 25% accuracy for free."
         ],
         "commonMistake": "Letting the timer expire with unattempted questions.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["guessing", "endgame"]},

        {"id": f"{lid}-p15", "module": mod, "topic": "pacing-drift-check", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "In a 60-minute, 45-question test, at the 30-minute mark you have answered 15 questions. How many questions behind optimal pace are you?",
         "answer": 7.5, "check": "float(45 * 0.5 - 15)", "unit": "questions", "tolerance": 0.5,
         "hint": "At half-time (30 min), you should have completed 45 / 2 = 22.5 questions.",
         "solutionSteps": [
             "Target at 30 minutes = 45 * (30/60) = 22.5 questions.",
             "Actual completed = 15 questions.",
             "Deficit = 22.5 - 15 = 7.5 questions."
         ],
         "commonMistake": "Not monitoring intermediate milestones at 15, 30, and 45 minutes.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["pacing", "diagnostics"]}
    ]

    quiz_qs = [
        {"id": f"{lid}-q01", "module": mod, "topic": "ev-blind-guessing", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "Under a -0.25 penalty in a 4-choice question, what is the mathematical expected value of a purely random blind guess?",
         "answer": 0.0625, "check": "float(0.25 * 1 - 0.75 * 0.25)", "unit": "marks", "tolerance": 0.01,
         "hint": "0.25 * 1 - 0.75 * 0.25.",
         "solutionSteps": [
             "Probability of right answer = 0.25; wrong = 0.75.",
             "EV = 0.25(1) - 0.75(0.25) = 0.25 - 0.1875 = +0.0625 marks."
         ],
         "commonMistake": "Assuming blind guessing under -0.25 is strongly negative.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["probability", "guessing"]},

        {"id": f"{lid}-q02", "module": mod, "topic": "triage-priority", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is solving an easy 15-second accounting question better than solving an intricate 4-minute quantitative puzzle?",
         "options": [
             "Both questions yield the exact same 1 mark, but the accounting question takes 1/16th the time, maximizing score per minute",
             "Accounting questions carry hidden bonus points",
             "Consulting firms don't care about quantitative skills",
             "Quantitative questions are scored lower by the computer"
         ],
         "correctIndex": 0, "hint": "Difficulty is not weighted in standard OAs.",
         "solutionSteps": [
             "All questions carry equal marks in standard assessments.",
             "Maximizing marks per minute requires clearing all low-friction items first."
         ],
         "commonMistake": "Equating question difficulty with point value.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["triage", "efficiency"]},

        {"id": f"{lid}-q03", "module": mod, "topic": "two-pass-pass2-allocation", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "In a 60-minute test, approximately how many minutes should be reserved for Pass 2 (revisiting flagged questions)?",
         "answer": 20.0, "check": "float(20)", "unit": "minutes", "tolerance": 5.0,
         "hint": "Roughly 30% to 35% of total time (18-22 minutes).",
         "solutionSteps": [
             "Pass 1 takes approximately 65% of time (around 40 minutes).",
             "Pass 2 takes the remaining 35% of time (around 20 minutes) for marked questions."
         ],
         "commonMistake": "Spending 58 minutes on Pass 1 leaving zero time for return review.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["two-pass", "time-budget"]},

        {"id": f"{lid}-q04", "module": mod, "topic": "skip-criterion", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the primary psychological cue that you should immediately skip a question?",
         "options": [
             "After reading the prompt twice (60 seconds), you still do not have a clear formula, equation, or elimination path",
             "The question mentions numbers larger than 100",
             "You feel tired",
             "The question contains the word 'percentage'"
         ],
         "correctIndex": 0, "hint": "No clear mental model after 60 seconds is the trigger to skip.",
         "solutionSteps": [
             "If the problem structure is unclear after 60 seconds, cognitive friction is high.",
             "Flag for review and move on immediately."
         ],
         "commonMistake": "Rereading the question five times hoping for inspiration.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["skip-rule", "psychology"]},

        {"id": f"{lid}-q05", "module": mod, "topic": "blank-question-penalty", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "In standard Indian campus placements and analytics assessments, what is the score penalty for leaving a question unattempted?",
         "answer": 0.0, "check": "float(0)", "unit": "marks", "tolerance": 0.0,
         "hint": "Leaving a question blank incurs zero points.",
         "solutionSteps": [
             "Unattempted questions receive 0 marks (no positive mark, no negative deduction).",
             "Negative marks only apply to incorrect attempts."
         ],
         "commonMistake": "Thinking leaving a question blank subtracts marks.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["scoring", "basics"]},

        {"id": f"{lid}-q06", "module": mod, "topic": "screen-reconnaissance", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What should you check during the initial 2-minute scan before clicking Start?",
         "options": [
             "Total number of questions, total time, negative marking rules, sectional timers, and whether backward navigation is allowed",
             "The color of the website header",
             "The LinkedIn profiles of the software creators",
             "Your personal social media notifications"
         ],
         "correctIndex": 0, "hint": "Check assessment constraints: time, marking scheme, and navigation rules.",
         "solutionSteps": [
             "Knowing whether you can navigate backward determines if Two-Pass strategy is possible.",
             "Understanding negative marking dictates your guessing threshold."
         ],
         "commonMistake": "Rushing into Q1 without knowing if sectional timers exist.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["reconnaissance", "strategy"]},

        {"id": f"{lid}-q07", "module": mod, "topic": "break-even-p-calc", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "If a test penalizes incorrect answers by -0.50 marks (with +1.0 for correct), what minimum probability of being correct is required for a guess to break even?",
         "answer": 33.33, "check": "round(0.50 / 1.50 * 100, 2)", "unit": "%", "tolerance": 0.5,
         "hint": "p * 1 - (1-p) * 0.50 = 0 -> 1.5p = 0.5 -> p = 1/3.",
         "solutionSteps": [
             "EV = p(1) - (1-p)(0.50) = 0.",
             "p + 0.5p = 0.50 => 1.5p = 0.50 => p = 1/3 ≈ 33.33%."
         ],
         "commonMistake": "Guessing blindly when the penalty is -0.50 (where EV of blind guess is -0.125).",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["probability", "break-even"]},

        {"id": f"{lid}-q08", "module": mod, "topic": "flagged-count-target", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the recommended maximum number of flagged questions in a 45-question assessment to maintain high return-pass focus?",
         "answer": 8.0, "check": "float(8)", "unit": "questions", "tolerance": 2.0,
         "hint": "Around 6 to 8 questions.",
         "solutionSteps": [
             "Limiting flags to 6-8 questions ensures you revisit only high-probability near-solves.",
             "Flagging 15-20 questions dilutes attention and leads to panic."
         ],
         "commonMistake": "Flagging almost every question on the test.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["palette", "triage"]},

        {"id": f"{lid}-q09", "module": mod, "topic": "pen-paper-setup", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "How many sheets of clean scratch paper should be laid out on your desk before starting a quantitative assessment?",
         "options": [
             "3 to 4 fresh A4 blank sheets with two tested, working pens",
             "Zero sheets to prove you do mental math",
             "A single sticky note",
             "A 500-page bound textbook"
         ],
         "correctIndex": 0, "hint": "Have 3-4 blank sheets and two working pens ready.",
         "solutionSteps": [
             "Running out of scratch paper mid-test causes severe panic.",
             "Testing two pens beforehand guarantees zero disruption if one runs out of ink."
         ],
         "commonMistake": "Starting an assessment without paper or with a dried-out pen.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["logistics", "setup"]},

        {"id": f"{lid}-q10", "module": mod, "topic": "speed-math-usage", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "When options are widely spaced (e.g., A: 12%, B: 24%, C: 48%, D: 75%), which technique should be used?",
         "options": [
             "Rapid approximation and order-of-magnitude rounding to pick the answer in under 15 seconds without exact long division",
             "Calculating to 6 decimal places on scratch paper",
             "Skipping the question entirely",
             "Writing a Python script during the test"
         ],
         "correctIndex": 0, "hint": "Widely spaced options invite aggressive rounding and estimation.",
         "solutionSteps": [
             "When option spreads exceed 15-20%, exact arithmetic is a waste of time.",
             "Round numbers aggressively to eliminate distractors within seconds."
         ],
         "commonMistake": "Doing exact decimal arithmetic when options are 20 percentage points apart.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["approximation", "speed-math"]}
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "skip-rule", "deck": "concept", "priority": "P0", "front": "What is the 90-second skip rule?", "back": "If you don't have a clear formula or setup within 60-90s, flag and skip immediately; all questions carry equal marks."},
        {"id": f"{lid}-f02", "topic": "two-pass-method", "deck": "concept", "priority": "P0", "front": "What is the Two-Pass Method in OAs?", "back": "Pass 1: Sweep for low-hanging fruit in first 65% of time. Pass 2: Revisit 6-8 flagged multi-step items with remaining 35%."},
        {"id": f"{lid}-f03", "topic": "guessing-ev-formula", "deck": "formula", "priority": "P0", "front": "What is the Expected Value formula for guessing?", "back": "EV = p*(+1) - (1-p)*w, where p is probability of correct answer and w is penalty weight."},
        {"id": f"{lid}-f04", "topic": "guessing-1-eliminated", "deck": "concept", "priority": "P0", "front": "When should you guess with -0.25 penalty?", "back": "Always guess if you can eliminate at least 1 option: EV = (1/3)*1 - (2/3)*0.25 = +0.167 > 0."},
        {"id": f"{lid}-f05", "topic": "zero-penalty-rule", "deck": "concept", "priority": "P0", "front": "What is the golden rule for zero negative marking tests?", "back": "100% attempt rate; never leave a blank question when time expires."},
        {"id": f"{lid}-f06", "topic": "scratch-paper-quadrants", "deck": "concept", "priority": "P0", "front": "Why divide scratch paper into numbered quadrants?", "back": "Preserves intermediate math so returning in Pass 2 doesn't require restarting calculations from scratch."},
        {"id": f"{lid}-f07", "topic": "di-set-reading-rule", "deck": "concept", "priority": "P0", "front": "How much time should you spend understanding a DI chart before answering Q1?", "back": "Invest 25-30 seconds verifying title, axes, column units (e.g. ₹ cr vs thousands), and footnotes."},
        {"id": f"{lid}-f08", "topic": "palette-discipline", "deck": "concept", "priority": "P0", "front": "What is disciplined question palette flagging?", "back": "Flag only 5 to 8 high-probability questions where you know the method but need extra calculation time."},
        {"id": f"{lid}-f09", "topic": "section-order-triage", "deck": "concept", "priority": "P0", "front": "Which section should you start with if navigation is open?", "back": "Your highest-accuracy, high-confidence domain to bank rapid marks and build psychological momentum."},
        {"id": f"{lid}-f10", "topic": "initial-scan-checklist", "deck": "concept", "priority": "P0", "front": "What do you check in the first 2 minutes of an OA?", "back": "Total questions, total duration, negative marking penalty, sectional timers, and backward navigation permissions."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P0",
            "question": "How do you approach an analytical test or problem set when the exact format, topics, and scoring weights are unknown beforehand?",
            "whatInterviewerIsTesting": "Structured decision-making under ambiguity, resource triage, and self-regulation.",
            "modelAnswer": "I handle unknown formats through a structured three-step protocol: First, Initial Reconnaissance: I spend the first 2 minutes checking test constraints—total question count, duration, sectional timers, and negative marking penalties. Second, The Two-Pass Execution: In Pass 1, I adhere to a strict 90-second skip rule, sweeping through the entire assessment to lock in all low-hanging fruit and direct conceptual questions in accounting, Excel, and straightforward arithmetic. I flag at most 6 to 8 questions where I know the method but need multi-step arithmetic. Third, Disciplined Endgame: In Pass 2, I allocate my remaining 20 minutes to flagged items. Under negative marking, I only guess if I can eliminate at least one distractor choice where expected value is positive; under zero penalty, I ensure 100% completion before the clock expires. This disciplined triage prevents getting stuck in ego traps on hard puzzles and maximizes total score per unit of time.",
            "followUps": [
                {"q": "How does this apply to live consulting projects at Preferred Square?", "a": "Client due diligence sprints face strict deadlines and ambiguous data; prioritizing high-impact workstreams and eliminating analytical bottlenecks first mirrors this exact test triage framework."}
            ],
            "commonMistakes": ["Admitting to getting stuck on hard problems or showing a lack of awareness regarding negative marking."]
        },
        {
            "id": f"{lid}-i02", "category": "technical", "priority": "P0",
            "question": "Suppose you are in an assessment with 10 minutes remaining and 15 questions unattempted. How do you triage your remaining time?",
            "whatInterviewerIsTesting": "Composure under severe time pressure and mathematical prioritization.",
            "modelAnswer": "With 10 minutes and 15 questions left, attempting all 15 sequentially guarantees failure. I immediately triage: First, I scan the question palette to identify question types, immediately picking out rapid 20-second conceptual items—such as Excel formula definitions, 3-statement accounting linkages, and verbal sentence corrections. Second, I bypass complex Data Interpretation tables or multi-stage probability puzzles that require heavy reading. Third, for the remaining quantitative problems, I use aggressive approximation against the multiple-choice options rather than exact arithmetic. Finally, in the last 45 seconds, if there is no negative marking, I sweep through any remaining blanks with a consistent elimination guess. This approach typically salvages 8 to 10 accurate marks out of 15 rather than rushing through 4 and guessing blindly on 11.",
            "followUps": [
                {"q": "What if the test has a heavy -0.50 negative marking penalty?", "a": "I strictly avoid blind guessing; I answer only the questions I can solve or where I have eliminated at least 2 options, preserving banked marks."}
            ],
            "commonMistakes": ["Panicking and attempting to solve complex calculation questions in order."]
        },
        {
            "id": f"{lid}-i03", "category": "fit", "priority": "P0",
            "question": "Tell me about a time when you realized your approach to a test or project was failing midway through. What pivot did you execute?",
            "whatInterviewerIsTesting": "Intellectual honesty, adaptability, and decisive mid-flight correction.",
            "modelAnswer": "During an econometric modeling contest in university, our team had 4 hours to forecast logistics demand. In the first 90 minutes, I attempted to build an elaborate non-linear multi-variate neural network, but the training script was encountering memory errors and convergence failures. At the 2-hour halfway mark, I realized our pacing had drifted dangerously and we had zero working deliverables. Rather than falling for the sunk-cost fallacy, I called an immediate 3-minute pivot huddle: we shelved the complex neural net, reverted to an interpretable Ridge-regularized linear regression in Python with engineered rolling features, and had a working model validated in 40 minutes. We spent the final hour stress-testing sensitivity and polishing our executive slides. We placed 3rd overall, and the judges highlighted our clean error diagnostics. I learned that recognizing when an approach is stalling and executing a decisive pivot is far superior to stubbornly riding a sinking ship.",
            "followUps": [
                {"q": "How do you recognize when to pivot during an analytical task?", "a": "I establish predetermined time gates: if an analytical pathway hasn't yielded verifiable directional output within 30% of the allocated timeframe, it triggers an automatic review and pivot."}
            ],
            "commonMistakes": ["Blaming teammates or claiming to have never experienced an analytical failure."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

# =============================================================================
# 2. m12-mock-analysis-method (P0)
# =============================================================================
def build_m12_mock_analysis_method():
    lid = "m12-mock-analysis-method"
    mod = "m12"

    mdx = '''---
id: m12-mock-analysis-method
module: m12
title: "Mock Analysis: Topic, Time, Accuracy & What to Skip"
priority: P0
estMinutes: 25
prerequisites: [m12-oa-strategy]
days: [9]
jd: "Implement post-mock diagnostic routines: three-lens error categorization, skip list generation, and Error Notebook systems"
summary: "Systematic post-assessment diagnostic framework: evaluating accuracy by topic, time per question, and error taxonomy (concept gaps, careless calculation errors, and time-out traps). How to build an actionable skip list and prevent repeated failure modes."
---

## TL;DR

<TLDR>

- **Taking Mocks Without Analysis is Worthless:** Taking 10 mocks without deep post-test diagnosis merely cements bad habits. The real learning happens in the **60-minute post-mock diagnostic debrief**.
- **The Three Diagnostic Lenses:**
  1. **Accuracy by Topic:** Quantify percentage correct in Quant, DI, Accounting, Excel, and Reasoning.
  2. **Time per Question:** Flag questions where you spent $>100$ seconds regardless of whether you got them right or wrong.
  3. **The 3-Way Error Classification:**
     - **Type A (Conceptual Gap):** You didn't know the formula or theory (Fix: Relearn topic).
     - **Type B (Careless/Execution Error):** You knew the method but made an arithmetic, unit, or misreading slip (Fix: Slow down setup, box intermediate numbers).
     - **Type C (Time-Out / Ego Trap):** You spent 3+ minutes and got it wrong or ran out of time downstream (Fix: Add to Skip List).
- **The Skip List vs Bank List:** Maintain a binary operational list:
  - **Bank List:** High-accuracy, fast topics to attack immediately (e.g., 3-Statement linkages, Excel shortcuts, linear series).
  - **Skip List:** High-friction, low-accuracy topics to skip on sight in Pass 1 (e.g., 4-circle Venn diagrams, multi-stage compound interest, intricate seating puzzles).
- **The Error Notebook:** Record the exact question, your mistake, the underlying root cause, and the 1-sentence prevention rule.

</TLDR>

## Learning objectives

- Conduct structured post-mock performance debriefs across three analytical lenses.
- Classify assessment mistakes into Type A (Concept), Type B (Execution), and Type C (Time-out).
- Build and maintain personalized Bank Lists and Skip Lists.
- Formulate enforceable 1-sentence behavioral rules for subsequent mock assessments.
- Calculate topic-wise score leverage to optimize remaining preparation hours.

## Why this matters at PS

At Preferred Square Analytics, every financial model, valuation pitch deck, and due diligence report undergoes rigorous peer review. An analyst who makes the same modeling error twice loses client credibility. Maintaining an **Error Notebook** and practicing root-cause failure analysis builds the institutional discipline required to produce zero-defect client deliverables from day one.

## L0 Intuition

Imagine you are a professional tennis player reviewing match footage. Do you simply check the final score (Win/Loss), or do you analyze first-serve percentage, unforced backhand errors, and breakpoint conversion rates? 

In test preparation, raw score is merely an output metric; **error taxonomy is the input leverage**. If 8 of your 10 lost marks come from rushing calculations on questions you actually knew how to solve, studying more advanced formulas will not raise your score—fixing your calculation pace and scratch paper habits will.

## L1 Mechanics

### 1. The Three Diagnostic Lenses

$$\\begin{array}{llll}
\\hline
\\textbf{Lens} & \\textbf{Metric Tracked} & \\textbf{Diagnostic Threshold} & \\textbf{Prescribed Action} \\\\
\\hline
\\text{1. Topic Accuracy} & \\text{Accuracy } \\% & < 70\\% \\text{ in domain} & \\text{Revisit core concept module} \\\\
\\text{2. Time Allocation} & \\text{Seconds / Q} & > 100\\text{ s (or } < 20\\text{ s rush)} & \\text{Apply strict 90s cutoff} \\\\
\\text{3. Error Type} & \\text{Error Distribution} & > 40\\% \\text{ Type B (Careless)} & \\text{Implement scratch quadrant rule} \\\\
\\hline
\\end{array}$$

### 2. The 3-Way Error Classification Taxonomy

1. **Type A: Conceptual Gap**
   - *Symptom:* "I have never seen this formula" or "I don't know how deferred tax assets unwind."
   - *Remedy:* Add flashcards, review relevant module (M1/M2/M5), and re-solve 5 practice problems.
2. **Type B: Careless / Execution Error**
   - *Symptom:* "I added instead of subtracted", "I missed the ₹ crore vs thousand unit", or "I picked option C when I solved for B."
   - *Remedy:* Circle units in the prompt; write out final answer explicitly before clicking.
3. **Type C: Time-Out / Ego Trap**
   - *Symptom:* Spent 180 seconds battling a puzzle, got it wrong, and missed 2 easy questions at the end.
   - *Remedy:* Add problem archetype to **The Skip List**.

### 3. The Error Notebook Schema

$$\\begin{array}{|c|c|c|c|c|}
\\hline
\\textbf{Mock \\#} & \\textbf{Topic / Q ID} & \\textbf{Error Type} & \\textbf{Root Cause} & \\textbf{Enforceable Prevention Rule} \\\\
\\hline
\\text{Mock 1} & \\text{m5-si-ci-p12} & \\text{Type B} & \\text{Used annual rate for semi-annual} & \\text{Circle compounding frequency first} \\\\
\\text{Mock 1} & \\text{m1-cfs-q04} & \\text{Type A} & \\text{Forgot capex in CFO vs CFI} & \\text{Capex is always CFI; review M1 cash flows} \\\\
\\text{Mock 1} & \\text{m6-puzzles-p08} & \\text{Type C} & \\text{Sunk 4 min into circular table} & \\text{Skip any 8-person circular puzzle in Pass 1} \\\\
\\hline
\\end{array}$$

## L2 Worked examples

<WorkedExample
  title="Example 1: Mock Diagnostic Score Breakdown"
  time="3 min"
  difficulty="medium"
>

A candidate scores 28/45 on a 60-minute mock. Post-test audit reveals:
- 10 questions wrong due to Careless Slips (Type B)
- 4 questions wrong due to Unknown Concepts (Type A)
- 3 questions unattempted due to running out of time after sinking 5 minutes into a single puzzle (Type C)

If the candidate eliminates 70% of careless slips and skips the 5-minute puzzle to answer the 3 unattempted questions with 66.7% accuracy, what would their new score be?

$$\\Delta_{\\text{Careless}} = 10 \\times 0.70 = 7.0$$
$$\\Delta_{\\text{Time}} = 3 \\times 0.6667 = 2.0$$
$$\\text{New Score} = 28 + 7.0 + 2.0 = 37.0$$

<Result expr="28 + 7 + 2" value={37} />

</WorkedExample>

<WorkedExample
  title="Example 2: Time Waste Efficiency Metric"
  time="3 min"
  difficulty="medium"
>

Candidate D spends 220 seconds on a complex question and gets it right (+1 mark). In the rest of the test, their average time per correct question is 65 seconds. How many additional correct answers could Candidate D have mathematically secured with those 220 seconds if deployed at their average pace?

$$\\text{Potential answers} = \\frac{220}{65} \\approx 3.38$$
$$\\text{Opportunity cost} = 3.38 - 1.0 = 2.38 \\text{ marks lost}$$

<Result expr="round(220 / 65 - 1, 2)" value={2.38} />

</WorkedExample>

<WorkedExample
  title="Example 3: Error Taxonomy Distribution"
  time="3 min"
  difficulty="medium"
>

In a 45-question test, an analyst gets 15 questions wrong: 3 are Type A, 9 are Type B, and 3 are Type C. What percentage of total errors represent operational carelessness (Type B)?

$$\\% \\text{ Type B} = \\frac{9}{15} \\times 100 = 60.0\\%$$

<Result expr="round(9 / 15 * 100, 1)" value={60.0} />

</WorkedExample>

<WorkedExample
  title="Example 4: Topic-Wise Accuracy Weighting"
  time="3 min"
  difficulty="medium"
>

An assessment consists of three sections: Quant (20 Qs, 65% accuracy), Accounting (15 Qs, 80% accuracy), and Verbal (10 Qs, 90% accuracy). What is the candidate's overall assessment accuracy percentage?

$$\\text{Correct} = 20(0.65) + 15(0.80) + 10(0.90) = 13 + 12 + 9 = 34$$
$$\\text{Accuracy} = \\frac{34}{45} \\times 100 \\approx 75.56\\%$$

<Result expr="round((20 * 0.65 + 15 * 0.80 + 10 * 0.90) / 45 * 100, 2)" value={75.56} />

</WorkedExample>

<WorkedExample
  title="Example 5: Return on Prep Investment"
  time="3 min"
  difficulty="medium"
>

An analyst has 10 hours of remaining preparation before the live OA. Domain X (Quant) currently yields 50% accuracy on 15 questions, and 6 hours of drill will lift it to 75%. Domain Y (Accounting) yields 80% accuracy on 15 questions, and 4 hours of drill will lift it to 90%. What is the total expected score increase from this 10-hour study plan?

$$\\Delta \\text{ Quant} = 15 \\times (0.75 - 0.50) = 15 \\times 0.25 = 3.75$$
$$\\Delta \\text{ Accounting} = 15 \\times (0.90 - 0.80) = 15 \\times 0.10 = 1.50$$
$$\\text{Total Gain} = 3.75 + 1.50 = 5.25 \\text{ marks}$$

<Result expr="round(15 * 0.25 + 15 * 0.10, 2)" value={5.25} />

</WorkedExample>
## Common mistakes

| Mistake | Why it happens | Better practice |
| :--- | :--- | :--- |
| **Score-Only Review** | "I got 32/45, that's okay, on to the next mock." | Spend at least 60 minutes analyzing why every mistake occurred. |
| **Ignoring Correct but Slow Questions** | "I got it right, so no problem!" (spent 210s). | Any correct question taking $>120$s was a tactical failure. Analyze alternative shortcuts. |
| **No Written Error Log** | Believing you will remember mistakes without documenting them. | Maintain a written Error Notebook with 1-sentence enforceable rules. |
| **Drilling Only Strengths** | Practicing Excel shortcuts because it feels good rather than fixing probability gaps. | Use mock diagnostic data to target the highest score-delta domains. |

## Practice questions

<PracticeSet lesson="m12-mock-analysis-method" />

## Mini quiz

<MiniQuiz lesson="m12-mock-analysis-method" />

## L3 Interview angle

<InterviewAngle lesson="m12-mock-analysis-method" />

In executive interviews at Preferred Square, partners frequently test your self-audit capabilities:
- *"Tell me about a project or model that failed—how did you diagnose what went wrong?"*
- *"When you produce an error in a financial analysis, what systematic checks do you implement to ensure it never happens again?"*

Demonstrate your **root-cause mindset**: explaining the difference between systemic conceptual flaws and execution slips, and presenting your personal quality-assurance checklists.

## Further reading

<FurtherReading items={[
  { link: "case-interview-vc", note: "Case interview and behavioral execution guides." },
  { link: "case-interview-vc", note: "Case interview and behavioral execution guides." }
]} />
'''

    practice_qs = [
        {"id": f"{lid}-p01", "module": mod, "topic": "error-type-definition", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What defines a Type B error in the post-mock diagnostic framework?",
         "options": [
             "A careless execution or calculation error on a question where the candidate understood the underlying concept perfectly",
             "A total conceptual lack of knowledge regarding the formula",
             "A software crash caused by the web browser",
             "A question written incorrectly by the test administrator"
         ],
         "correctIndex": 0, "hint": "Type B is a careless slip on known material.",
         "solutionSteps": [
             "Type B errors stem from rushing, misreading units, or simple arithmetic slips.",
             "They represent the fastest marks to recover through better execution discipline."
         ],
         "commonMistake": "Conflating careless calculation slips with conceptual gaps.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["error-taxonomy", "diagnostics"]},

        {"id": f"{lid}-p02", "module": mod, "topic": "diagnostic-debrief-time", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "For a 60-minute mock assessment, what is the minimum recommended time in minutes you should spend reviewing and analyzing errors?",
         "answer": 60.0, "check": "float(60)", "unit": "minutes", "tolerance": 10.0,
         "hint": "Spend at least as much time reviewing as taking the test (60 minutes).",
         "solutionSteps": [
             "Taking mocks without debriefing merely reinforces existing mistakes.",
             "A 1:1 ratio between testing time and review time guarantees meaningful learning."
         ],
         "commonMistake": "Glancing at the final score for 2 minutes and moving on.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["review", "pacing"]},

        {"id": f"{lid}-p03", "module": mod, "topic": "type-a-remedy", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the appropriate corrective action when a mock diagnostic reveals a Type A (Conceptual Gap) error?",
         "options": [
             "Return to the underlying module notes, understand the derivation, create flashcards, and drill 5 practice questions",
             "Skip the topic forever and hope it never appears on the live test",
             "Take another mock immediately",
             "Blame the test platform"
         ],
         "correctIndex": 0, "hint": "Conceptual gaps require targeted relearning and flashcard reinforcement.",
         "solutionSteps": [
             "Type A errors indicate missing domain knowledge.",
             "Relearning the concept and reinforcing with targeted drills fixes the root cause."
         ],
         "commonMistake": "Ignoring conceptual gaps and taking more mocks without learning the theory.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["type-a", "learning"]},

        {"id": f"{lid}-p04", "module": mod, "topic": "skip-list-criteria", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "Which type of problem archetype belongs on your personal 'Skip List' during Pass 1?",
         "options": [
             "High-friction, multi-condition puzzles (e.g., complex circular seating arrangements or 4-set Venn diagrams) with historically low personal accuracy",
             "Direct 1-step percentage calculations",
             "Questions covering topics you scored 100% on previously",
             "The first question of every section"
         ],
         "correctIndex": 0, "hint": "Skip List holds high-friction, low-accuracy archetypes.",
         "solutionSteps": [
             "Skip List questions consume excessive time and have high failure rates.",
             "Bypassing them in Pass 1 protects your time for high-accuracy items."
         ],
         "commonMistake": "Attempting time-sink puzzles because they look intellectually stimulating.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["skip-list", "triage"]},

        {"id": f"{lid}-p05", "module": mod, "topic": "slow-correct-danger", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "Why is getting a question correct after spending 240 seconds classified as a tactical failure in a 60-minute, 45-question test?",
         "options": [
             "The 240 seconds consumed represents the budget for 3 questions, meaning you forfeited an expected 2+ marks elsewhere to secure 1 mark",
             "The computer penalizes questions that take longer than 60 seconds",
             "The answer does not count if solved slowly",
             "It proves the candidate guessed"
         ],
         "correctIndex": 0, "hint": "Sinking 4 minutes for 1 mark sacrifices marks downstream.",
         "solutionSteps": [
             "With an 80-second average budget, spending 240 seconds starves other questions.",
             "Even if correct, the net opportunity cost in lost downstream marks is negative."
         ],
         "commonMistake": "Celebrating correct answers that consumed excessive time.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["opportunity-cost", "time-analysis"]},

        {"id": f"{lid}-p06", "module": mod, "topic": "enforceable-rule-form", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "Which of the following represents an effective, enforceable rule for an Error Notebook?",
         "options": [
             "'Circle compounding frequency (annual vs semi-annual) and tenure in the question prompt before writing the formula'",
             "'Try to do better next time'",
             "'Be more careful with math'",
             "'Don't make stupid mistakes'"
         ],
         "correctIndex": 0, "hint": "Enforceable rules specify clear physical or procedural actions.",
         "solutionSteps": [
             "Vague aspirations like 'be careful' do not change cognitive behavior.",
             "Concrete procedural rules (like circling units or boxing intermediate steps) prevent slips."
         ],
         "commonMistake": "Writing generic motivational quotes instead of concrete action rules.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["error-notebook", "behavior"]},

        {"id": f"{lid}-p07", "module": mod, "topic": "careless-error-target", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "In a well-calibrated candidate, Type B (Careless) errors should account for no more than what percentage of total incorrect questions?",
         "answer": 20.0, "check": "float(20)", "unit": "%", "tolerance": 5.0,
         "hint": "Target below 20%.",
         "solutionSteps": [
             "If careless slips exceed 20-30%, the candidate is rushing beyond their execution threshold.",
             "Slowing down slightly eliminates careless errors and lifts net score."
         ],
         "commonMistake": "Accepting 60% careless error rates as normal bad luck.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["metrics", "careless-slips"]},

        {"id": f"{lid}-p08", "module": mod, "topic": "accuracy-threshold-green", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the minimum topic accuracy percentage required in a domain (e.g., Accounting or Quant) for it to qualify for your 'Bank List'?",
         "answer": 80.0, "check": "float(80)", "unit": "%", "tolerance": 5.0,
         "hint": "At least 80% accuracy.",
         "solutionSteps": [
             "Bank List topics must deliver reliable marks with minimal cognitive friction.",
             "An 80%+ historical accuracy benchmark qualifies a topic for immediate Pass 1 attack."
         ],
         "commonMistake": "Putting 50%-accuracy topics on the Bank List.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["bank-list", "benchmarks"]},

        {"id": f"{lid}-p09", "module": mod, "topic": "time-delta-calculation", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "In a mock, an analyst spent an average of 140 seconds on 10 quant questions (getting 5 right), and 50 seconds on 10 accounting questions (getting 9 right). How many total seconds were spent on the quant questions?",
         "answer": 1400.0, "check": "float(10 * 140)", "unit": "seconds", "tolerance": 0.0,
         "hint": "10 * 140.",
         "solutionSteps": [
             "Total quant time = 10 questions * 140 seconds = 1,400 seconds (23.3 minutes).",
             "Notice that quant delivered only 5 marks for 1,400 seconds while accounting delivered 9 marks for 500 seconds."
         ],
         "commonMistake": "Failing to notice severe ROI disparities between sections.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["time-audit", "arithmetic"]},

        {"id": f"{lid}-p10", "module": mod, "topic": "error-notebook-review-timing", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "When should you review your Error Notebook to maximize retention and prevent error recurrence?",
         "options": [
             "Immediately before taking any new mock assessment and during the final 24-hour review window",
             "Once a month after all tests are finished",
             "Only after you fail an actual interview",
             "Never, once written it should be archived"
         ],
         "correctIndex": 0, "hint": "Review the Error Notebook immediately prior to testing.",
         "solutionSteps": [
             "Reviewing past errors primes working memory to avoid known cognitive traps.",
             "Pre-test review reinforces procedural rules like checking units and formula signs."
         ],
         "commonMistake": "Writing error logs but never reviewing them before subsequent tests.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["review-cadence", "retention"]},

        {"id": f"{lid}-p11", "module": mod, "topic": "opportunity-cost-gain", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "If an analyst saves 180 seconds by skipping a tough puzzle and uses that time to solve two 90-second questions with 85% accuracy, what is their expected net mark gain (assuming the puzzle had a 20% guess accuracy)?",
         "answer": 1.5, "check": "round(2 * 0.85 - 0.20, 2)", "unit": "marks", "tolerance": 0.05,
         "hint": "Gain = 2 * 0.85 - 0.20.",
         "solutionSteps": [
             "Expected score on two easy questions = 2 * 0.85 = 1.70 marks.",
             "Expected score on tough puzzle = 0.20 marks.",
             "Net gain = 1.70 - 0.20 = 1.50 marks."
         ],
         "commonMistake": "Overestimating the chance of getting a rushed puzzle correct.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["opportunity-cost", "math"]},

        {"id": f"{lid}-p12", "module": mod, "topic": "scratch-audit", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What does auditing your physical scratch paper after a mock assessment reveal?",
         "options": [
             "Whether illegible handwriting, overlapping numbers, or chaotic calculations contributed directly to arithmetic mistakes",
             "Whether the paper is recyclable",
             "The brand of the pencil",
             "How hard you pressed on the desk"
         ],
         "correctIndex": 0, "hint": "Scratch paper audits reveal the physical origins of calculation slips.",
         "solutionSteps": [
             "Chaotic scratch notes cause sign errors, missed decimals, and lost intermediate answers.",
             "Auditing paper habits helps enforce clean quadrant discipline."
         ],
         "commonMistake": "Throwing away scratch paper without checking why arithmetic errors happened.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["scratch-audit", "discipline"]},

        {"id": f"{lid}-p13", "module": mod, "topic": "mock-frequency-plateau", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "Why does taking 3 mocks a day during final preparation often lead to declining scores?",
         "options": [
             "Cognitive fatigue sets in, and zero time is allocated to diagnose root-cause errors or remediate conceptual gaps",
             "The computer platform blocks multiple attempts",
             "Mock questions get harder on subsequent attempts",
             "Preparation requires zero practice"
         ],
         "correctIndex": 0, "hint": "Excessive mocks without analysis induce fatigue and entrench errors.",
         "solutionSteps": [
             "High-frequency testing without analysis burns working memory and entrenches bad habits.",
             "1 high-quality mock per day with 90 minutes of debriefing is vastly superior."
         ],
         "commonMistake": "Treating mock count as a vanity metric while ignoring review quality.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["study-pacing", "fatigue"]},

        {"id": f"{lid}-p14", "module": mod, "topic": "accuracy-leakage-calc", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "A candidate attempts 40 questions and scores 26 marks under +1 / -0.25 scoring. How many questions did they answer incorrectly?",
         "answer": 11.2, "check": "round((40 - 26) / 1.25, 1)", "unit": "questions", "tolerance": 0.5,
         "hint": "Score = C - 0.25*W; C + W = 40 -> 40 - W - 0.25W = 26 -> 1.25W = 14.",
         "solutionSteps": [
             "Let C be correct, W be wrong: C + W = 40.",
             "Score = C - 0.25W = 26 => (40 - W) - 0.25W = 26.",
             "1.25W = 14 => W = 14 / 1.25 = 11.2 questions (approx 11 wrong)."
         ],
         "commonMistake": "Subtracting 26 from 40 directly without accounting for the -0.25 penalty weight.",
         "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["scoring-math", "algebra"]},

        {"id": f"{lid}-p15", "module": mod, "topic": "one-rule-commitment", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is it vital to enter your next mock with exactly ONE primary behavioral rule (e.g., 'Never spend >90s on any puzzle')?",
         "options": [
             "Human working memory under testing stress can reliably enforce only one major behavioral habit shift at a time",
             "Rules are forbidden in corporate assessments",
             "It ensures you fail the exam",
             "Only one question matters"
         ],
         "correctIndex": 0, "hint": "Focusing on one behavioral rule enables real habit change.",
         "solutionSteps": [
             "Trying to remember 10 different tips during a high-stakes test leads to cognitive overload.",
             "Mastering one habit per mock sequentially builds flawless exam execution."
         ],
         "commonMistake": "Trying to fix 12 different habits simultaneously.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["habit-change", "psychology"]}
    ]

    quiz_qs = [
        {"id": f"{lid}-q01", "module": mod, "topic": "type-c-definition", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What characterizes a Type C error in assessment diagnostics?",
         "options": [
             "A time-out or ego-trap error where excessive time spent (>2.5 min) cost marks downstream",
             "A missing software license",
             "An invalid internet connection",
             "A question written in a foreign language"
         ],
         "correctIndex": 0, "hint": "Type C is a time-out / ego trap.",
         "solutionSteps": [
             "Type C errors are strategic failures of self-regulation and time triage.",
             "They occur when you refuse to abandon a question and starve later questions of time."
         ],
         "commonMistake": "Treating spending 4 minutes on a question as a standard error.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["type-c", "diagnostics"]},

        {"id": f"{lid}-q02", "module": mod, "topic": "error-log-columns", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Which of the following is an essential column in a professional Error Notebook?",
         "options": [
             "Enforceable Prevention Rule (concrete physical/procedural action to prevent recurrence)",
             "Candidate's favorite song",
             "Weather on test day",
             "The test proctor's shirt color"
         ],
         "correctIndex": 0, "hint": "Error logs must have concrete, actionable prevention rules.",
         "solutionSteps": [
             "Documenting the mistake without an enforceable action rule fails to change behavior.",
             "The prevention rule specifies the exact procedure for future tests."
         ],
         "commonMistake": "Logging questions without writing an enforceable prevention rule.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["error-log", "structure"]},

        {"id": f"{lid}-q03", "module": mod, "topic": "review-time-allocation", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "If an assessment has 45 questions, how many total questions (correct, incorrect, and unattempted) should be audited during a full post-mock debrief?",
         "answer": 45.0, "check": "float(45)", "unit": "questions", "tolerance": 0.0,
         "hint": "Audit all 45 questions.",
         "solutionSteps": [
             "Auditing only wrong questions misses correct answers that took too long.",
             "Auditing unattempted questions reveals missed easy marks downstream."
         ],
         "commonMistake": "Only reviewing red (incorrect) marks and ignoring slow green (correct) marks.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["audit-scope", "thoroughness"]},

        {"id": f"{lid}-q04", "module": mod, "topic": "bank-list-purpose", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the primary operational role of your 'Bank List' during an OA?",
         "options": [
             "Identifying high-accuracy, fast topics to solve immediately in Pass 1 to build confidence and bank quick marks",
             "Listing the bank account where your salary will be deposited",
             "Memorizing banking stock tickers",
             "Calculating compound interest on mortgages"
         ],
         "correctIndex": 0, "hint": "Bank List items are your immediate high-confidence targets.",
         "solutionSteps": [
             "The Bank List represents your competitive advantage.",
             "Attacking these topics first secures high-accuracy marks early."
         ],
         "commonMistake": "Confusing Bank List with topics that look interesting.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["bank-list", "strategy"]},

        {"id": f"{lid}-q05", "module": mod, "topic": "careless-error-reduction", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "What is the most effective tactical fix for chronic unit-misreading slips (e.g., confusing ₹ Lakh with ₹ Crore)?",
         "options": [
             "Physically circling or underlining the unit in scratch notes before starting arithmetic calculations",
             "Drinking an energy drink",
             "Doing all calculations twice on scratch paper",
             "Staring at the screen with your eyes closed"
         ],
         "correctIndex": 0, "hint": "Physically writing and circling the unit prevents misreading.",
         "solutionSteps": [
             "Writing down the target unit explicitly creates a physical pause.",
             "This simple check eliminates over 80% of unit-scaling errors."
         ],
         "commonMistake": "Rushing into arithmetic without writing down the required unit.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["careless-slips", "units"]},

        {"id": f"{lid}-q06", "module": mod, "topic": "type-distribution-benchmark", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "In a diagnostic debrief of 12 wrong questions, 6 are Type B (Careless), 4 are Type A (Concept), and 2 are Type C (Time-out). What percentage are Type A?",
         "answer": 33.33, "check": "round(4 / 12 * 100, 2)", "unit": "%", "tolerance": 0.5,
         "hint": "4 / 12 * 100.",
         "solutionSteps": [
             "Type A count = 4; total wrong = 12.",
             "Percentage = (4 / 12) * 100 = 33.33%."
         ],
         "commonMistake": "Miscalculating the percentage of conceptual errors.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["error-distribution", "math"]},

        {"id": f"{lid}-q07", "module": mod, "topic": "slow-correct-threshold", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "In an assessment with an 80-second average pace, any question that takes longer than how many seconds should be flagged for time-audit review?",
         "answer": 120.0, "check": "float(120)", "unit": "seconds", "tolerance": 15.0,
         "hint": "Around 120 seconds (1.5x average pace).",
         "solutionSteps": [
             "Questions taking >120s represent significant time drains.",
             "Reviewing them uncovers missed shortcuts and speed-math heuristics."
         ],
         "commonMistake": "Ignoring slow questions because the answer was marked correct.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["time-audit", "threshold"]},

        {"id": f"{lid}-q08", "module": mod, "topic": "skip-list-evolution", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "Can a topic ever move from the Skip List to the Bank List?",
         "options": [
             "Yes, if the candidate remediates the concept, completes targeted drills, and demonstrates >80% accuracy across 3 subsequent mocks",
             "No, once a topic is on the Skip List it is permanently cursed",
             "Only with permission from the proctor",
             "Only after passing the interview"
         ],
         "correctIndex": 0, "hint": "Targeted remediation can promote topics to the Bank List.",
         "solutionSteps": [
             "The Skip List is dynamic and reflects current capability.",
             "Targeted drills can transform a weak topic into a reliable scoring domain."
         ],
         "commonMistake": "Viewing the Skip List as a fixed, permanent death sentence.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["skip-list", "progression"]},

        {"id": f"{lid}-q09", "module": mod, "topic": "diagnostic-cadence", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the optimal sequence for a 3-hour study block dedicated to mock preparation?",
         "options": [
             "60 min taking the timed mock -> 15 min mental break -> 75 min deep error debrief and logging -> 30 min targeted concept drilling",
             "Taking three 60-minute mocks back-to-back without stopping",
             "Staring at the timer for 3 hours",
             "Writing flashcards without testing yourself"
         ],
         "correctIndex": 0, "hint": "Follow test -> break -> debrief -> targeted drill cadence.",
         "solutionSteps": [
             "A clean structured cadence prevents burnout and cements learning.",
             "The debrief and targeted drill stages are where actual score improvement occurs."
         ],
         "commonMistake": "Doing back-to-back testing without recovery or diagnostic review.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["study-schedule", "cadence"]},

        {"id": f"{lid}-q10", "module": mod, "topic": "root-cause-honesty", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is radical intellectual honesty essential when categorizing error types in your notebook?",
         "options": [
             "Labeling a conceptual gap as 'just a careless mistake' leads to false confidence, preventing the necessary study remediation",
             "The computer knows if you are lying",
             "Lying in an error notebook is punishable by law",
             "It changes the test algorithm"
         ],
         "correctIndex": 0, "hint": "Honesty prevents rationalizing conceptual gaps as bad luck.",
         "solutionSteps": [
             "Rationalizing conceptual gaps as 'silly mistakes' halts learning.",
             "Honest classification directs study time to genuine weak areas."
         ],
         "commonMistake": "Blaming every wrong answer on 'careless reading' to protect your ego.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["mindset", "intellectual-honesty"]}
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "three-lenses", "deck": "concept", "priority": "P0", "front": "What are the three lenses of mock analysis?", "back": "1. Accuracy by topic (domain percentage). 2. Time per question (seconds spent). 3. Error taxonomy (Type A, B, C)."},
        {"id": f"{lid}-f02", "topic": "type-a-error", "deck": "concept", "priority": "P0", "front": "What is a Type A error and its fix?", "back": "Concept gap (didn't know theory/formula). Fix: Revisit module, add flashcards, drill 5 practice problems."},
        {"id": f"{lid}-f03", "topic": "type-b-error", "deck": "concept", "priority": "P0", "front": "What is a Type B error and its fix?", "back": "Careless execution/arithmetic slip on known topic. Fix: Circle units in prompt, write clean scratch quadrants."},
        {"id": f"{lid}-f04", "topic": "type-c-error", "deck": "concept", "priority": "P0", "front": "What is a Type C error and its fix?", "back": "Time-out / ego trap (>2.5 min sunk). Fix: Add problem archetype to Skip List for immediate bypass."},
        {"id": f"{lid}-f05", "topic": "bank-list-def", "deck": "concept", "priority": "P0", "front": "What is the Bank List?", "back": "High-accuracy (>80%), fast topics to attack immediately in Pass 1 to build momentum and bank rapid marks."},
        {"id": f"{lid}-f06", "topic": "skip-list-def", "deck": "concept", "priority": "P0", "front": "What is the Skip List?", "back": "High-friction, low-accuracy archetypes to skip on sight in Pass 1 to protect downstream time."},
        {"id": f"{lid}-f07", "topic": "slow-correct-trap", "deck": "concept", "priority": "P0", "front": "Why audit questions marked 'Correct'?", "back": "To identify slow answers (>120s) that cost net marks downstream and uncover speed-math shortcuts."},
        {"id": f"{lid}-f08", "topic": "error-notebook-schema", "deck": "concept", "priority": "P0", "front": "What are the 4 core fields of an Error Notebook entry?", "back": "Topic/Q ID, Error Type (A/B/C), Root Cause, Enforceable Prevention Rule."},
        {"id": f"{lid}-f09", "topic": "enforceable-rule", "deck": "concept", "priority": "P0", "front": "What makes an enforceable prevention rule effective?", "back": "Specifying a concrete physical or procedural action (e.g. 'Circle unit before calculating') rather than vague advice."},
        {"id": f"{lid}-f10", "topic": "debrief-ratio", "deck": "concept", "priority": "P0", "front": "What is the minimum recommended mock debrief ratio?", "back": "1:1 time ratio—spend at least 60 minutes analyzing a 60-minute assessment."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P0",
            "question": "Walk me through how you analyze your performance after completing a timed mock assessment or practice test.",
            "whatInterviewerIsTesting": "Structured self-audit, diagnostic metrics, and continuous improvement systems.",
            "modelAnswer": "I review practice assessments using a structured three-lens diagnostic protocol: First, Accuracy by Topic: I calculate percentage accuracy across quantitative, data interpretation, financial accounting, and Excel sections to identify domain gaps. Second, Time per Question: I audit all questions where I spent over 100 seconds—including ones I answered correctly—to detect inefficient calculation pathways. Third, 3-Way Error Classification: I categorize every mistake into Type A (conceptual gap), Type B (careless calculation slip), or Type C (time-out ego trap). For Type A errors, I relearn the theory and add flashcards; for Type B errors, I enforce scratch paper quadrant discipline and prompt unit-circling; and for Type C errors, I add that question archetype to my personal Skip List. I log all findings into my Error Notebook with a single enforceable rule for the subsequent test. This systematic debrief ensures that every mock directly drives higher score efficiency.",
            "followUps": [
                {"q": "What is an example of an enforceable rule you created?", "a": "After missing a compound interest question due to annual vs semi-annual compounding, my rule was: 'Always box the compounding frequency and period exponent before writing numbers on scratch paper.' That completely eliminated the error."}
            ],
            "commonMistakes": ["Saying 'I look at the questions I got wrong and see the correct answer' without any systematic error taxonomy."]
        },
        {
            "id": f"{lid}-i02", "category": "fit", "priority": "P0",
            "question": "How do you distinguish between bad luck and a systemic flaw when evaluating analytical errors?",
            "whatInterviewerIsTesting": "Intellectual honesty, root-cause attribution, and accountability.",
            "modelAnswer": "In analytical work, 'bad luck' is almost always a comforting rationalization for poor execution discipline. I differentiate by looking at repetition: if an error involves misreading a metric unit once, it might appear to be a slip, but if unit confusion or decimal displacement occurs across three separate models or tests, it is not bad luck—it is a systemic flaw in my checking protocol. When an error occurs, I ask 'What physical check in my process was missing that allowed this mistake to pass undetected?' If the answer is that I relied on visual scanning rather than an explicit Excel check formula or written scratch paper box, I fix the protocol. Systemic flaws require systemic procedural guardrails.",
            "followUps": [
                {"q": "How will this approach safeguard client work at Preferred Square?", "a": "In client deliverables, a wrong decimal or inverted margin can derail an M&A due diligence sprint; institutionalizing self-checking guardrails ensures zero-defect analysis before team review."}
            ],
            "commonMistakes": ["Blaming ambiguous question wording or time limits rather than taking ownership."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P0",
            "question": "What is the difference between a Bank List and a Skip List, and how do they interact during an assessment?",
            "whatInterviewerIsTesting": "Strategic triage, self-awareness, and dynamic test execution.",
            "modelAnswer": "The Bank List and Skip List form the operational core of my Two-Pass assessment strategy. The Bank List consists of high-accuracy (>80%), fast topics where my execution is nearly automatic—such as 3-statement financial statement linkages, Excel formula syntax, and linear series. In Pass 1, I attack Bank List questions immediately to secure marks and build psychological momentum. Conversely, the Skip List consists of high-friction, multi-stage archetypes—such as 8-person circular seating arrangements or 4-set Venn diagrams—where my historical accuracy is low and time consumption is high. In Pass 1, I skip these on sight within 10 seconds, preserving cognitive energy and time. In Pass 2, if time remains, I revisit Skip List items that have partial setups. This binary classification prevents getting bogged down in low-yield puzzles and guarantees maximum marks per minute.",
            "followUps": [
                {"q": "How do you prevent the Skip List from becoming an excuse to avoid learning hard topics?", "a": "The Skip List governs in-test execution, not preparation; during study hours, Skip List topics receive targeted conceptual drilling until their diagnostic accuracy justifies promotion to the Bank List."}
            ],
            "commonMistakes": ["Failing to understand the operational purpose of skipping, or viewing skipping as quitting."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

if __name__ == '__main__':
    print("Building Module 12 Part 1...")
    build_m12_oa_strategy()
    build_m12_mock_analysis_method()
    print("Part 1 Complete!")
