"""
Builds the remaining Batch 6 lessons:
1. m6-analytical-reasoning (P1)
2. m8-stats-for-analysts (P1)
3. m8-kpi-design (P1)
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
        json.dump({
            "lesson": lid,
            "module": mod,
            "practice": practice,
            "quiz": quiz
        }, f, indent=2, ensure_ascii=False)
    print(f"Wrote questions: {p}")

def write_flashcards(mod, lid, cards):
    p = f"src/content/flashcards/{mod}/{lid}.json"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump({
            "lesson": lid,
            "module": mod,
            "cards": cards
        }, f, indent=2, ensure_ascii=False)
    print(f"Wrote flashcards: {p}")

def write_interview(mod, lid, questions):
    p = f"src/content/interview/{mod}/{lid}.json"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump({
            "lesson": lid,
            "module": mod,
            "questions": questions
        }, f, indent=2, ensure_ascii=False)
    print(f"Wrote interview: {p}")

# =============================================================================
# 1. m6-analytical-reasoning (P1)
# =============================================================================
def build_m6_analytical_reasoning():
    lid = "m6-analytical-reasoning"
    mod = "m6"
    
    mdx = '''---
id: m6-analytical-reasoning
module: m6
title: "Analytical Reasoning: Statements, Assumptions & Inference"
priority: P1
estMinutes: 30
prerequisites: [m6-syllogisms]
days: []
jd: "Critically evaluate arguments, implicit assumptions, inferences, and courses of action in business assessments"
summary: "Master critical reasoning frameworks for verbal and analytical assessments: statement-assumption negation tests, statement-argument strength criteria, direct vs speculative inference, and course of action evaluation."
---

## TL;DR

<TLDR>

- **Assumptions** are unstated premises that the author *must* believe for the argument to hold. Test every assumption using the **Negation Test**: if negating the statement destroys the argument, the assumption is valid; if the argument survives, the assumption is invalid.
- **Inferences** are logical conclusions that *must* be 100% true based solely on the stated facts. Never bring outside world knowledge or speculative leaps ("probably", "might be") into inference questions.
- **Strong vs Weak Arguments:** Strong arguments are directly relevant, realistic, and address core operational trade-offs without relying on emotional appeals, vague generalities, or mere opinions.
- **Courses of Action:** A correct course of action must directly address the identified root problem and must be feasible without causing disproportionate collateral harm.
- In business analyst online assessments, critical reasoning tests your ability to separate verified facts from executive bias and ungrounded management claims.

</TLDR>

## Learning objectives

- Apply the Negation Test to isolate valid underlying assumptions with 100% precision.
- Distinguish between strictly deduced inferences and plausible but unproven external extrapolations.
- Evaluate the logical strength of competing business arguments using relevance and feasibility criteria.
- Assess executive courses of action for problem alignment, proportionality, and operational side-effects.
- Eliminate verbal reasoning distractor options under strict 60-second assessment constraints.

## Why this matters at PS

At Preferred Square, analysts review management presentations, market research reports, and founder claims where assumptions are frequently disguised as established facts. For example, a target firm might state: "Our app downloads grew 40%, proving that our marketing campaign was a massive success." A sharp analyst immediately identifies the unstated assumption — that app downloads translate directly into active, paying users and that downloads were caused by the campaign rather than seasonal baseline drift. Analytical reasoning is the core intellectual defense against sloppy commercial due diligence.

## L0 Intuition

Think of an analytical argument like a bridge across a river:

- **The Stated Premise** is the concrete pier on your side of the river (e.g., "Company X launched 5 new stores this quarter").
- **The Stated Conclusion** is the pier on the far side (e.g., "Company X will achieve higher net profit this fiscal year").
- **The Assumption** is the hidden steel beam supporting the roadway between them (e.g., "The new stores will generate positive operating cash flows exceeding their fixed setup costs").
- If that hidden beam is false (negated) — if the new stores bleed cash and drag down consolidated margins — the entire bridge collapses. If the bridge stands even when the beam is removed, it wasn't a load-bearing assumption.

## L1 Mechanics

### 1. Statement & Assumptions: The Negation Test
An assumption is an implicit premise taken for granted by the speaker.
- **Step 1:** Identify the explicit Premise and the explicit Conclusion.
- **Step 2:** Formulate the logical opposite (negation) of the candidate assumption.
- **Step 3:** Evaluate the argument with the negated statement.
  - If the conclusion becomes untenable or absurd, the assumption is **Implicit (Valid)**.
  - If the conclusion can still hold independently, the assumption is **Not Implicit (Invalid)**.

### 2. Statement & Inferences
An inference is a proposition that follows logically from the premises.
- **Golden Rule:** If it cannot be proven strictly from the text, it is incorrect — even if it is factually true in the real world.
- Watch out for extreme qualifiers: `always`, `never`, `all`, `solely`, `impossible`. Valid inferences typically preserve moderate probability qualifiers (`may`, `some`, `can`).

### 3. Statement & Arguments
When asked if an argument is "Strong" or "Weak":
- **Strong Argument:** Directly addresses the crux of the issue, cites verifiable cause-and-effect, and considers institutional feasibility.
- **Weak Argument:** Relies on personal opinion ("I feel this is unfair"), false analogies ("Country X did it, so we must"), or emotional rhetoric without economic substance.

### 4. Courses of Action
A valid business course of action must satisfy two tests:
1. **Root-Cause Alignment:** Does it solve or mitigate the immediate problem described?
2. **Operational Feasibility:** Is it actionable without triggering a catastrophe elsewhere in the business?

## L2 Worked examples

<WorkedExample
  title="Assumption Testing via Negation"
  time="3 min"
  difficulty="medium"
>

**Statement:** "The management of HexaCorp decided to replace 50 manual data entry clerks with an automated OCR invoice processing system to eliminate processing errors in vendor payouts."

**Candidate Assumption I:** An automated OCR invoice processing system makes fewer processing errors than manual data entry clerks.
**Candidate Assumption II:** The cost of implementing the OCR system is lower than the annual salary of 50 data entry clerks.

Evaluate which assumption(s) are implicit.

**Step-by-step resolution:**
1. Premise: Replacing 50 clerks with OCR.
2. Stated Objective / Conclusion: To eliminate processing errors in vendor payouts.
3. Test Assumption I:
   - Negate: "An automated OCR system does *not* make fewer errors than manual data entry clerks (it makes equal or more errors)."
   - If negated, replacing clerks with OCR to eliminate errors becomes completely illogical. The argument collapses. Therefore, Assumption I is **Implicit**.
4. Test Assumption II:
   - Negate: "The cost of implementing the OCR system is *not* lower (it is higher) than the clerks' salaries."
   - The stated objective was solely error elimination, not immediate financial cost savings. Even if the system is more expensive, management's stated goal of error reduction still stands. Therefore, Assumption II is **Not Implicit**.

Hence, only Assumption I is implicit.

<Result expr="1" value={1} />

</WorkedExample>

<WorkedExample
  title="Deducing Strict Inferences"
  time="3 min"
  difficulty="medium"
>

**Passage:** "In fiscal 2024, Zenith Logistics reported that 80% of its total freight revenue originated from interstate highway container trucking. However, due to fuel excise hikes and toll revisions, operating margins on highway trucking declined from 14% to 9%, while its rail-freight segment maintained a stable 18% operating margin."

Which of the following must be logically inferred?
- Option A: Rail freight generated higher gross profit in rupees than highway trucking in fiscal 2024.
- Option B: Fuel excise hikes and toll revisions affected highway trucking operating margins more severely than rail-freight margins.
- Option C: Zenith Logistics will shift 50% of its road freight volume to rail next year.
- Option D: Highway trucking remained Zenith Logistics' majority revenue contributor in fiscal 2024 despite margin compression.

**Step-by-step resolution:**
1. Evaluate Option A: Highway trucking represents 80% of revenue at 9% margin ($0.80 \\times 0.09 = 0.072$ of total revenue). Rail freight represents at most 20% of revenue at 18% margin ($0.20 \\times 0.18 = 0.036$). Highway trucking gross profit ($0.072$) is larger than rail ($0.036$). Option A claims rail generated higher gross profit, which is mathematically false.
2. Evaluate Option B: While plausible, the passage states margins declined due to fuel/toll revisions, but does not detail rail's fuel cost structure.
3. Evaluate Option C: Complete future speculation not stated in the text.
4. Evaluate Option D: 80% is an absolute majority (> 50%). The text explicitly confirms highway trucking was 80% of freight revenue in fiscal 2024. Hence, Option D is a strictly deduced fact.

Correct option is Option D (index 3).

<Result expr="3" value={3} />

</WorkedExample>

<WorkedExample
  title="Course of Action Feasibility"
  time="3 min"
  difficulty="easy"
>

**Problem Statement:** "A tier-1 IT services provider observed an unexpected spike in voluntary attrition among senior software architects (with 7+ years of domain experience), primarily driven by competitor headhunting offering 30% higher compensation packages."

**Proposed Course of Action I:** Immediately institute a blanket 40% salary hike across all 45,000 employees in the organization.
**Proposed Course of Action II:** Conduct targeted retention reviews for top-quartile performers in senior technical tracks, aligning compensation benchmarks and granting milestone-based retention bonuses.

Evaluate which course of action is viable:
- Action I fails the proportionality and feasibility test: a blanket 40% hike across 45,000 employees would decimate the firm's operating margin to solve a problem localized to senior architects.
- Action II directly targets the affected cohort with financially sustainable retention mechanisms.

Hence, only Course of Action II is viable (Code: 2).

<Result expr="2" value={2} />

</WorkedExample>

## Common mistakes

| Failure Mode | Flawed Approach | Correct Analytical Practice |
| :--- | :--- | :--- |
| **Common Sense Contamination** | Bringing real-world industry knowledge into an inference question. | Restrict evidence 100% to what is stated explicitly inside the question boundary. |
| **Confusing Plausibility with Necessity** | Marking an assumption valid because it "makes good business sense". | Apply the Negation Test: if the argument survives when negated, it is not a required assumption. |
| **Ignoring Scope Shifts** | Permitting premises about "revenue" to deduce conclusions about "profit". | Always verify that cost structures or intermediate variables are accounted for before accepting profitability claims. |
| **Extreme Language Traps** | Selecting inferences that claim something happens "invariably", "solely", or "permanently". | Prefer nuanced, bounded phrasing matching the degree of certainty in the prompt. |

## Practice questions

<PracticeSet lesson="m6-analytical-reasoning" />

## Mini quiz

<MiniQuiz lesson="m6-analytical-reasoning" />

## L3 Interview angle

<InterviewAngle lesson="m6-analytical-reasoning" />

## Further reading

<FurtherReading items={[
  { link: "khan-stats", note: "Formal logic, inductive vs deductive reasoning, and statistical fallacies." },
  { link: "case-interview-vc", note: "Critically assessing founder assertions and commercial diligence hypotheses." }
]} />
'''

    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "assumptions", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Statement: 'The state government has banned single-use plastic carry bags with immediate effect to curb urban waterlogging during monsoons.' Which assumption is implicit?",
            "options": [
                "Single-use plastic carry bags contribute significantly to choking municipal drainage systems.",
                "Citizens will stop purchasing groceries from open-air markets.",
                "Paper bag manufacturing capacity has doubled overnight.",
                "Waterlogging is solely caused by plastic waste."
            ],
            "correctIndex": 0,
            "hint": "Negate the connection between plastic carry bags and drainage clogging.",
            "solutionSteps": [
                "Premise: Ban plastic bags to curb urban waterlogging.",
                "Negation of Option 1: Plastic bags do NOT contribute to drainage clogging. If so, banning them to prevent waterlogging is pointless. Thus, Option 1 is implicit.",
                "Options 2, 3, and 4 are extreme or irrelevant."
            ],
            "commonMistake": "Selecting extreme assumptions containing 'solely' or unrelated supply chain claims.",
            "interviewFrequency": "high", "estimatedSeconds": 45, "tags": ["assumptions", "negation-test"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "inference", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Statement: 'All listed commercial banks in India are subject to RBI Cash Reserve Ratio (CRR) mandates. Bank ABC is a listed commercial bank in India.' What must be inferred?",
            "options": [
                "Bank ABC holds exactly 4.5% of its deposits in cash with RBI.",
                "Bank ABC is subject to RBI CRR mandates.",
                "Bank ABC is the most profitable commercial bank in India.",
                "Unlisted banks are exempt from all RBI regulations."
            ],
            "correctIndex": 1,
            "hint": "Classic syllogistic deduction: All X have Y. A is X.",
            "solutionSteps": [
                "Premise 1: All listed commercial banks in India -> subject to CRR.",
                "Premise 2: Bank ABC -> listed commercial bank in India.",
                "Conclusion: Bank ABC must be subject to CRR mandates.",
                "Other options introduce unstated rates (4.5%), profitability claims, or rules for unlisted banks."
            ],
            "commonMistake": "Importing actual current real-world CRR percentages into the logical deduction.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["deduction", "inference"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "arguments", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Statement: 'Should companies allow remote work for software developers permanently?' Argument I: 'Yes, because remote flexibility reduces office real estate overhead and widens the talent pool.' Argument II: 'No, because working from home makes employees lazy.' Which argument is strong?",
            "options": [
                "Only Argument I is strong",
                "Only Argument II is strong",
                "Both arguments are strong",
                "Neither argument is strong"
            ],
            "correctIndex": 0,
            "hint": "Look for economic substance and verifiable business trade-offs versus sweeping subjective stereotypes.",
            "solutionSteps": [
                "Argument I cites concrete cost factors (real estate overhead) and recruiting reach (talent pool) -> Strong.",
                "Argument II makes an unverified, derogatory generalization ('makes employees lazy') without objective empirical basis -> Weak.",
                "Therefore, only Argument I is strong."
            ],
            "commonMistake": "Treating emotional or personal workplace opinions as logically strong arguments.",
            "interviewFrequency": "medium", "estimatedSeconds": 40, "tags": ["arguments", "business-logic"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "course-of-action", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Problem: 'A quick-commerce company notices delivery rider accidents have risen 25% following the launch of a 10-minute delivery guarantee.' Course of Action I: 'Immediately suspend all delivery operations permanently.' Course of Action II: 'Re-evaluate route algorithmic dispatch times and remove punitive penalties for delayed delivery.' Which action is appropriate?",
            "options": [
                "Only Course of Action I",
                "Only Course of Action II",
                "Both I and II",
                "Neither I nor II"
            ],
            "correctIndex": 1,
            "hint": "Proportionality test: Does the action solve the root cause without killing the company?",
            "solutionSteps": [
                "Action I is disproportionate and economically destructive (shuts down the entire enterprise).",
                "Action II addresses the behavioral incentive driving speeding (algorithmic dispatch and punitive penalties) while keeping operations running.",
                "Thus, only Action II is a viable course of action."
            ],
            "commonMistake": "Approving extreme nuclear options that eliminate the business entirely.",
            "interviewFrequency": "high", "estimatedSeconds": 35, "tags": ["course-of-action", "feasibility"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "assumptions", "priority": "P1", "difficulty": "hard", "type": "mcq",
            "question": "Statement: 'By investing ₹50 Crore in solar rooftop installations across its manufacturing plants, Apex Textiles will reduce its energy bills by 30% over the next 5 years.' Which of the following is an essential assumption?",
            "options": [
                "Grid electricity tariffs will drop to zero in the next 5 years.",
                "Solar panel output and daylight hours across the plants will generate sufficient power to offset 30% of energy consumption.",
                "Apex Textiles will become the largest textile exporter in India.",
                "The government will subsidize 100% of the ₹50 Crore capital expenditure."
            ],
            "correctIndex": 1,
            "hint": "Apply the negation test to power generation feasibility.",
            "solutionSteps": [
                "Negate Option 2: Solar installations will NOT generate enough electricity to offset 30% of power needs.",
                "If negated, reducing energy bills by 30% becomes impossible. The claim collapses.",
                "Hence, Option 2 is an essential implicit assumption."
            ],
            "commonMistake": "Assuming government subsidies or market leadership without textual evidence.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["assumptions", "energy"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "cause-and-effect", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Event A: 'Global crude oil prices spiked 40% due to geopolitical tensions in the Middle East.' Event B: 'Indian aviation companies raised domestic passenger airfares by 15%.' What is the relationship?",
            "options": [
                "Event A is the cause and Event B is its effect",
                "Event B is the cause and Event A is its effect",
                "Both are effects of independent causes",
                "Both are independent causes with no connection"
            ],
            "correctIndex": 0,
            "hint": "Aviation turbine fuel (ATF) accounts for 35-40% of an airline's operating expenses.",
            "solutionSteps": [
                "Global crude oil spikes directly increase Aviation Turbine Fuel (ATF) input costs.",
                "Airlines pass on higher fuel costs to passengers via fuel surcharges and ticket price hikes.",
                "Therefore, Event A is the cause and Event B is the direct economic effect."
            ],
            "commonMistake": "Treating macroeconomic input price shocks and consumer price adjustments as unrelated.",
            "interviewFrequency": "high", "estimatedSeconds": 40, "tags": ["cause-effect", "macro"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "inference", "priority": "P1", "difficulty": "hard", "type": "mcq",
            "question": "Statement: 'In a sample of 500 fintech startups founded in Bangalore between 2020 and 2023, every startup that achieved operating profitability had a customer acquisition cost (CAC) payback period of under 8 months.' Which of the following CANNOT be inferred?",
            "options": [
                "No startup with a 14-month CAC payback period in the sample was operating profitable.",
                "A CAC payback period under 8 months guarantees that a startup will become operating profitable.",
                "Some startups in the sample achieved operating profitability.",
                "CAC payback duration is correlated with profitability in this sample."
            ],
            "correctIndex": 1,
            "hint": "A necessary condition is not a sufficient condition (Profit -> Payback < 8 months does not mean Payback < 8 months -> Profit).",
            "solutionSteps": [
                "Text states: Profitable -> Payback < 8 months (Payback < 8 is a necessary condition).",
                "Option 2 asserts that Payback < 8 months is sufficient to guarantee profit. This is a classic converse error and cannot be inferred.",
                "Option 1 is the contrapositive: Payback >= 8 -> Not Profitable (Valid).",
                "Thus, Option 2 is the statement that CANNOT be inferred."
            ],
            "commonMistake": "Confusing necessary conditions with sufficient conditions.",
            "interviewFrequency": "high", "estimatedSeconds": 50, "tags": ["logic", "contrapositive"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "arguments", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Statement: 'Should the central bank introduce strict loan-to-value caps on commercial real estate lending?' Argument I: 'Yes, to prevent speculative asset bubbles and protect the banking system from systemic default risks.' Argument II: 'No, because developers will feel offended.' Which argument is strong?",
            "options": [
                "Only Argument I is strong",
                "Only Argument II is strong",
                "Both arguments are strong",
                "Neither argument is strong"
            ],
            "correctIndex": 0,
            "hint": "Evaluate regulatory and financial stability objectives versus personal sentiment.",
            "solutionSteps": [
                "Argument I focuses on systemic financial stability and credit risk mitigation -> Strong.",
                "Argument II cites subjective emotional offense of developers, which has zero prudential relevance -> Weak.",
                "Hence, only Argument I is strong."
            ],
            "commonMistake": "Weighing emotional reactions equally against prudential banking regulations.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["banking", "arguments"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "course-of-action", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Statement: 'Customer service call wait times at an online brokerage surged from 45 seconds to 18 minutes on volatile market days, leading to heavy client dissatisfaction.' Which course of action is most appropriate?",
            "options": [
                "Deploy an automated AI voicebot for routine balance and order-status inquiries, reserving live human brokers for complex trading escalations.",
                "Disconnect incoming phone lines on days when the Nifty fluctuates by more than 2%.",
                "Tell clients to stop calling during market hours.",
                "Fire all existing customer support agents immediately."
            ],
            "correctIndex": 0,
            "hint": "Which action solves call queuing bottlenecks without abandoning customer service obligations?",
            "solutionSteps": [
                "Option 1 deflects standard high-volume low-complexity queries to automated channels, freeing human bandwidth for complex requests.",
                "Options 2, 3, and 4 violate regulatory fiduciary norms and damage client trust irrevocably.",
                "Therefore, Option 1 is the only sound course of action."
            ],
            "commonMistake": "Selecting reactive defensive actions that harm customer relationships.",
            "interviewFrequency": "high", "estimatedSeconds": 35, "tags": ["operations", "course-of-action"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "assumptions", "priority": "P1", "difficulty": "hard", "type": "mcq",
            "question": "Statement: 'To improve employee productivity, Zenith Consulting has decided to sponsor annual gym memberships for all consultants.' What is the underlying assumption?",
            "options": [
                "Physical fitness and regular exercise positively impact workplace productivity and energy levels.",
                "All employees currently suffer from severe health complications.",
                "Gym memberships will replace annual performance bonus payouts.",
                "Consultants will work 18 hours every day if they attend the gym."
            ],
            "correctIndex": 0,
            "hint": "Apply the negation test to the link between fitness and workplace productivity.",
            "solutionSteps": [
                "Negate Option 1: Physical fitness and exercise do NOT impact workplace productivity.",
                "If negated, sponsoring gym memberships specifically to improve productivity has no logical rationale.",
                "Options 2, 3, and 4 make unwarranted extreme leaps."
            ],
            "commonMistake": "Assuming extreme unstated corporate motives like eliminating cash bonuses.",
            "interviewFrequency": "medium", "estimatedSeconds": 40, "tags": ["assumptions", "hr"]
        }
    ]

    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "negation-test", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the primary diagnostic function of the Negation Test in critical reasoning?",
            "options": [
                "To determine whether an unstated assumption is strictly necessary for an argument's conclusion to hold",
                "To disprove mathematical formulas in data interpretation",
                "To prove that the author is lying intentionally",
                "To calculate the probability of a market crash"
            ],
            "correctIndex": 0,
            "hint": "If the negated assumption destroys the conclusion, the assumption is necessary.",
            "solutionSteps": [
                "The negation test isolates necessary implicit premises.",
                "If negating a premise breaks the argument's logic, that premise is a load-bearing assumption."
            ],
            "commonMistake": "Thinking the negation test is used to prove factual truth rather than structural necessity.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["negation-test", "core-concept"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "inferences", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Which word in an answer option is most frequently a red flag for an invalid inference in analytical reasoning?",
            "options": [
                "Invariably (or Always)",
                "Likely",
                "May",
                "Indicates"
            ],
            "correctIndex": 0,
            "hint": "Absolute qualifiers require 100% airtight universal proof in the passage.",
            "solutionSteps": [
                "'Invariably' is an absolute universal claim.",
                "Unless the passage states an absolute universal law, absolute words create ungrounded claims."
            ],
            "commonMistake": "Ignoring extreme qualifiers when scanning fast through multiple choice options.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["inferences", "qualifiers"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "arguments", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Which of the following defines a logically 'Weak' argument?",
            "options": [
                "An argument based on personal emotional bias, vague moralizing, or irrelevant analogies",
                "An argument that cites audited financial statements",
                "An argument that presents two sides of an economic trade-off",
                "An argument backed by controlled empirical testing"
            ],
            "correctIndex": 0,
            "hint": "Weak arguments lack objective causal grounding and rely on emotional rhetoric.",
            "solutionSteps": [
                "A weak argument fails to establish relevant causal linkage to the prompt's central premise.",
                "Emotional appeals and unfounded generalizations represent classic weak arguments."
            ],
            "commonMistake": "Confusing passionate emotional rhetoric with analytical strength.",
            "interviewFrequency": "medium", "estimatedSeconds": 25, "tags": ["arguments", "fallacies"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "contrapositive", "priority": "P1", "difficulty": "hard", "type": "mcq",
            "question": "If statement 'If Company X achieves EBITDA margin > 25%, it qualifies for low-cost debt financing' is true, which statement must also be true?",
            "options": [
                "If Company X does not qualify for low-cost debt financing, its EBITDA margin is not > 25%.",
                "If Company X qualifies for low-cost debt financing, its EBITDA margin must be > 25%.",
                "If Company X has EBITDA margin of 20%, it can never borrow debt.",
                "Low-cost debt guarantees an EBITDA margin > 25%."
            ],
            "correctIndex": 0,
            "hint": "The contrapositive of (P implies Q) is (~Q implies ~P).",
            "solutionSteps": [
                "P -> Q: (EBITDA > 25%) -> (Qualifies for low-cost debt).",
                "The contrapositive ~Q -> ~P is logically equivalent: (Does not qualify) -> (EBITDA <= 25%).",
                "Option 1 exactly mirrors the contrapositive rule."
            ],
            "commonMistake": "Selecting the converse (Q -> P), which is a formal logical fallacy.",
            "interviewFrequency": "high", "estimatedSeconds": 35, "tags": ["contrapositive", "formal-logic"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "course-of-action", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What are the two foundational criteria for evaluating a correct business Course of Action?",
            "options": [
                "Direct problem mitigation and operational feasibility without excessive collateral disruption",
                "Maximum speed and aggressive cost cutting regardless of legal compliance",
                "Public relations popularity and short-term stock price momentum",
                "Unanimous approval by junior staff members"
            ],
            "correctIndex": 0,
            "hint": "A viable business solution must actually solve the root problem and be realistically implementable.",
            "solutionSteps": [
                "Step 1: Direct root-cause alignment (does it alleviate the stated issue?).",
                "Step 2: Proportional feasibility (can the company execute it without fatal side effects?)."
            ],
            "commonMistake": "Selecting sensational or retaliatory actions that ignore long-term corporate viability.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["course-of-action", "framework"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "fallacies", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "An analyst claims: 'Consumer goods company Y saw revenue rise 15% after sponsoring a cricket tournament; therefore, sports sponsorship always delivers positive ROI.' What fallacy is this?",
            "options": [
                "False cause (Post hoc ergo propter hoc) and hasty generalization",
                "Circular reasoning (Begging the question)",
                "Ad hominem attack",
                "Sunk cost fallacy"
            ],
            "correctIndex": 0,
            "hint": "Correlation or sequential timing does not prove universal causal efficacy.",
            "solutionSteps": [
                "Assuming sequential occurrence proves causation is post hoc ergo propter hoc.",
                "Extrapolating a single event into an 'always delivers' rule is hasty generalization."
            ],
            "commonMistake": "Confusing temporal correlation with universal causal proof.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["fallacies", "causation"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "syllogism-connection", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Which of the following statements represents an unstated value judgment rather than an objective inference?",
            "options": [
                "Company A is the best and most ethical firm in the retail industry.",
                "Company A's reported revenues increased by 12% year-on-year.",
                "Company A operates 45 retail stores across Maharashtra.",
                "Company A employs 1,200 full-time staff members."
            ],
            "correctIndex": 0,
            "hint": "'Best' and 'most ethical' are normative subjective opinions, not verifiable facts.",
            "solutionSteps": [
                "Revenues, store counts, and employee counts are audited quantitative facts.",
                "'Best and most ethical' is a subjective value judgment that cannot be an objective inference without explicit defined criteria."
            ],
            "commonMistake": "Accepting corporate PR slogans as factual analytical inferences.",
            "interviewFrequency": "medium", "estimatedSeconds": 25, "tags": ["subjectivity", "inference"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "assumption-scope", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "When assessing whether an assumption is implicit, what must be done if the prompt does not mention price elasticity or market share?",
            "options": [
                "Reject any candidate assumption that depends critically on unmentioned market share dynamics unless strictly entailed",
                "Assume market share is 50% by default",
                "Look up actual real-world market share data on Google",
                "Assume the largest company has monopoly power"
            ],
            "correctIndex": 0,
            "hint": "Assessment boundaries are strictly limited to the text provided in the prompt.",
            "solutionSteps": [
                "Analytical reasoning questions are self-contained universes.",
                "Assumptions that bring in unmentioned external economic concepts without logical textual foundation are invalid."
            ],
            "commonMistake": "Speculating on unmentioned industry factors and justifying them via personal background knowledge.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["scope", "assumptions"]
        }
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "negation-test", "deck": "concept", "priority": "P1", "front": "What is the Negation Test for assumptions?", "back": "Formulate the opposite of the candidate assumption. If negating it invalidates the argument's conclusion, the assumption is necessary (implicit)."},
        {"id": f"{lid}-f02", "topic": "inference-rule", "deck": "concept", "priority": "P1", "front": "What is the Golden Rule of Inferences?", "back": "An inference must be 100% deducible strictly from the passage text. Outside real-world knowledge cannot be used."},
        {"id": f"{lid}-f03", "topic": "contrapositive", "deck": "formula", "priority": "P1", "front": "What is the contrapositive of (P implies Q)?", "back": "(Not Q) implies (Not P). It is logically equivalent to the original statement."},
        {"id": f"{lid}-f04", "topic": "fallacy-post-hoc", "deck": "concept", "priority": "P1", "front": "What is the Post Hoc Ergo Propter Hoc fallacy?", "back": "Assuming that because Event B followed Event A, Event A must have caused Event B (confusing sequence with causation)."},
        {"id": f"{lid}-f05", "topic": "strong-argument", "deck": "concept", "priority": "P1", "front": "What makes an argument logically 'Strong'?", "back": "Direct causal relevance to the prompt, economic realism, and consideration of core structural trade-offs."},
        {"id": f"{lid}-f06", "topic": "weak-argument", "deck": "concept", "priority": "P1", "front": "What makes an argument logically 'Weak'?", "back": "Reliance on subjective emotions, personal opinions, ungrounded generalities, or false analogies."},
        {"id": f"{lid}-f07", "topic": "course-of-action", "deck": "concept", "priority": "P1", "front": "What two tests must a valid Course of Action pass?", "back": "1. Root-Cause Alignment (solves the issue).\n2. Operational Feasibility (actionable without causing fatal side effects)."},
        {"id": f"{lid}-f08", "topic": "qualifier-red-flag", "deck": "concept", "priority": "P1", "front": "Why are words like 'all', 'never', 'solely' dangerous in inferences?", "back": "They make absolute universal claims that are rarely supported by nuanced business passages."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P1",
            "question": "How do you evaluate whether a client's business forecast relies on unstated assumptions versus verified operational facts?",
            "whatInterviewerIsTesting": "Ability to apply rigorous analytical due diligence to financial and commercial models.",
            "modelAnswer": "I deconstruct the client's thesis into explicit premises and stated conclusions, then apply the Negation Test to each intermediate bridge. For example, if a management deck forecasts a 20% revenue expansion based on hiring 50 new sales reps, the unstated assumption is that current rep productivity will not dilute and territory capacity is not saturated. I negate that: 'What if new territories produce 40% lower pipeline?' If the model's target fails under that condition, the entire growth projection hinges on an unverified operational assumption. I then request cohort-level rep ramp data and historical territory saturation metrics to stress-test the assumption before accepting the model.",
            "followUps": [
                {"q": "What if the client does not have cohort ramp data?", "a": "I build a sensitivity table showing the breakeven rep productivity required to cover their incremental base salaries."}
            ],
            "commonMistakes": ["Accepting executive revenue targets without isolating the underlying driver assumptions."]
        },
        {
            "id": f"{lid}-i02", "category": "case", "priority": "P1",
            "question": "A portfolio company reports a 30% jump in website visits following a ₹2 Crore TV ad campaign and concludes that the campaign drove customer acquisition. How would you dissect this claim?",
            "whatInterviewerIsTesting": "Distinguishing correlation from causation and identifying confounding variables.",
            "modelAnswer": "This is a classic 'Post hoc ergo propter hoc' assertion. To evaluate it, I investigate three alternative explanations: First, seasonal baseline drift — did traffic rise during this exact calendar window last year due to festival demand? Second, concurrent marketing activities — did performance marketing spend, influencer campaigns, or PR events launch simultaneously? Third, conversion quality — did this 30% traffic surge generate qualified signups and paying transactions, or did it bounce immediately? Unless we isolate the campaign via branded organic search lift in regional TV broadcast clusters versus non-broadcast control regions, attributing acquisition solely to the TV campaign is an ungrounded inference.",
            "followUps": [
                {"q": "How would you design a control group test?", "a": "Compare website conversion rates in markets where the TV ad aired against matched control cities where the ad did not air during the same 4-week window."}
            ],
            "commonMistakes": ["Assuming that sequential timing automatically proves advertising causality."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P1",
            "question": "In assessment tests, how do you manage time on lengthy statement-argument and inference passages?",
            "whatInterviewerIsTesting": "Assessment execution strategy and structured triage speed under time pressure.",
            "modelAnswer": "I use a reverse-reading framework. Rather than reading the dense paragraph first, I read the question stem and the candidate assumptions or inferences. This primes my attention to look for specific logical bridges — such as cost drivers or operational constraints. While evaluating options, I immediately eliminate choices with extreme universal qualifiers like 'always', 'solely', or 'impossible' unless the text explicitly states a deterministic law. For assumptions, I run the 10-second Negation Test: negate the option mentally; if the author's argument collapses, it is the correct answer. This allows me to answer critical reasoning questions in 40 to 50 seconds with high accuracy.",
            "followUps": [
                {"q": "What do you do if two options both seem plausible?", "a": "I select the one that stays strictly within the text boundary without requiring external business facts."}
            ],
            "commonMistakes": ["Reading the entire paragraph multiple times before looking at the options."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

# =============================================================================
# 2. m8-stats-for-analysts (P1)
# =============================================================================
def build_m8_stats_for_analysts():
    lid = "m8-stats-for-analysts"
    mod = "m8"
    
    mdx = '''---
id: m8-stats-for-analysts
module: m8
title: "Statistics for Analysts"
priority: P1
estMinutes: 30
prerequisites: [m5-averages, m5-probability]
days: []
jd: "Apply statistical distributions, hypothesis testing, confidence intervals, and regression metrics to business data"
summary: "Foundational statistics for commercial analytics: mean vs median in skewed distributions, variance and standard deviation, normal distribution empirical rule, p-values and hypothesis testing, and regression R-squared interpretation."
---

## TL;DR

<TLDR>

- **Mean vs Median:** In skewed financial data (e.g., salaries, customer deal sizes, home prices), the **median** is the robust measure of central tendency because the arithmetic mean is distorted by extreme outliers.
- **Empirical Rule (68-95-99.7):** For normal distributions:
  - $\\mu \\pm 1\\sigma$: ~68.27% of observations.
  - $\\mu \\pm 2\\sigma$: ~95.45% of observations.
  - $\\mu \\pm 3\\sigma$: ~99.73% of observations.
- **Hypothesis Testing:** $H_0$ (null hypothesis: no real effect) vs $H_1$ (alternative hypothesis). A **p-value < 0.05** indicates that if the null hypothesis were true, observing such extreme data has under 5% probability; we reject $H_0$ as statistically significant.
- **Type I vs Type II Error:** Type I error ($\alpha$) is a false positive (rejecting a true null). Type II error ($\beta$) is a false negative (failing to reject a false null). Power is $1 - \beta$.
- **Regression Metrics:** $R^2$ represents the proportion of variance in the dependent variable explained by the independent variables ($0 \\le R^2 \\le 1$). Correlation does not imply causation.

</TLDR>

## Learning objectives

- Select appropriate summary metrics (mean, median, trimmed mean) based on data skewness and tail outliers.
- Apply the Empirical Rule and Z-scores to identify statistical anomalies and calculate distribution probabilities.
- Formulate null and alternative hypotheses and interpret p-values in A/B tests and operational experiments.
- Distinguish between Type I and Type II errors and explain business trade-offs in risk management.
- Evaluate linear regression summaries ($R^2$, adjusted $R^2$, t-statistics, and p-values) for pricing and demand models.

## Why this matters at PS

At Preferred Square, analysts analyze commercial datasets that are rarely textbook bell curves. Customer revenue distributions in B2B SaaS are heavily right-skewed — where top 5% enterprise accounts generate 60% of Annual Recurring Revenue (ARR). Reporting a simple arithmetic average deal size misleads client executive teams on customer unit economics. Furthermore, when evaluating client marketing campaigns or supply chain pilot programs, analysts must determine whether a 4% margin uplift is statistically significant or merely sampling noise.

## L0 Intuition

Imagine you walk into a cafe with 10 people whose average annual salary is ₹12 Lakh. Suddenly, Mukesh Ambani walks into the cafe.

- The **mean salary** in the room instantly surges to ₹500 Crore. If a financial analyst concludes "the average customer in this cafe is a billionaire," their business recommendation to sell ₹50 Lakh luxury watches will fail.
- The **median salary** remains virtually unchanged at ₹12 Lakh, accurately reflecting the economic reality of 10 out of the 11 people in the room.
- Statistical discipline prevents you from letting a single extreme data point distort entire corporate strategies.

## L1 Mechanics

### 1. Measures of Dispersion
- **Sample Variance ($s^2$):**
  $$s^2 = \\frac{\\sum_{i=1}^{n} (x_i - \\bar{x})^2}{n - 1}$$
- **Sample Standard Deviation ($s$):**
  $$s = \\sqrt{s^2}$$
- **Coefficient of Variation (CV):**
  $$CV = \\frac{s}{\\bar{x}} \\times 100$$
  CV allows apples-to-apples risk comparison across assets with different price scales.

### 2. Standardized Scores (Z-score)
$$z = \\frac{x - \\mu}{\\sigma}$$
A Z-score indicates how many standard deviations an observation falls above or below the population mean. In a standard normal distribution, observations with $|z| > 3$ are typically flagged as statistical anomalies.

### 3. Hypothesis Testing Framework
1. **Formulate Hypotheses:**
   - $H_0: \\mu_{treatment} = \\mu_{control}$ (no effect)
   - $H_1: \\mu_{treatment} \\ne \\mu_{control}$ (two-tailed) or $\\mu_{treatment} > \\mu_{control}$ (one-tailed)
2. **Calculate Test Statistic ($t$ or $z$):**
   $$t = \\frac{\\bar{x}_1 - \\bar{x}_2}{\\sqrt{\\frac{s_1^2}{n_1} + \\frac{s_2^2}{n_2}}}$$
3. **Decision Rule:** Reject $H_0$ if $p < \\alpha$ (typically $\\alpha = 0.05$).

### 4. Ordinary Least Squares (OLS) Regression
$$y = \\beta_0 + \\beta_1 x + \\epsilon$$
- **$R^2$ (Coefficient of Determination):**
  $$R^2 = 1 - \\frac{SS_{res}}{SS_{tot}} = \\frac{SS_{reg}}{SS_{tot}}$$
- If $R^2 = 0.75$, 75% of the variation in $y$ is explained by the linear relationship with $x$.

## L2 Worked examples

<WorkedExample
  title="Mean vs Median under Skewness"
  time="4 min"
  difficulty="easy"
>

A boutique financial consultancy has 7 employees with the following annual compensation (in ₹ Lakh):
`[10, 12, 12, 14, 15, 18, 98]`

Calculate:
1. The arithmetic mean compensation.
2. The median compensation.
3. The absolute difference between mean and median.

**Step-by-step resolution:**
1. Sum of salaries:
   $$10 + 12 + 12 + 14 + 15 + 18 + 98 = 179$$
   $$\\text{Mean} = \\frac{179}{7} \\approx 25.5714 \\text{ Lakh}$$
2. Median:
   Sorted array: `[10, 12, 12, 14, 15, 18, 98]`
   With $n = 7$, median is the 4th element:
   $$\\text{Median} = 14.0 \\text{ Lakh}$$
3. Difference:
   $$\\text{Mean} - \\text{Median} = 25.5714 - 14.0 = 11.5714 \\text{ Lakh}$$

The single partner salary (₹98 Lakh) inflates the arithmetic mean by over ₹11.57 Lakh above the median experience of the staff.

<Result expr="14.0" value={14.0} />

</WorkedExample>

<WorkedExample
  title="Empirical Rule Probability Calculation"
  time="4 min"
  difficulty="medium"
>

Daily trading volume for a mid-cap manufacturing stock is normally distributed with a mean ($\\mu$) of 500,000 shares and a standard deviation ($\\sigma$) of 50,000 shares.

What is the expected percentage of trading days where volume falls between 450,000 shares and 600,000 shares?

**Step-by-step resolution:**
1. Determine Z-scores for the bounds:
   $$z_{low} = \\frac{450,000 - 500,000}{50,000} = -1.0$$
   $$z_{high} = \\frac{600,000 - 500,000}{50,000} = +2.0$$
2. Recall normal distribution areas from Empirical Rule:
   - Between $\\mu$ and $\\mu - 1\\sigma$: $\\frac{68.27\\%}{2} = 34.135\\%$
   - Between $\\mu$ and $\\mu + 2\\sigma$: $\\frac{95.45\\%}{2} = 47.725\\%$
3. Total percentage between $-1\\sigma$ and $+2\\sigma$:
   $$\\text{Percentage} = 34.135\\% + 47.725\\% = 81.86\\%$$

<Result expr="81.86" value={81.86} />

</WorkedExample>

<WorkedExample
  title="Interpreting Regression R-Squared"
  time="3 min"
  difficulty="easy"
>

An analyst regresses weekly marketing ad spend ($x$) against retail store sales ($y$) across 52 weeks.
The resulting regression output reports:
- Total Sum of Squares ($SS_{tot}$): 500,000
- Residual Sum of Squares ($SS_{res}$): 125,000

Calculate the $R^2$ metric of this model (in percentage form, $0$ to $100\\%$).

**Step-by-step resolution:**
1. Formula:
   $$R^2 = 1 - \\frac{SS_{res}}{SS_{tot}}$$
2. Substitute values:
   $$R^2 = 1 - \\frac{125,000}{500,000} = 1 - 0.25 = 0.75$$
3. Percentage form:
   $$0.75 \\times 100 = 75.0\\%$$

Thus, 75% of the total variance in weekly retail store sales is explained by marketing ad spend.

<Result expr="75.0" value={75.0} />

</WorkedExample>

## Common mistakes

| Failure Mode | Flawed Approach | Correct Analytical Practice |
| :--- | :--- | :--- |
| **Using Mean on Skewed Data** | Reporting arithmetic average revenue per user (ARPU) when 1% of whales generate 80% of revenue. | Report both median and interquartile range (IQR) alongside mean to highlight skewness. |
| **P-value Misinterpretation** | Claiming that $p = 0.03$ means "there is a 97% probability that the alternative hypothesis is true". | A p-value is the probability of observing data at least as extreme under the assumption that $H_0$ is true. |
| **Confusing Correlation with Causation** | Assuming high $R^2$ proves that $x$ causes $y$. | Check for omitted variable bias, reverse causality, and confounding economic factors. |
| **Sample Size Neglect in A/B Testing** | Declaring a conversion rate win after 30 visitors because $p < 0.05$. | Ensure minimum sample size powered to detect minimum detectable effect (MDE) before running hypothesis tests. |

## Practice questions

<PracticeSet lesson="m8-stats-for-analysts" />

## Mini quiz

<MiniQuiz lesson="m8-stats-for-analysts" />

## L3 Interview angle

<InterviewAngle lesson="m8-stats-for-analysts" />

## Further reading

<FurtherReading items={[
  { link: "khan-stats", note: "Interactive modules on hypothesis testing, p-values, and linear regression." },
  { link: "pandas-docs", note: "Using DataFrame.describe(), quantile(), and scipy.stats in Python." }
]} />
'''

    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "central-tendency", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "Find the median of the following set of client deal sizes (in ₹ Crore): 4.5, 6.0, 2.0, 9.5, 3.0, 15.0, 8.0.",
            "answer": 6.0, "check": "float(sorted([4.5, 6.0, 2.0, 9.5, 3.0, 15.0, 8.0])[3])", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Sort the 7 values and pick the 4th item.",
            "solutionSteps": [
                "Sorted array: [2.0, 3.0, 4.5, 6.0, 8.0, 9.5, 15.0].",
                "With n = 7, median is the 4th value: 6.0."
            ],
            "commonMistake": "Calculating the arithmetic mean instead of sorting for the median.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["median", "central-tendency"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "z-score", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "An equity fund has an annualized return of 18% with a standard deviation of 4%. A benchmark market return is 10%. Calculate the Z-score of this fund's performance relative to the market distribution (mean = 10%, SD = 4%).",
            "answer": 2.0, "check": "float((18 - 10) / 4)", "unit": "", "tolerance": 0.01,
            "hint": "Z = (X - mu) / sigma.",
            "solutionSteps": [
                "Z = (X - mu) / sigma.",
                "Z = (18 - 10) / 4 = 8 / 4 = 2.0."
            ],
            "commonMistake": "Dividing by variance instead of standard deviation.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["z-score", "dispersion"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "empirical-rule", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A production line fills beverage cans with a mean volume of 330 ml and a standard deviation of 5 ml. Assuming a normal distribution, what percentage of cans contain between 320 ml and 340 ml?",
            "answer": 95.45, "check": "float(95.45)", "unit": "%", "tolerance": 0.1,
            "hint": "320 to 340 ml corresponds to mu - 2*sigma to mu + 2*sigma.",
            "solutionSteps": [
                "320 = 330 - 2(5) -> mu - 2*sigma.",
                "340 = 330 + 2(5) -> mu + 2*sigma.",
                "By the empirical rule for a normal distribution, ~95.45% of data falls within 2 standard deviations of the mean."
            ],
            "commonMistake": "Using 68% (1 standard deviation) instead of 95.45% (2 standard deviations).",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["normal-distribution", "empirical-rule"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "hypothesis-testing", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "In an A/B test for a landing page checkout button, the test produces a p-value of 0.018 against a significance threshold of alpha = 0.05. What is the correct business conclusion?",
            "options": [
                "Reject the null hypothesis; the observed conversion rate improvement is statistically significant.",
                "Accept the null hypothesis; there is an 18% chance the button is broken.",
                "Conclude that 98.2% of future visitors will click the button.",
                "Retest because p-values below 0.05 indicate invalid test data."
            ],
            "correctIndex": 0,
            "hint": "When p < alpha, we reject H0.",
            "solutionSteps": [
                "Since p = 0.018 < alpha (0.05), we reject the null hypothesis (H0).",
                "The result is statistically significant at the 5% significance level, suggesting the button design difference is unlikely to be pure sampling noise."
            ],
            "commonMistake": "Interpreting p = 0.018 as an 18% probability or confusing it with conversion rate.",
            "interviewFrequency": "high", "estimatedSeconds": 35, "tags": ["ab-testing", "p-value"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "regression", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "If the correlation coefficient between promotional spend and quarterly revenue is r = 0.80, what is the coefficient of determination (R^2) in percentage form?",
            "answer": 64.0, "check": "float((0.80 ** 2) * 100)", "unit": "%", "tolerance": 0.01,
            "hint": "In simple linear regression, R^2 = r^2.",
            "solutionSteps": [
                "R^2 = r^2 = 0.80^2 = 0.64.",
                "In percentage: 0.64 * 100 = 64.0%."
            ],
            "commonMistake": "Reporting r directly (80%) instead of squaring it to find R^2.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["correlation", "r-squared"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "type-errors", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "A fraud detection algorithm flags a legitimate banking transaction as fraudulent and blocks the customer's card. In statistical hypothesis testing (where H0: Transaction is Legitimate), what type of error has occurred?",
            "options": [
                "Type I Error (False Positive)",
                "Type II Error (False Negative)",
                "Standard Error",
                "Sampling Bias"
            ],
            "correctIndex": 0,
            "hint": "Rejecting a true null hypothesis is a Type I error.",
            "solutionSteps": [
                "H0 is that the transaction is legitimate (true state).",
                "The algorithm rejected H0 and flagged it as fraud.",
                "Rejecting a true null hypothesis is a Type I error (False Positive)."
            ],
            "commonMistake": "Confusing Type I (false alarm) with Type II (missed fraud).",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["type-errors", "hypothesis-testing"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "variance", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "Calculate the sample variance of the numbers: 2, 4, 6, 8. (Recall: divide by n - 1).",
            "answer": 6.67, "check": "round(float(sum((x - 5)**2 for x in [2,4,6,8]) / 3), 2)", "unit": "", "tolerance": 0.02,
            "hint": "Mean = 5. Deviations: (-3)^2 + (-1)^2 + (1)^2 + (3)^2 = 9 + 1 + 1 + 9 = 20. Divide by 3.",
            "solutionSteps": [
                "Mean = (2 + 4 + 6 + 8) / 4 = 20 / 4 = 5.0.",
                "Squared deviations: (2-5)^2 + (4-5)^2 + (6-5)^2 + (8-5)^2 = 9 + 1 + 1 + 9 = 20.",
                "Sample variance = 20 / (4 - 1) = 20 / 3 = 6.666... approx 6.67."
            ],
            "commonMistake": "Dividing by n (4) instead of sample degrees of freedom n - 1 (3).",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["variance", "dispersion"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "skewness", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "In a right-skewed (positively skewed) distribution of customer order values, what is the expected relationship between the Mean, Median, and Mode?",
            "options": [
                "Mean > Median > Mode",
                "Mode > Median > Mean",
                "Mean = Median = Mode",
                "Median > Mean > Mode"
            ],
            "correctIndex": 0,
            "hint": "The long right tail pulls the arithmetic mean upwards the most.",
            "solutionSteps": [
                "In positive skewness, extreme values in the right tail inflate the arithmetic mean.",
                "The median is less affected, and the mode remains at the peak.",
                "Therefore, Mean > Median > Mode."
            ],
            "commonMistake": "Thinking positive skew pulls the mode higher than the mean.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["skewness", "distributions"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "standard-error", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A survey of 100 retail stores has a sample standard deviation of sales equal to ₹40,000. What is the Standard Error of the mean (in ₹)?",
            "answer": 4000.0, "check": "float(40000 / (100 ** 0.5))", "unit": "₹", "tolerance": 0.01,
            "hint": "SE = s / sqrt(n).",
            "solutionSteps": [
                "Standard Error (SE) = s / sqrt(n).",
                "SE = 40,000 / sqrt(100) = 40,000 / 10 = ₹4,000.0."
            ],
            "commonMistake": "Dividing by n (100) instead of sqrt(n) (10).",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["standard-error", "sampling"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "confidence-intervals", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "A 95% confidence interval for average customer tenure is estimated as [14.2 months, 18.6 months]. What does this statistically represent?",
            "options": [
                "If we repeat the sampling process many times, 95% of such calculated confidence intervals will contain the true population mean tenure.",
                "There is a 95% probability that an individual customer will stay between 14.2 and 18.6 months.",
                "95% of all customers in the database have a tenure between 14.2 and 18.6 months.",
                "The sample size was exactly 95 customers."
            ],
            "correctIndex": 0,
            "hint": "Confidence intervals describe the long-run coverage rate of the estimation procedure.",
            "solutionSteps": [
                "A 95% CI is a frequentist statement about the estimation procedure, not individual observations.",
                "Under repeated sampling, 95% of constructed intervals contain the true population parameter."
            ],
            "commonMistake": "Confusing confidence intervals with individual customer data dispersion.",
            "interviewFrequency": "high", "estimatedSeconds": 40, "tags": ["confidence-interval", "inference"]
        }
    ]

    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "central-tendency", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Why is the median preferred over the mean for real estate prices in Mumbai?",
            "options": [
                "Luxury penthouses worth hundreds of crores severely distort the arithmetic mean upwards",
                "The median is always higher than the mean in housing markets",
                "Real estate prices follow an exact normal distribution",
                "The government mandates reporting medians only"
            ],
            "correctIndex": 0,
            "hint": "Median is robust to severe positive tail outliers.",
            "solutionSteps": [
                "Real estate prices feature an extreme right tail of ultra-luxury properties.",
                "The median provides a realistic reflection of typical homebuyer transaction levels."
            ],
            "commonMistake": "Believing housing prices are symmetrically normally distributed.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["median", "robustness"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "empirical-rule", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "What percentage of observations lie within 1 standard deviation of the mean in a perfectly normal distribution?",
            "answer": 68.27, "check": "float(68.27)", "unit": "%", "tolerance": 0.1,
            "hint": "Empirical rule 68-95-99.7.",
            "solutionSteps": [
                "In a normal distribution, mu +/- 1*sigma covers approximately 68.27% of all data.",
                "The value is 68.27%."
            ],
            "commonMistake": "Confusing 1 standard deviation (68.27%) with 2 standard deviations (95.45%).",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["normal-distribution", "empirical-rule"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "p-value", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is the formal definition of a p-value in hypothesis testing?",
            "options": [
                "The probability of obtaining test results at least as extreme as the observed results, assuming the null hypothesis is true",
                "The probability that the null hypothesis is true",
                "The probability that the alternative hypothesis is false",
                "The percentage error in data collection"
            ],
            "correctIndex": 0,
            "hint": "p-value is P(Data >= Observed | H0 is True).",
            "solutionSteps": [
                "A p-value measures conditional evidence against the null.",
                "It is P(extreme data | H0), not P(H0 | data)."
            ],
            "commonMistake": "Defining p-value as the probability that the null hypothesis is true.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["p-value", "definition"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "type-ii-error", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is a Type II error in an operational quality control test?",
            "options": [
                "Failing to reject a false null hypothesis (False Negative / missing a defective batch)",
                "Rejecting a true null hypothesis (False Positive)",
                "Making a calculation error in standard deviation",
                "Using a sample size that is too large"
            ],
            "correctIndex": 0,
            "hint": "Type II is beta: failing to catch an actual effect or defect.",
            "solutionSteps": [
                "Type I error = False alarm (rejecting good batch).",
                "Type II error = Missed defect (accepting bad batch when defect is present)."
            ],
            "commonMistake": "Swapping Type I and Type II error definitions.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["type-errors", "quality-control"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "regression-metrics", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What does an R^2 of 0.85 in a multiple regression model indicate?",
            "options": [
                "85% of the total variation in the dependent variable is explained by the independent variables in the model",
                "The model will make accurate forecasts 85% of the time",
                "85% of the data points fall exactly on the regression line",
                "The slope of the regression line is 0.85"
            ],
            "correctIndex": 0,
            "hint": "R^2 measures proportion of variance explained.",
            "solutionSteps": [
                "R^2 = Explained Sum of Squares / Total Sum of Squares.",
                "It quantifies the fraction of variance accounted for by the regression."
            ],
            "commonMistake": "Confusing variance explained with directional forecasting accuracy percentage.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["r-squared", "regression"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "degrees-of-freedom", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "When calculating the sample variance of a dataset with 25 observations, how many degrees of freedom are used in the denominator?",
            "answer": 24.0, "check": "float(25 - 1)", "unit": "", "tolerance": 0.01,
            "hint": "Degrees of freedom = n - 1.",
            "solutionSteps": [
                "Degrees of freedom = n - 1.",
                "25 - 1 = 24.0."
            ],
            "commonMistake": "Using n (25) instead of Bessel's correction n - 1 (24).",
            "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["degrees-of-freedom", "variance"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "correlation", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "If the Pearson correlation coefficient between variable X and variable Y is 0.0, what does this strictly indicate?",
            "options": [
                "There is no linear relationship between X and Y",
                "There is absolutely no relationship (linear or non-linear) between X and Y",
                "X and Y must be independent constants",
                "The data collection was flawed"
            ],
            "correctIndex": 0,
            "hint": "Pearson correlation measures linear relationships only (e.g., Y = X^2 has r ~ 0).",
            "solutionSteps": [
                "Pearson r specifically measures linear association.",
                "A non-linear relationship (such as quadratic y = x^2) can yield r = 0 despite a perfect deterministic relationship."
            ],
            "commonMistake": "Assuming zero correlation guarantees complete mathematical independence.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["correlation", "linearity"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "z-score-threshold", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "In a two-tailed standard normal hypothesis test at a 5% significance level (alpha = 0.05), what is the critical Z-score threshold (absolute value, rounded to 2 decimal places)?",
            "answer": 1.96, "check": "float(1.96)", "unit": "", "tolerance": 0.01,
            "hint": "95% of standard normal density falls between -1.96 and +1.96.",
            "solutionSteps": [
                "Two-tailed alpha = 0.05 splits into 0.025 in each tail.",
                "The critical Z-value corresponding to cumulative probability 0.975 is 1.96."
            ],
            "commonMistake": "Using 1.645 (one-tailed critical value) instead of 1.96 (two-tailed).",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["z-critical", "hypothesis-testing"]
        }
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "central-tendency", "deck": "concept", "priority": "P1", "front": "When should you use Median instead of Mean?", "back": "When data is skewed or contains extreme tail outliers (e.g., salaries, house prices, deal sizes)."},
        {"id": f"{lid}-f02", "topic": "empirical-rule", "deck": "formula", "priority": "P1", "front": "What is the 68-95-99.7 Empirical Rule for normal distributions?", "back": "mu +/- 1 sigma: 68.27%\nmu +/- 2 sigma: 95.45%\nmu +/- 3 sigma: 99.73%"},
        {"id": f"{lid}-f03", "topic": "z-score", "deck": "formula", "priority": "P1", "front": "What is the Z-score formula?", "back": "Z = (X - mu) / sigma. Measures distance from the mean in units of standard deviation."},
        {"id": f"{lid}-f04", "topic": "p-value", "deck": "concept", "priority": "P1", "front": "What does a p-value represent?", "back": "The probability of observing data at least as extreme as observed, assuming the null hypothesis (H0) is true."},
        {"id": f"{lid}-f05", "topic": "type-i-error", "deck": "concept", "priority": "P1", "front": "What is a Type I Error (alpha)?", "back": "False Positive: Rejecting a true null hypothesis (e.g., convicting an innocent person, flagging valid transaction as fraud)."},
        {"id": f"{lid}-f06", "topic": "type-ii-error", "deck": "concept", "priority": "P1", "front": "What is a Type II Error (beta)?", "back": "False Negative: Failing to reject a false null hypothesis (e.g., acquitting a guilty person, missing an actual defect)."},
        {"id": f"{lid}-f07", "topic": "r-squared", "deck": "formula", "priority": "P1", "front": "What does R^2 measure in linear regression?", "back": "Proportion of total variance in the dependent variable explained by the independent variable(s). R^2 = 1 - (SS_res / SS_tot)."},
        {"id": f"{lid}-f08", "topic": "standard-error", "deck": "formula", "priority": "P1", "front": "What is the Standard Error of the mean formula?", "back": "SE = s / sqrt(n). Measures sampling variability of the sample mean."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P1",
            "question": "How do you explain the difference between a high R-squared and statistical significance in a financial regression model?",
            "whatInterviewerIsTesting": "Understanding regression diagnostics, overfitting, and sample size effects.",
            "modelAnswer": "R-squared measures the proportion of total variance explained by the model, whereas statistical significance (t-stat and p-value) tests whether individual coefficients are reliably different from zero rather than sampling artifacts. You can easily have a model with a high R-squared of 0.85 where none of the individual coefficients are statistically significant — this occurs under severe multicollinearity, where predictors are heavily correlated with each other. Conversely, in large sample sizes (e.g., 500,000 credit card records), a coefficient can have an extremely significant p-value (< 0.001) while the model's R-squared is only 0.04 because human spending has high residual variance. At Preferred Square, I evaluate both: R-squared for overall explanatory power and individual p-values to verify that specific business drivers are statistically sound.",
            "followUps": [
                {"q": "What diagnostic metric guards against adding useless variables to inflate R-squared?", "a": "Adjusted R-squared, which penalizes the score for each additional degree of freedom consumed."}
            ],
            "commonMistakes": ["Assuming high R-squared guarantees that all individual model features are statistically meaningful."]
        },
        {
            "id": f"{lid}-i02", "category": "case", "priority": "P1",
            "question": "A client ran an A/B test on a pricing page for two weeks and observed a 6% conversion rate for Variant B versus 5% for Variant A, with p = 0.08. Would you recommend rolling out Variant B?",
            "whatInterviewerIsTesting": "Business pragmatism versus statistical dogma, risk asymmetry, and testing power.",
            "modelAnswer": "I would not recommend an immediate blind rollout without evaluating three factors. First, at p = 0.08, the result fails the standard 5% significance threshold, meaning there is an 8% probability this 1% uplift is random sampling noise. Second, I examine statistical power and sample size: was the test underpowered because traffic was low, or did it run for a full business cycle? Two weeks often suffers from day-of-week seasonality. Third, I assess the downside risk: if rolling out Variant B involves zero fixed engineering costs and only upside, a risk-tolerant commercial team might accept an 8% false-positive risk. However, if Variant B changes pricing structures and could alienate long-term contract renewals, I would recommend extending the test for another two weeks to achieve statistical confidence below p = 0.05.",
            "followUps": [
                {"q": "What is the risk of stopping an A/B test early the moment p dips below 0.05?", "a": "Early stopping causes severe 'peeking bias' (inflated Type I error), creating false positive declarations."}
            ],
            "commonMistakes": ["Treating p = 0.05 as an absolute mathematical wall without evaluating economic risk asymmetry."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P1",
            "question": "When would you prefer using a trimmed mean or interquartile range (IQR) over standard deviation?",
            "whatInterviewerIsTesting": "Robust statistics and handling heavy-tailed commercial data distributions.",
            "modelAnswer": "Standard deviation and sample variance square the distance of every observation from the mean. When dealing with heavy-tailed distributions — such as e-commerce basket sizes or transaction processing latencies — a single 99.9th percentile anomaly squares and exponentially inflates the calculated standard deviation, masking the true operational spread. In those scenarios, I use non-parametric or robust statistics: the Interquartile Range (IQR = Q3 - Q1), which measures the spread of the middle 50% of the data and is completely impervious to tail outliers, or a 5% trimmed mean, which drops the top and bottom 5% of extreme observations. This ensures that executive dashboards reflect consistent operational reality rather than occasional server glitches.",
            "followUps": [
                {"q": "How does IQR define statistical outliers in a box plot?", "a": "Any observation below Q1 - 1.5*IQR or above Q3 + 1.5*IQR is flagged as a potential outlier."}
            ],
            "commonMistakes": ["Relying exclusively on mean and standard deviation for datasets with power-law distributions."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

# =============================================================================
# 3. m8-kpi-design (P1)
# =============================================================================
def build_m8_kpi_design():
    lid = "m8-kpi-design"
    mod = "m8"
    
    mdx = '''---
id: m8-kpi-design
module: m8
title: "KPI Design, LTV & Churn Definitions"
priority: P1
estMinutes: 30
prerequisites: [m1-break-even, m5-si-ci]
days: []
jd: "Define, calculate, and evaluate business KPIs, unit economics, Customer Lifetime Value (LTV), customer acquisition cost (CAC), and cohort churn"
summary: "Master corporate and tech unit economics: Customer Acquisition Cost (CAC), CAC Payback Period, Customer Lifetime Value (LTV), Logo Churn vs Net Revenue Retention (NRR), Quick Ratio, and Magic Number for executive due diligence."
---

## TL;DR

<TLDR>

- **Customer Acquisition Cost (CAC):** $\\text{CAC} = \\frac{\\text{Total Sales \\& Marketing Expense}}{\\text{Number of New Customers Acquired}}$.
- **Customer Lifetime Value (LTV):** $\\text{LTV} = \\frac{\\text{ARPU} \\times \\text{Gross Margin (\\%)}}{\\text{Customer Churn Rate}}$.
- **LTV/CAC Benchmark:** Healthy B2B businesses target $\\text{LTV}/\\text{CAC} \\ge 3.0x$. A ratio $< 1.0x$ destroys capital; a ratio $> 5.0x$ indicates chronic underinvestment in growth.
- **CAC Payback Period:** $\\text{Payback (Months)} = \\frac{\\text{CAC}}{\\text{ARPU} \\times \\text{Gross Margin (\\%)}} \\times 12$. Good benchmark is $< 12$ months.
- **Logo Churn vs Dollar Churn:** Logo churn tracks the percentage of customer accounts lost. Dollar churn (and Net Revenue Retention, NRR) tracks revenue retention. An enterprise SaaS firm can have 10% logo churn but 120% NRR if expansion from remaining customers outpaces lost logos.

</TLDR>

## Learning objectives

- Formulate mathematically rigorous definitions of SaaS and consumer unit economics (CAC, ARPU, LTV).
- Calculate CAC Payback Period adjusted for gross margin to assess working capital runway.
- Differentiate between Logo Churn, Gross Revenue Retention (GRR), and Net Revenue Retention (NRR).
- Analyze cohort retention curves to identify product-market fit inflection points.
- Evaluate executive dashboard KPIs to prevent vanity metrics from disguising commercial decay.

## Why this matters at PS

At Preferred Square, analysts perform commercial and financial due diligence on high-growth technology, D2C, and subscription business models. Founders frequently present flattering vanity metrics — such as cumulative registered users or top-line gross merchandise value (GMV) — while masking negative unit economics. By computing true fully loaded CAC, margin-adjusted LTV, and net revenue retention cohorts, analysts uncover whether a business model is an economically viable cash engine or a venture-subsidized treadmill.

## L0 Intuition

Think of customer unit economics like operating an automated vending machine:

- **CAC** is how much money you spend on flyers and billboard ads to convince one customer to walk up to the machine (e.g., ₹500).
- **Gross Margin per Transaction** is the profit you keep on each snack sold after paying the wholesale supplier (e.g., ₹50 profit on a ₹100 drink = 50% margin).
- **Payback Period** is how many snacks that customer must buy before you break even on the ₹500 advertising cost ($500 / 50 = 10$ snacks).
- **LTV** is the total cumulative profit you pocket across the customer's entire lifetime before they move away or stop snacking.
- If you spend ₹500 to acquire a customer who buys only 3 snacks (generating ₹150 in gross profit) before churning forever, you lose ₹350 on every single customer you attract. Scaling that business simply accelerates bankruptcy.

## L1 Mechanics

### 1. Fully Loaded CAC
Always use fully loaded costs:
$$\\text{CAC} = \\frac{\\text{S\\&M Salaries} + \\text{Commissions} + \\text{Ad Spend} + \\text{Software Tooling}}{\\text{New Customers Acquired}}$$
Excluding sales team salaries or onboarding overhead artificially deflates CAC.

### 2. Customer Lifetime Value (LTV)
For a business with recurring revenue:
$$\\text{LTV} = \\frac{\\text{ARPU} \\times \\text{Gross Margin (\\%)}}{c}$$
Where:
- $\\text{ARPU}$ = Average Revenue Per User (per year or month)
- $\\text{Gross Margin (\\%)}$ = (Revenue - COGS) / Revenue
- $c$ = Churn rate across the same time period

### 3. Net Revenue Retention (NRR)
$$\\text{NRR} = \\frac{\\text{Starting ARR} + \\text{Expansion} - \\text{Contraction} - \\text{Churn}}{\\text{Starting ARR}} \\times 100$$
- $\\text{NRR} > 100\\%$ indicates the business expands revenue from existing cohorts even without acquiring a single new customer (the holy grail of B2B SaaS).
- Top-quartile enterprise SaaS companies achieve $\\text{NRR} \\ge 120\\%$.

### 4. SaaS Magic Number
$$\\text{Magic Number} = \\frac{(\\text{Quarter } Q \\text{ ARR} - \\text{Quarter } Q-1 \\text{ ARR}) \\times 4}{\\text{Quarter } Q-1 \\text{ S\\&M Spend}}$$
- $> 1.0$: Highly efficient sales engine; invest aggressively in sales capacity.
- $0.75 - 1.0$: Healthy efficiency.
- $< 0.5$: Inefficient sales engine; fix onboarding, product-market fit, or churn before scaling marketing.

## L2 Worked examples

<WorkedExample
  title="Margin-Adjusted LTV and LTV/CAC Ratio"
  time="4 min"
  difficulty="medium"
>

A B2B enterprise software provider reports the following operational metrics:
- Annual subscription price per client (ARPU): ₹1,200,000
- Cost of Goods Sold (hosting, customer support, data fees): 25% of revenue
- Annual logo churn rate: 15%
- Total annual Sales & Marketing expenditure: ₹24,000,000
- New clients acquired during the year: 40 clients

Calculate:
1. Fully loaded CAC.
2. Gross Margin percentage.
3. Customer Lifetime Value (LTV).
4. The LTV/CAC ratio.

**Step-by-step resolution:**
1. Customer Acquisition Cost:
   $$\\text{CAC} = \\frac{₹24,000,000}{40} = ₹600,000$$
2. Gross Margin percentage:
   $$\\text{Gross Margin} = 100\\% - 25\\% = 75.0\\%$$
3. Margin-adjusted LTV:
   $$\\text{LTV} = \\frac{\\text{ARPU} \\times \\text{Gross Margin}}{c} = \\frac{1,200,000 \\times 0.75}{0.15} = \\frac{900,000}{0.15} = ₹6,000,000$$
4. LTV/CAC ratio:
   $$\\frac{\\text{LTV}}{\\text{CAC}} = \\frac{6,000,000}{600,000} = 10.0x$$

An LTV/CAC of 10.0x indicates an exceptionally profitable unit economic model, suggesting the company could aggressively accelerate sales investments.

<Result expr="10.0" value={10.0} />

</WorkedExample>

<WorkedExample
  title="CAC Payback Period Calculation"
  time="3 min"
  difficulty="medium"
>

A cloud storage company acquires SME customers at a CAC of ₹45,000. Each customer pays ₹5,000 per month on a subscription plan. The company's gross margin on server infrastructure is 60%.

Calculate the CAC Payback Period (in months).

**Step-by-step resolution:**
1. Monthly Gross Profit per customer:
   $$\\text{Monthly Gross Profit} = \\text{Monthly Fee} \\times \\text{Gross Margin} = ₹5,000 \\times 0.60 = ₹3,000$$
2. Payback Period formula:
   $$\\text{Payback Months} = \\frac{\\text{CAC}}{\\text{Monthly Gross Profit}} = \\frac{45,000}{3,000} = 15.0 \\text{ months}$$

It takes 15 months of active customer retention for the company to fully recover its acquisition cash outlay.

<Result expr="15.0" value={15.0} />

</WorkedExample>

<WorkedExample
  title="Net Revenue Retention (NRR) Calculation"
  time="4 min"
  difficulty="easy"
>

An enterprise SaaS company starts the fiscal year with ₹100 Crore in Annual Recurring Revenue (ARR) from its existing customer base. Over the year, this exact cohort generated:
- ₹22 Crore in expansion ARR (upsells and tier upgrades)
- ₹5 Crore in contraction ARR (downgrades)
- ₹7 Crore in churned ARR (cancellations)

Calculate the Net Revenue Retention (NRR) percentage of this cohort.

**Step-by-step resolution:**
1. Ending ARR from the starting cohort:
   $$\\text{Ending ARR} = \\text{Starting ARR} + \\text{Expansion} - \\text{Contraction} - \\text{Churn}$$
   $$\\text{Ending ARR} = 100 + 22 - 5 - 7 = 110.0 \\text{ Crore}$$
2. NRR percentage:
   $$\\text{NRR} = \\frac{\\text{Ending ARR}}{\\text{Starting ARR}} \\times 100 = \\frac{110.0}{100.0} \\times 100 = 110.0\\%$$

Because NRR is 110%, the existing customer base grew by 10% net of churn, providing an organic compounding growth engine.

<Result expr="110.0" value={110.0} />

</WorkedExample>

## Common mistakes

| Failure Mode | Flawed Approach | Correct Analytical Practice |
| :--- | :--- | :--- |
| **Gross Margin Omission in LTV** | Calculating $\\text{LTV} = \\text{Revenue} / c$ without multiplying by gross margin. | Revenue is not profit; delivering software and services incurs hosting and support costs. Always use margin-adjusted LTV. |
| **Blended CAC Distortion** | Blending organic word-of-mouth traffic with paid digital ads to claim an artificially low CAC. | Calculate Paid CAC separately from Blended CAC to see true marginal acquisition efficiency. |
| **Confusing Logo Churn with NRR** | Assuming a high logo churn rate means revenue must be shrinking. | Enterprise accounts can expand through seat licenses and usage tiers, driving > 115% NRR even with 10% logo loss. |
| **Ignoring Churn in Early Cohorts** | Calculating lifetime value on a 6-month-old startup by projecting a 5-year straight line. | Look at actual 30-day and 90-day cohort retention curves to check if retention flattens into an asymptote. |

## Practice questions

<PracticeSet lesson="m8-kpi-design" />

## Mini quiz

<MiniQuiz lesson="m8-kpi-design" />

## L3 Interview angle

<InterviewAngle lesson="m8-kpi-design" />

## Further reading

<FurtherReading items={[
  { link: "cfi-resources", note: "SaaS metrics guide: CAC, LTV, Magic Number, and Rule of 40." },
  { link: "case-interview-vc", note: "Unit economics breakdown in venture capital and growth equity due diligence." }
]} />
'''

    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "cac", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "A direct-to-consumer brand spends ₹15 Lakh on performance marketing and ₹5 Lakh on sales team salaries in Q1. It acquires 2,500 new customers. What is the fully loaded CAC (in ₹)?",
            "answer": 800.0, "check": "float((1500000 + 500000) / 2500)", "unit": "₹", "tolerance": 0.01,
            "hint": "Fully loaded spend = 15L + 5L = 20L. Divide by 2,500.",
            "solutionSteps": [
                "Total S&M expenditure = ₹15,00,000 + ₹5,00,000 = ₹20,00,000.",
                "CAC = ₹20,00,000 / 2,500 = ₹800.0."
            ],
            "commonMistake": "Omitting sales salaries and counting only performance marketing spend.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["cac", "unit-economics"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "ltv", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A SaaS business has an annual ARPU of ₹20,000, gross margin of 80%, and an annual customer churn rate of 16%. Calculate the Customer Lifetime Value (LTV in ₹).",
            "answer": 100000.0, "check": "float(20000 * 0.80 / 0.16)", "unit": "₹", "tolerance": 0.01,
            "hint": "LTV = (ARPU * Gross Margin) / Churn.",
            "solutionSteps": [
                "Annual gross profit per customer = ₹20,000 * 0.80 = ₹16,000.",
                "LTV = ₹16,000 / 0.16 = ₹100,000.0."
            ],
            "commonMistake": "Forgetting to multiply by 80% gross margin.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["ltv", "saas-metrics"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "ltv-cac-ratio", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "If a startup's LTV is ₹120,000 and its CAC is ₹30,000, what is its LTV/CAC ratio?",
            "answer": 4.0, "check": "float(120000 / 30000)", "unit": "x", "tolerance": 0.01,
            "hint": "Divide LTV by CAC.",
            "solutionSteps": [
                "LTV / CAC formula = 120,000 / 30,000.",
                "Ratio = 4.0x."
            ],
            "commonMistake": "Inverting the ratio (CAC/LTV).",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["ltv-cac", "unit-economics"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "payback-period", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "An ed-tech platform charges ₹4,000 per month with a gross margin of 75%. If its CAC is ₹18,000, how many months does it take to achieve CAC payback?",
            "answer": 6.0, "check": "float(18000 / (4000 * 0.75))", "unit": "months", "tolerance": 0.01,
            "hint": "Monthly gross profit = 4000 * 0.75 = 3000. Divide CAC by monthly gross profit.",
            "solutionSteps": [
                "Monthly Gross Profit = ₹4,000 * 0.75 = ₹3,000.",
                "Payback Period = ₹18,000 / ₹3,000 = 6.0 months."
            ],
            "commonMistake": "Dividing CAC by gross revenue (₹4,000) instead of gross profit (₹3,000).",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["payback", "unit-economics"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "nrr", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A cohort starts with ₹50 Crore ARR. During the year, expansion is ₹12 Crore, contraction is ₹2 Crore, and churn is ₹4 Crore. What is the Net Revenue Retention (NRR) in percent?",
            "answer": 112.0, "check": "float((50 + 12 - 2 - 4) / 50 * 100)", "unit": "%", "tolerance": 0.01,
            "hint": "Ending ARR = 50 + 12 - 2 - 4 = 56 Crore. NRR = 56 / 50 * 100.",
            "solutionSteps": [
                "Ending cohort ARR = 50 + 12 - 2 - 4 = 56.0 Crore.",
                "NRR = (56.0 / 50.0) * 100 = 112.0%."
            ],
            "commonMistake": "Subtracting expansion and adding churn.",
            "interviewFrequency": "high", "estimatedSeconds": 35, "tags": ["nrr", "retention"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "magic-number", "priority": "P1", "difficulty": "hard", "type": "numeric",
            "question": "A SaaS company increased its ARR from ₹80 Crore in Q1 to ₹90 Crore in Q2. Its Sales & Marketing spend in Q1 was ₹8 Crore. Calculate the SaaS Magic Number.",
            "answer": 5.0, "check": "float((90 - 80) * 4 / 8)", "unit": "", "tolerance": 0.01,
            "hint": "Magic Number = (Q2 ARR - Q1 ARR) * 4 / Q1 S&M.",
            "solutionSteps": [
                "Net New ARR = ₹90 - ₹80 = ₹10 Crore.",
                "Annualized Net New ARR = ₹10 * 4 = ₹40 Crore.",
                "Magic Number = ₹40 / ₹8 = 5.0."
            ],
            "commonMistake": "Forgetting to annualize the quarterly ARR growth by multiplying by 4.",
            "interviewFrequency": "medium", "estimatedSeconds": 45, "tags": ["magic-number", "saas"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "logo-vs-revenue-churn", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "If a software firm has a 12% annual logo churn rate but a 115% Net Revenue Retention (NRR), what does this indicate about its customer base?",
            "options": [
                "Smaller customers are leaving, but surviving enterprise clients are expanding their spend more than enough to offset the lost accounts",
                "The business is losing money rapidly on every customer",
                "The company's customer support department is failing completely",
                "Logo churn and revenue retention must always match mathematically"
            ],
            "correctIndex": 0,
            "hint": "Account count loss can be outweighed by expansion dollars from top customers.",
            "solutionSteps": [
                "Logo churn measures the percentage of accounts lost.",
                "NRR > 100% means total dollar spend from the surviving accounts expanded more than the dollars lost from departed accounts."
            ],
            "commonMistake": "Assuming high logo churn automatically means total cohort revenue is shrinking.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["churn", "nrr"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "rule-of-40", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "According to the SaaS 'Rule of 40', the sum of a company's revenue growth rate and free cash flow margin should equal or exceed 40%. If a software company has an annual revenue growth rate of 32%, what is the minimum FCF margin required to meet the Rule of 40?",
            "answer": 8.0, "check": "float(40 - 32)", "unit": "%", "tolerance": 0.01,
            "hint": "Growth Rate + FCF Margin >= 40%.",
            "solutionSteps": [
                "Rule of 40: Growth% + FCF% >= 40%.",
                "32% + FCF% = 40% -> FCF% = 8.0%."
            ],
            "commonMistake": "Subtracting 40 from 32 and getting a negative number.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["rule-of-40", "saas-benchmarks"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "blended-vs-paid-cac", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Why do private equity and growth investors insist on analyzing 'Paid CAC' separately from 'Blended CAC'?",
            "options": [
                "Blended CAC includes organic and viral users, disguising the true marginal cost of acquiring the next customer via paid marketing",
                "Paid CAC is required by Ind AS accounting standards",
                "Blended CAC ignores revenue completely",
                "Paid CAC is always zero for digital businesses"
            ],
            "correctIndex": 0,
            "hint": "Blending free organic users makes paid acquisition look cheaper than it actually is.",
            "solutionSteps": [
                "Blended CAC divides paid ad spend by total new users (including organic traffic).",
                "This artificially lowers apparent CAC. Paid CAC reveals the true marginal acquisition cost when scaling paid channels."
            ],
            "commonMistake": "Believing blended CAC accurately predicts the cost of scaling future ad budgets.",
            "interviewFrequency": "high", "estimatedSeconds": 35, "tags": ["cac", "due-diligence"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "quick-ratio", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "SaaS Quick Ratio is defined as (New ARR + Expansion ARR) / (Contraction ARR + Churn ARR). If a company adds ₹15 Cr in New ARR and ₹5 Cr in Expansion ARR, while losing ₹2 Cr in Contraction and ₹3 Cr in Churn, calculate its SaaS Quick Ratio.",
            "answer": 4.0, "check": "float((15 + 5) / (2 + 3))", "unit": "", "tolerance": 0.01,
            "hint": "Inflow = 15 + 5 = 20. Outflow = 2 + 3 = 5. Divide 20 by 5.",
            "solutionSteps": [
                "ARR Growth Inflow = 15 + 5 = ₹20 Crore.",
                "ARR Contraction/Churn Outflow = 2 + 3 = ₹5 Crore.",
                "SaaS Quick Ratio = 20 / 5 = 4.0."
            ],
            "commonMistake": "Confusing SaaS Quick Ratio with the balance sheet acid-test liquidity ratio.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["quick-ratio", "saas-metrics"]
        }
    ]

    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "ltv-cac-target", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the industry standard benchmark target for an LTV/CAC ratio in healthy subscription software companies?",
            "options": [
                "At least 3.0x (3x to 5x)",
                "Exactly 0.5x",
                "Between 0.8x and 1.0x",
                "Greater than 20x"
            ],
            "correctIndex": 0,
            "hint": "3x is the sweet spot balancing healthy profitability with growth investment.",
            "solutionSteps": [
                "An LTV/CAC ratio around 3x is widely recognized as the institutional benchmark.",
                "Below 1.0x loses money; above 5x often signals underinvestment in growth."
            ],
            "commonMistake": "Thinking 1.0x is an acceptable long-term target (1.0x leaves zero margin for operating overhead).",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["ltv-cac", "benchmark"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "nrr-growth", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What does an NRR of 125% imply about a software company's business model?",
            "options": [
                "Even without acquiring any new customers, revenue from the existing customer base grows by 25% annually",
                "The company is losing 25% of its customers each year",
                "Customer acquisition costs have increased by 25%",
                "Gross margins are 25%"
            ],
            "correctIndex": 0,
            "hint": "NRR > 100% means expansion exceeds churn and contraction.",
            "solutionSteps": [
                "NRR = (Beginning ARR + Expansion - Contraction - Churn) / Beginning ARR.",
                "At 125%, net organic expansion from retained clients generates 25% compound growth."
            ],
            "commonMistake": "Confusing NRR with gross logo churn percentage.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["nrr", "expansion"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "cac-payback", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Why is CAC Payback Period critical for startup cash flow and capital efficiency?",
            "options": [
                "It determines how quickly cash invested in customer acquisition is recycled back into the business to fund further growth",
                "It determines the CEO's annual bonus formula",
                "It replaces the balance sheet cash flow statement",
                "It measures corporate income tax liability"
            ],
            "correctIndex": 0,
            "hint": "Shorter payback means faster cash recycling and lower venture dilution.",
            "solutionSteps": [
                "CAC Payback measures cash velocity.",
                "A 6-month payback allows a company to reinvest the same dollar twice in a single year."
            ],
            "commonMistake": "Viewing CAC payback merely as an accounting line rather than a working capital driver.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["payback", "cash-flow"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "ltv-gross-margin", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Why must Customer Lifetime Value (LTV) always incorporate Gross Margin rather than pure Top-Line Revenue?",
            "options": [
                "Because delivering products incurs COGS (hosting, raw materials, support); revenue is not profit",
                "Because SEBI mandates gross margin inclusion",
                "Because gross margin is always 100% in digital business",
                "To lower the company's valuation artificially"
            ],
            "correctIndex": 0,
            "hint": "You cannot pay back marketing acquisition costs with top-line revenue that gets consumed by COGS.",
            "solutionSteps": [
                "LTV is the cumulative gross profit contribution generated by a customer.",
                "Using revenue overstates LTV, especially in businesses with meaningful COGS."
            ],
            "commonMistake": "Calculating LTV as Revenue / Churn without gross margin adjustment.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["ltv", "gross-margin"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "cohort-retention", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "In a cohort retention graph (User % vs Months since signup), what indicates strong Product-Market Fit (PMF)?",
            "options": [
                "The retention curve flattens out into a stable horizontal asymptote parallel to the x-axis",
                "The retention curve trends steadily toward zero at a constant slope",
                "The curve shows 100% retention forever",
                "The curve fluctuates randomly each week"
            ],
            "correctIndex": 0,
            "hint": "A flattening curve means a loyal core of users retains permanently.",
            "solutionSteps": [
                "A declining curve that flattens into a horizontal asymptote proves a core user base retains indefinitely.",
                "A curve that touches zero indicates a leaky bucket with no long-term product-market fit."
            ],
            "commonMistake": "Accepting downward-sloping curves that never flatten as evidence of product-market fit.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["cohorts", "pmf"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "magic-number-threshold", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "A SaaS company has a Magic Number of 0.35. What should management prioritize?",
            "options": [
                "Fix product onboarding, churn, and sales efficiency before expanding sales & marketing headcount",
                "Double the digital marketing budget immediately",
                "Fire all software engineers",
                "Lower subscription prices to zero"
            ],
            "correctIndex": 0,
            "hint": "A Magic Number below 0.5 indicates an inefficient go-to-market engine.",
            "solutionSteps": [
                "Magic Number < 0.75 (and specifically < 0.5) signals poor sales efficiency.",
                "Pouring more money into marketing when Magic Number is 0.35 burns cash inefficiently."
            ],
            "commonMistake": "Recommending scaling marketing spend when sales efficiency is broken.",
            "interviewFrequency": "medium", "estimatedSeconds": 25, "tags": ["magic-number", "strategy"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "grr-vs-nrr", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is the key difference between Gross Revenue Retention (GRR) and Net Revenue Retention (NRR)?",
            "options": [
                "GRR excludes expansion revenue and is strictly capped at 100%, whereas NRR includes expansion revenue and can exceed 100%",
                "GRR includes new customer acquisition, while NRR excludes it",
                "GRR is measured in rupees, while NRR is measured in dollars",
                "There is no mathematical difference"
            ],
            "correctIndex": 0,
            "hint": "GRR cannot exceed 100% because it only measures retention of the base without upsells.",
            "solutionSteps": [
                "GRR = (Beginning ARR - Contraction - Churn) / Beginning ARR (max 100%).",
                "NRR adds Expansion ARR back into the numerator, allowing it to surpass 100%."
            ],
            "commonMistake": "Believing GRR can exceed 100% through upsells.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["grr", "nrr"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "vanity-metrics", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Which of the following is commonly classified as a 'vanity metric' during commercial due diligence?",
            "options": [
                "Cumulative registered app downloads",
                "Net Revenue Retention (NRR)",
                "Margin-adjusted CAC Payback Period",
                "Free Cash Flow conversion percentage"
            ],
            "correctIndex": 0,
            "hint": "Cumulative numbers only go up and ignore active usage, paying status, or retention.",
            "solutionSteps": [
                "Cumulative registered downloads can grow continuously even if 95% of users uninstall the app after Day 1.",
                "NRR, CAC Payback, and FCF are actionable unit-economic and financial metrics."
            ],
            "commonMistake": "Using cumulative registered accounts as proof of active customer traction.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["vanity-metrics", "due-diligence"]
        }
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "cac", "deck": "formula", "priority": "P1", "front": "What is the formula for Fully Loaded CAC?", "back": "CAC = (Sales & Marketing Salaries + Commissions + Ad Spend + Tools) / New Customers Acquired."},
        {"id": f"{lid}-f02", "topic": "ltv", "deck": "formula", "priority": "P1", "front": "What is the formula for Margin-Adjusted LTV?", "back": "LTV = (ARPU * Gross Margin %) / Churn Rate."},
        {"id": f"{lid}-f03", "topic": "ltv-cac-benchmark", "deck": "concept", "priority": "P1", "front": "What is the target LTV/CAC benchmark for healthy B2B SaaS?", "back": "Target is >= 3.0x (3x to 5x). < 1x loses capital; > 5x suggests underinvestment in growth."},
        {"id": f"{lid}-f04", "topic": "cac-payback", "deck": "formula", "priority": "P1", "front": "How is the CAC Payback Period calculated?", "back": "Payback Months = CAC / (Monthly ARPU * Gross Margin %). Good benchmark is < 12 months."},
        {"id": f"{lid}-f05", "topic": "nrr", "deck": "formula", "priority": "P1", "front": "What is Net Revenue Retention (NRR) and its formula?", "back": "NRR = (Beginning ARR + Expansion - Contraction - Churn) / Beginning ARR * 100. > 100% means organic expansion."},
        {"id": f"{lid}-f06", "topic": "grr", "deck": "formula", "priority": "P1", "front": "What is Gross Revenue Retention (GRR)?", "back": "GRR = (Beginning ARR - Contraction - Churn) / Beginning ARR * 100. Capped at 100% (excludes expansion)."},
        {"id": f"{lid}-f07", "topic": "magic-number", "deck": "formula", "priority": "P1", "front": "What is the SaaS Magic Number formula?", "back": "Magic Number = (Q_t ARR - Q_{t-1} ARR) * 4 / Q_{t-1} S&M Spend. > 1.0 means highly efficient sales engine."},
        {"id": f"{lid}-f08", "topic": "rule-of-40", "deck": "concept", "priority": "P1", "front": "What is the SaaS 'Rule of 40'?", "back": "Year-over-Year Revenue Growth % + Free Cash Flow Margin % >= 40%."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P1",
            "question": "Walk me through how you would evaluate whether a fast-growing D2C startup's unit economics are sustainable.",
            "whatInterviewerIsTesting": "Ability to break down unit economics beyond marketing claims and uncover true cash margins.",
            "modelAnswer": "I analyze the unit economics on a per-order and per-customer cohort basis. First, I isolate Paid CAC from Blended CAC: if the company acquired 10,000 customers but 7,000 came from organic brand search, blending them masks an expensive ₹1,500 Paid CAC as ₹450. Second, I look at Contribution Margin 2 (CM2): Revenue minus COGS, payment gateway fees (2%), pick-and-pack logistics, and return/refund allowances (often 20-30% in Indian e-commerce). Third, I check repeat purchase behavior: does CM2 on the initial order cover the CAC? In most D2C models, initial orders are CM2-negative; profitability depends on 60-day and 180-day repeat reorder rates without paying incremental CAC. If the 90-day repeat cohort retention curve declines to zero, the company is merely buying top-line revenue at a structural cash loss.",
            "followUps": [
                {"q": "What is the impact of Cash on Delivery (COD) on Indian D2C unit economics?", "a": "COD incurs Return-to-Origin (RTO) rates of 20-30%, adding two-way shipping costs and inventory lockup that crushes CM2."}
            ],
            "commonMistakes": ["Assuming high gross margins on paper equate to positive operating contribution without factoring in logistics and returns."]
        },
        {
            "id": f"{lid}-i02", "category": "case", "priority": "P1",
            "question": "A SaaS target company claims an LTV/CAC ratio of 8.0x, but its cash balance is rapidly dwindling. What could explain this paradox?",
            "whatInterviewerIsTesting": "Commercial skepticism, working capital lag, churn calculation errors, and cost exclusions.",
            "modelAnswer": "An 8x LTV/CAC paired with dwindling cash usually points to four common accounting or operational traps: First, CAC Payback lag: if LTV is high but CAC payback takes 24 to 36 months, fast customer acquisition requires massive upfront sales cash outlays that drain working capital long before cumulative subscription cash arrives. Second, CAC under-reporting: management may have excluded sales executive salaries, onboarding customer success teams, or software tooling, artificially deflating CAC. Third, Churn understated via early cohorts: using an annual churn rate of 5% based on enterprise clients while rapid growth is driven by SME customers with 30% churn inflates calculated LTV. Fourth, Revenue LTV instead of Margin LTV: forgetting to multiply by gross margin overstates LTV by 20% to 40%. At Preferred Square, I would audit the cash flow statement to verify actual cash collection timelines against model assumptions.",
            "followUps": [
                {"q": "How would you quickly verify their churn assumption?", "a": "Review monthly cohort retention tables (heatmaps) across the last 12 months rather than relying on an annualized blended churn rate."}
            ],
            "commonMistakes": ["Accepting the 8.0x ratio at face value and assuming cash flow problems must be due to unrelated administrative expenses."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P1",
            "question": "Why is Net Revenue Retention (NRR) considered the single most predictive metric of long-term enterprise software enterprise value?",
            "whatInterviewerIsTesting": "Understanding compound organic growth, customer lock-in, and valuation multiples.",
            "modelAnswer": "NRR reflects the inherent product-market fit, pricing power, and customer expansion of a software platform. When a company achieves an NRR of 120%, its installed base of customers generates 20% net revenue growth year-over-year even if the company freezes its entire sales and marketing team and acquires zero new logos. This creates a compounding revenue floor that massively lowers Customer Acquisition Cost as a percentage of revenue over time. In public markets and M&A diligence, enterprise SaaS companies with NRR > 125% trade at significant valuation premiums (often 2x to 3x higher EV/ARR multiples) because their growth is durable, capital-efficient, and less vulnerable to macroeconomic advertising cost shocks.",
            "followUps": [
                {"q": "Can a company with 85% NRR survive long-term?", "a": "At 85% NRR, the company loses 15% of its revenue annually and must constantly run on a marketing treadmill just to stay flat."}
            ],
            "commonMistakes": ["Focusing solely on top-line new customer acquisition speed while ignoring existing customer cohort decay."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

if __name__ == "__main__":
    print("Building Batch 6 finish lessons...")
    build_m6_analytical_reasoning()
    build_m8_stats_for_analysts()
    build_m8_kpi_design()
    print("Completed!")
