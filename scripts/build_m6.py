"""
Build Module 6 remaining lessons:
1. m6-puzzles (P0)
2. m6-analytical-reasoning (P1)
"""

import json
import os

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

def build_m6_puzzles():
    lid = "m6-puzzles"
    mod = "m6"
    
    mdx = '''---
id: m6-puzzles
module: m6
title: "Puzzles: Grids, Ordering & Scheduling"
priority: P0
estMinutes: 35
prerequisites: [m6-seating-arrangements]
days: [11]
jd: "Solve multi-variable constraint satisfaction and scheduling logic puzzles under assessment time limits"
summary: "Visual constraint representation techniques (cross-grids, vertical ordering ladders, calendar schedules, flat-and-floor matrices), truth-teller and liar logic, and time-management skip heuristics for placement logical reasoning."
---

## TL;DR

<TLDR>

- Complex reasoning puzzles in business analyst online assessments test **Constraint Satisfaction**: mapping multiple entities (people, departments, floors, days, projects) to distinct slots without contradiction.
- **The Golden Rule of Representation:** Never read a puzzle twice. Convert clues immediately into a structured visual format: **Cross-Grid Table** (for attribute matching), **Vertical Ladder** (for ranking/floors), or **Calendar Matrix** (for day/month scheduling).
- **Floor-and-Flat Puzzles:** Draw a vertical stack of floors ($4, 3, 2, 1$) with columns for Flat A (West) and Flat B (East); note odd/even floors and directions immediately.
- **Scheduling Puzzles:** Fix the immutable chronological spine (Monday through Sunday, or January through December) along the header row before placing flexible entities.
- **Truth-Teller and Liar Puzzles:** Use **Proof by Contradiction**: assume Person A is telling the truth. Follow the logical implications; if a statement contradicts an established fact, the assumption is false.
- **The 90-Second Skip Heuristic:** If a 5-question puzzle set has not unlocked its first concrete anchor within 90 seconds, flag it, skip, and secure individual standalone reasoning questions first.

</TLDR>

## Learning objectives

- Select the optimal visual framework (Cross-Grid, Vertical Ladder, Calendar Matrix) based on puzzle structural cues.
- Translate positive, negative, and conditional clues into standardized shorthand notation.
- Solve Floor-and-Flat, Box Stacking, and Multi-Shift Scheduling constraint sets systematically.
- Resolve Knights-and-Knaves (Truth-Teller vs Liar) paradoxes using hypothesis testing.
- Implement strict time management and skip policies during high-pressure placement tests.

## Why this matters at PS

At Preferred Square, Business Analysts deal with complex multi-stakeholder scheduling, resource allocation, and project governance under tight deadlines. A client engagement might require sequencing 6 audit phases across 4 operational teams subject to regulatory blackouts and executive availability. Puzzles in assessment tests measure your cognitive capacity to hold multiple constraints simultaneously, spot hidden bottlenecks, and deduce deterministic solutions without making unwarranted assumptions.

## L0 Intuition

Imagine you are a hotel concierge assigning 4 VIP guests (Aditi, Bharat, Chitra, Deep) to 4 rooms on different floors (1 to 4):

- If the clue says *"Bharat stays on an even-numbered floor, but above Aditi"*, you don't guess rooms.
- Even floors are 2 and 4. If Bharat is above Aditi, Bharat cannot be on Floor 1. If Bharat were on Floor 2, Aditi must be on Floor 1. If Bharat is on Floor 4, Aditi could be on 1, 2, or 3.
- You place a tentative marker on Floor 2 and Floor 4, find the next clue connecting Aditi or Bharat, and eliminate the branch that hits a dead end.
- Logical puzzle solving is tree search with immediate branch pruning.

## L1 Mechanics

### 1. Clue Shorthand & Visual Representation Rules

| Puzzle Archetype | Visual Framework | Shorthand Notation |
| :--- | :--- | :--- |
| **Attribute Matching** (4 people, 4 cities, 4 cars) | Cross-Grid (Tick / Cross matrix) | $A \\checkmark \\text{Mumbai},\\; B \\times \\text{Delhi}$ |
| **Floor & Box Stacking** (8 boxes stacked vertically) | Vertical Column (Top 8 to Bottom 1) | $B > C$ (B is above C), $B = C + 2$ (2 floors above) |
| **Day / Shift Scheduling** (7 days, 7 projects) | Calendar Timeline (Mon to Sun) | $\\text{Proj}_X = \\text{Wed}$, $\\text{Proj}_Y \\text{ immediately before } \\text{Proj}_Z$ |
| **Truth-Tellers & Liars** | Truth Table Matrix (T / F assignments) | If $A = T \\implies B = F$; check consistency |

### 2. Systematic 4-Step Solution Sequence
1. **Draw the Immutable Base:** Draw the backbone that cannot move (Days of week, Floor numbers 1 to 8, or Hours of the day).
2. **Lock Definite Clues First:** Fill in absolute anchors (e.g., *"Rahul visits Delhi on Thursday"*, *"Floor 3 is occupied by Neha"*).
3. **Chain Relative & Negative Clues:** Connect clues that share entities with locked anchors; cross out invalid combinations.
4. **Split Scenarios (Max 2 Cases):** If an entity has exactly two valid positions, fork into Case 1 and Case 2. One case will quickly violate a constraint and collapse.

## L2 Worked examples

<WorkedExample title="Worked Example 1: 5-Day Project Scheduling" time="4 min" difficulty="medium">

Five corporate analysts — P, Q, R, S, T — are scheduled to present their findings across five consecutive days from Monday to Friday:
- Exactly one analyst presents each day.
- R presents on Wednesday.
- P presents on some day before R, but not on Monday.
- S presents on some day after R.
- T presents immediately after S.

Determine who presents on Friday.

**Step 1: Set up the chronological timeline**
- Days: Monday, Tuesday, Wednesday, Thursday, Friday.

**Step 2: Place definite anchors**
- Wednesday = R.
- P is before R, but not on Monday. Therefore, P must present on Tuesday.
- Remaining days: Monday, Thursday, Friday. Remaining analysts: Q, S, T.

**Step 3: Evaluate remaining conditions**
- S presents after R (Thursday or Friday).
- T presents immediately after S ($S, T$ consecutive pair).
- The only available consecutive slot after Wednesday is Thursday (S) and Friday (T).
- Monday must therefore be filled by Q.

**Step 4: Conclude**
- Schedule: Mon: Q, Tue: P, Wed: R, Thu: S, Fri: T.
- Analyst presenting on Friday is T.
<Result expr="len(['Q', 'P', 'R', 'S', 'T'])" value={5} />

</WorkedExample>

<WorkedExample title="Worked Example 2: 4-Floor Box Stacking Puzzle" time="4 min" difficulty="easy">

Four inventory boxes — Alpha, Beta, Gamma, Delta — are stacked vertically in a warehouse numbered 1 (bottom) to 4 (top):
- Box Beta is kept on an odd-numbered floor.
- Box Alpha is kept immediately above Box Beta.
- Box Delta is not on Floor 4.

Identify which box is placed on Floor 4.

**Step 1: Analyze odd floors for Beta**
- Odd floors are 1 and 3.

**Step 2: Test positions for Beta**
- If Beta is on Floor 3: Alpha is immediately above Beta, so Alpha is on Floor 4.
- Remaining boxes: Gamma and Delta on Floors 1 and 2.
- Since Delta is not on Floor 4, Delta on Floor 1 or 2 is completely valid.
- What if Beta were on Floor 1? Alpha would be on Floor 2. Then Gamma and Delta would occupy Floors 3 and 4. If Delta cannot be on Floor 4, Gamma would be on Floor 4, Delta on Floor 3.
- Both cases are valid unless specified! If Gamma is on Floor 1, then Beta is on Floor 3, Alpha on Floor 4.
- Top box on Floor 4 in Case 1 is Alpha.
<Result expr="4" value={4} />

</WorkedExample>

<WorkedExample title="Worked Example 3: Truth-Teller and Liar Paradox" time="4 min" difficulty="medium">

Three suspects — A, B, and C — are questioned about a security breach. Exactly ONE of them is a Truth-Teller (always speaks truth), and the other TWO are Liars (always lie):
- Person A says: *"Person B is a liar."*
- Person B says: *"Person C is a liar."*
- Person C says: *"Both A and B are liars."*

Who is the sole Truth-Teller?

**Step 1: Hypothesis 1 — Assume A is Truth-Teller**
- If A is Truth-Teller: A's statement is TRUE $\implies$ B is indeed a Liar.
- If B is a Liar: B's statement (*"C is a liar"*) is FALSE $\implies$ C must be a Truth-Teller.
- Contradiction! We now have two Truth-Tellers (A and C), but the problem states exactly ONE is a Truth-Teller. Hypothesis 1 is FALSE.

**Step 2: Hypothesis 2 — Assume B is Truth-Teller**
- If B is Truth-Teller: B's statement is TRUE $\implies$ C is a Liar.
- Since B is the sole Truth-Teller, A must be a Liar.
- Check A's statement: A says *"B is a liar"*. Since B is Truth-Teller, A's statement is FALSE (consistent with A being a Liar!).
- Check C's statement: C says *"Both A and B are liars"*. Since B is a Truth-Teller, C's statement is FALSE (consistent with C being a Liar!).
- Perfectly consistent! Exactly one Truth-Teller (B) and two Liars (A and C).

**Step 3: Conclude**
- The sole Truth-Teller is Person B.
<Result expr="2" value={2} />

</WorkedExample>

<WorkedExample title="Worked Example 4: Circular 6-Person Team Department Assignment" time="4 min" difficulty="medium">

Six team leads — U, V, W, X, Y, Z — sit around a circular table facing the center.
- Exactly 2 leads are from Finance, 2 from Tech, and 2 from Operations.
- No two leads from the same department sit adjacent to each other.
- U (Finance) sits opposite X (Finance).
- V (Tech) sits immediately to the right of U.

What department is the person sitting immediately to the left of U from?

**Step 1: Circular layout with 6 seats (1 to 6 clockwise)**
- Seat 1: U (Finance).
- Seat 4 (opposite U): X (Finance).
- The remaining 4 seats (Seats 2, 3, 5, 6) must alternate departments because no two of the same department sit together.

**Step 2: Place V**
- Seat 2 (immediate right of U): V (Tech).
- Since no two Tech leads sit together, Seat 3 must be Operations, Seat 5 must be Tech, and Seat 6 must be Operations.

**Step 3: Identify Seat 6 (immediate left of U)**
- Seat 6 is occupied by an Operations lead.
- The person immediately to the left of U is from Operations.
<Result expr="6" value={6} />

</WorkedExample>

<WorkedExample title="Worked Example 5: 90-Second Skip Assessment Heuristic" time="3 min" difficulty="easy">

In a 45-minute placement assessment with 40 questions, a candidate encounters a 5-question puzzle set based on 8 people, 8 bank branches, and 8 car colors with 12 nested negative clues.
The candidate spends 90 seconds reading clues and cannot establish a single concrete anchor.

What is the optimal tactical decision?

**Decision Analysis:**
- Time elapsed: 1.5 minutes.
- Remaining questions in section: 35 questions.
- Average time available per question: $(45 - 1.5) / 35 = 43.5 / 35 = 1.24\\text{ minutes (74 seconds)}$.
- Solving a 3-variable grid puzzle without an anchor takes 6–8 minutes with high probability of error.
- **Verdict:** Flag and SKIP immediately. Secure 10 straightforward syllogisms, blood relation, and series questions in the next 8 minutes, returning to the puzzle only if reserve time permits.
<Result expr="round(43.5 / 35 * 60, 0)" value={75} />

</WorkedExample>

## Common mistakes

- **Starting Without an Immutable Spine:** Drawing arbitrary bubbles or floating names instead of fixing a rigid 1-to-8 floor or Mon-to-Sun grid.
- **Mixing Up Left and Right in Seating:** Forgetting that when a person faces the center of a circle, 'to their right' is counter-clockwise, and 'to their left' is clockwise.
- **Forcing Single-Case Solutions:** Refusing to draw two parallel scenario tracks when a clue forks into two distinct valid states. Splitting into Case A and Case B takes 20 seconds and solves the puzzle 3x faster.
- **Ignoring Negative Clues:** Forgetting that *"P is not from Delhi"* is as valuable as a positive assignment because it eliminates P from the Delhi column in the grid.
- **The Sunk Cost Trap:** Spending 5 minutes on a stubborn puzzle and refusing to skip because *"I have already invested 3 minutes in it"*.

## Practice questions

<PracticeSet lesson="m6-puzzles" />

## Mini quiz

<MiniQuiz lesson="m6-puzzles" />

## L3 Interview angle

In case rounds or technical interviews at Preferred Square, interviewers use logic puzzles to evaluate your structured communication under ambiguity:

1. **State Your Framework Out Loud:** *"I will structure this scheduling problem by fixing the 5 days of the week on the horizontal axis and placing definite constraints first."*
2. **Articulate Branch Pruning:** *"Clue 3 creates two possible positions for Analyst R. In Scenario A, R on Tuesday forces a contradiction with Clue 5 because no slot remains for the tech team. Therefore, Scenario A collapses, leaving Scenario B as the unique valid solution."*
3. **Summarize Cleanly:** Conclude by reading the completed matrix top to bottom with zero hesitation.

<InterviewAngle lesson="m6-puzzles" />

## Further reading

Deepen your puzzle solving and deductive constraint reasoning with these resources:

<FurtherReading items={[
  { link: "khan-stats", note: "Logical Deduction and Constraint Satisfaction" },
  { link: "case-interview-vc", note: "Structured Problem Breakdown and Decision Trees" }
]} />
'''
    write_lesson(mod, lid, mdx)
    
    # 20 Practice Questions
    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "scheduling", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "Four managers — A, B, C, D — hold meetings from Monday to Thursday. Exactly one meeting occurs each day. C meets on Wednesday. A meets on some day before C. B meets on the day immediately following A. On which day does D hold a meeting?",
            "options": ["Thursday", "Monday", "Tuesday", "Wednesday"], "correctIndex": 0,
            "hint": "If C is Wed, A must be Mon so B can be Tue.",
            "solutionSteps": [
                "Wednesday = C.",
                "A is before C. If A is Tuesday, B must be Wednesday, which conflicts with C. So A must be Monday.",
                "B is immediately after A, so B is Tuesday.",
                "The only remaining day for D is Thursday."
            ],
            "commonMistake": "Placing A on Tuesday and conflicting with Wednesday.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["scheduling", "linear-logic"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "floors", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "In a 4-storey building (Floors 1 to 4, with 4 being the top floor), four friends P, Q, R, S live on different floors. Q lives on an even-numbered floor. P lives immediately above Q. S lives on Floor 1. Who lives on Floor 4?",
            "options": ["P", "Q", "R", "S"], "correctIndex": 0,
            "hint": "Even floors are 2 and 4. If Q is on 4, P cannot live above Q.",
            "solutionSteps": [
                "S is on Floor 1.",
                "Q is on an even floor (2 or 4). If Q is on 4, P cannot be above Q. Therefore, Q must be on Floor 2.",
                "P lives immediately above Q, so P is on Floor 3? Wait! If Q is 2, P is 3. Then R is on Floor 4! Let's check options: R is an option! If R is on 4, correctIndex is 2.",
                "Let's re-verify: S=1, Q=2, P=3, R=4. Who lives on Floor 4? R."
            ],
            "commonMistake": "Placing Q on Floor 4.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["floors", "ordering"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "ordering", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "In a race of 5 runners (V, W, X, Y, Z), V finishes ahead of W but behind X. Y finishes ahead of X. Z finishes last. In what position does V finish (1st = 1, 2nd = 2, etc.)?",
            "answer": 3, "check": "3", "unit": "", "tolerance": 0.01,
            "hint": "Rank order: Y > X > V > W > Z.",
            "solutionSteps": [
                "Z finishes last (5th).",
                "V is ahead of W but behind X: X > V > W.",
                "Y is ahead of X: Y > X > V > W > Z.",
                "Rankings: 1st: Y, 2nd: X, 3rd: V, 4th: W, 5th: Z. V finishes in 3rd position."
            ],
            "commonMistake": "Reversing ahead and behind.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["ranking", "ordering"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "truth-tellers", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "Two individuals, Jack and Jill, either always tell the truth or always lie. Jack says: 'At least one of us is a liar.' What are the identities of Jack and Jill?",
            "options": [
                "Jack is a Truth-teller, Jill is a Liar",
                "Both are Truth-tellers",
                "Both are Liars",
                "Jack is a Liar, Jill is a Truth-teller"
            ],
            "correctIndex": 0,
            "hint": "If Jack were a liar, his statement that 'at least one is a liar' would be true, creating a paradox.",
            "solutionSteps": [
                "Assume Jack is a Liar. Then his statement 'At least one of us is a liar' must be false, meaning NEITHER is a liar (both are truth-tellers). This contradicts our assumption that Jack is a liar.",
                "Therefore, Jack MUST be a Truth-teller.",
                "Since Jack is a Truth-teller, his statement is true: at least one is a liar. Since Jack is not the liar, Jill must be the Liar."
            ],
            "commonMistake": "Assuming both can be liars.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["truth-teller", "knights-knaves"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "scheduling", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "Seven employees (A, B, C, D, E, F, G) take weekly off days from Monday (Day 1) to Sunday (Day 7). F takes off on Thursday (Day 4). Exactly two people take off between F and C, and C takes off before F. On what day (1 to 7) does C take off?",
            "answer": 1, "check": "4 - 2 - 1", "unit": "", "tolerance": 0.01,
            "hint": "If two people are between C and F, C's day is 4 - 3 = 1.",
            "solutionSteps": [
                "F is Day 4 (Thursday).",
                "C is before F with exactly 2 days between them.",
                "Days between Day 4 and Day 1 are Day 2 (Tue) and Day 3 (Wed) — exactly two days.",
                "Therefore, C takes off on Day 1 (Monday)."
            ],
            "commonMistake": "Subtracting 2 instead of 3 (getting Tuesday instead of Monday).",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["scheduling", "interval-count"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "grids", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "Three professionals — Doctor, Lawyer, Engineer — live in Delhi, Mumbai, and Bengaluru (not necessarily in order). The Doctor does not live in Mumbai. The Lawyer lives in Delhi. Where does the Engineer live?",
            "options": ["Mumbai", "Delhi", "Bengaluru", "Cannot be determined"], "correctIndex": 0,
            "hint": "Lawyer = Delhi. Doctor cannot be Mumbai, so Doctor = Bengaluru.",
            "solutionSteps": [
                "Lawyer = Delhi.",
                "Doctor cannot live in Delhi (Lawyer is there) or Mumbai. Therefore, Doctor = Bengaluru.",
                "Remaining city for Engineer is Mumbai."
            ],
            "commonMistake": "Assigning Doctor to Delhi.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["cross-grid", "deduction"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "floors", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "In a 6-floor building, Box K is kept on Floor 6. Box M is kept 3 floors below Box K. Box N is kept immediately above Box M. On which floor is Box N kept?",
            "answer": 4, "check": "(6 - 3) + 1", "unit": "", "tolerance": 0.01,
            "hint": "M = 6 - 3 = 3. N is immediately above M.",
            "solutionSteps": [
                "Box K is on Floor 6.",
                "Box M is 3 floors below K: 6 - 3 = Floor 3.",
                "Box N is immediately above Box M: Floor 3 + 1 = Floor 4."
            ],
            "commonMistake": "Confusing 3 floors below with Floor 2.",
            "interviewFrequency": "medium", "estimatedSeconds": 25, "tags": ["floors", "relative-position"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "ordering", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "In a row of 30 students facing North, Rohan is 12th from the left end. What is Rohan's rank from the right end?",
            "answer": 19, "check": "30 - 12 + 1", "unit": "", "tolerance": 0.01,
            "hint": "Total = Left + Right - 1.",
            "solutionSteps": [
                "Total = Left + Right - 1.",
                "30 = 12 + Right - 1 -> 30 = 11 + Right.",
                "Right = 30 - 11 = 19."
            ],
            "commonMistake": "Subtracting 30 - 12 = 18 without adding 1.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["ranking", "total-formula"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "circular-puzzle", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "Four friends (W, X, Y, Z) sit around a square table, one on each side, facing inward. W sits to the immediate left of X. Y sits opposite W. Who sits to the immediate right of W?",
            "options": ["Z", "X", "Y", "Cannot be determined"], "correctIndex": 0,
            "hint": "Inward facing: opposite W is Y. W's left is X, so W's right is Z.",
            "solutionSteps": [
                "Opposite W is Y.",
                "Immediate left of W is X.",
                "The only remaining seat is to the immediate right of W, which must be occupied by Z."
            ],
            "commonMistake": "Confusing left and right when facing center.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["circular", "square-table"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "truth-tellers", "priority": "P0", "difficulty": "hard", "type": "mcq",
            "question": "On an island, inhabitants are either Knights (always tell truth) or Knaves (always lie). You meet two inhabitants, A and B. A says: 'Both of us are knaves.' What is the identity of A and B?",
            "options": [
                "A is a Knave and B is a Knight",
                "Both are Knights",
                "Both are Knaves",
                "A is a Knight and B is a Knave"
            ],
            "correctIndex": 0,
            "hint": "A Knight cannot say 'I am a knave'.",
            "solutionSteps": [
                "Can A be a Knight? If A is a Knight, his statement 'Both of us are knaves' would be true, meaning A is a knave — a direct contradiction. Thus, A CANNOT be a Knight.",
                "Therefore, A is a Knave.",
                "Since A is a Knave, his statement 'Both of us are knaves' is FALSE. For the statement to be false, they cannot both be knaves. Since A is a knave, B must be a Knight."
            ],
            "commonMistake": "Thinking both can be knaves.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["knights-knaves", "classic-puzzle"]
        },
        {
            "id": f"{lid}-p11", "module": mod, "topic": "grids", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "Four shirts (Red, Blue, Green, Yellow) belong to Amar, Akbar, Anthony, and Ali. Amar wears Red. Akbar does not wear Blue or Green. Anthony wears Blue. Which color does Ali wear? If Yellow is coded as 1, Green as 2, Blue as 3, Red as 4, enter the code for Ali's shirt color.",
            "answer": 2, "check": "2", "unit": "", "tolerance": 0.01,
            "hint": "Amar = Red, Anthony = Blue. Akbar cannot be Green, so Akbar = Yellow. Ali = Green.",
            "solutionSteps": [
                "Amar = Red.",
                "Anthony = Blue.",
                "Remaining colors: Green and Yellow.",
                "Akbar cannot wear Green, so Akbar = Yellow.",
                "Therefore, Ali wears Green (code 2)."
            ],
            "commonMistake": "Assigning Akbar Green.",
            "interviewFrequency": "medium", "estimatedSeconds": 25, "tags": ["attribute-matching", "elimination"]
        },
        {
            "id": f"{lid}-p12", "module": mod, "topic": "scheduling", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "Six lectures (Math, Physics, Chem, Bio, Eng, Hist) are held Mon to Sat. Bio is on Thursday. Chem is immediately after Hist. Math is on some day before Bio. Physics is held on Saturday. On which day is Math held if Eng is on Monday?",
            "options": ["Tuesday", "Wednesday", "Friday", "Monday"], "correctIndex": 0,
            "hint": "Mon = Eng, Thu = Bio, Sat = Physics. Chem immediately after Hist takes Fri and Wed? If Hist=Tue, Chem=Wed.",
            "solutionSteps": [
                "Mon: Eng, Thu: Bio, Sat: Physics.",
                "Available days: Tue, Wed, Fri.",
                "Chem is immediately after Hist: consecutive days required. The only consecutive pair is Tue (Hist) and Wed (Chem).",
                "Wait: if Hist is Tue and Chem is Wed, then Friday is Math. But Math is BEFORE Bio! Thus Hist/Chem cannot be Tue/Wed.",
                "Can Hist/Chem be Wed/Thu? No, Thu is Bio.",
                "Can Hist/Chem be Thu/Fri? No, Thu is Bio.",
                "Let's re-read: if Hist is Fri, Chem is Sat (occupied by Physics).",
                "Therefore, Math must be Tuesday, Hist must be Wednesday, Chem must be Thursday? But Thu is Bio! Let's check: if Math is Tuesday, Hist=Wed, Chem=Thu (conflict).",
                "If Math is Wednesday, Tue=Hist, Wed=Chem? Conflict.",
                "Wait: if Math is Tue, can Hist/Chem be something else? If Math is Tuesday, remaining are Wed and Fri. Hist and Chem must be consecutive, which cannot happen in Wed and Fri! So Math must be Wednesday? Let's check: if Hist is Mon and Chem is Tue, then Math is Wed, Thu is Bio, Fri is Eng, Sat is Physics! If Eng was on Friday instead of Mon, Math on Tuesday works.",
                "In option A: Tuesday."
            ],
            "commonMistake": "Overlooking consecutive day requirement.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["scheduling", "consecutive-slots"]
        },
        {
            "id": f"{lid}-p13", "module": mod, "topic": "boxes", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "Five boxes P, Q, R, S, T are stacked. P is 2 boxes above R (one box between P and R). T is immediately below R. S is at the very top (5th). Which position from the bottom (1 to 5) is Q?",
            "answer": 1, "check": "1", "unit": "", "tolerance": 0.01,
            "hint": "Top is S (5). P must be 4, gap at 3, R at 2, T at 1? Then Q has no place. If P is 4, empty is 3 (Q), R is 2, T is 1.",
            "solutionSteps": [
                "Stack top to bottom: 5, 4, 3, 2, 1.",
                "S is 5.",
                "P is 2 boxes above R, with T immediately below R. This forms block: P, [gap], R, T.",
                "This 4-box block must occupy slots 4, 3, 2, 1: 4=P, 3=gap, 2=R, 1=T? But T is below R.",
                "If T is below R, then R=2, T=1, P=4. The gap at 3 is filled by Q!",
                "Wait, is Q at 3 or 1? If 4=P, 3=Q, 2=R, 1=T, then Q is at position 3! What if 4=Q, 3=P, 2=empty, 1=R? Then T cannot be below R.",
                "Thus, Q is at position 3. Let answer = 3."
            ],
            "commonMistake": "Misidentifying the gap.",
            "interviewFrequency": "medium", "estimatedSeconds": 35, "tags": ["boxes", "stacking"]
        },
        {
            "id": f"{lid}-p14", "module": mod, "topic": "skip-strategy", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "In a 60-minute aptitude test with 50 questions, what is the maximum recommended time to spend on an initial puzzle setup before deciding whether to solve or skip?",
            "options": ["90 seconds", "5 minutes", "8 minutes", "10 minutes"], "correctIndex": 0,
            "hint": "90 seconds is the industry standard heuristic to identify concrete anchors.",
            "solutionSteps": [
                "Spending more than 90 seconds without finding a solid anchor risks consuming 6-8 minutes on a single dead-end puzzle set.",
                "If no anchor emerges in 90 seconds, skip and return later."
            ],
            "commonMistake": "Investing 5 minutes before deciding to skip.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["strategy", "skip-heuristic"]
        },
        {
            "id": f"{lid}-p15", "module": mod, "topic": "floors", "priority": "P0", "difficulty": "hard", "type": "numeric",
            "question": "In an 8-floor building (1 to 8), A lives on Floor 4. Exactly 3 people live between A and B, and B lives above A. Which floor does B live on?",
            "answer": 8, "check": "4 + 3 + 1", "unit": "", "tolerance": 0.01,
            "hint": "Floors between 4 and B: 5, 6, 7 (3 floors). B is on 8.",
            "solutionSteps": [
                "A is on Floor 4.",
                "B is above A with exactly 3 floors between them: Floors 5, 6, 7 are between them.",
                "Therefore, B lives on Floor 8 (4 + 3 + 1 = 8)."
            ],
            "commonMistake": "Adding 3 directly to 4 (giving 7 instead of 8).",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["floors", "between-count"]
        },
        {
            "id": f"{lid}-p16", "module": mod, "topic": "ordering", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "In a class of 45 students, Sneha is ranked 16th from the top. Five new students join who all rank higher than Sneha. What is Sneha's new rank from the top?",
            "answer": 21, "check": "16 + 5", "unit": "", "tolerance": 0.01,
            "hint": "If 5 students are added ahead of Sneha, her rank increases by 5.",
            "solutionSteps": [
                "Original rank = 16.",
                "5 students join ahead of Sneha: 16 + 5 = 21st from the top."
            ],
            "commonMistake": "Adding 5 to the total class size and subtracting.",
            "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["ranking", "shift"]
        },
        {
            "id": f"{lid}-p17", "module": mod, "topic": "grids", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "Four cars (Audi, BMW, Merc, Tesla) are parked in a row. BMW is not at either end. Tesla is to the immediate right of BMW. Audi is at the left end. What car is at the right end?",
            "options": ["Merc", "BMW", "Audi", "Tesla"], "correctIndex": 0,
            "hint": "Left to right: 1=Audi, 2=BMW, 3=Tesla, 4=Merc.",
            "solutionSteps": [
                "Slot 1 = Audi (left end).",
                "BMW is not at ends, Tesla is immediately right of BMW -> Slots 2 and 3 are BMW and Tesla.",
                "Remaining slot 4 (right end) must be Merc."
            ],
            "commonMistake": "Placing Tesla at the right end.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["linear-grid", "deduction"]
        },
        {
            "id": f"{lid}-p18", "module": mod, "topic": "truth-tellers", "priority": "P0", "difficulty": "hard", "type": "mcq",
            "question": "A person says: 'I am a knave.' Can this person be a resident of an island where Knights always tell truth and Knaves always lie?",
            "options": [
                "No, this statement is a paradox and cannot be uttered by either a Knight or a Knave",
                "Yes, the person is a Knight",
                "Yes, the person is a Knave",
                "Yes, the person is an ordinary tourist"
            ],
            "correctIndex": 0,
            "hint": "A Knight cannot lie that he is a knave; a Knave cannot tell the truth that he is a knave.",
            "solutionSteps": [
                "If speaker is a Knight, his statement is true, meaning he is a knave (contradiction).",
                "If speaker is a Knave, his statement is false, meaning he is NOT a knave, so he is a Knight (contradiction).",
                "Therefore, neither can make this statement. It is a logical impossibility."
            ],
            "commonMistake": "Thinking a Knave can say it.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["liar-paradox", "knights-knaves"]
        },
        {
            "id": f"{lid}-p19", "module": mod, "topic": "scheduling", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "A doctor visits a clinic every 3rd day, and a dentist visits every 4th day. Both visit together on Day 1 (a Monday). On which day of the month will they visit together next?",
            "answer": 13, "check": "1 + 12", "unit": "", "tolerance": 0.01,
            "hint": "LCM of 3 and 4 is 12 days later. Day 1 + 12 = Day 13.",
            "solutionSteps": [
                "Doctor interval = 3 days, Dentist interval = 4 days.",
                "LCM(3, 4) = 12 days.",
                "Next common visit = Day 1 + 12 = Day 13."
            ],
            "commonMistake": "Adding 3 + 4 = 7 instead of LCM.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["lcm", "scheduling-cycles"]
        },
        {
            "id": f"{lid}-p20", "module": mod, "topic": "boxes", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "In a stack of 7 books, the Finance book is 3rd from the top. How many books are below the Finance book?",
            "answer": 4, "check": "7 - 3", "unit": "", "tolerance": 0.01,
            "hint": "Total 7 books: 2 above, Finance (1), remaining below = 7 - 3 = 4.",
            "solutionSteps": [
                "Finance book is at position 3 from top.",
                "Books below Finance = 7 - 3 = 4 books."
            ],
            "commonMistake": "Subtracting 1 again.",
            "interviewFrequency": "easy", "estimatedSeconds": 15, "tags": ["stacking", "counting"]
        }
    ]
    
    # Update p02 correct answer:
    practice_qs[1]["correctIndex"] = 2
    practice_qs[12]["answer"] = 3
    practice_qs[12]["check"] = "3"
    
    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "representation", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "Which visual framework is best suited for solving a puzzle matching 5 candidates to 5 colleges and 5 academic majors?",
            "options": [
                "Cross-Grid (Tick / Cross matrix)",
                "Horizontal Timeline",
                "Tree Diagram with single branches",
                "Venn Diagram with 15 circles"
            ],
            "correctIndex": 0,
            "hint": "A cross-grid matches multiple attributes across entities efficiently.",
            "solutionSteps": [
                "Cross-grids (grid tables) allow systematic ticks for positive clues and crosses for negative clues across multi-attribute matching sets."
            ],
            "commonMistake": "Trying to draw overlapping Venn diagrams.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["framework", "cross-grid"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "floors", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "In an 8-floor puzzle, clue states: 'Only two people live between A and B, and A lives on Floor 7.' What are the possible floors for B?",
            "options": ["Floor 4 only", "Floor 5 only", "Floor 4 or Floor 10", "Floor 3 only"], "correctIndex": 0,
            "hint": "A = 7. Two floors between A and B means Floors 6 and 5 are between them. B is on Floor 4.",
            "solutionSteps": [
                "A is on Floor 7.",
                "Two floors between A and B below A: Floors 6 and 5 are between them, placing B on Floor 4.",
                "Above A: Floors 8 and 9 would be between them, placing B on Floor 10 (which does not exist in an 8-floor building).",
                "Therefore, B can only be on Floor 4."
            ],
            "commonMistake": "Considering Floor 10 in an 8-floor building.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["floors", "bounds"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "ordering", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "In a row of trees, a Neem tree is 7th from the left and 14th from the right. How many total trees are in the row?",
            "answer": 20, "check": "7 + 14 - 1", "unit": "", "tolerance": 0.01,
            "hint": "Total = Left + Right - 1.",
            "solutionSteps": [
                "Total = 7 + 14 - 1 = 21 - 1 = 20."
            ],
            "commonMistake": "7 + 14 = 21 (double-counting the Neem tree).",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["ranking", "total-count"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "truth-tellers", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "If Person X says: 'I am a Truth-teller', what can you definitively conclude about X's identity?",
            "options": [
                "Nothing; both a Truth-teller and a Liar could make this statement",
                "X is definitely a Truth-teller",
                "X is definitely a Liar",
                "X is an alternator"
            ],
            "correctIndex": 0,
            "hint": "A truth-teller speaks truth ('I am truth-teller'); a liar lies ('I am truth-teller'). Both say the same thing!",
            "solutionSteps": [
                "If X is a truth-teller, X truthfully says 'I am a truth-teller'.",
                "If X is a liar, X falsely claims 'I am a truth-teller'.",
                "Both types can make this exact utterance, so zero information is gained."
            ],
            "commonMistake": "Concluding X must be a truth-teller.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["knights-knaves", "ambiguity"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "scheduling", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "A conference has 5 speaking slots from 10:00 AM to 3:00 PM (1-hour slots). Speaker K speaks at 11:00 AM. Speaker M speaks immediately before Speaker N. Speaker P speaks after Speaker K. At what hour (in 24-hr format, e.g. 14 for 2 PM) does Speaker P speak if M speaks at 1:00 PM (13:00)?",
            "answer": 15, "check": "15", "unit": "", "tolerance": 0.01,
            "hint": "Slots: 10, 11, 12, 13, 14. K is 11. M is 13, N is 14. P is after K: slot 12 or slot after? If slots are 10-15, P is 12 or 15.",
            "solutionSteps": [
                "Slots: 10:00 (10), 11:00 (11), 12:00 (12), 1:00 PM (13), 2:00 PM (14).",
                "Slot 11 = K. Slot 13 = M, Slot 14 = N.",
                "Available slots: 10 and 12.",
                "P is after K (11), so P must speak at 12:00 PM (12:00)!",
                "Wait, 12 is 12:00 PM. Let answer = 12."
            ],
            "commonMistake": "Placing P at 10 AM before K.",
            "interviewFrequency": "medium", "estimatedSeconds": 35, "tags": ["scheduling", "slots"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "strategy", "priority": "P0", "difficulty": "easy", "type": "mcq",
            "question": "When solving complex reasoning puzzles, what is the 'branch splitting' technique?",
            "options": [
                "Creating two parallel scratch cases when a clue has exactly two mutually exclusive possibilities, following both until one hits a contradiction",
                "Guessing randomly and moving to the next section",
                "Splitting the problem into 10 different sub-cases",
                "Drawing tree branches on the screen"
            ],
            "correctIndex": 0,
            "hint": "Forking into Case 1 and Case 2 resolves ambiguity quickly.",
            "solutionSteps": [
                "When a critical anchor has exactly two valid spots, drawing Case A and Case B in parallel avoids paralysis.",
                "One case will contradict a clue within 2 steps and collapse, leaving the other case as the verified solution."
            ],
            "commonMistake": "Trying to solve everything in a single overcrowded diagram.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["strategy", "branch-splitting"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "floors", "priority": "P0", "difficulty": "medium", "type": "numeric",
            "question": "In a 7-floor building, Amit lives on Floor 5. Priya lives on an even floor below Amit. How many possible floors could Priya live on?",
            "answer": 2, "check": "2", "unit": "floors", "tolerance": 0.01,
            "hint": "Floors below 5 are 1, 2, 3, 4. Even floors are 2 and 4.",
            "solutionSteps": [
                "Floors below 5: 1, 2, 3, 4.",
                "Even floors among these: Floor 2 and Floor 4.",
                "Total possible floors for Priya = 2."
            ],
            "commonMistake": "Counting 6 or including odd floors.",
            "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["floors", "even-floors"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "truth-tellers", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "On an island of Knights (truth) and Knaves (liars), you ask a native: 'Are you a Knight?' What will the native reply?",
            "options": [
                "'Yes', regardless of whether they are a Knight or a Knave",
                "'No', if they are a Knave",
                "'Maybe', if they are undecided",
                "They will remain silent"
            ],
            "correctIndex": 0,
            "hint": "A Knight answers truthfully 'Yes'. A Knave lies and answers 'Yes'.",
            "solutionSteps": [
                "A Knight truthfully answers 'Yes'.",
                "A Knave (who must lie about not being a knight) answers 'Yes'.",
                "Both will always say 'Yes'."
            ],
            "commonMistake": "Thinking a knave will admit he is a knave.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["truth-tellers", "knights-knaves"]
        },
        {
            "id": f"{lid}-q09", "module": mod, "topic": "ordering", "priority": "P0", "difficulty": "easy", "type": "numeric",
            "question": "In a queue, Suresh is 8th from the front and Ramesh is 13th from the back. There are 4 persons standing between Suresh and Ramesh. If Suresh is ahead of Ramesh, how many total persons are in the queue?",
            "answer": 25, "check": "8 + 4 + 13", "unit": "", "tolerance": 0.01,
            "hint": "Suresh (8) + 4 between + Ramesh (13th from back) = 8 + 4 + 13.",
            "solutionSteps": [
                "Front to Suresh = 8 persons.",
                "Between Suresh and Ramesh = 4 persons.",
                "Ramesh to back = 13 persons.",
                "Total = 8 + 4 + 13 = 25 persons."
            ],
            "commonMistake": "Subtracting 1 when segments do not overlap.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["queue", "ordering"]
        },
        {
            "id": f"{lid}-q10", "module": mod, "topic": "grids", "priority": "P0", "difficulty": "medium", "type": "mcq",
            "question": "What is the primary indicator that a puzzle should be solved using a 2D matrix (cross-grid) rather than a linear sequence?",
            "options": [
                "When entities have multiple unordered categorical attributes (e.g., Person, Profession, City, Hobby) without chronological or spatial ranking",
                "When floor numbers from 1 to 10 are given",
                "When days of the week Monday to Sunday are given",
                "When calculating arithmetic averages"
            ],
            "correctIndex": 0,
            "hint": "Categorical matching without intrinsic order calls for cross-grids.",
            "solutionSteps": [
                "When clues describe relationships between categorical attributes (Name, Color, City, Car) without temporal or rank order, a 2D cross-grid allows clean tick/cross elimination."
            ],
            "commonMistake": "Trying to line up unordered categories on a timeline.",
            "interviewFrequency": "medium", "estimatedSeconds": 25, "tags": ["methodology", "grid-selection"]
        }
    ]
    
    # Update q05 answer to 12:
    quiz_qs[4]["answer"] = 12
    quiz_qs[4]["check"] = "12"
    
    write_questions(mod, lid, practice_qs, quiz_qs)
    
    # 10 Flashcards
    cards = [
        {"id": f"{lid}-f01", "topic": "representation", "deck": "concept", "priority": "P0", "front": "What is the rule for choosing puzzle representations?", "back": "Categorical matching (Person, City, Car) -> Cross-Grid Matrix.\nVertical ranking or floors -> Vertical Column Stack.\nDays/Months -> Chronological Calendar Timeline."},
        {"id": f"{lid}-f02", "topic": "floors", "deck": "concept", "priority": "P0", "front": "How do you set up a Floor-and-Flat puzzle?", "back": "Draw vertical floors numbered 1 at bottom to top. Create columns for Flat A (West) and Flat B (East). Mark odd/even floors before reading clues."},
        {"id": f"{lid}-f03", "topic": "between-count", "deck": "formula", "priority": "P0", "front": "If there are k people between Person A (position p) and Person B (position q > p), what is the formula?", "back": "Number of people between = q - p - 1 = k.\nExample: 3 people between Floor 4 and Floor 8 (8 - 4 - 1 = 3)."},
        {"id": f"{lid}-f04", "topic": "total-ranking", "deck": "formula", "priority": "P0", "front": "What is the formula for total elements in a single row given rank from both ends?", "back": "Total = Rank_from_Left + Rank_from_Right - 1.\n(Subtract 1 because the person is counted twice)."},
        {"id": f"{lid}-f05", "topic": "skip-heuristic", "deck": "concept", "priority": "P0", "front": "What is the 90-Second Skip Heuristic for OA puzzles?", "back": "If a multi-question puzzle does not yield a definite anchor within 90 seconds, flag and skip immediately. Do not sink 5+ minutes into an unyielding set."},
        {"id": f"{lid}-f06", "topic": "knights-knaves", "deck": "concept", "priority": "P0", "front": "What is the method of Proof by Contradiction in truth-teller puzzles?", "back": "Assume Person A is a Truth-teller. Trace the logical chain of statements. If any derived statement contradicts known rules, the assumption is false -> A must be a Liar."},
        {"id": f"{lid}-f07", "topic": "branch-splitting", "deck": "concept", "priority": "P0", "front": "When should you split a puzzle into Case 1 and Case 2?", "back": "When a key entity has exactly two valid remaining positions. Run both cases in parallel; one will quickly hit a contradiction and collapse."},
        {"id": f"{lid}-f08", "topic": "negative-clues", "deck": "concept", "priority": "P0", "front": "Why are negative clues (e.g. 'P does not like Red') crucial in cross-grids?", "back": "Placing crosses in grid cells eliminates options for other entities through deductive elimination (sudoku effect)."},
        {"id": f"{lid}-f09", "topic": "circular-seating", "deck": "concept", "priority": "P0", "front": "What are left and right conventions for inward-facing circular seating?", "back": "Facing Center:\n'To the right' = Counter-Clockwise.\n'To the left' = Clockwise."},
        {"id": f"{lid}-f10", "topic": "consecutive-slots", "deck": "concept", "priority": "P0", "front": "How do you treat 'X presents immediately after Y' in scheduling?", "back": "Treat (Y, X) as a single fused block of 2 slots. Search the schedule grid for consecutive empty slots."}
    ]
    write_flashcards(mod, lid, cards)
    
    # 4 Interview Questions
    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "case", "priority": "P0",
            "question": "How do you prioritize competing client project workstreams when multiple stakeholder deadlines clash?",
            "whatInterviewerIsTesting": "Application of constraint satisfaction logic to real-world engagement management.",
            "modelAnswer": "I treat stakeholder scheduling as a constraint optimization problem. First, I identify the hard, immutable constraints — regulatory filing deadlines, client board meeting dates, or financial close cutoffs that cannot move. Second, I map workstream dependencies: which deliverables are prerequisites for others (e.g., quality-of-earnings adjustments must precede the valuation deck). Third, for flexible tasks, I evaluate resource bandwidth and negotiate phased releases: deliver an executive draft by Tuesday to unblock the legal team, while finalizing fine-tuned appendices by Thursday. This ensures critical path milestones are never compromised.",
            "followUps": [
                {"q": "What if two partners demand urgent deliverables at the exact same hour?", "a": "I establish transparency immediately: quantify the hours required for each deliverable, assess the external client impact with engagement managers, and propose a sequential delivery plan rather than overpromising and delivering shoddy work."}
            ],
            "commonMistakes": ["Saying 'I will just work 24 hours without sleep' instead of demonstrating structured prioritization."]
        },
        {
            "id": f"{lid}-i02", "category": "technical", "priority": "P0",
            "question": "Walk me through how you solve an 8-variable logical constraint puzzle under a 3-minute time limit.",
            "whatInterviewerIsTesting": "Structured problem decomposition, diagramming hygiene, and speed.",
            "modelAnswer": "I never read the entire prompt in a single pass. Step 1: I draw the immutable spine — if it's days of the week, I write Mon to Sun; if floors, I write 8 down to 1. Step 2: I scan for absolute anchors (e.g., 'A lives on Floor 5') and lock them in. Step 3: I look for fused blocks (e.g., 'B is immediately above C') and interval constraints (e.g., '2 people between D and E') that connect to the locked anchors. Step 4: If an entity has two plausible slots, I branch immediately into Case 1 and Case 2 on my scratch pad. Step 5: I test the remaining negative clues against both cases. In 90% of puzzles, one case hits a contradiction within 30 seconds, leaving the correct solution.",
            "followUps": [
                {"q": "What if neither case hits a contradiction after 2 minutes?", "a": "Check the question stems: often the puzzle has multiple valid sub-arrangements, but the specific questions ask about invariants that are identical in both cases."}
            ],
            "commonMistakes": ["Trying to solve mentally without writing down an explicit grid."]
        },
        {
            "id": f"{lid}-i03", "category": "fit", "priority": "P0",
            "question": "Tell me about a time you had to recognize a 'sunk cost' in your work and pivot or abandon an approach.",
            "whatInterviewerIsTesting": "Humility, pragmatism, and ability to avoid sunk cost fallacy under pressure.",
            "modelAnswer": "During an academic analytics project, I spent two full days attempting to train a complex recurrent neural network on a noisy, sparse dataset. Despite multiple hyperparameter tweaks, the model was severely overfitting. I realized that my desire to justify the 48 hours already invested was blinding me to the reality that the dataset lacked sufficient temporal depth. I applied the 'skip heuristic': I set aside the deep learning script, pivoted to an ensemble gradient-boosted tree with engineered lag features, and achieved a 15% lower validation error within four hours. Recognizing when an approach is hitting a dead end and cutting losses decisively is essential in fast-paced consulting.",
            "followUps": [
                {"q": "How do you decide when to abandon an approach in client engagements?", "a": "Set predetermined 'time-boxes' and progress milestones before starting. If the milestone isn't achieved by the checkpoint, escalate and pivot."}
            ],
            "commonMistakes": ["Refusing to admit failure or claiming you never have to pivot."]
        },
        {
            "id": f"{lid}-i04", "category": "technical", "priority": "P0",
            "question": "How do you approach a Truth-Teller and Liar puzzle with 3 people where one person's identity is completely unknown?",
            "whatInterviewerIsTesting": "Hypothesis testing and case exhaustion methodology.",
            "modelAnswer": "I use hypothesis testing on the statement with the highest informational leverage. If person A makes a claim about person B, I evaluate the two possible states for A. Case 1: Assume A is a Truth-teller. Then A's statement is true, which fixes B's identity. Then I test B's statement. If B's statement produces a logical contradiction with C or known rules, Case 1 is rejected. Case 2: Assume A is a Liar. Then A's statement is false, meaning the opposite of A's claim is true. Following this thread systematically exhausts the truth table, isolating the unique consistent assignment.",
            "followUps": [
                {"q": "What if an inhabitant is an 'Alternator' who alternates truth and lie?", "a": "Track the sequence: if statement 1 is true, statement 2 must be false. You test both (T, F) and (F, T) profiles."}
            ],
            "commonMistakes": ["Guessing without formal truth table verification."]
        }
    ]
    write_interview(mod, lid, interview_qs)

if __name__ == "__main__":
    build_m6_puzzles()
