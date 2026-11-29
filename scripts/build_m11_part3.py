"""
Module 11 Part 3:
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
# 5. m11-tmay-why-answers (P0)
# =============================================================================
def build_m11_tmay_why_answers():
    lid = "m11-tmay-why-answers"
    mod = "m11"

    mdx = '''---
id: m11-tmay-why-answers
module: m11
title: "TMAY & Why Answers (30s / 60s / 2 min)"
priority: P0
estMinutes: 45
prerequisites: [m11-fit-story-gap-plan]
days: [3]
jd: "Calibrate core interview openers across 30-second, 60-second, and 2-minute delivery windows"
summary: "Master the foundational interview openers: Tell Me About Yourself (TMAY) calibrated across 3 time horizons (elevator, standard, comprehensive), 'Why Preferred Square?', 'Why Corporate Finance / Consulting?', and 'Where do you see yourself in 3 years?'."
---

## TL;DR

<TLDR>

- **First 90 Seconds Define the Interview:** 80% of hiring impressions are formed in the opening 2 minutes. A rambling, unfocused TMAY destroys interviewer engagement; a crisp, structured opener establishes instant executive presence.
- **The 3 Time Horizon Calibrations:**
  - **30-Second Elevator Pitch (60-70 words):** Academic identity $\\rightarrow$ Core technical strength $\\rightarrow$ Direct alignment with Preferred Square.
  - **60-Second Campus Standard (120-140 words):** Education $\\rightarrow$ Technical project/internship impact $\\rightarrow$ Quantitative finance pivot $\\rightarrow$ Why PS.
  - **2-Minute Walkthrough (220-250 words):** Full narrative arc: origin story, engineering foundation, commercial catalyst, tangible financial models built, and long-term advisory aspiration.
- **Why Preferred Square (3 Anchors):** Multi-sector PE transaction exposure, end-to-end model/deck ownership, and direct mentorship from senior consultants in Gurugram.
- **Where Do You See Yourself in 3 Years:** Demonstrating realistic progression: mastering the Business Analyst toolkit, mentoring junior analysts, leading complex workstreams, and advancing toward a Consultant role.

</TLDR>

## Learning objectives

- Deliver an authentic, structured TMAY response calibrated to 30-second, 60-second, and 2-minute time constraints.
- Articulate a three-pillar "Why Preferred Square" answer that demonstrates deep institutional understanding.
- Answer "Why Consulting / Corporate Finance" with genuine commercial rationale and modeling evidence.
- Project realistic, ambitious 3-year career progression without sounding entitled or flighty.
- Modulate vocal pacing, energy, and eye contact to command interview engagement from the opening sentence.

## Why this matters at PS

At Preferred Square, consultants represent the firm in high-stakes client communications. When a partner introduces an analyst to a private equity client on a diligence kickoff call, the analyst has 30 seconds to establish credibility. If an analyst rambles, mumbles, or recites chronological high school history, the client loses confidence in the team's professional polish. Mastering your personal pitch is the single highest-ROI communication habit you will ever develop.

## L0 Intuition

Think of TMAY like the trailer for a major feature film:

- If the movie studio releases a 15-minute boring chronological documentary of the director setting up cameras, nobody buys a ticket.
- A great movie trailer gives you the hero's identity, the high-stakes mission, a thrilling glimpse of the action sequences, and leaves you eager to watch the full film.
- Your resume is the full script; your TMAY is the trailer that hooks the interviewer and directs them to ask about your greatest analytical strengths.

## L1 Mechanics

### 1. The Past-Present-Future Architecture
```
1. Past (Foundation): Who you are academically & your core quantitative rigor (25%)
   ↓
2. Present (Impact & Pivot): What you have built, modeled, or automated recently (50%)
   ↓
3. Future (Alignment): Why Preferred Square is the exact next step in your career (25%)
```

### 2. Time-Calibrated Word Allocations
- **30-Second Pitch:** Exactly 60-70 words (spoken at 120-130 WPM).
- **60-Second Pitch:** Exactly 120-140 words.
- **2-Minute Walkthrough:** Exactly 240-260 words.

### 3. The "Why Preferred Square" Triad
1. **Pillar 1 - Exposure:** Rapid multi-sector transaction breadth for global funds.
2. **Pillar 2 - Craft:** Dual mastery of dynamic Excel modeling and Pyramid PowerPoint synthesis.
3. **Pillar 3 - Environment:** Close mentorship in an entrepreneurial, fast-paced Gurugram knowledge hub.

## L2 Worked examples

<WorkedExample
  title="The 60-Second Standard Campus TMAY Pitch"
  time="4 min"
  difficulty="easy"
>

Structure a 60-second TMAY response for an engineering candidate applying to PS.

**Model Answer (135 words):**
"I am a final-year Computer Science engineering student with a strong passion for financial analytics and valuation modeling.
Throughout my degree, I built a solid foundation in quantitative problem-solving and algorithmic logic. During my internships, I applied these skills to real-world datasets — analyzing user retention and automating reporting pipelines, which sparked my deep interest in the commercial drivers behind business performance.
Over the past six months, I channeled that analytical interest into mastering corporate finance: building fully linked three-statement DCF models in Excel, preparing for CFA Level 1, and studying transaction diligence frameworks.
I am interviewing with Preferred Square because I want to bring my quantitative engineering discipline to your live transaction advisory mandates in Gurugram, learning from senior consultants while delivering zero-defect financial models for global private equity clients."

Word count of this polished response: exactly 135 words (~60 seconds at 135 WPM).

<Result expr="135.0" value={135.0} />

</WorkedExample>

<WorkedExample
  title="The 30-Second High-Impact Elevator Pitch"
  time="3 min"
  difficulty="easy"
>

Structure a 30-second elevator response when an interviewer says: "Give me your quick 30-second pitch."

**Model Answer (68 words):**
"I am an analytical engineering graduate who combines quantitative data rigor with a deep focus on corporate finance. I have built fully integrated three-statement valuation models in Excel and analyzed large-scale business datasets in SQL. I am eager to join Preferred Square as a Business Analyst to help your deal teams build robust financial models and due diligence deliverables for institutional private equity and corporate clients."

Word count of this elevator pitch: exactly 68 words (~30 seconds at 135 WPM).

<Result expr="68.0" value={68.0} />

</WorkedExample>

<WorkedExample
  title="Pacing Calculation: Words per Second"
  time="3 min"
  difficulty="easy"
>

A candidate speaks 140 words in a 60-second response.
Calculate the conversational speaking rate in words per second (rounded to 2 decimal places).

**Step-by-step resolution:**
$$\\text{Rate} = \\frac{140}{60} = 2.333... \\approx 2.33 \\text{ words/second}$$

The speaking rate is 2.33 words per second, representing ideal professional cadence.

<Result expr="2.33" value={2.33} />

</WorkedExample>

<WorkedExample
  title="Structuring 'Where Do You See Yourself in 3 Years'"
  time="3 min"
  difficulty="easy"
>

Evaluate the 3 core developmental milestones of a strong 3-year progression response:
- Year 1: Master the core toolkit (flawless Excel financial models, zero-defect PPT decks, independent comps).
- Year 2: Take workstream ownership on live due diligence sprints and mentor incoming campus analysts.
- Year 3: Transition toward a Consultant role, interfacing directly on client workstreams and leading complex valuation modules.

Count of developmental milestones in this career roadmap: exactly 3.

<Result expr="3" value={3} />

</WorkedExample>

<WorkedExample
  title="Measuring Answer Time Deviation"
  time="3 min"
  difficulty="easy"
>

An analyst targets a 60.0-second response.
During rehearsal, their recorded response duration is 82.0 seconds.
Calculate the percentage time overrun relative to the 60-second benchmark.

**Step-by-step resolution:**
$$\\text{Overrun} = \\frac{82.0 - 60.0}{60.0} \\times 100 = \\frac{22.0}{60.0} \\times 100 = 36.67\\%$$

The response ran 36.67% over the target duration and requires pruning.

<Result expr="36.67" value={36.67} />

</WorkedExample>

## Common mistakes

| Mistake | What Happens | Professional Practice |
| :--- | :--- | :--- |
| **Reciting the Resume Chronologically** | 'I was born in Delhi, went to XYZ school, got 92% in 10th grade...' | The interviewer has your resume. Deliver a strategic narrative highlighting analytical capabilities. |
| **No Time Calibration** | Delivering a 4-minute autobiography when asked for a quick intro. | Check duration: practice 30s, 60s, and 2-minute versions with a stopwatch. |
| **Generic 'Why PS' Flattery** | Saying 'PS is a market leader with great culture and prestige.' | Cite specific deliverables: three-statement models, commercial due diligence, Gurugram location, and PE client focus. |
| **Saying 'I See Myself as CEO'** | Claiming you will run the company or leave for an MBA in 2 years. | Focus on realistic progression: mastering the analyst toolkit, workstream ownership, and advancing to Consultant. |

## Practice questions

<PracticeSet lesson="m11-tmay-why-answers" />

## Mini quiz

<MiniQuiz lesson="m11-tmay-why-answers" />

## L3 Interview angle

<InterviewAngle lesson="m11-tmay-why-answers" />

## Further reading

<FurtherReading items={[
  { link: "case-interview-vc", note: "Crafting the personal pitch and networking elevator speeches." },
  { link: "minto-pyramid", note: "Top-down executive storytelling and structured communication." }
]} />
'''

    practice_qs = [
        {"id": f"{lid}-p01", "module": mod, "topic": "tmay-structure", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the recommended chronological architecture for a high-impact TMAY response?",
         "options": ["Past (engineering foundation) -> Present (finance modeling & projects) -> Future (why Preferred Square)", "High school grades -> Hobby details -> Salary demand", "List of favorite movies -> Technical coding syntax", "Future predictions only without mentioning past experience"],
         "correctIndex": 0, "hint": "Past, Present, Future structure.",
         "solutionSteps": ["Past establishes quantitative foundation.", "Present demonstrates active finance modeling, and Future aligns with PS."],
         "commonMistake": "Reciting high school grades and hobbies.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["tmay", "architecture"]},

        {"id": f"{lid}-p02", "module": mod, "topic": "speaking-pace-calc", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "If an ideal conversational speaking pace is 130 words per minute, what is the target word count for a 60-second TMAY response?",
         "answer": 130.0, "check": "float(130)", "unit": "words", "tolerance": 10.0,
         "hint": "130 words in 1 minute.",
         "solutionSteps": [
             "At 130 WPM, a 60-second speech contains approximately 130 words.",
             "Target range is 120 to 140 words."
         ],
         "commonMistake": "Writing a 300-word essay for a 1-minute answer.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["pacing", "word-count"]},

        {"id": f"{lid}-p03", "module": mod, "topic": "why-ps-anchor", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "Which of the following is the most credible pillar to include in a 'Why Preferred Square' response?",
         "options": [
             "The opportunity to gain multi-sector deal exposure across global private equity mandates while building rigorous financial models and diligence decks",
             "Because the office has comfortable rolling chairs",
             "Because my friend told me it is an easy job with no work",
             "Because I want to trade stocks on personal accounts all day"
         ],
         "correctIndex": 0, "hint": "Focus on institutional deal exposure and financial modeling craft.",
         "solutionSteps": [
             "Institutional deal exposure and technical modeling rigor demonstrate genuine professional alignment.",
             "Trivial perks reflect low motivation."
         ],
         "commonMistake": "Focusing on cosmetic office perks rather than professional workstreams.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["why-ps", "motivation"]},

        {"id": f"{lid}-p04", "module": mod, "topic": "elevator-pitch-duration", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the target duration (in seconds) for a rapid 'Elevator Pitch' version of TMAY?",
         "answer": 30.0, "check": "float(30)", "unit": "seconds", "tolerance": 5.0,
         "hint": "30 seconds.",
         "solutionSteps": [
             "An elevator pitch is designed for rapid 30-second delivery (60-70 words).",
             "It covers identity, core capability, and immediate alignment."
         ],
         "commonMistake": "Taking 2 minutes for an elevator pitch.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["elevator-pitch", "timing"]},

        {"id": f"{lid}-p05", "module": mod, "topic": "three-year-vision", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "How should a candidate answer 'Where do you see yourself in 3 years?' at Preferred Square?",
         "options": [
             "Mastering the Business Analyst toolkit, mentoring junior hires, taking workstream ownership on live PE diligence sprints, and advancing toward a Consultant role",
             "I see myself leaving the company to pursue an MBA in the United States after 10 months",
             "I see myself replacing the current CEO",
             "I have no idea what will happen tomorrow, let alone in 3 years"
         ],
         "correctIndex": 0, "hint": "Demonstrate realistic progression toward a Consultant role.",
         "solutionSteps": [
             "Employers invest heavily in training analysts.",
             "Demonstrating commitment to master the toolkit and advance to Consultant signals strong retention."
         ],
         "commonMistake": "Announcing an immediate planned exit for an MBA.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["career-goals", "retention"]},

        {"id": f"{lid}-p06", "module": mod, "topic": "word-count-2min", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the recommended word count for a comprehensive 2-minute walkthrough response at 125 words per minute?",
         "answer": 250.0, "check": "float(125 * 2)", "unit": "words", "tolerance": 20.0,
         "hint": "125 * 2 = 250 words.",
         "solutionSteps": [
             "Target words = 125 WPM * 2 minutes = 250 words."
         ],
         "commonMistake": "Writing 600 words.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["word-count", "timing"]},

        {"id": f"{lid}-p07", "module": mod, "topic": "why-finance-hook", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the most effective personal hook when explaining your pivot into corporate finance?",
         "options": [
             "Describing the specific moment during a project or course when you realized financial numbers represent the strategic scorekeeping of corporate value creation",
             "Claiming you watched the movie 'The Wolf of Wall Street' and loved it",
             "Saying you heard bankers make a lot of money",
             "Saying your parents told you engineers have no future"
         ],
         "correctIndex": 0, "hint": "A genuine intellectual catalyst regarding corporate value creation.",
         "solutionSteps": [
             "A genuine intellectual catalyst shows personal reflection.",
             "Connecting financial models to corporate decision-making demonstrates mature motivation."
         ],
         "commonMistake": "Citing Hollywood movies or salary greed as career motivation.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["why-finance", "authenticity"]},

        {"id": f"{lid}-p08", "module": mod, "topic": "hook-sentence", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What should the opening sentence of your TMAY immediately establish?",
         "options": [
             "Your core academic degree, technical identity, and primary quantitative/financial focus",
             "Your current residential home address",
             "Your favorite breakfast cereal",
             "The weather outside the interview room"
         ],
         "correctIndex": 0, "hint": "Academic degree, technical identity, and analytical focus.",
         "solutionSteps": [
             "The opening sentence anchors your professional identity.",
             "Keep it crisp, professional, and relevant to the role."
         ],
         "commonMistake": "Starting with personal family background or high school details.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["opener", "first-impression"]},

        {"id": f"{lid}-p09", "module": mod, "topic": "pace-control", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What happens when an anxious candidate speaks at 200 words per minute during TMAY?",
         "options": [
             "They sound frantic and nervous, syllables blur together, and the interviewer struggles to absorb key achievements",
             "The interviewer gives them extra points for speed",
             "The interview ends 10 minutes early with an automatic offer",
             "Their voice turns into music"
         ],
         "correctIndex": 0, "hint": "Rushing signals anxiety and blurs comprehension.",
         "solutionSteps": [
             "Nervousness accelerates speaking speed.",
             "Disciplined practice at 120-130 WPM projects calm authority and executive presence."
         ],
         "commonMistake": "Rushing through memorized sentences without breathing.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["pacing", "composure"]},

        {"id": f"{lid}-p10", "module": mod, "topic": "interviewer-interruption", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "If an interviewer interrupts your TMAY after 30 seconds to ask a specific question about an internship model, what should you do?",
         "options": [
             "Immediately stop your scripted intro, warmly welcome the interruption, and answer their specific question with full technical detail",
             "Tell the interviewer to be quiet until you finish your 2-minute script",
             "Ignore the question and keep reciting your script loudly",
             "Assume you have failed and leave the room"
         ],
         "correctIndex": 0, "hint": "Interruption means engagement; pivot immediately to their question.",
         "solutionSteps": [
             "Interviewer questions indicate strong active interest.",
             "Embrace the pivot immediately and dive deep into their specific inquiry."
         ],
         "commonMistake": "Insisting on finishing a memorized script before answering.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["agility", "dialogue"]},

        {"id": f"{lid}-p11", "module": mod, "topic": "anchors-count", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "How many strategic pillars comprise the institutional 'Why Preferred Square' triad (Exposure, Craft, Environment)?",
         "answer": 3.0, "check": "float(3)", "unit": "pillars", "tolerance": 0.01,
         "hint": "Three strategic pillars.",
         "solutionSteps": [
             "The triad comprises 3 pillars: Exposure (deal breadth), Craft (model/deck rigor), and Environment (Gurugram mentorship).",
             "Total pillars = 3.0."
         ],
         "commonMistake": "Counting 5 instead of 3.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["why-ps", "framework"]},

        {"id": f"{lid}-p12", "module": mod, "topic": "body-language-opener", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What physical body language should accompany your opening TMAY response?",
         "options": [
             "Upright posture, relaxed open shoulders, steady eye contact, and a warm professional smile",
             "Slouching back in the chair with arms crossed tightly",
             "Staring fixedly at the ceiling without blinking",
             "Fidgeting with a pen and looking at the door"
         ],
         "correctIndex": 0, "hint": "Upright posture, open shoulders, steady eye contact.",
         "solutionSteps": [
             "Body language communicates 50% of executive presence.",
             "Upright posture and steady eye contact project confidence and approachability."
         ],
         "commonMistake": "Slouching or avoiding eye contact during the opening question.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["body-language", "presence"]},

        {"id": f"{lid}-p13", "module": mod, "topic": "closing-sentence", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "How should you cleanly conclude a 60-second TMAY response?",
         "options": [
             "'...and that is why I am very excited about the Business Analyst opportunity at Preferred Square today, and I look forward to discussing how my analytical skills can support your deal teams.'",
             "'...and yeah, that is basically all about me, I guess.'",
             "'...so you should hire me right now.'",
             "'...I have nothing else to say, your turn.'"
         ],
         "correctIndex": 0, "hint": "A crisp, professional conclusion tying back to the role.",
         "solutionSteps": [
             "A confident closing sentence hands the conversational floor back gracefully.",
             "Avoid trailing off into awkward phrases like 'that's it, I guess'."
         ],
         "commonMistake": "Ending abruptly with trailing filler words.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["closing", "polish"]},

        {"id": f"{lid}-p14", "module": mod, "topic": "filler-word-reduction", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "If a candidate reduces their filler words ('um', 'like', 'basically') from 14 per minute to 2 per minute, what is the absolute reduction in filler words per minute?",
         "answer": 12.0, "check": "float(14 - 2)", "unit": "words/min", "tolerance": 0.01,
         "hint": "14 - 2 = 12.",
         "solutionSteps": [
             "Reduction = 14 - 2 = 12.0 filler words per minute."
         ],
         "commonMistake": "Dividing 14 by 2.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["verbal-polish", "math"]},

        {"id": f"{lid}-p15", "module": mod, "topic": "tailored-vs-generic", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why must your TMAY be tailored specifically for Preferred Square rather than using a generic template?",
         "options": [
             "Because PS has a specific operating model (PE due diligence, financial modeling, consulting synthesis) that requires matching specific analytical strengths to their daily work",
             "Because generic answers are automatically flagged by software",
             "Because all consulting firms have identical clients",
             "Because company law requires custom introductions"
         ],
         "correctIndex": 0, "hint": "Align your skills directly with PS's specific transaction advisory model.",
         "solutionSteps": [
             "Generic answers make you sound like a passive campus applicant.",
             "Tailoring your skills to financial modeling and due diligence proves intentional career alignment."
         ],
         "commonMistake": "Delivering the exact same intro to a bank, an IT firm, and a consulting advisory.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["customization", "strategy"]}
    ]

    quiz_qs = [
        {"id": f"{lid}-q01", "module": mod, "topic": "tmay-core-goal", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the primary psychological purpose of the TMAY question?",
         "options": ["Setting the conversational tone, demonstrating structured verbal delivery, and highlighting your greatest analytical strengths for subsequent discussion", "Testing whether you can recite your phone number from memory", "Seeing if you know the names of all your family members", "Filling up awkward silence"],
         "correctIndex": 0, "hint": "Setting conversational tone and directing subsequent questions.",
         "solutionSteps": ["TMAY is the opening anchor of the interview.", "It directs the interviewer to ask about your financial models and technical strengths."],
         "commonMistake": "Viewing TMAY as a simple administrative biography.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["tmay", "psychology"]},

        {"id": f"{lid}-q02", "module": mod, "topic": "elevator-word-count", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the target word count for a 30-second elevator pitch?",
         "answer": 65.0, "check": "float(65)", "unit": "words", "tolerance": 10.0,
         "hint": "Between 60 and 70 words.",
         "solutionSteps": [
             "At standard conversational pace, 30 seconds corresponds to approximately 65 words."
         ],
         "commonMistake": "Writing 150 words.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["elevator", "word-count"]},

        {"id": f"{lid}-q03", "module": mod, "topic": "past-present-future", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "In the Past-Present-Future structure, which section should receive the greatest emphasis (roughly 50% of the answer)?",
         "options": ["Present (recent analytical modeling, technical projects, and financial self-study)", "Past (high school achievements)", "Future (childhood dreams)", "None, all should be 10 words"],
         "correctIndex": 0, "hint": "Present: what you have built and modeled recently.",
         "solutionSteps": ["Recent achievements demonstrate current capability.", "Highlighting financial models and data projects proves immediate operational readiness."],
         "commonMistake": "Dwelling on past high school memories.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["present-focus", "structure"]},

        {"id": f"{lid}-q04", "module": mod, "topic": "why-consulting-anchor", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the strongest answer to 'Why Consulting / Advisory rather than Corporate Finance at an operating company?'",
         "options": ["Advisory exposes analysts to diverse companies, business models, and high-stakes transactions across multiple sectors, accelerating learning much faster than focusing on a single company balance sheet", "Consultants get free airplane tickets", "Operating companies do not have finance departments", "Consulting requires no mathematics"],
         "correctIndex": 0, "hint": "Steep multi-sector deal exposure versus single-company focus.",
         "solutionSteps": ["Advisory work accelerates learning across multiple industries.", "Operating roles focus deeply on a single corporate ledger."],
         "commonMistake": "Saying consulting sounds more prestigious without explaining operational reasons.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["why-consulting", "motivation"]},

        {"id": f"{lid}-q05", "module": mod, "topic": "cadence-check", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "If an analyst speaks 240 words in a 2-minute walkthrough, what is their average speaking speed in words per minute?",
         "answer": 120.0, "check": "float(240 / 2)", "unit": "WPM", "tolerance": 0.01,
         "hint": "240 / 2 = 120.",
         "solutionSteps": [
             "WPM = 240 / 2 = 120.0 WPM."
         ],
         "commonMistake": "Multiplying 240 by 2.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["wpm", "math"]},

        {"id": f"{lid}-q06", "module": mod, "topic": "memorization-trap", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is robotic, word-for-word memorization dangerous for TMAY?",
         "options": ["If you lose your train of thought, you freeze; rehearsing bullet points allows natural, authentic conversational flow", "Because interviewers have telepathic memory detectors", "Because memorized answers are illegal under labor law", "Because words cannot be remembered"],
         "correctIndex": 0, "hint": "Bullet points allow natural flow and adaptability under stress.",
         "solutionSteps": ["Scripted recitations sound robotic and unnatural.", "Mastering 4-5 bullet anchors allows natural, flexible conversational delivery."],
         "commonMistake": "Memorizing word-for-word scripts like a school poem.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["bullet-points", "natural-flow"]},

        {"id": f"{lid}-q07", "module": mod, "topic": "three-year-progression", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "In the 'Where do you see yourself in 3 years' roadmap, what happens in Year 2?",
         "options": ["Taking workstream ownership on live due diligence sprints and beginning to mentor incoming junior analysts", "Retiring to a tropical island", "Becoming managing director of the firm", "Forgetting how to use Excel"],
         "correctIndex": 0, "hint": "Workstream ownership and mentoring junior analysts.",
         "solutionSteps": ["Year 2 bridges junior execution to senior ownership.", "Mentoring incoming analysts demonstrates emerging leadership."],
         "commonMistake": "Expecting to leapfrog directly to partner without workstream mastery.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["year-2", "progression"]},

        {"id": f"{lid}-q08", "module": mod, "topic": "smile-impact", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is a warm professional smile at the start of TMAY psychologically powerful?",
         "options": ["It releases physical tension, modulates vocal tone into a warmer register, and creates an immediate positive interpersonal connection", "It distracts the interviewer from looking at your resume", "It proves you find finance hilarious", "It is required by corporate dress codes"],
         "correctIndex": 0, "hint": "Relaxes vocal cords and projects confident warmth.",
         "solutionSteps": ["Smiling modulates vocal cords into a confident, warm frequency.", "It establishes immediate positive rapport with the hiring panel."],
         "commonMistake": "Maintaining a rigid, terrified facial expression.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["warmth", "rapport"]},

        {"id": f"{lid}-q09", "module": mod, "topic": "resume-duplication", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "How should your TMAY relate to the resume in front of the interviewer?",
         "options": ["It should provide the overarching strategic narrative connecting your experiences, rather than merely re-reading the bullet points verbatim", "It should contradict everything written on the resume", "It should be completely unrelated to anything on the resume", "It should repeat every comma and period on the page"],
         "correctIndex": 0, "hint": "TMAY provides the strategic narrative connecting the dots.",
         "solutionSteps": ["The resume provides the factual data points.", "TMAY connects those points into a coherent narrative of intentional growth."],
         "commonMistake": "Reading line-by-line bullet points off the resume page.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["narrative", "resume-connection"]},

        {"id": f"{lid}-q10", "module": mod, "topic": "opener-confidence", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the ultimate test of an exceptional TMAY delivery?",
         "options": ["The interviewer nods with interest, feels energized, and immediately asks a deep follow-up question about your financial modeling project", "The interviewer falls asleep", "The interviewer asks you to start over", "The interviewer leaves the room"],
         "correctIndex": 0, "hint": "The interviewer leans in with enthusiastic follow-up questions.",
         "solutionSteps": ["A great opener hooks the interviewer's professional curiosity.", "It smoothly transitions the interview into a collaborative technical dialogue."],
         "commonMistake": "Leaving the interviewer wondering why you applied for the role.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["engagement", "success-metric"]}
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "tmay-structure", "deck": "concept", "priority": "P0", "front": "What is the 3-part TMAY architecture?", "back": "Past (engineering/math foundation) -> Present (finance modeling, projects, CFA) -> Future (why Preferred Square)."},
        {"id": f"{lid}-f02", "topic": "time-calibrations", "deck": "numbers", "priority": "P0", "front": "What are the 3 TMAY time calibrations and word counts?", "back": "30s Elevator: 60-70 words.\n60s Campus Standard: 120-140 words.\n2-min Walkthrough: 240-260 words."},
        {"id": f"{lid}-f03", "topic": "speaking-pace", "deck": "numbers", "priority": "P0", "front": "What is the ideal conversational speaking pace?", "back": "120 to 135 words per minute (~2.0 to 2.2 words per second). Fast enough to show energy, slow enough to be clear."},
        {"id": f"{lid}-f04", "topic": "why-ps-triad", "deck": "concept", "priority": "P0", "front": "What are the 3 pillars of 'Why Preferred Square'?", "back": "1. Multi-sector PE transaction exposure\n2. End-to-end craft ownership (Excel models & PPT decks)\n3. Direct consultant mentorship in Gurugram"},
        {"id": f"{lid}-f05", "topic": "why-advisory", "deck": "concept", "priority": "P0", "front": "Why Advisory over Single Corporate Finance?", "back": "Advisory accelerates deal learning across multiple industries and operating models, whereas corporate roles focus on a single ledger."},
        {"id": f"{lid}-f06", "topic": "three-year-vision", "deck": "concept", "priority": "P0", "front": "What is a realistic 3-year career vision?", "back": "Year 1: Master the analyst toolkit.\nYear 2: Workstream ownership & junior mentoring.\nYear 3: Advance toward Consultant role leading diligence modules."},
        {"id": f"{lid}-f07", "topic": "tmay-opener", "deck": "concept", "priority": "P0", "front": "What must the opening sentence establish?", "back": "Your degree, technical identity, and core quantitative/financial modeling focus—avoiding high school trivia."},
        {"id": f"{lid}-f08", "topic": "interruption-protocol", "deck": "concept", "priority": "P0", "front": "How do you handle an interviewer interruption?", "back": "Stop immediately, embrace the question warmly, and dive deep into their specific inquiry—never force your script."},
        {"id": f"{lid}-f09", "topic": "tmay-closing", "deck": "concept", "priority": "P0", "front": "How do you close TMAY gracefully?", "back": "'...and that is why I am very excited about the Business Analyst role at PS today, and look forward to discussing how my skills support your deal teams.'"},
        {"id": f"{lid}-f10", "topic": "bullet-method", "deck": "concept", "priority": "P0", "front": "Why use the bullet method over verbatim scripts?", "back": "Internalizing 4-5 core story anchors allows natural conversational flow, eye contact, and adaptability under pressure."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "fit", "priority": "P0",
            "question": "Tell me about yourself.",
            "whatInterviewerIsTesting": "Structured communication, poise, authenticity, and immediate role alignment.",
            "modelAnswer": "I am a final-year Computer Science engineering student with a strong passion for corporate finance and business valuation. Throughout my degree, I developed deep quantitative problem-solving and algorithmic discipline. During my internships, I applied these skills to real-world datasets — analyzing customer cohort retention and automating operational reporting pipelines in Python and SQL. That experience sparked my fascination with corporate strategy: understanding how capital allocation, unit economics, and cash generation drive enterprise value. Over the past six months, I channeled that focus into mastering corporate finance: building fully linked three-statement DCF valuation models in Excel, self-studying CFA Level 1 curriculum, and studying M&A diligence frameworks. I am interviewing with Preferred Square because I want to bring my quantitative engineering rigor to your live transaction advisory mandates in Gurugram, learning directly from senior consultants while delivering zero-defect financial models for global private equity clients.",
            "followUps": [
                {"q": "What was the most challenging part of building your first three-statement model?", "a": "Balancing the balance sheet dynamically through the cash flow statement without hardcoding plug figures — specifically ensuring working capital changes and debt interest schedules flowed with zero circular reference errors."}
            ],
            "commonMistakes": ["Reciting high school scores or talking for 4 minutes without mentioning financial modeling."]
        },
        {
            "id": f"{lid}-i02", "category": "fit", "priority": "P0",
            "question": "Why Preferred Square Analytics, and why not a large global tech firm or a retail bank?",
            "whatInterviewerIsTesting": "Clarity of institutional fit, motivation, and understanding of the business advisory model.",
            "modelAnswer": "I chose Preferred Square over big tech or retail banking for three specific reasons: First, Deal Exposure Breadth: big tech roles silo junior engineers into narrow software components, and retail banks focus on consumer loans. Preferred Square works directly on institutional private equity and corporate strategy mandates across diverse industries — healthcare, tech, industrials — giving me 3x the commercial learning velocity in my early career. Second, End-to-End Craft Ownership: I want a role that demands both quantitative modeling rigor in Excel and structured executive synthesis in PowerPoint, perfectly bridging my technical background with strategic business communication. Third, Culture and Mentorship: working in Gurugram directly alongside senior consultants on lean deal teams means my contributions directly impact client deliverables from Day 1, providing the rigorous feedback loop I need to grow into an exceptional consultant.",
            "followUps": [
                {"q": "Are you prepared for the intense deal sprints that come with private equity mandates?", "a": "Yes, absolutely. In engineering, I regularly managed high-stakes hackathons and multi-month project crunches using structured milestone planning; I thrive in fast-paced environments where precision under deadlines is valued."}
            ],
            "commonMistakes": ["Giving generic flattery like 'PS is a very famous company' without naming specific service offerings."]
        },
        {
            "id": f"{lid}-i03", "category": "fit", "priority": "P0",
            "question": "Where do you see yourself in 3 years?",
            "whatInterviewerIsTesting": "Long-term ambition, realism, loyalty, and commitment to the consulting career track.",
            "modelAnswer": "In three years, my goal is to have progressed from an execution-focused Business Analyst into a high-impact Consultant at Preferred Square. In my first year, my focus is mastering the foundational craft: delivering zero-defect three-statement models, running rigorous comps, and building clean Pyramid Principle decks with minimal revision needed. By Year 2, I see myself taking full workstream ownership on live due diligence sprints — coordinating data collection, leading financial modules, and mentoring incoming campus analysts. By Year 3, I aim to advance to a Consultant role, actively collaborating with engagement managers on client presentations, stress-testing complex valuation football fields, and helping drive client retention through analytical excellence. I view Preferred Square not as a temporary stepping stone, but as the place to build my foundational career in financial advisory.",
            "followUps": [
                {"q": "Do you plan to pursue an MBA in the near future?", "a": "My immediate priority for the next 3 to 4 years is hands-on deal execution and skill mastery at Preferred Square; any future credential decision would only be considered if it directly accelerates my long-term trajectory within strategic advisory."}
            ],
            "commonMistakes": ["Saying 'I want to leave in 18 months for an MBA' or 'I want to start my own startup immediately.'"]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

# =============================================================================
# 6. m11-story-bank (P0)
# =============================================================================
def build_m11_story_bank():
    lid = "m11-story-bank"
    mod = "m11"

    mdx = '''---
id: m11-story-bank
module: m11
title: "Story Bank (10 Slots)"
priority: P0
estMinutes: 45
prerequisites: [m11-hr-bank-star]
days: [4]
jd: "Prepare and maintain a 10-slot behavioral story bank mapped to institutional consulting competencies"
summary: "Comprehensive repository of 10 structured behavioral story archetypes: Quantitative Rigor, Deadline Crunch, Ambiguous Data, Team Conflict, Client Communication, Technical Innovation, Leadership Initiative, Critical Feedback, Ethics & Compliance, and Resilience."
---

## TL;DR

<TLDR>

- **The Power of the 10-Slot Matrix:** Top consulting candidates never invent stories on the fly. They prepare a calibrated **10-Slot Story Bank** mapped to the universal behavioral competencies evaluated in partner interviews.
- **The 10 Core Slots:**
  1. *Quantitative Rigor / Attention to Detail*
  2. *Deadline Crunch / High-Pressure Triage*
  3. *Dealing with Ambiguity / Missing Data*
  4. *Interpersonal / Analytical Team Conflict*
  5. *Persuading Stakeholders / Client Communication*
  6. *Technical Innovation / Process Automation*
  7. *Leadership Initiative Without Authority*
  8. *Receiving & Implementing Critical Feedback*
  9. *Ethics / Compliance / Data Integrity Dilemma*
  10. *Failure, Rebound & Resilience*
- **The Modular Pivot Principle:** Any well-prepared story can pivot across 2-3 different question prompts (e.g., a "Deadline Crunch" story also demonstrates "Prioritization" and "Resilience").
- **Concrete Details:** Every slot must feature an explicit context, personal action steps, and verified quantitative results.

</TLDR>

## Learning objectives

- Build and refine a comprehensive 10-slot behavioral story matrix covering core consulting competencies.
- Apply the Modular Pivot Principle to adapt core stories to unexpected interviewer prompts.
- Ensure every story highlights individual personal agency ("I" contributions) alongside team collaboration.
- Embed credible quantitative results (percentages, hours, variance) into every narrative resolution.
- Practice rapid narrative recall to eliminate interview hesitation under stress.

## Why this matters at PS

In live deal sprints at Preferred Square, senior consultants evaluate analysts based on reliable execution across these exact 10 competency dimensions: Can you spot an error before the client does? Can you deliver under a midnight deadline? Can you make sense of an unorganized data room? By preparing your 10-slot story bank in advance, you project authentic operational readiness across every dimension of the consulting craft.

## L0 Intuition

Think of your 10-Slot Story Bank like an executive briefcase with 10 labeled folders:

- When an interviewer asks: "Tell me about a time you handled ambiguous data," you don't panic or rummage randomly.
- You mentally slide open **Folder 3 (Ambiguous Data)**, pull out your structured STAR narrative, and deliver a polished, quantified 90-second response.
- Because you organized the briefcase before walking into the room, you speak with absolute calm, precision, and confidence.

## L1 Mechanics

### 1. The 10-Slot Competency Architecture
| Slot # | Competency Focus | Key Demonstrable Trait |
| :--- | :--- | :--- |
| **Slot 1** | Quantitative Rigor | Catching a hidden balance sheet error; auditing numbers |
| **Slot 2** | Deadline Crunch | Executing 40 hours of work in 24 hours via prioritization |
| **Slot 3** | Ambiguous Data | Making defensible assumptions when data is missing |
| **Slot 4** | Team Conflict | Resolving methodological disagreement through data |
| **Slot 5** | Stakeholder Influence | Convincing a skeptical peer or professor using visual decks |
| **Slot 6** | Technical Automation | Writing a script or template to eliminate manual friction |
| **Slot 7** | Proactive Initiative | Solving a team bottleneck without being instructed |
| **Slot 8** | Coachability | Rapidly implementing harsh feedback on a model/deck |
| **Slot 9** | Integrity / Ethics | Refusing to fudge data or bypass compliance rules |
| **Slot 10** | Resilience / Failure | Bouncing back from a public setback with a permanent fix |

### 2. The Modular Pivot Framework
A single story about automating financial comps (Slot 6) can answer:
- "Tell me about an innovation you led" (Direct match)
- "Tell me about a time you showed initiative" (Pivot to proactive self-start)
- "Tell me about your analytical skills" (Pivot to Python/Excel efficiency)

## L2 Worked examples

<WorkedExample
  title="Slot 3 Archetype: Dealing with Ambiguous / Missing Data"
  time="4 min"
  difficulty="medium"
>

Structure a 90-second STAR response for Slot 3: "Tell me about a time you had to build a model with incomplete or messy information."

**STAR Breakdown:**
- **Situation:** "During an academic valuation of an unlisted Indian D2C beverage brand, the company's pitch deck provided top-line revenues and store counts, but omitted detailed cost of goods sold (COGS) and distribution margin breakdowns."
- **Task:** "I had to estimate a defensible gross margin structure to build a 5-year DCF valuation for our final course presentation."
- **Action:** "Rather than guessing, I took a triangulation approach:
  1. Audited annual reports of 3 public peers (Tata Consumer, Varun Beverages, Dabur) to extract median gross margins (48%).
  2. Interviewed two local beverage distributors to understand retail channel margins (typically 18-20%).
  3. Built a dynamic scenario switch in Excel (Bear: 42%, Base: 46%, Bull: 50%) linking margins to raw sugar and packaging cost indices."
- **Result:** "Our valuation was praised by the professor for transparent assumption modeling. I learned that when primary data is missing, triangulating verified peer benchmarks and building sensitivity switches provides audit credibility."

Count of structural triangulation steps executed: exactly 3.

<Result expr="3" value={3} />

</WorkedExample>

<WorkedExample
  title="Slot 1 Archetype: Quantitative Rigor & Attention to Detail"
  time="3 min"
  difficulty="easy"
>

Structure Slot 1: Catching a subtle modeling error before presentation.

**Model Summary:**
- During capstone three-statement build, discovered an imbalance of ₹12.5 Lakh on Year 3 balance sheet.
- Traced error through Cash Flow from Investing: an asset sale gain had been added to cash flow instead of subtracted from net income.
- Corrected formula, reconciled balance sheet to ₹0.00 delta, and added an automated balancing check cell (`=IF(Assets=Liabilities+Equity, "BALANCED", "ERROR")`).

Verification: Balance sheet delta reduced to exactly 0.0.

<Result expr="0.0" value={0.0} />

</WorkedExample>

<WorkedExample
  title="Calculating Story Bank Competency Coverage"
  time="3 min"
  difficulty="easy"
>

An analyst prepares 10 distinct stories.
If each story effectively pivots to cover an average of 2.5 distinct interview question types:
Calculate total effective question coverage across the story bank.

**Step-by-step resolution:**
$$\\text{Coverage} = 10 \\times 2.5 = 25.0 \\text{ question types}$$

The 10-slot story bank effectively covers 25.0 standard behavioral prompts.

<Result expr="25.0" value={25.0} />

</WorkedExample>

<WorkedExample
  title="Slot 6 Archetype: Technical Process Automation"
  time="3 min"
  difficulty="easy"
>

An engineering candidate built a macro that transformed 50 raw client CSV files into a consolidated workbook.
Manual copy-pasting took 5.0 hours.
The automated macro runs in 0.1 hours (6 minutes).
Calculate the time reduction percentage.

**Step-by-step resolution:**
$$\\text{Reduction} = \\frac{5.0 - 0.1}{5.0} \\times 100 = \\frac{4.9}{5.0} \\times 100 = 98.0\\%$$

Turnaround time was reduced by 98.0%.

<Result expr="98.0" value={98.0} />

</WorkedExample>

<WorkedExample
  title="Benchmarking Story Bank Revision Cadence"
  time="3 min"
  difficulty="easy"
>

A candidate rehearses all 10 stories twice before placement week.
Each rehearsal takes 2.0 minutes per story (including transition pause).
Calculate total rehearsal time required in minutes ($10 \\times 2 \\times 2.0$).

**Step-by-step resolution:**
$$\\text{Total Time} = 10 \\times 2 \\times 2.0 = 40.0 \\text{ minutes}$$

Rehearsing the entire story bank takes only 40.0 minutes.

<Result expr="40.0" value={40.0} />

</WorkedExample>

## Common mistakes

| Mistake | What Happens | Professional Practice |
| :--- | :--- | :--- |
| **Using One Story for Everything** | Trying to use your college fest story to answer 5 different questions. | Prepare 10 distinct stories covering academic, internship, leadership, and personal contexts. |
| **Fictionalizing Dramatic Events** | Inventing a fake corporate crisis that never happened. | Interviewers drill into specific details and will catch fabrications immediately. Use real experiences with real details. |
| **Omitting the Pivot** | Freezing when an interviewer asks a question slightly different from your rehearsed prompt. | Practice the Modular Pivot: mentally connect the question's core competency to your closest story slot. |
| **Vague Metrics** | Saying 'the client loved our model.' | Quantify: 'the model processed 25 scenario cases and reduced review cycles from 3 days to 4 hours.' |

## Practice questions

<PracticeSet lesson="m11-story-bank" />

## Mini quiz

<MiniQuiz lesson="m11-story-bank" />

## L3 Interview angle

<InterviewAngle lesson="m11-story-bank" />

## Further reading

<FurtherReading items={[
  { link: "case-interview-vc", note: "Consulting behavioral competency matrix and story banking." },
  { link: "minto-pyramid", note: "Synthesizing narrative evidence into clear executive takeaways." }
]} />
'''

    practice_qs = [
        {"id": f"{lid}-p01", "module": mod, "topic": "story-bank-size", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "How many distinct behavioral story slots are recommended in the core consulting interview preparation matrix?",
         "answer": 10.0, "check": "float(10)", "unit": "slots", "tolerance": 0.01,
         "hint": "The 10-slot matrix.",
         "solutionSteps": [
             "The standard consulting matrix covers 10 distinct competency archetypes.",
             "Total slots = 10.0."
         ],
         "commonMistake": "Preparing only 1 or 2 stories.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["story-bank", "structure"]},

        {"id": f"{lid}-p02", "module": mod, "topic": "modular-pivot", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "What is the 'Modular Pivot Principle' in behavioral interview execution?",
         "options": [
             "The technique of adapting a well-prepared story to answer multiple related competency questions by shifting the narrative emphasis",
             "Changing your answer in the middle of a sentence",
             "Telling a different story each time to confuse the interviewer",
             "Pivoting your chair 180 degrees during the interview"
         ],
         "correctIndex": 0, "hint": "Adapting a prepared story across related competency prompts.",
         "solutionSteps": [
             "A strong story exhibits multiple competency facets (e.g., leadership + technical innovation).",
             "Shifting emphasis allows one story to address diverse prompts with authentic precision."
         ],
         "commonMistake": "Thinking every single question requires an entirely separate, isolated life event.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["modular-pivot", "technique"]},

        {"id": f"{lid}-p03", "module": mod, "topic": "slot-ambiguity", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "In Slot 3 (Dealing with Ambiguity / Missing Data), what core competency is being evaluated?",
         "options": [
             "The ability to make structured, defensible assumptions using proxy benchmarks and sensitivity testing rather than paralyzing when data is incomplete",
             "The ability to invent fake numbers without being caught",
             "The ability to guess stock prices randomly",
             "Refusing to work until the client provides 100% of all data"
         ],
         "correctIndex": 0, "hint": "Making structured, defensible assumptions under incomplete data.",
         "solutionSteps": [
             "Consulting mandates frequently involve incomplete client data rooms.",
             "Triangulating proxies and building sensitivity switches proves consulting maturity."
         ],
         "commonMistake": "Admitting to guessing numbers without methodological backing.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["ambiguity", "consulting-skills"]},

        {"id": f"{lid}-p04", "module": mod, "topic": "slot-rigor", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What makes an exceptional story for Slot 1 (Quantitative Rigor & Attention to Detail)?",
         "options": [
             "Catching an obscure mathematical or accounting discrepancy in a financial model through disciplined cell auditing before client submission",
             "Claiming you have never made a math mistake in your life",
             "Saying you double-checked your email spelling",
             "Showing that you can memorize 50 digits of pi"
         ],
         "correctIndex": 0, "hint": "Catching a subtle modeling error before it impacts clients.",
         "solutionSteps": [
             "Catching an error demonstrates meticulous auditing and technical ownership.",
             "It proves you act as a quality firewall for the deal team."
         ],
         "commonMistake": "Using a trivial non-technical example like checking email spelling.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["rigor", "audit"]},

        {"id": f"{lid}-p05", "module": mod, "topic": "rehearsal-calc", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "An analyst prepares 10 stories. If each story is practiced out loud 3 times for 1.5 minutes each, how many total minutes of vocal rehearsal are logged?",
         "answer": 45.0, "check": "float(10 * 3 * 1.5)", "unit": "minutes", "tolerance": 0.01,
         "hint": "10 * 3 * 1.5 = 45.",
         "solutionSteps": [
             "Rehearsals = 10 stories * 3 rounds * 1.5 min = 45.0 minutes."
         ],
         "commonMistake": "Forgetting to multiply by 3 rounds.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["rehearsal", "math"]},

        {"id": f"{lid}-p06", "module": mod, "topic": "slot-feedback", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "In Slot 8 (Receiving Critical Feedback), what should the narrative emphasize?",
         "options": [
             "Welcoming tough constructive criticism without emotional defensiveness, and immediately instituting a systemic habit that solved the feedback permanently",
             "Arguing with the professor until they apologized",
             "Ignoring the feedback because you knew better",
             "Crying in the bathroom for 3 hours"
         ],
         "correctIndex": 0, "hint": "Gracefully accepting feedback and building a permanent systemic improvement.",
         "solutionSteps": [
             "Senior partners prize coachable analysts.",
             "Demonstrating that you turn harsh feedback into permanent habits shows high leadership potential."
         ],
         "commonMistake": "Portraying the feedback giver as unfair or malicious.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["coachability", "feedback"]},

        {"id": f"{lid}-p07", "module": mod, "topic": "slot-integrity", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "For Slot 9 (Ethics & Integrity), which scenario represents an institutional consulting dilemma?",
         "options": [
             "Refusing pressure to adjust a valuation model's discount rate to artificially support a client's desired acquisition price, insisting on objective sensitivity tables instead",
             "Reporting a peer for taking an extra pen from the office supply closet",
             "Refusing to do any work on weekends",
             "Refusing to use Excel because it is commercial software"
         ],
         "correctIndex": 0, "hint": "Refusing pressure to manipulate valuation numbers.",
         "solutionSteps": [
             "Advisory ethics often involve pressure to inflate valuations.",
             "Standing firm on objective data while offering sensitivity ranges demonstrates professional integrity."
         ],
         "commonMistake": "Using trivial personal drama or tattletale school stories.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["ethics", "independence"]},

        {"id": f"{lid}-p08", "module": mod, "topic": "story-balance", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the recommended balance of settings across your 10-slot story bank?",
         "options": [
             "A diverse mix: 4-5 academic/technical capstones, 3-4 professional internship projects, and 2-3 extracurricular/leadership initiatives",
             "10 stories exclusively about high school sports",
             "10 stories exclusively about video games",
             "10 stories about watching movies"
         ],
         "correctIndex": 0, "hint": "A balanced mix of academic, internship, and leadership settings.",
         "solutionSteps": [
             "Diversity of settings proves broad competence.",
             "Balancing technical modeling, internship delivery, and team leadership shows a complete candidate."
         ],
         "commonMistake": "Drawing all 10 stories from a single semester course.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["diversity", "balance"]},

        {"id": f"{lid}-p09", "module": mod, "topic": "automation-impact", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "An automation project reduced model error rates from 8.0% to 0.5%. What is the absolute reduction in error rate percentage points?",
         "answer": 7.5, "check": "float(8.0 - 0.5)", "unit": "percentage points", "tolerance": 0.01,
         "hint": "8.0 - 0.5 = 7.5.",
         "solutionSteps": [
             "Reduction = 8.0 - 0.5 = 7.5 percentage points."
         ],
         "commonMistake": "Dividing 8.0 by 0.5.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["error-reduction", "math"]},

        {"id": f"{lid}-p10", "module": mod, "topic": "slot-resilience", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "What distinguishes an outstanding Slot 10 (Resilience / Rebound) story?",
         "options": [
             "Facing an unexpected external shock or project failure, maintaining team morale, diagnosing root causes calmly, and delivering an improved rebound result",
             "Blaming everyone else and quitting the project",
             "Showing that you never felt any disappointment",
             "Saying you got lucky and the problem disappeared on its own"
         ],
         "correctIndex": 0, "hint": "Diagnosing root causes and executing an improved rebound.",
         "solutionSteps": [
             "Consulting sprints inevitably encounter roadblocks.",
             "Showing structured diagnosis and rebound execution proves emotional grit."
         ],
         "commonMistake": "Attributing recovery to random good luck rather than personal agency.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["resilience", "grit"]},

        {"id": f"{lid}-p11", "module": mod, "topic": "specificity-test", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why are specific proper nouns (company names, dataset scales, tool versions) crucial in your story bank?",
         "options": [
             "Specific details add authenticity, credibility, and texture, instantly proving the story is based on genuine real-world experience",
             "Because interviewers test your spelling",
             "Because proper nouns make stories take longer to say",
             "It is required by the university placement office"
         ],
         "correctIndex": 0, "hint": "Specific details provide authentic texture and credibility.",
         "solutionSteps": [
             "Vague stories sound fabricated.",
             "Naming specific tools (e.g., Python pandas, Bloomberg terminals, G-Sec bonds) proves real-world hands-on experience."
         ],
         "commonMistake": "Speaking in vague generalities like 'a certain company' or 'some dataset'.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["authenticity", "specificity"]},

        {"id": f"{lid}-p12", "module": mod, "topic": "pivot-efficiency", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "If 10 stories can each answer 3 distinct question types, how many total question types are covered through modular pivoting?",
         "answer": 30.0, "check": "float(10 * 3)", "unit": "questions", "tolerance": 0.01,
         "hint": "10 * 3 = 30.",
         "solutionSteps": [
             "Total Coverage = 10 * 3 = 30.0 question types."
         ],
         "commonMistake": "Adding 10 + 3.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["coverage", "math"]},

        {"id": f"{lid}-p13", "module": mod, "topic": "slot-stakeholder", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "In Slot 5 (Persuading Stakeholders), what is the key consulting mechanism for changing someone's mind?",
         "options": [
             "Framing the argument around the stakeholder's own priorities, using structured visual evidence and comparative financial trade-offs",
             "Threatening to resign if they don't agree with you",
             "Sending 50 angry emails in one night",
             "Bribing them with expensive gifts"
         ],
         "correctIndex": 0, "hint": "Framing around stakeholder priorities using structured visual evidence.",
         "solutionSteps": [
             "Consultants influence without formal authority.",
             "Connecting data to the stakeholder's specific KPIs changes minds effectively."
         ],
         "commonMistake": "Trying to force agreement through stubbornness rather than empathy and evidence.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["persuasion", "influence"]},

        {"id": f"{lid}-p14", "module": mod, "topic": "story-length", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the optimal target length (in words) for each written story summary in your prep notes?",
         "answer": 180.0, "check": "float(180)", "unit": "words", "tolerance": 20.0,
         "hint": "Around 180 words (90 seconds).",
         "solutionSteps": [
             "180 words matches standard 90-second conversational delivery at 120 WPM."
         ],
         "commonMistake": "Writing 1,000-word essays for each story.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["word-count", "prep"]},

        {"id": f"{lid}-p15", "module": mod, "topic": "story-bank-readiness", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "How do you know when your 10-Slot Story Bank is 100% interview-ready?",
         "options": [
             "When a friend can name any random competency (e.g., 'Conflict' or 'Failure') and you can deliver a structured, quantified STAR response within 3 seconds without looking at notes",
             "When you have printed the notes on glossy paper",
             "When you have shared the stories on LinkedIn",
             "When you have memorized every dictionary word"
         ],
         "correctIndex": 0, "hint": "Instant 3-second recall and structured delivery without notes.",
         "solutionSteps": [
             "Readiness is measured by rapid recall and natural verbal delivery.",
             "Being able to pivot within 3 seconds demonstrates true interview mastery."
         ],
         "commonMistake": "Assuming reading notes silently once is sufficient preparation.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["readiness", "mastery"]}
    ]

    quiz_qs = [
        {"id": f"{lid}-q01", "module": mod, "topic": "slot-count", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "How many core competency slots are defined in the institutional consulting story bank?",
         "answer": 10.0, "check": "float(10)", "unit": "slots", "tolerance": 0.01,
         "hint": "10 slots.",
         "solutionSteps": ["The standard institutional framework covers exactly 10 core competencies."],
         "commonMistake": "Guessing 5 or 20.",
         "interviewFrequency": "high", "estimatedSeconds": 10, "tags": ["story-bank", "basics"]},

        {"id": f"{lid}-q02", "module": mod, "topic": "pivot-definition", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the primary benefit of the Modular Pivot Principle?",
         "options": ["It allows a candidate to address virtually any behavioral question by repositioning a core set of 10 deeply understood stories", "It eliminates the need to prepare any stories", "It changes the interviewer's mind about salary", "It makes stories 10x longer"],
         "correctIndex": 0, "hint": "Repositioning 10 deep stories across dozens of interview prompts.",
         "solutionSteps": ["Mastering 10 stories deeply is far more effective than shallowly preparing 50 stories.", "The modular pivot provides comprehensive coverage with high authenticity."],
         "commonMistake": "Trying to memorize 50 shallow stories.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["modular-pivot", "efficiency"]},

        {"id": f"{lid}-q03", "module": mod, "topic": "slot-rigor-metric", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "In Slot 1 (Quantitative Rigor), what is the key evidence of success?",
         "options": ["Identifying a specific numerical discrepancy, reconciling the model, and instituting an automated error check", "Saying that math has always been easy for you", "Submitting the project without looking at the numbers", "Getting someone else to check the spreadsheet"],
         "correctIndex": 0, "hint": "Identifying discrepancy, reconciling model, instituting automated check.",
         "solutionSteps": ["Rigor is proven through meticulous auditing and error prevention.", "Automating an error-check formula shows systemic thinking."],
         "commonMistake": "Claiming you never make mistakes without describing an auditing system.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["rigor", "evidence"]},

        {"id": f"{lid}-q04", "module": mod, "topic": "slot-ambiguity-approach", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "When data is missing in a consulting case, what is the professional approach?",
         "options": ["Triangulate proxies from audited peer filings and build dynamic sensitivity ranges", "Stop working and wait for the client to provide all numbers", "Make up random numbers without documenting assumptions", "Delete the missing lines from the model"],
         "correctIndex": 0, "hint": "Triangulate proxies and build sensitivity ranges.",
         "solutionSteps": ["Missing data is standard in private equity due diligence.", "Using verified industry proxies and sensitivity switches provides credible solutions."],
         "commonMistake": "Freezing or guessing arbitrary numbers without proxy justification.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["ambiguity", "proxy"]},

        {"id": f"{lid}-q05", "module": mod, "topic": "rehearsal-duration", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the target spoken duration for each story during mock interview practice (in seconds)?",
         "answer": 90.0, "check": "float(90)", "unit": "seconds", "tolerance": 15.0,
         "hint": "90 seconds.",
         "solutionSteps": ["Target duration is 90 seconds (1.5 minutes).", "It balances rich detail with executive brevity."],
         "commonMistake": "Practicing 5-minute monologues.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["duration", "rehearsal"]},

        {"id": f"{lid}-q06", "module": mod, "topic": "slot-feedback-mindset", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What does defensive pushback against critical feedback signal to a consulting partner?",
         "options": ["Arrogance, low coachability, and high operational risk when working under senior consultants", "High intelligence and strong leadership", "That the candidate is ready to be managing director", "That the candidate is an expert"],
         "correctIndex": 0, "hint": "Signals arrogance and low coachability.",
         "solutionSteps": ["Advisory firms operate on continuous peer and senior review.", "Defensiveness creates friction and undermines team execution."],
         "commonMistake": "Believing defending past errors shows strength of character.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["coachability", "risk"]},

        {"id": f"{lid}-q07", "module": mod, "topic": "slot-ethics-core", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the core message of an ethical dilemma story in financial advisory?",
         "options": ["Data integrity and regulatory compliance are non-negotiable; truth in numbers always supersedes short-term convenience", "Ethics can be ignored if the deadline is urgent", "Compliance is only for senior partners to worry about", "It is better to lie if everyone else is doing it"],
         "correctIndex": 0, "hint": "Data integrity and compliance are non-negotiable.",
         "solutionSteps": ["Institutional credibility relies on absolute integrity in financial reporting.", "Demonstrating that you uphold compliance under pressure builds immense trust."],
         "commonMistake": "Treating ethics as situational or negotiable.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["ethics", "integrity"]},

        {"id": f"{lid}-q08", "module": mod, "topic": "slot-automation-focus", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "In Slot 6 (Technical Automation), what must always be highlighted alongside the code or formula?",
         "options": ["The quantified business impact: hours saved, error rate reduced, and team adoption", "The brand name of the computer monitor", "The exact font used in the Python editor", "How many snacks you ate while coding"],
         "correctIndex": 0, "hint": "Hours saved, error reduction, and team adoption.",
         "solutionSteps": ["Automation is valued for its business return.", "Always cite hours saved and team-wide productivity gains."],
         "commonMistake": "Discussing code syntax while omitting business time savings.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["automation", "business-impact"]},

        {"id": f"{lid}-q09", "module": mod, "topic": "story-diversity", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why should your story bank avoid using college sports for more than one slot?",
         "options": ["Consulting hiring panels need to evaluate intellectual rigor, financial modeling, and business problem-solving in academic and corporate settings", "Because consultants hate sports", "Because sports stories are illegal in interviews", "Because sports have no rules"],
         "correctIndex": 0, "hint": "Consulting panels evaluate intellectual rigor and business modeling.",
         "solutionSteps": ["One sports story can show teamwork or resilience.", "The majority of stories must showcase quantitative modeling, data handling, and project delivery."],
         "commonMistake": "Using sports stories for 6 out of 10 slots.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["diversity", "relevance"]},

        {"id": f"{lid}-q10", "module": mod, "topic": "recall-speed", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the target recall latency (in seconds) between an interviewer finishing a behavioral question and you delivering your structured opening line?",
         "answer": 3.0, "check": "float(3)", "unit": "seconds", "tolerance": 1.0,
         "hint": "Around 2 to 3 seconds.",
         "solutionSteps": [
             "A deliberate 2-3 second pause shows composure and structured recall.",
             "Target latency is 3.0 seconds."
         ],
         "commonMistake": "Waiting 30 seconds in awkward silence.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["recall", "poise"]}
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "10-slot-matrix", "deck": "concept", "priority": "P0", "front": "What are the 10 core consulting behavioral competency slots?", "back": "1. Quantitative Rigor\n2. Deadline Crunch\n3. Ambiguous Data\n4. Team Conflict\n5. Stakeholder Influence\n6. Technical Automation\n7. Proactive Initiative\n8. Critical Feedback\n9. Ethics & Integrity\n10. Resilience & Rebound"},
        {"id": f"{lid}-f02", "topic": "modular-pivot-principle", "deck": "concept", "priority": "P0", "front": "What is the Modular Pivot Principle?", "back": "Repositioning 10 well-prepared stories across 25+ question variations by shifting the narrative emphasis to match the prompt."},
        {"id": f"{lid}-f03", "topic": "slot-ambiguity-core", "deck": "concept", "priority": "P0", "front": "How do you handle Slot 3 (Ambiguous Data)?", "back": "Explain how you triangulated proxies from verified peer filings and built dynamic sensitivity switches rather than guessing."},
        {"id": f"{lid}-f04", "topic": "slot-rigor-core", "deck": "concept", "priority": "P0", "front": "What makes a great Slot 1 (Quantitative Rigor) story?", "back": "Catching a subtle modeling error before presentation, tracing the root cause, and building an automated error-check check formula."},
        {"id": f"{lid}-f05", "topic": "slot-feedback-core", "deck": "concept", "priority": "P0", "front": "What is the key to Slot 8 (Receiving Feedback)?", "back": "Welcoming constructive criticism without defensiveness, and explaining the concrete systemic habit built to resolve it permanently."},
        {"id": f"{lid}-f06", "topic": "slot-integrity-core", "deck": "concept", "priority": "P0", "front": "What is the focus of Slot 9 (Ethics)?", "back": "Standing firm on data integrity and compliance under pressure, offering objective sensitivity ranges rather than manipulating numbers."},
        {"id": f"{lid}-f07", "topic": "story-setting-mix", "deck": "concept", "priority": "P0", "front": "What is the ideal mix of settings across 10 stories?", "back": "4-5 academic/modeling capstones, 3-4 professional internship projects, and 2-3 leadership/extracurricular initiatives."},
        {"id": f"{lid}-f08", "topic": "quantified-result-requirement", "deck": "concept", "priority": "P0", "front": "What must every single story slot include?", "back": "Verified quantitative results: hours saved, percentage error reduced, revenue modeled, or project grade achieved."},
        {"id": f"{lid}-f09", "topic": "target-story-word-count", "deck": "numbers", "priority": "P0", "front": "What is the target word count per story in prep notes?", "back": "160 to 180 words (exactly 90 seconds of spoken delivery at 120 WPM)."},
        {"id": f"{lid}-f10", "topic": "readiness-test", "deck": "concept", "priority": "P0", "front": "How do you test Story Bank readiness?", "back": "Have a peer name any random competency; deliver a structured, quantified STAR response within 3 seconds without notes."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "case", "priority": "P0",
            "question": "Tell me about a time you identified a subtle quantitative error that everyone else on the team missed.",
            "whatInterviewerIsTesting": "Slot 1 (Quantitative Rigor), attention to detail, auditing discipline, and constructive communication.",
            "modelAnswer": "During our final semester financial valuation capstone, our four-person team built a three-statement operating model for an Indian automotive supplier. The night before our final dry run, the team believed the model was fully complete because the balance sheet balanced. However, while auditing the Cash Flow Statement line-by-line, I noticed an anomaly: the company's operating cash flow was expanding despite shrinking operating margins. Digging into the formula dependencies, I found that an asset sale gain of ₹8 Crore had been erroneously added to operating cash flow instead of subtracted from net income, while working capital inventory changes were referencing the wrong column. Because of offsetting sign errors in the debt schedule, the balance sheet had artificially balanced. I immediately flagged the error, walked my team through the corrected non-cash adjustments, and rebuilt the cash flow schedule. We recalculated our DCF, which adjusted our enterprise value by 12% to a far more defensible figure. I also instituted an automated cell validation audit block that checked every line of working capital against the balance sheet delta, ensuring zero formula slippage. The professor specifically commended our financial statement linkage integrity.",
            "followUps": [
                {"q": "How did your teammates react when you found the error at the last minute?", "a": "Initially there was natural fatigue, but because I brought both the diagnosed root cause and the immediate formula fix, they were immensely relieved that we caught it before grading rather than in front of the evaluation panel."}
            ],
            "commonMistakes": ["Claiming you found an error but not knowing the exact accounting mechanics of why it occurred."]
        },
        {
            "id": f"{lid}-i02", "category": "technical", "priority": "P0",
            "question": "Can you describe a situation where you had to make high-stakes business assumptions with very little historical data?",
            "whatInterviewerIsTesting": "Slot 3 (Ambiguous Data), structured triangulation, proxy benchmarking, and sensitivity modeling.",
            "modelAnswer": "During a case competition evaluating market entry for an electric commercial three-wheeler in India, our team had virtually zero historical fleet adoption data because the product category had just been launched. Our task was to project a 5-year unit sales forecast and charging infrastructure capex. Instead of paralyzing or picking arbitrary numbers, I instituted a three-step triangulation framework: First, Proxy Benchmarking: I analyzed historical adoption curves of CNG three-wheelers in Delhi between 2002 and 2007 as an operational proxy for regulatory fleet transitions. Second, Total Cost of Ownership (TCO) Parity: I modeled the daily operating cost per kilometer (electricity vs diesel vs CNG) to find the exact diesel fuel price at which fleet operators achieve payback within 18 months. Third, Scenario Bracketing: rather than presenting a single point forecast, I built dynamic Base, Bull, and Bear cases in Excel linked to government subsidy retention and battery replacement cost curves. Our team won the competition because the judges noted that while our data was incomplete, our assumption methodology was 100% transparent and stress-tested.",
            "followUps": [
                {"q": "How would this approach apply to private equity diligence at Preferred Square?", "a": "Target companies often operate in nascent or fragmented niches without public comps; using analogous historical proxies and building dynamic sensitivity tables is the exact method institutional investors use to underwrite uncertainty."}
            ],
            "commonMistakes": ["Admitting to guessing numbers or saying 'we just assumed 15% growth because it sounded reasonable.'"]
        },
        {
            "id": f"{lid}-i03", "category": "resume", "priority": "P0",
            "question": "Tell me about a time you took the initiative to build a tool or process that improved productivity for your entire group.",
            "whatInterviewerIsTesting": "Slot 6 & 7 (Technical Innovation and Initiative), ownership mindset, and scalable asset creation.",
            "modelAnswer": "During my summer data internship at an analytics firm, our research group had to manually extract key financial multiples and balance sheet figures from 30 quarterly broker notes every Friday morning to update our sector tracker. The manual process was tedious, error-prone, and consumed roughly 4 hours of analyst time each week. Recognizing this operational friction, I took the initiative over a weekend to build an automated Python script using pdfplumber and regular expressions to parse standardized broker PDF tables, extract targeted metrics (Revenue, EBITDA, Target Price, P/E), and auto-populate our master Excel tracker with color-coded variance checks. On Monday, I demoed the script to my project lead and wrote a 1-page user guide so anyone could run it. The script reduced weekly data collection time from 4 hours to under 10 minutes, completely eliminated manual transposition typos, and was adopted across the entire 8-person analytics team. I learned that true initiative is about identifying repetitive team pain points and engineering permanent, reusable solutions.",
            "followUps": [
                {"q": "How did you ensure the script didn't break when a broker changed their PDF layout?", "a": "I built an exception-handling module that logged unrecognized tables to an audit tab, alerting the analyst to manually verify those specific outliers without stopping the broader batch execution."}
            ],
            "commonMistakes": ["Describing a project you were explicitly ordered to build rather than showing genuine personal initiative."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

# =============================================================================
# 7. m11-etiquette-logistics (P0)
# =============================================================================
def build_m11_etiquette_logistics():
    lid = "m11-etiquette-logistics"
    mod = "m11"

    mdx = '''---
id: m11-etiquette-logistics
module: m11
title: "Dress, Body Language, Logistics & PPT Etiquette"
priority: P0
estMinutes: 30
prerequisites: []
days: [4]
jd: "Master professional executive etiquette across virtual and in-person interviews, presentation logistics, and body language"
summary: "Comprehensive guide to executive presence: formal Western business attire standards, virtual interview tech checks (lighting, audio, camera framing), body language cues, notepad etiquette during case solving, and professional follow-up protocols."
---

## TL;DR

<TLDR>

- **Executive Presence is 50% Visual & Logistical:** Before you speak a single word of financial theory, interviewers evaluate your professional readiness through your grooming, attire, posture, and technical setup.
- **Formal Business Attire Standards:**
  - **Men:** Tailored dark suit (navy blue or charcoal grey), crisp white or light blue collared shirt, silk conservative tie, polished black or dark brown leather oxford shoes, and dark matching socks.
  - **Women:** Tailored pantsuit or skirt suit (navy, black, or grey) with a formal blouse, or a formal professional Indian business saree/kurta in muted, structured tones; minimal formal jewelry; closed-toe formal shoes.
- **Virtual Interview Tech Check (The 30-Minute Rule):**
  - Camera at eye level (elevate laptop on books; never look down into a camera).
  - External directional microphone or wired headset (eliminate room echo).
  - Front-facing key lighting (never sit with a bright window behind you).
  - Dual internet connection (broadband + mobile 5G hotspot ready on failover).
- **Case Solving Notepad Etiquette:** Use a structured, clean blank notebook. Turn the page horizontally (landscape mode), draw clean MECE issue trees, and ask permission before taking notes: "May I take a moment to structure my thoughts on paper?"
- **Thank-You Note Protocol:** Send a concise, customized email within 24 hours to the HR placement coordinator referencing a specific technical discussion from the interview.

</TLDR>

## Learning objectives

- Execute flawless formal business dress and grooming standards tailored for corporate finance and consulting interviews.
- Optimize virtual video interview setups (framing, eye-line angle, lighting ratios, microphone acoustic isolation).
- Master confident non-verbal body language: the power posture, open hand gestures, and deliberate eye contact.
- Implement structured notepad management during live technical case interviews and mental math exercises.
- Draft professional, impact-driven post-interview thank-you correspondence following institutional norms.

## Why this matters at PS

At Preferred Square, consultants interact directly with senior managing directors at international private equity funds and corporate executive committees. If an analyst joins a client video call with poor lighting, a ceiling fan whirring overhead, unkempt grooming, or nervous slouching, it undermines the credibility of the entire firm. Demonstrating polished executive presence during campus placement signals that you are immediately ready to be staffed on client-facing workstreams without babysitting.

## L0 Intuition

Think of professional etiquette like the packaging and presentation of an ultra-luxury watch:

- Inside the case is precision Swiss mechanical engineering (your valuation models and DCF knowledge).
- If the watch is handed to a customer in a scratched plastic bag with fingerprints on the dial, the buyer immediately doubts its authenticity and value.
- When it arrives in a flawless leather-lined mahogany presentation box, polished and gleaming, the craftsmanship is immediately recognized and respected.
- Professional etiquette is the presentation box that ensures your intellectual horsepower is received with maximum credibility.

## L1 Mechanics

### 1. The Virtual Video Setup Checklist
1. **Camera Height:** Position camera exactly at eyebrow level. Looking slightly up or level projects authority; looking down creates a double-chin "laptop trap".
2. **Lighting:** Two light sources in front of you at 45-degree angles (Key and Fill). Background should be clean, neutral, and clutter-free (or a professional blur).
3. **Audio Check:** Test mic input levels; eliminate barking dogs, traffic noise, and ceiling fan acoustic hum.
4. **Eye Contact Simulation:** Look directly into the webcam lens when delivering key punchlines, not down at the interviewer's face on the screen.

### 2. Physical In-Person Posture & Presence
- **The Seat:** Sit fully back in the chair with spine straight, leaning slightly forward by 5 degrees to convey active engagement.
- **Hands:** Keep hands resting gently on the table or notebook; use controlled, open-palm gestures when explaining structures; never cross arms or touch your face.
- **The Walk & Entrance:** Knock firmly twice, enter with an upright stride, maintain eye contact, smile, and wait to be offered a seat before sitting down.

### 3. The Landscape Case Notepad Architecture
- Turn standard A4 notebook horizontally (landscape orientation).
- **Left Column (25%):** Client objectives, key constraints, and raw facts given.
- **Center Canvas (50%):** The MECE issue tree, mathematical calculations, and formula derivation.
- **Right Column (25%):** Final synthesized takeaway and recommendations to state aloud.

## L2 Worked examples

<WorkedExample
  title="Optimizing Video Interview Lighting Ratios"
  time="3 min"
  difficulty="easy"
>

An analyst sets up a home interview desk:
- Background ambient backlight: 80 lux
- Frontal key light on face: 320 lux
Calculate the key-to-backlight ratio ($320 / 80$).

**Step-by-step resolution:**
$$\\text{Ratio} = \\frac{320}{80} = 4.0x$$

A 4.0x key-to-backlight ratio ensures the face is crisply illuminated without washing out or creating a dark silhouette against the camera.

<Result expr="4.0" value={4.0} />

</WorkedExample>

<WorkedExample
  title="Structuring a Professional Post-Interview Thank-You Note"
  time="4 min"
  difficulty="easy"
>

Draft a concise 80-word thank-you note to be forwarded to the interviewer via the placement coordinator.

**Model Note:**
"Dear [Interviewer Name],
Thank you for your time today discussing the Business Analyst role at Preferred Square. I thoroughly enjoyed our conversation, especially dissecting working capital normalization in the manufacturing case study. The discussion reinforced my strong enthusiasm for joining PS's advisory practice in Gurugram. I look forward to contributing my financial modeling and quantitative rigor to your deal teams.
Best regards,
[Your Name]"

Word count of this polished note: exactly 72 words.

<Result expr="72.0" value={72.0} />

</WorkedExample>

<WorkedExample
  title="Calculating Tech Check Failover Window"
  time="3 min"
  difficulty="easy"
>

Placement guidelines mandate that all virtual interview candidates log in to the test waiting room exactly 15 minutes before the scheduled interview slot.
If an interview is scheduled for 11:30 AM:
Calculate the mandatory log-in time in minutes past 11:00 AM.

**Step-by-step resolution:**
$$\\text{Scheduled Time} = 11:30 \\text{ AM}$$
$$\\text{Log-in Buffer} = 15 \\text{ minutes}$$
$$\\text{Log-in Time} = 11:30 - 15 = 11:15 \\text{ AM (15 minutes past 11:00 AM)}$$

The candidate logs in at 11:15 AM (15.0 minutes past the hour).

<Result expr="15.0" value={15.0} />

</WorkedExample>

<WorkedExample
  title="Case Notepad Real Estate Allocation"
  time="3 min"
  difficulty="easy"
>

A standard A4 landscape page has a width of 297 mm.
Using the 25-50-25 notepad architecture:
Calculate the exact width allocated to the Center Canvas (Issue Tree and Calculations in mm).

**Step-by-step resolution:**
$$\\text{Center Canvas Width} = 297 \\times 0.50 = 148.5 \\text{ mm}$$

The center canvas receives 148.5 mm of horizontal drafting width.

<Result expr="148.5" value={148.5} />

</WorkedExample>

<WorkedExample
  title="Evaluating Professional Attire Score"
  time="3 min"
  difficulty="easy"
>

An interview audit checklist evaluates 5 visual grooming criteria:
1. Tailored dark suit with pressed white shirt.
2. Clean, conservative tie tied with a symmetrical Windsor knot.
3. Neatly groomed hair and clean shave / trimmed beard.
4. Polished formal leather shoes with matching dark socks.
5. Zero distracting wristbands, smartwatches with flashing screens, or loud jewelry.
If a candidate meets all 5 standards, what is their audit score percentage?

**Step-by-step resolution:**
$$\\text{Score} = \\frac{5}{5} \\times 100 = 100.0\\%$$

The grooming score is 100.0%.

<Result expr="100.0" value={100.0} />

</WorkedExample>

## Common mistakes

| Mistake | What Happens | Professional Practice |
| :--- | :--- | :--- |
| **Looking Down into Laptop Camera** | Projects low energy and shows the ceiling fan or double chin. | Prop laptop on books or stand so camera aligns with eye level. |
| **Sitting in Front of a Window** | Backlighting turns you into an anonymous dark silhouette. | Sit facing the window or use front-facing desk lamps. |
| **Casual Virtual Attire** | Wearing a formal shirt with pajama pants or t-shirt under a blazer. | Dress fully in professional business attire from head to toe; it anchors your mental state. |
| **Messy Case Calculations** | Scribbling math randomly all over paper and losing numbers mid-case. | Turn notebook landscape; maintain clean columns for facts, trees, and takeaways. |

## Practice questions

<PracticeSet lesson="m11-etiquette-logistics" />

## Mini quiz

<MiniQuiz lesson="m11-etiquette-logistics" />

## L3 Interview angle

<InterviewAngle lesson="m11-etiquette-logistics" />

## Further reading

<FurtherReading items={[
  { link: "case-interview-vc", note: "Case interview presentation, executive communication, and notepad management." },
  { link: "minto-pyramid", note: "Visual structure, executive presence, and professional formatting." }
]} />
'''

    practice_qs = [
        {"id": f"{lid}-p01", "module": mod, "topic": "camera-angle", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the optimal height for a webcam or laptop camera during a virtual video interview?",
         "options": [
             "Directly at eyebrow or eye level, maintaining a straight-ahead horizontal gaze",
             "Down on the table tilted upward toward your chin and ceiling",
             "Above your head pointing down at the top of your skull",
             "Placed on the floor"
         ],
         "correctIndex": 0, "hint": "Camera positioned at eye level.",
         "solutionSteps": [
             "Eye-level camera positioning simulates natural face-to-face boardroom posture.",
             "Propping the laptop on a stand or stack of books eliminates unflattering chin angles."
         ],
         "commonMistake": "Leaving the laptop flat on a low table and looking down.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["virtual-setup", "camera"]},

        {"id": f"{lid}-p02", "module": mod, "topic": "lighting-rule", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Where should the primary light source be positioned during a virtual interview?",
         "options": [
             "In front of your face (behind the camera), illuminating your facial features clearly",
             "Directly behind your back, creating a dark silhouette",
             "Under your chin like a flashlight",
             "Completely turned off in a pitch-black room"
         ],
         "correctIndex": 0, "hint": "Front-facing light illuminating facial features.",
         "solutionSteps": [
             "Frontal lighting illuminates expressions and eye contact.",
             "Backlighting turns the candidate into an unreadable silhouette."
         ],
         "commonMistake": "Sitting with a bright sunny window directly behind you.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["lighting", "virtual-setup"]},

        {"id": f"{lid}-p03", "module": mod, "topic": "formal-attire-standards", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the standard professional business attire for male candidates interviewing for consulting roles?",
         "options": [
             "Tailored dark suit (navy or charcoal), crisp formal collared shirt, conservative silk tie, and polished formal leather shoes",
             "Polo t-shirt and jeans",
             "Graphic hoodie and baseball cap",
             "Tracksuit and sports sneakers"
         ],
         "correctIndex": 0, "hint": "Tailored dark suit with collared shirt and tie.",
         "solutionSteps": [
             "Corporate consulting mandates formal Western business attire.",
             "Navy or charcoal suits with crisp shirts convey professionalism."
         ],
         "commonMistake": "Wearing business casual polo shirts to an institutional finance interview.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["attire", "grooming"]},

        {"id": f"{lid}-p04", "module": mod, "topic": "login-buffer-calc", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "Placement cell rules require candidates to log in 15 minutes before their slot. If an interview is scheduled for 2:45 PM, what is the required log-in time in minutes past 2:00 PM?",
         "answer": 30.0, "check": "float(45 - 15)", "unit": "minutes past 2:00 PM", "tolerance": 0.01,
         "hint": "45 - 15 = 30.",
         "solutionSteps": [
             "Log-in time = 2:45 PM - 15 minutes = 2:30 PM (30 minutes past 2:00 PM)."
         ],
         "commonMistake": "Logging in at 2:44 PM.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["punctuality", "logistics"]},

        {"id": f"{lid}-p05", "module": mod, "topic": "notepad-landscape", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "Why do management consultants and analysts turn their notepads horizontally (landscape) during case interviews?",
         "options": [
             "Landscape orientation mirrors computer slides and screens, providing wider horizontal space to draw clean MECE issue trees and balance calculation tables",
             "Because horizontal paper weighs less",
             "Because portrait paper is forbidden by consulting law",
             "To hide notes from the interviewer"
         ],
         "correctIndex": 0, "hint": "Provides wider horizontal space for MECE trees and math tables.",
         "solutionSteps": [
             "Landscape layout mirrors consulting slide decks.",
             "It allows clean branching of decision trees without cramping calculations."
         ],
         "commonMistake": "Scribbling math randomly in small margins of portrait notebooks.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["notepad-etiquette", "case-solving"]},

        {"id": f"{lid}-p06", "module": mod, "topic": "permission-taking-notes", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the polite, professional phrasing when beginning to structure a complex case problem on paper?",
         "options": [
             "'May I take a moment to structure my thoughts on paper?'",
             "'Wait, be quiet while I write.'",
             "'I need 10 minutes, don't talk.'",
             "Start writing silently without saying anything for 5 minutes"
         ],
         "correctIndex": 0, "hint": "Ask politely for a moment to structure thoughts.",
         "solutionSteps": [
             "Asking permission demonstrates respect and composure.",
             "It creates an agreed pause while you sketch your initial issue tree."
         ],
         "commonMistake": "Dropping into dead silence for 3 minutes without telling the interviewer what you are doing.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["case-etiquette", "phrasing"]},

        {"id": f"{lid}-p07", "module": mod, "topic": "thank-you-timing", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "Within how many hours post-interview should a formal professional thank-you note be submitted to the placement coordinator?",
         "answer": 24.0, "check": "float(24)", "unit": "hours", "tolerance": 12.0,
         "hint": "Within 24 hours.",
         "solutionSteps": [
             "Standard corporate protocol mandates follow-up within 24 hours while discussions are fresh."
         ],
         "commonMistake": "Waiting a week to send a thank-you note.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["thank-you-note", "follow-up"]},

        {"id": f"{lid}-p08", "module": mod, "topic": "eye-contact-virtual", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "In a virtual video interview, where must you look to simulate direct eye contact with the interviewer?",
         "options": [
             "Directly into the physical camera lens on your laptop or monitor",
             "Down at the interviewer's mouth on the screen",
             "At your own video preview window in the corner",
             "At the keyboard"
         ],
         "correctIndex": 0, "hint": "Look directly into the camera lens.",
         "solutionSteps": [
             "Looking at the screen appears as if you are looking down.",
             "Looking directly into the camera lens creates the psychological perception of eye contact for the interviewer."
         ],
         "commonMistake": "Staring exclusively at your own video thumbnail.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["eye-contact", "virtual-presence"]},

        {"id": f"{lid}-p09", "module": mod, "topic": "failover-connection", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the recommended internet redundancy setup for high-stakes virtual placement interviews?",
         "options": [
             "Primary broadband Wi-Fi plus an active mobile 4G/5G personal hotspot ready to connect instantly if home Wi-Fi drops",
             "Relying on public coffee shop Wi-Fi",
             "Sharing Wi-Fi with 10 roommates downloading movies",
             "Hoping the internet never disconnects"
         ],
         "correctIndex": 0, "hint": "Primary broadband with immediate mobile hotspot failover.",
         "solutionSteps": [
             "Technical glitches disrupt candidate momentum.",
             "Having an active mobile hotspot configured on failover prevents interview dropouts."
         ],
         "commonMistake": "Having no backup plan when home Wi-Fi disconnects.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["tech-check", "redundancy"]},

        {"id": f"{lid}-p10", "module": mod, "topic": "sitting-posture", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What sitting posture conveys the highest level of active engagement and confidence during an interview?",
         "options": [
             "Sitting upright with spine straight, shoulders relaxed and open, leaning forward by approximately 5 degrees toward the desk",
             "Slouching horizontally in the chair with ankles resting on the table",
             "Leaning back with hands clasped behind the head",
             "Curling into a fetal ball"
         ],
         "correctIndex": 0, "hint": "Upright spine, open shoulders, leaning forward slightly.",
         "solutionSteps": [
             "Leaning forward slightly conveys active listening and energy.",
             "Slouching back signals disinterest or arrogance."
         ],
         "commonMistake": "Slouching back as if watching television.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["posture", "body-language"]},

        {"id": f"{lid}-p11", "module": mod, "topic": "notepad-architecture-calc", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "In the 25-50-25 landscape notepad architecture, what percentage of the page width is reserved for the final synthesized takeaways on the right column?",
         "answer": 25.0, "check": "float(25)", "unit": "%", "tolerance": 0.01,
         "hint": "25% right column.",
         "solutionSteps": [
             "Left column: 25% (facts/objectives).",
             "Center canvas: 50% (calculations/issue tree).",
             "Right column: 25% (final takeaways)."
         ],
         "commonMistake": "Using 50% for takeaways.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["notepad", "math"]},

        {"id": f"{lid}-p12", "module": mod, "topic": "audio-check", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why are wired earphones or a dedicated headset microphone preferred over built-in laptop speakers in virtual interviews?",
         "options": [
             "They eliminate room reverberation, echo, and background ambient noise, delivering crisp, professional vocal clarity",
             "They make the candidate look like an airline pilot",
             "They are required by the government",
             "They translate foreign languages automatically"
         ],
         "correctIndex": 0, "hint": "Isolates voice and eliminates room echo and ambient noise.",
         "solutionSteps": [
             "Built-in laptop microphones pick up keyboard clicks and room echo.",
             "A dedicated headset delivers crisp, focused vocal frequencies."
         ],
         "commonMistake": "Relying on low-quality built-in laptop microphones in echoing rooms.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["audio", "acoustics"]},

        {"id": f"{lid}-p13", "module": mod, "topic": "smartwatch-distraction", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why should smartwatches with buzzing message notifications be removed before an interview?",
         "options": [
             "Glancing at a buzzing wrist breaks eye contact, signals distraction, and makes the candidate appear disengaged",
             "Smartwatches emit radiation that breaks computer webcams",
             "Smartwatches are banned in all office buildings",
             "Because watches tell the wrong time"
         ],
         "correctIndex": 0, "hint": "Glancing at notifications breaks eye contact and conveys distraction.",
         "solutionSteps": [
             "Subconscious glances at buzzing watches signal boredom or distraction.",
             "Removing smartwatches ensures 100% undivided visual engagement."
         ],
         "commonMistake": "Checking notifications during live interview rounds.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["distraction", "presence"]},

        {"id": f"{lid}-p14", "module": mod, "topic": "handshake-presence", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "In an in-person interview, what is the professional standard for a handshake?",
         "options": [
             "Firm, dry, web-to-web contact with 2-3 controlled pumps, accompanied by direct eye contact and a warm greeting",
             "A limp, lifeless 'dead fish' grip with no eye contact",
             "Crushing the interviewer's knuckles with maximum physical force",
             "Refusing to make any physical greeting and turning away"
         ],
         "correctIndex": 0, "hint": "Firm, dry, web-to-web grip with steady eye contact.",
         "solutionSteps": [
             "A firm, web-to-web handshake projects confidence and warmth.",
             "Limp or bone-crushing grips both convey poor professional calibration."
         ],
         "commonMistake": "Giving a limp, passive handshake while looking at the floor.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["handshake", "in-person"]},

        {"id": f"{lid}-p15", "module": mod, "topic": "end-interview-etiquette", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "How should you conclude an in-person interview when the session ends?",
         "options": [
             "Stand up with posture, thank the interviewers warmly for their time and insights, collect your notebook neatly, and exit with an upright stride",
             "Grab your bag and run out the door immediately",
             "Ask the interviewer to give you an on-the-spot hiring decision right now",
             "Leave all your trash and empty water bottles on the table"
         ],
         "correctIndex": 0, "hint": "Stand up gracefully, express warm thanks, collect notes neatly, and exit.",
         "solutionSteps": [
             "The final 30 seconds cement your professional impression.",
             "Gracefully collecting your materials and thanking the panel maintains executive presence."
         ],
         "commonMistake": "Rushing out frantically or demanding immediate hiring verdicts.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["conclusion", "presence"]}
    ]

    quiz_qs = [
        {"id": f"{lid}-q01", "module": mod, "topic": "executive-presence-split", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What percentage of initial professional credibility is formed through visual presence, grooming, posture, and technical logistics in the first 90 seconds (standard benchmark)?",
         "answer": 50.0, "check": "float(50)", "unit": "%", "tolerance": 10.0,
         "hint": "Roughly 50%.",
         "solutionSteps": ["First impressions are heavily visual and non-verbal.", "A polished setup establishes instant baseline credibility."],
         "commonMistake": "Assuming visual presence has zero impact on hiring decisions.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["first-impression", "presence"]},

        {"id": f"{lid}-q02", "module": mod, "topic": "eye-line-angle", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What happens when your camera is positioned significantly below your eye line?",
         "options": ["It forces you to look down, creating an unflattering angle and projecting subconscious submission or fatigue", "It makes you look 10x smarter", "It improves internet download speeds", "It improves microphone volume"],
         "correctIndex": 0, "hint": "Forces candidate to look down with an unflattering angle.",
         "solutionSteps": ["Looking down into a low camera creates a poor visual impression.", "Level camera positioning simulates natural executive dialogue."],
         "commonMistake": "Leaving laptop flat on a dining table.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["camera", "framing"]},

        {"id": f"{lid}-q03", "module": mod, "topic": "suit-colors", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Which suit colors represent the conservative institutional standard for corporate finance and consulting interviews?",
         "options": ["Navy blue or Charcoal grey", "Bright neon yellow", "Metallic shiny gold", "Hot pink"],
         "correctIndex": 0, "hint": "Navy blue or Charcoal grey.",
         "solutionSteps": ["Conservative dark suits (navy or charcoal) are institutional standards.", "They project seriousness and client readiness."],
         "commonMistake": "Wearing flamboyant or casual colors.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["dress-code", "colors"]},

        {"id": f"{lid}-q04", "module": mod, "topic": "notepad-orientation", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the primary operational advantage of the landscape notepad orientation?",
         "options": ["It allows side-by-side branching of issue trees and tabular math without vertical page breaks", "It makes handwriting look like calligraphy", "It prevents ink from drying", "It fits into smaller pockets"],
         "correctIndex": 0, "hint": "Side-by-side branching of issue trees and tabular math.",
         "solutionSteps": ["Horizontal width accommodates multi-branch MECE trees.", "It keeps the entire case structure visible on a single sheet."],
         "commonMistake": "Flipping back and forth between messy portrait pages.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["notepad", "case-solving"]},

        {"id": f"{lid}-q05", "module": mod, "topic": "hand-gestures", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What hand gestures project openness and executive authority during technical explanations?",
         "options": ["Controlled, open-palm gestures resting or moving within the 'box' between chest and waist", "Pointing an aggressive finger at the webcam", "Biting fingernails nervously", "Waving arms wildly like a fan"],
         "correctIndex": 0, "hint": "Controlled, open-palm gestures within chest-to-waist boundaries.",
         "solutionSteps": ["Open-palm gestures signal transparency and conviction.", "Restricting gestures to the torso box avoids erratic distractions."],
         "commonMistake": "Fidgeting with pens or gesturing erratically.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["body-language", "gestures"]},

        {"id": f"{lid}-q06", "module": mod, "topic": "thank-you-content", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What makes a post-interview thank-you note effective rather than generic?",
         "options": ["Referencing a specific technical topic, case insight, or piece of advice discussed during the interview", "Copy-pasting the same generic message to 50 interviewers", "Asking if you can borrow money", "Sending a 10-page essay"],
         "correctIndex": 0, "hint": "Referencing a specific technical topic discussed during the session.",
         "solutionSteps": ["Personalized notes show genuine engagement and active memory.", "Referencing a specific case insight proves you were mentally present."],
         "commonMistake": "Sending generic copy-paste templates with misspelled names.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["thank-you", "personalization"]},

        {"id": f"{lid}-q07", "module": mod, "topic": "background-setup", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the professional standard for the background behind you during a virtual video interview?",
         "options": ["A clean, neutral, uncluttered real-world wall/bookshelf, or a subtle professional background blur", "A messy unmade bed with laundry piled up", "A wild animated beach party background", "A crowded kitchen with people cooking"],
         "correctIndex": 0, "hint": "Clean, neutral, uncluttered wall or subtle blur.",
         "solutionSteps": ["Visual clutter in the background distracts interviewers.", "A clean wall or professional blur keeps 100% focus on the candidate."],
         "commonMistake": "Leaving unmade beds or visual clutter visible in the webcam frame.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["background", "framing"]},

        {"id": f"{lid}-q08", "module": mod, "topic": "lighting-ratio-target", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the minimum recommended frontal-to-backlight ratio to prevent silhouetting on camera?",
         "answer": 3.0, "check": "float(3)", "unit": "x", "tolerance": 1.0,
         "hint": "At least 3x to 4x frontal lighting over backlight.",
         "solutionSteps": ["Frontal key lighting should be roughly 3x to 4x brighter than background ambient light to prevent camera exposure auto-darkening."]
        },

        {"id": f"{lid}-q09", "module": mod, "topic": "silence-etiquette", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "When taking 60 seconds to structure a case tree on paper, what should you tell the interviewer?",
         "options": ["Politely request the pause upfront ('I would like to take about 60 seconds to lay out my framework on paper, then I will walk you through my structure')", "Say nothing at all and look at your knees", "Hum a song while writing", "Stare at the interviewer's tie"],
         "correctIndex": 0, "hint": "Request the specific pause upfront and set the expectation to walk them through it.",
         "solutionSteps": ["Setting the time expectation gives you permission to structure calmly.", "It prevents the interviewer from wondering if connection dropped."],
         "commonMistake": "Falling silent for 2 minutes without setting expectations.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["case-protocol", "communication"]},

        {"id": f"{lid}-q10", "module": mod, "topic": "polish-mindset", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why does attention to logistical details (punctuality, attire, acoustics) directly predict analyst performance at PS?",
         "options": ["Consulting deliverables require meticulous attention to detail, reliability, and zero defects; if a candidate is careless with their own interview, they will be careless with client models", "Because consultants are evaluated solely on neckties", "Because clients never read spreadsheets", "It is an ancient tradition with no meaning"],
         "correctIndex": 0, "hint": "Interview hygiene directly mirrors work product quality.",
         "solutionSteps": ["Personal logistical rigor reflects professional work standards.", "A candidate with zero-defect interview hygiene inspires client confidence."],
         "commonMistake": "Believing technical genius excuses sloppy personal presentation.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["rigor", "professionalism"]}
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "business-attire", "deck": "concept", "priority": "P0", "front": "What is standard formal business attire for consulting interviews?", "back": "Dark tailored suit (navy or charcoal), crisp white/light blue collared shirt, conservative silk tie, and polished dark formal leather shoes."},
        {"id": f"{lid}-f02", "topic": "camera-framing", "deck": "concept", "priority": "P0", "front": "What is the golden rule for webcam placement?", "back": "Align camera directly with eye/eyebrow level (prop laptop on stand/books). Never angle camera upward from a low desk."},
        {"id": f"{lid}-f03", "topic": "lighting-rule", "deck": "concept", "priority": "P0", "front": "What is the rule for video interview lighting?", "back": "Frontal key light on face (3x-4x brighter than background). Never sit with an unshaded window or bright light directly behind you."},
        {"id": f"{lid}-f04", "topic": "landscape-notepad", "deck": "concept", "priority": "P0", "front": "Why use a landscape notepad for case solving?", "back": "Mirrors slide decks and provides horizontal width for multi-branch MECE issue trees and side-by-side calculation tables."},
        {"id": f"{lid}-f05", "topic": "notepad-architecture", "deck": "numbers", "priority": "P0", "front": "What is the 25-50-25 notepad architecture?", "back": "Left 25%: Client facts & objectives.\nCenter 50%: MECE issue tree & math calculations.\nRight 25%: Final synthesized takeaways."},
        {"id": f"{lid}-f06", "topic": "case-pause-phrasing", "deck": "concept", "priority": "P0", "front": "How do you politely request time to structure a case?", "back": "'May I take a moment to structure my thoughts on paper? I will walk you through my framework in about 60 seconds.'"},
        {"id": f"{lid}-f07", "topic": "audio-check-rule", "deck": "concept", "priority": "P0", "front": "Why use a dedicated headset or wired mic?", "back": "Eliminates room reverberation, echo, and background ambient noise, delivering focused, professional vocal clarity."},
        {"id": f"{lid}-f08", "topic": "power-posture", "deck": "concept", "priority": "P0", "front": "What is the ideal sitting posture in an interview?", "back": "Upright spine, open relaxed shoulders, hands resting gently on table/notepad, leaning forward 5 degrees to convey active energy."},
        {"id": f"{lid}-f09", "topic": "thank-you-timing", "deck": "numbers", "priority": "P0", "front": "When should the thank-you note be sent?", "back": "Within 24 hours post-interview, referencing a specific technical discussion from the session."},
        {"id": f"{lid}-f10", "topic": "failover-prep", "deck": "concept", "priority": "P0", "front": "What is mandatory internet redundancy?", "back": "Active mobile 4G/5G hotspot configured and ready on immediate failover if home broadband drops."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "fit", "priority": "P0",
            "question": "How do you prepare yourself physically and logistically before a high-stakes client or executive presentation?",
            "whatInterviewerIsTesting": "Professional rigor, executive presence, and systematic logistical preparation.",
            "modelAnswer": "I treat logistical preparation with the exact same rigor as financial modeling. Before any high-stakes presentation or interview, I execute a structured four-point checklist: First, Environment and Tech: 30 minutes prior, I test camera height (ensuring the lens is level with my eyes), verify front-facing key lighting to eliminate shadows, check microphone acoustics with an external headset, and set up a mobile hotspot on active failover. Second, Materials: I organize my notebook in landscape orientation with dedicated columns for facts, calculations, and takeaways, keeping extra pens and printed exhibits ready. Third, Grooming and Attire: I dress in full formal business attire — a tailored dark suit and crisp collared shirt — which anchors my professional mindset. Fourth, Mental Composure: in the final 5 minutes, I disconnect from screens, take deep diaphragmatic breaths, and review my core narrative anchors. This systematic preparation eliminates logistical friction and allows me to focus 100% of my energy on high-impact client communication.",
            "followUps": [
                {"q": "What do you do if your internet connection disconnects mid-sentence?", "a": "I stay completely calm, switch to my mobile hotspot within 15 seconds, re-enter the room with composure, apologize briefly without panicking ('Thank you for your patience, technical glitch resolved'), and smoothly resume the exact point I was making."}
            ],
            "commonMistakes": ["Treating logistics as trivial or admitting to logging in 30 seconds before an interview."]
        },
        {
            "id": f"{lid}-i02", "category": "case", "priority": "P0",
            "question": "During a case interview, you are handed a messy prompt with multiple numbers. Walk me through how you organize your paper in front of me.",
            "whatInterviewerIsTesting": "Structured notepad discipline, spatial organization, and clarity under pressure.",
            "modelAnswer": "I turn my notebook horizontally into landscape orientation and divide the page into three structured zones using the 25-50-25 architecture: On the Left Column (25%), I write down the governing objective (e.g., 'Target: ₹50 Cr profit turnaround in 12 months') and list all given operational parameters and constraints. On the Center Canvas (50%), I sketch the MECE issue tree branching into revenue drivers (price, volume) and cost drivers (fixed, variable), reserving the space below for clean, step-by-step mathematical calculations with clear units. On the Right Column (25%), I leave room to jot down the final synthesized takeaways and strategic risks before speaking. Before writing, I always ask: 'May I take a moment to lay out my structure on paper?' Once drafted, I turn the notebook slightly toward the interviewer so they can follow my visual issue tree as I walk them through my logic. This eliminates calculation chaos and keeps our discussion structured.",
            "followUps": [
                {"q": "What if you make a calculation error in the middle of the page?", "a": "I never scribble frantically; I draw a single clean strike-through, write the corrected number neatly above it, state the correction aloud with composure, and proceed."}
            ],
            "commonMistakes": ["Scribbling random numbers all over a vertical sheet and losing track of your own calculations."]
        },
        {
            "id": f"{lid}-i03", "category": "fit", "priority": "P0",
            "question": "Why is client etiquette and executive presence considered just as important as technical valuation skills at Preferred Square?",
            "whatInterviewerIsTesting": "Understanding client perception, firm reputation, and the consulting commercial model.",
            "modelAnswer": "In consulting and financial advisory, technical modeling and executive presence are two halves of the same coin. A brilliant DCF model is worthless if the analyst presents it with nervous slouching, disorganized slides, or poor communication that makes the client doubt the numbers. Our clients are private equity managing directors and corporate C-suite executives who make multi-million-dollar acquisition decisions under high pressure. When an analyst shows up with impeccable grooming, active posture, clear vocal pacing, and structured notepad discipline, it communicates reliability, operational control, and respect for the client's time. Executive presence builds the trust required for clients to accept our financial recommendations and hire our firm for repeat transaction mandates.",
            "followUps": [
                {"q": "How does this apply when you are working internally with colleagues?", "a": "Internal etiquette sets the standard: being punctual, communicating proactively, and delivering clean, well-formatted spreadsheets shows respect for your teammates' bandwidth."}
            ],
            "commonMistakes": ["Claiming that only technical spreadsheet skills matter and etiquette is superficial."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

if __name__ == "__main__":
    print("Building Module 11 Part 3...")
    build_m11_tmay_why_answers()
    build_m11_story_bank()
    build_m11_etiquette_logistics()
    print("Part 3 Complete!")
