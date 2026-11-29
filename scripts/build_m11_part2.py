"""
Module 11 Part 2:
4. m11-hr-bank-star (P0)
5. m11-tmay-why-answers (P0)
6. m11-story-bank (P0)
7. m11-etiquette-logistics (P0)
"""

import json
import os
from build_batch8_m11 import (
    write_lesson, write_questions, write_flashcards, write_interview
)

# =============================================================================
# 4. m11-hr-bank-star (P0)
# =============================================================================
def build_m11_hr_bank_star():
    lid = "m11-hr-bank-star"
    mod = "m11"

    mdx = '''---
id: m11-hr-bank-star
module: m11
title: "HR Bank & STAR Answers"
priority: P0
estMinutes: 45
prerequisites: [m11-fit-story-gap-plan]
days: [3]
jd: "Master the STAR framework (Situation, Task, Action, Result) to deliver structured, high-impact behavioral answers"
summary: "Comprehensive behavioral interview masterclass: structuring STAR responses, quantifying business impact, handling tough situational probes (conflict, failure, tight deadlines, ethical dilemmas), and mastering executive presence."
---

## TL;DR

<TLDR>

- **The STAR Method:**
  - **Situation:** Set the context in 1-2 concise sentences (organization, stakeholder, stakes).
  - **Task:** Define the specific problem, goal, or quantitative hurdle you owned.
  - **Action:** Spend $60\\%$ of your answer on specific actions *you personally took* (methodology, tools, leadership, decision-making).
  - **Result:** Conclude with quantified impact, business metrics improved, and long-term learning.
- **Quantification is King:** Never say "we improved efficiency"; say "we reduced manual processing latency from 4 hours to 45 minutes, saving 15 analyst hours weekly."
- **Handling Failure & Weakness:** Pick a genuine operational weakness (e.g., initial reluctance to delegate or over-optimistic project scheduling), explain the concrete coping system you built, and demonstrate measurable improvement.
- **Team Conflict Resolution:** Frame interpersonal conflict around conflicting analytical assumptions and prioritization rather than personal animosity; resolve via objective data testing.

</TLDR>

## Learning objectives

- Deconstruct behavioral HR questions into structured, chronological STAR components.
- Formulate high-impact Action statements highlighting personal agency and analytical problem-solving.
- Quantify Results using percentage improvements, hours saved, and operational metrics.
- Navigate critical behavioral traps: failures, interpersonal friction, and ethical dilemmas without defensiveness.
- Maintain executive composure and authentic delivery under behavioral pressure testing.

## Why this matters at PS

At Preferred Square, technical brilliance is meaningless if an analyst cannot collaborate effectively in high-pressure deal teams. In live private equity engagements, analysts must handle conflicting priorities between multiple consultants, communicate complex data roadblocks calmly, and take feedback without becoming defensive. Behavioral interview rounds assess whether you have the emotional maturity, resilience, and executive presence required to thrive in a demanding knowledge consulting environment.

## L0 Intuition

Think of answering a behavioral interview question like pitching a cinematic documentary:

- **Situation (The Opening Scene):** Establish the setting and the impending storm (e.g., a major project deadline with corrupted data).
- **Task (The Objective):** State the impossible mission that fell on your shoulders.
- **Action (The Climax):** Show your character in action — opening the laptop, writing the triage script, coordinating team shifts, and testing assumptions under pressure.
- **Result (The Epilogue):** Show the sunrise — the project delivered on time, the client commending the team, and the quantitative metric saved.

## L1 Mechanics

### 1. The STAR Time Distribution (90-Second Rule)
$$\\text{Total Answer Duration} \\approx 90 \\text{ seconds (150-180 words)}$$
- **Situation:** 15 seconds (15%)
- **Task:** 15 seconds (15%)
- **Action:** 45 seconds (50%) — *Focus on "I", not just "we"*
- **Result:** 15 seconds (20%) — *Quantified metric + key learning*

### 2. High-Yield Question Archetypes
1. **Handling Conflict:** "Tell me about a time you disagreed with a team member." (Resolution via data, not emotion).
2. **Failure & Resilience:** "Describe a major mistake you made." (Acknowledge error, show immediate mitigation, and outline the permanent systemic fix).
3. **Tight Deadlines & Triage:** "How do you handle multiple competing high-priority deadlines?" (Eisenhower matrix, stakeholder communication, and execution).

## L2 Worked examples

<WorkedExample
  title="Structuring a STAR Response on Team Conflict"
  time="4 min"
  difficulty="medium"
>

Structure a 90-second response to: "Tell me about a time you had a serious disagreement with a peer during a project."

**STAR Breakdown:**
- **Situation:** "During our final-year data capstone project, our 4-person team had to build a predictive pricing model for a retail client within 3 weeks."
- **Task:** "My teammate insisted on building a complex deep neural network, while I argued for a regularized linear regression and gradient-boosted tree model because the dataset had only 1,200 rows."
- **Action:** "Rather than arguing opinion, I proposed an objective benchmark: I spent 4 hours building a rapid prototype of both models on a 5-fold cross-validation split. The deep learning model severely overfitted with a test error of 28%, while the gradient-boosted model achieved 11% error and offered full feature interpretability."
- **Result:** "My teammate reviewed the cross-validation metrics, agreed with the data, and we deployed the gradient-boosted model, achieving an A grade and client commendation. I learned that data-driven prototyping dissolves interpersonal friction faster than verbal debate."

Count of distinct STAR components cleanly articulated: exactly 4.

<Result expr="4" value={4} />

</WorkedExample>

<WorkedExample
  title="Quantifying Operational Efficiency in STAR Results"
  time="3 min"
  difficulty="easy"
>

An analyst automated a reporting deck during an internship:
- Baseline manual report generation: 16.0 hours per month
- Post-automation generation time: 2.0 hours per month
Calculate:
1. Absolute hours saved per month.
2. Percentage reduction in reporting turnaround time.

**Step-by-step resolution:**
$$\\text{Hours Saved} = 16.0 - 2.0 = 14.0 \\text{ hours/month}$$
$$\\text{Percentage Reduction} = \\frac{14.0}{16.0} \\times 100 = 87.5\\%$$

Turnaround time was reduced by 87.5%, saving 14.0 hours monthly.

<Result expr="87.5" value={87.5} />

</WorkedExample>

<WorkedExample
  title="Structuring a Genuine Weakness Answer"
  time="3 min"
  difficulty="easy"
>

Evaluate the professional viability of 3 candidate weakness statements:
- Statement 1: "I am a perfectionist who cares too much about quality." (Cliché / Inauthentic)
- Statement 2: "I sometimes lose my temper when people are slow." (Toxic / Unprofessional)
- Statement 3: "Early on, I struggled with over-optimistic project scheduling, often underestimating data-cleaning friction. To solve this, I instituted a mandatory 20% contingency buffer and use daily milestone tracking, which eliminated missed deadlines over the past year." (Genuine operational weakness with systemic fix).

The count of professionally viable weakness responses is exactly 1 (Statement 3).

<Result expr="1" value={1} />

</WorkedExample>

<WorkedExample
  title="Benchmarking Action vs Context Word Allocation"
  time="3 min"
  difficulty="easy"
>

In a 180-word STAR interview answer:
- Target Action allocation: 50% of total words
- Target Situation & Task allocation: 30% of total words
- Target Result allocation: 20% of total words
Calculate the exact target word count allocated to the Action section.

**Step-by-step resolution:**
$$\\text{Action Words} = 180 \\times 0.50 = 90.0 \\text{ words}$$

The Action section should contain approximately 90.0 words.

<Result expr="90.0" value={90.0} />

</WorkedExample>

<WorkedExample
  title="Handling Constructive Feedback"
  time="3 min"
  difficulty="easy"
>

During a case review, an interviewer points out that your revenue growth assumption of 25% is unrealistically high for a mature industry.
Evaluate the 3 core elements of a mature response:
1. Accept the feedback without defensiveness.
2. Provide the original rationale (e.g., historical client target).
3. Immediately recalibrate the model with a conservative 8-10% assumption and state the revised valuation impact.

Count of professional feedback response steps: exactly 3.

<Result expr="3" value={3} />

</WorkedExample>

## Common mistakes

| Mistake | What Happens | Professional Practice |
| :--- | :--- | :--- |
| **Spending 80% on Situation** | Talking for 2 minutes setting the scene before mentioning your actions. | Keep Situation to 2 sentences; spend the majority of your time on personal Actions. |
| **The 'We' Trap** | Answering with 'We decided, we coded, we delivered' without clarifying your personal role. | Use 'I led the financial modeling workstream while my peer managed slide graphics.' |
| **The Fake Weakness** | Saying 'My weakness is that I work too hard.' | Interviewers roll their eyes. Pick a real operational challenge and explain your concrete coping system. |
| **Unquantified Results** | Ending with 'It went really well and everyone was happy.' | Conclude with numbers: percentage error reduced, hours saved, or project grade achieved. |

## Practice questions

<PracticeSet lesson="m11-hr-bank-star" />

## Mini quiz

<MiniQuiz lesson="m11-hr-bank-star" />

## L3 Interview angle

<InterviewAngle lesson="m11-hr-bank-star" />

## Further reading

<FurtherReading items={[
  { link: "case-interview-vc", note: "Behavioral interview preparation and executive presence frameworks." },
  { link: "minto-pyramid", note: "Structured verbal storytelling and logical communication." }
]} />
'''

    practice_qs = [
        {"id": f"{lid}-p01", "module": mod, "topic": "star-acronym", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What do the four letters in the STAR interview framework stand for?",
         "options": ["Situation, Task, Action, Result", "Strategy, Team, Analysis, Review", "System, Timing, Assessment, Report", "Speed, Tenacity, Agility, Rigor"],
         "correctIndex": 0, "hint": "Situation, Task, Action, Result.",
         "solutionSteps": ["STAR = Situation, Task, Action, Result.", "It provides chronological, structured behavioral storytelling."],
         "commonMistake": "Confusing Action with Analysis.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["star", "fundamentals"]},

        {"id": f"{lid}-p02", "module": mod, "topic": "action-weight", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "In a well-balanced 90-second STAR answer, what percentage of time should be dedicated to describing the specific Actions you personally took?",
         "answer": 50.0, "check": "float(50)", "unit": "%", "tolerance": 10.0,
         "hint": "Roughly 50% to 60% of the answer.",
         "solutionSteps": [
             "The Action section demonstrates your problem-solving agency and skills.",
             "Allocating approximately 50% of the total time ensures deep technical substance."
         ],
         "commonMistake": "Spending 80% on background situation and rushing through actions.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["time-allocation", "star"]},

        {"id": f"{lid}-p03", "module": mod, "topic": "we-vs-i", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "Why is exclusively using 'We' instead of 'I' a frequent red flag in behavioral interview answers?",
         "options": [
             "It obscures the candidate's individual contribution, leaving the interviewer uncertain whether the candidate led the work or merely observed others",
             "It violates corporate grammar rules",
             "It proves the candidate has no friends",
             "Companies only hire lone-wolf individualists"
         ],
         "correctIndex": 0, "hint": "The interviewer is hiring you, not your entire project group.",
         "solutionSteps": [
             "Acknowledge the team, but specify your individual deliverables.",
             "Using 'I owned the valuation model while the team gathered market data' provides clarity."
         ],
         "commonMistake": "Hiding behind collective 'we' language.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["agency", "clarity"]},

        {"id": f"{lid}-p04", "module": mod, "topic": "conflict-resolution", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "What is the most effective way to resolve an intellectual or analytical disagreement within a deal team?",
         "options": [
             "Propose an objective data-driven test or sensitivity analysis to evaluate both hypotheses against empirical facts",
             "Shout louder than your teammate until they surrender",
             "Complain directly to the managing director immediately",
             "Delete the teammate's files from the shared drive"
         ],
         "correctIndex": 0, "hint": "Resolve analytical disagreements using empirical data.",
         "solutionSteps": [
             "Professional consulting teams depersonalize debate through data testing.",
             "Building a comparative model or sensitivity test resolves conflict objectively."
         ],
         "commonMistake": "Viewing professional disagreement as a personal emotional battle.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["conflict", "teamwork"]},

        {"id": f"{lid}-p05", "module": mod, "topic": "quantified-result", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Which of the following represents the strongest 'Result' statement in a STAR response?",
         "options": [
             "'Our automated script reduced quarterly variance reporting time from 12 hours to 2 hours, eliminating reconciliation errors across 45 client portfolios'",
             "'The project was very successful and everyone said I did a great job'",
             "'I learned that working hard is important in life'",
             "'We submitted the assignment on time'"
         ],
         "correctIndex": 0, "hint": "Look for specific quantified metrics and scale.",
         "solutionSteps": [
             "Quantified business results provide concrete proof of competence.",
             "Citing hours saved and portfolio scale demonstrates tangible impact."
         ],
         "commonMistake": "Ending with vague subjective praise.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["results", "quantification"]},

        {"id": f"{lid}-p06", "module": mod, "topic": "failure-answer", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "When asked 'Tell me about a time you failed', what must you always include?",
         "options": [
             "A genuine operational mistake, the immediate actions taken to mitigate the damage, and the permanent systemic process implemented to prevent recurrence",
             "An explanation of how it was completely your teammate's fault",
             "A story where you saved the world and never actually failed",
             "A refusal to answer because professionals never fail"
         ],
         "correctIndex": 0, "hint": "Own the mistake and show the permanent systemic fix.",
         "solutionSteps": [
             "Interviewers test self-awareness and learning capacity.",
             "Admitting an operational error and highlighting the systemic safeguard built shows mature leadership."
         ],
         "commonMistake": "Giving a fake failure where you did everything right.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["failure", "resilience"]},

        {"id": f"{lid}-p07", "module": mod, "topic": "time-savings-calc", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "An analyst created an Excel template that saved 3.5 hours per due diligence sprint. If the team conducts 24 sprints annually, how many total analyst hours are saved per year?",
         "answer": 84.0, "check": "float(3.5 * 24)", "unit": "hours", "tolerance": 0.01,
         "hint": "3.5 * 24 = 84.",
         "solutionSteps": [
             "Annual Hours Saved = 3.5 * 24 = 84.0 hours."
         ],
         "commonMistake": "Dividing 24 by 3.5.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["efficiency", "math"]},

        {"id": f"{lid}-p08", "module": mod, "topic": "weakness-framework", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "Why is answering 'I am too much of a perfectionist' universally disliked by hiring managers?",
         "options": [
             "It is an insincere, rehearsed humblebrag that avoids answering the question and demonstrates a lack of genuine self-awareness",
             "Because perfectionism is legally forbidden in finance",
             "Because all models must contain at least five errors",
             "Because managers only hire careless people"
         ],
         "correctIndex": 0, "hint": "It sounds inauthentic and rehearsed.",
         "solutionSteps": [
             "Cliché answers like 'perfectionism' show lack of authenticity.",
             "Senior interviewers respect candidates who identify real operational growth areas."
         ],
         "commonMistake": "Using humblebrags disguised as weaknesses.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["weakness", "authenticity"]},

        {"id": f"{lid}-p09", "module": mod, "topic": "star-duration", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the recommended maximum duration (in seconds) for a standard behavioral interview response?",
         "answer": 90.0, "check": "float(90)", "unit": "seconds", "tolerance": 15.0,
         "hint": "Around 90 seconds (1.5 minutes).",
         "solutionSteps": [
             "A concise, structured response takes approximately 90 seconds (150-180 words).",
             "Speaking longer than 2 minutes risks rambling and losing interviewer attention."
         ],
         "commonMistake": "Monologuing for 5 minutes without checking for interviewer engagement.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["timing", "brevity"]},

        {"id": f"{lid}-p10", "module": mod, "topic": "pressure-handling", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "How should an analyst respond when an interviewer aggressively challenges their model assumptions?",
         "options": [
             "Remain calm, articulate the specific analytical rationale behind the assumption, and immediately demonstrate readiness to flex the assumption in a sensitivity scenario",
             "Argue defensively and tell the interviewer they don't understand valuation",
             "Start crying and apologize for applying",
             "Change every number in the model to zero"
         ],
         "correctIndex": 0, "hint": "Defend with logic, then flex via sensitivity.",
         "solutionSteps": [
             "Interviewer pushback is a stress test of composure and analytical flexibility.",
             "Explaining the baseline logic and flexing the assumption via sensitivity shows poise."
         ],
         "commonMistake": "Becoming emotionally defensive or instantly capitulating without explaining rationale.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["stress-test", "poise"]},

        {"id": f"{lid}-p11", "module": mod, "topic": "initiative-example", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Which of the following demonstrates 'taking initiative' in a consulting internship?",
         "options": [
             "Noticing a recurring manual bottleneck in peer comps collection and proactively building a reusable Excel template that standardizes the workflow for the whole team",
             "Waiting at your desk until a manager tells you what to do every hour",
             "Leaving work early without telling anyone",
             "Reformatting other people's personal computers"
         ],
         "correctIndex": 0, "hint": "Proactively solving team bottlenecks without being asked.",
         "solutionSteps": [
             "Initiative means identifying friction and creating reusable solutions.",
             "Building shared team assets demonstrates high organizational leadership."
         ],
         "commonMistake": "Confusing passive obedience with proactive initiative.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["initiative", "leadership"]},

        {"id": f"{lid}-p12", "module": mod, "topic": "word-count-calc", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "At a standard conversational pace of 120 words per minute, how many words are spoken in a 90-second response?",
         "answer": 180.0, "check": "float(120 * 1.5)", "unit": "words", "tolerance": 0.01,
         "hint": "120 * 1.5 = 180.",
         "solutionSteps": [
             "90 seconds = 1.5 minutes.",
             "Words = 120 * 1.5 = 180.0 words."
         ],
         "commonMistake": "Multiplying 120 by 90.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["speaking-pace", "math"]},

        {"id": f"{lid}-p13", "module": mod, "topic": "ethics-dilemma", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "If asked about an ethical dilemma during a project, what core principle must your answer demonstrate?",
         "options": [
             "Uncompromising commitment to data integrity, compliance rules, and professional transparency, even when under severe deadline pressure",
             "Willingness to hide errors if the client won't notice",
             "Blaming senior leadership for all compliance breaches",
             "Refusing to participate in any corporate work"
         ],
         "correctIndex": 0, "hint": "Data integrity and compliance are non-negotiable.",
         "solutionSteps": [
             "Integrity is the foundation of client trust in financial advisory.",
             "Demonstrating that you refuse to cut compliance corners builds trust."
         ],
         "commonMistake": "Admitting to cutting corners or fudging data to meet deadlines.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["ethics", "compliance"]},

        {"id": f"{lid}-p14", "module": mod, "topic": "listening-skills", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What should you do before launching into a STAR answer to a multi-part behavioral question?",
         "options": [
             "Pause for 2-3 seconds, briefly structure your thoughts, and clarify the specific angle if the prompt was ambiguous",
             "Start speaking immediately within 0.1 seconds without thinking",
             "Ask the interviewer to repeat the question 10 times",
             "Stare blankly at the floor for 5 minutes"
         ],
         "correctIndex": 0, "hint": "A deliberate 2-3 second pause shows composure and structured thinking.",
         "solutionSteps": [
             "A short pause demonstrates executive composure.",
             "It allows you to organize your narrative chronologically before speaking."
         ],
         "commonMistake": "Babbling immediately out of nervousness before formulating a point.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["composure", "active-listening"]},

        {"id": f"{lid}-p15", "module": mod, "topic": "learning-loop", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the ultimate purpose of the 'Result' section in a STAR answer?",
         "options": [
             "Demonstrating not only the project outcome, but the long-term operational learning and personal maturity gained from the experience",
             "Bragging about how much better you are than your peers",
             "Asking the interviewer for a round of applause",
             "Ending the interview immediately"
         ],
         "correctIndex": 0, "hint": "Tie the outcome to long-term operational learning.",
         "solutionSteps": [
             "Great candidates connect project results to permanent capability growth.",
             "It demonstrates continuous improvement and coachability."
         ],
         "commonMistake": "Stopping abruptly after stating a simple grade or milestone.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["learning", "maturity"]}
    ]

    quiz_qs = [
        {"id": f"{lid}-q01", "module": mod, "topic": "star-task-action", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the key difference between Task and Action in STAR?",
         "options": ["Task defines the goal or challenge faced; Action describes the specific steps YOU took to achieve it", "Task is for managers; Action is for interns", "Task is in the future; Action is in the past", "There is no difference"],
         "correctIndex": 0, "hint": "Task = objective; Action = execution steps.",
         "solutionSteps": ["Task sets the target objective.", "Action showcases personal technical problem-solving."],
         "commonMistake": "Confusing the assignment objective with the steps taken.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["star-structure", "basics"]},

        {"id": f"{lid}-q02", "module": mod, "topic": "quantification-value", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why are quantitative metrics essential in behavioral answers for finance roles?",
         "options": ["Finance is a quantitative discipline; citing precise numbers demonstrates analytical mindset and verified impact", "Numbers make answers take longer to say", "Because words are forbidden in finance", "It is required by SEBI regulations"],
         "correctIndex": 0, "hint": "Financial analysts speak in metrics, percentages, and variance.",
         "solutionSteps": ["Financial analysts measure success in numbers.", "Quantified outcomes prove you evaluate performance rigorously."],
         "commonMistake": "Using vague qualitative adjectives like 'great' or 'big'.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["metrics", "mindset"]},

        {"id": f"{lid}-q03", "module": mod, "topic": "weakness-remedy", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What makes a weakness answer genuinely credible to an HR interviewer?",
         "options": ["Naming a real professional habit and explaining the specific operational system or routine you use to manage it", "Saying you have zero weaknesses", "Saying you struggle with waking up before noon", "Saying you hate working with other people"],
         "correctIndex": 0, "hint": "A real operational area paired with a concrete coping routine.",
         "solutionSteps": ["Credible weaknesses describe real operational habits.", "The key is demonstrating the active system you built to manage it."],
         "commonMistake": "Confusing weaknesses with fatal disqualifying character flaws.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["weakness", "credibility"]},

        {"id": f"{lid}-q04", "module": mod, "topic": "conflict-cause", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "What should be the root cause of the conflict in your 'Team Disagreement' story?",
         "options": ["Differing analytical methodologies or strategic prioritization (task conflict), rather than personal insults or ego clashes (relationship conflict)", "A fistfight in the cafeteria", "An argument about sports teams", "Refusing to share class notes"],
         "correctIndex": 0, "hint": "Task conflict, not relationship conflict.",
         "solutionSteps": ["Consulting firms look for healthy task-oriented debate.", "Disagreements about analytical assumptions reflect high professional standards."],
         "commonMistake": "Sharing stories about petty interpersonal drama.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["task-conflict", "professionalism"]},

        {"id": f"{lid}-q05", "module": mod, "topic": "star-brevity", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "How many sentences should typically be spent setting the 'Situation' context in a crisp STAR response?",
         "answer": 2.0, "check": "float(2)", "unit": "sentences", "tolerance": 1.0,
         "hint": "1 to 2 sentences.",
         "solutionSteps": [
             "Setting the scene requires only 1 to 2 concise sentences.",
             "Spending 5-6 sentences on situation eats into your vital Action time."
         ],
         "commonMistake": "Narrating lengthy background company history.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["brevity", "situation"]},

        {"id": f"{lid}-q06", "module": mod, "topic": "coachability", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What personality trait are interviewers testing when they challenge your calculations during an interview?",
         "options": ["Coachability and emotional maturity (can you take critical feedback gracefully and adapt?)", "Your ability to scream under pressure", "How fast you can run away", "Whether you memorize every dictionary definition"],
         "correctIndex": 0, "hint": "Coachability and receptiveness to feedback.",
         "solutionSteps": ["Consultants spend hours reviewing junior analyst work.", "Hiring managers need analysts who welcome feedback and learn quickly."],
         "commonMistake": "Viewing feedback as a personal insult.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["coachability", "mentorship"]},

        {"id": f"{lid}-q07", "module": mod, "topic": "eisenhower-matrix", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What time management framework categorizes tasks into Urgent vs Important quadrants to handle deadline crunches?",
         "options": ["The Eisenhower Matrix", "The Fibonacci Sequence", "The Monte Carlo Simulation", "The Black-Scholes Model"],
         "correctIndex": 0, "hint": "Eisenhower Matrix (Urgent vs Important).",
         "solutionSteps": ["The Eisenhower Matrix prioritizes tasks by urgency and importance.", "Referencing it demonstrates structured time management."],
         "commonMistake": "Confusing time management with option pricing formulas.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["time-management", "framework"]},

        {"id": f"{lid}-q08", "module": mod, "topic": "personal-agency", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Which verb demonstrates the strongest personal agency in an Action sentence?",
         "options": ["'I engineered and audited a dynamic debt schedule...'", "'I helped out a little bit with...'", "'I was in the room when they built...'", "'I watched someone type...'"],
         "correctIndex": 0, "hint": "Use active, powerful ownership verbs.",
         "solutionSteps": ["Action verbs like 'engineered', 'audited', 'synthesized' highlight personal leadership.", "Passive language weakens candidate impact."],
         "commonMistake": "Using passive, weak verbs like 'helped out'.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["action-verbs", "impact"]},

        {"id": f"{lid}-q09", "module": mod, "topic": "stress-management", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the best way to demonstrate stress tolerance in an interview?",
         "options": ["Explaining a concrete past crisis, how you broke it into sequential tasks, maintained team communication, and delivered the outcome", "Claiming you have never felt stressed in your life", "Saying you ignore all emails during crises", "Saying you drink 10 energy drinks a day"],
         "correctIndex": 0, "hint": "Demonstrating sequential task breakdown and calm execution.",
         "solutionSteps": ["Stress tolerance is shown through structured execution during crises.", "Breaking chaos into ordered milestones reassures managers."],
         "commonMistake": "Claiming you are immune to human stress.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["stress", "resilience"]},

        {"id": f"{lid}-q10", "module": mod, "topic": "authenticity-test", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why do scripted, memorized behavioral answers fail in partner interviews?",
         "options": ["Partners ask spontaneous probing follow-up questions; scripted candidates freeze when questioned outside their memorized script", "Because memorization is illegal", "Because partners only speak in riddles", "Because partners check your brain waves"],
         "correctIndex": 0, "hint": "Follow-up probes immediately expose memorized scripts.",
         "solutionSteps": ["Senior interviewers dig deep into specific details ('Why did you choose that formula?').", "Internalizing story bullet points rather than memorizing scripts allows flexible, authentic responses."],
         "commonMistake": "Memorizing word-for-word essays that collapse under spontaneous questioning.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["authenticity", "follow-ups"]}
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "star-components", "deck": "concept", "priority": "P0", "front": "What are the 4 components of the STAR framework?", "back": "Situation (context in 2 sentences), Task (objective/problem), Action (50% of time: what YOU did), Result (quantified metrics & learning)."},
        {"id": f"{lid}-f02", "topic": "star-time-split", "deck": "numbers", "priority": "P0", "front": "What is the ideal time distribution for a 90s STAR response?", "back": "Situation: 15s (15%), Task: 15s (15%), Action: 45s (50%), Result: 15s (20%)."},
        {"id": f"{lid}-f03", "topic": "personal-agency-rule", "deck": "concept", "priority": "P0", "front": "What is the 'I vs We' rule in behavioral interviews?", "back": "Acknowledge the team, but articulate your specific individual deliverables using active verbs ('I modeled', 'I structured')."},
        {"id": f"{lid}-f04", "topic": "quantified-result-rule", "deck": "concept", "priority": "P0", "front": "How must every STAR Result conclude?", "back": "With verified numbers: percentage efficiency gained, hours saved, error rate reduced, or project grade achieved."},
        {"id": f"{lid}-f05", "topic": "weakness-strategy", "deck": "concept", "priority": "P0", "front": "How do you structure an honest weakness answer?", "back": "Name a genuine operational habit (not a fake humblebrag), explain the concrete system built to manage it, and cite recent improvement."},
        {"id": f"{lid}-f06", "topic": "conflict-resolution-rule", "deck": "concept", "priority": "P0", "front": "How should team conflict be framed and resolved?", "back": "Frame as an analytical disagreement over methodology (task conflict); resolve through objective data prototyping and empirical testing."},
        {"id": f"{lid}-f07", "topic": "failure-story-framework", "deck": "concept", "priority": "P0", "front": "What are the 3 parts of a great failure answer?", "back": "1. Own the operational mistake honestly.\n2. Detail immediate mitigation actions.\n3. Explain the permanent systemic safeguard built."},
        {"id": f"{lid}-f08", "topic": "eisenhower-prioritization", "deck": "concept", "priority": "P0", "front": "What is the Eisenhower Matrix for deadline triage?", "back": "Categorizing tasks into Urgent vs Important to prioritize high-leverage client deliverables under severe deadline crunch."},
        {"id": f"{lid}-f09", "topic": "composure-pause", "deck": "concept", "priority": "P0", "front": "Why pause 2-3 seconds before answering behavioral questions?", "back": "Demonstrates executive composure, active listening, and allows chronological thought structuring before speaking."},
        {"id": f"{lid}-f10", "topic": "coachability-signal", "deck": "concept", "priority": "P0", "front": "How do you demonstrate coachability when challenged?", "back": "Accept feedback without defensiveness, explain your baseline logic, and immediately flex assumptions via sensitivity analysis."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "hr", "priority": "P0",
            "question": "Tell me about a time when you were working under an intense deadline and realized your data was corrupted or incomplete. How did you handle it?",
            "whatInterviewerIsTesting": "Triage, calm execution under pressure, stakeholder communication, and problem-solving.",
            "modelAnswer": "During our university analytics competition, my team had 36 hours to deliver an econometric pricing model for a mobility startup. At the 24-hour mark, I discovered that 15% of the trip duration records had negative timestamps and missing GPS coordinates, throwing off our regression coefficients. I handled it in three steps: First, Triage and Scope: I immediately called a 5-minute team huddle, flagged the issue transparently, and estimated that cleaning the raw data would take 3 hours. Second, Execution: I wrote a Python script to isolate the corrupted sensor records, imputed missing coordinates using median neighborhood speed matrices, and ran robustness checks. Third, Communication: because data cleaning consumed 3 hours, we agreed to drop a secondary sentiment workstream and focus 100% on perfecting the core pricing model. We delivered the presentation on time, placed second out of 40 teams, and the judges commended our data cleaning methodology. I learned that during a data crisis, transparent triage and early scope adjustment beat silent panic every time.",
            "followUps": [
                {"q": "What would you do differently if that happened again?", "a": "I now run automated data integrity and null-value validation scripts in the first 30 minutes of receiving any dataset, catching corruption before modeling starts."}
            ],
            "commonMistakes": ["Claiming you stayed up all night without telling anyone about the corrupted data."]
        },
        {
            "id": f"{lid}-i02", "category": "hr", "priority": "P0",
            "question": "What is your greatest weakness, and what practical steps have you taken to address it?",
            "whatInterviewerIsTesting": "Authentic self-awareness, personal accountability, and continuous improvement systems.",
            "modelAnswer": "My greatest operational area for improvement has been over-optimistic project scheduling. In my early college projects, I tended to plan project timelines assuming zero friction — expecting data to arrive clean and software libraries to install smoothly. When unforeseen data inconsistencies arose, I had to work late into the night to meet deadlines. I realized that treating best-case scenarios as baseline schedules is a recipe for team stress. To fix this, I instituted a disciplined planning system: I now break every project into modular deliverables, apply a mandatory 20% time buffer for data cleaning and review, and track daily milestones. Over my final year academic capstones, this buffer completely eliminated last-minute panics and ensured our team submitted all deliverables comfortably ahead of deadlines.",
            "followUps": [
                {"q": "How will this help you as a Business Analyst at Preferred Square?", "a": "In live due diligence sprints, unexpected data gaps always emerge; building realistic milestones and flagging capacity early ensures our team never misses client delivery windows."}
            ],
            "commonMistakes": ["Answering with a humblebrag like 'I work too hard' or choosing a fatal flaw like 'I am terrible at math.'"]
        },
        {
            "id": f"{lid}-i03", "category": "hr", "priority": "P0",
            "question": "Describe a situation where you had to work with a difficult team member who wasn't pulling their weight. How did you get the project across the finish line?",
            "whatInterviewerIsTesting": "Empathy, conflict management, leadership without authority, and outcome ownership.",
            "modelAnswer": "In an engineering group project building a financial dashboard, one team member consistently missed their deadlines and stopped responding on the group chat, jeopardizing our final submission. Rather than escalating aggressively to the professor or badmouthing them, I called them for a private one-on-one conversation to understand what was happening. They admitted they were struggling with the SQL database connection and felt overwhelmed by the technical syntax. Once I understood the root cause, I restructured the division of labor: I paired with them for 45 minutes to debug the database script, and we adjusted their deliverable to focus on frontend dashboard charting in Power BI, where they felt much more confident. They re-engaged, completed their charting module ahead of the revised deadline, and we secured an 'A' grade. I learned that behind most project friction is hidden confusion or fear, and taking 10 minutes to understand the root cause is far more effective than public confrontation.",
            "followUps": [
                {"q": "What if they still refused to contribute after your conversation?", "a": "If private support fails, professional responsibility requires transparent escalation to the project lead with clear documentation of incomplete deliverables, ensuring the project is protected."}
            ],
            "commonMistakes": ["Saying 'I did all their work for them' or describing an angry shouting match."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

# =============================================================================
# Helper runner for Part 2
# =============================================================================
if __name__ == '__main__':
    print("Building Module 11 Part 2...")
    build_m11_hr_bank_star()
    print("Part 2 Complete!")

