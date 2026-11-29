"""
Module 12 Part 2:
3. m12-final-24h-checklist (P0)
4. m12-final-2h-checklist (P0)
"""

import json
import os
from build_m12_helpers import write_lesson, write_questions, write_flashcards, write_interview

# =============================================================================
# 3. m12-final-24h-checklist (P0)
# =============================================================================
def build_m12_final_24h_checklist():
    lid = "m12-final-24h-checklist"
    mod = "m12"

    mdx = '''---
id: m12-final-24h-checklist
module: m12
title: "Final 24-Hour Checklist"
priority: P0
estMinutes: 20
prerequisites: []
days: [12]
jd: "Master final 24-hour logistical, mental, and technical preparation for high-stakes assessments and partner interviews"
summary: "Comprehensive 24-hour countdown protocol: active revision of core formula sheets and Error Notebooks, avoiding last-minute conceptual cramming, hardware and environment lockdown, sleep hygiene, and physical logistics packing."
---

## TL;DR

<TLDR>

- **The Golden Rule of T-24 Hours:** Stop learning new topics. Trying to learn stochastic calculus, complex SQL window frames, or obscure econometrics the night before an interview induces panic and impairs working memory retrieval.
- **What to Review (High-Leverage Revision):**
  - **Formula Reference Sheets:** Core financial ratios (ROCE, ROE, Current Ratio), DCF/WACC formulas, CAGR shortcuts, and arithmetic approximations.
  - **Error Notebook Top 20:** Re-read your top 20 recorded failure modes and enforceable rules.
  - **Story Bank & TMAY:** Deliver your 90-second "Tell Me About Yourself" and your 4 STAR stories out loud twice.
  - **Preferred Square Fact Pack:** Re-read the verified corporate fact sheet (founders, Gurugram HQ, service verticals, core financial offerings).
- **Physical & Technical Logistics (Evening Pack):**
  - Physical interviews: Formal attire laid out, 3 printed copies of resume, government ID, notepad, 2 black pens, water bottle.
  - Virtual interviews: Primary laptop plugged in, backup 4G hotspot configured, webcam eye-level stand, wired headset tested, neutral background.
- **Sleep Target:** Non-negotiable $7.5$ to $8$ hours of sleep. Sleep deprivation directly degrades working memory, working speed, and composure under pressure.

</TLDR>

## Learning objectives

- Execute a structured 24-hour preparation schedule that maximizes cognitive peak performance.
- Prioritize high-retention review materials (cheat sheets, story bank, error logs) over low-yield cramming.
- Complete hardware, environment, and physical document checklists with zero omissions.
- Implement science-backed sleep and nutritional protocols to prevent cognitive fatigue.
- Rehearse the critical first 90 seconds of the interview interaction.

## Why this matters at PS

At Preferred Square Analytics, high-stakes client deliverables are never assembled in an all-night panic the evening before presentation. Rigorous corporate professionals prepare materials, contingency backups, and executive speaking storylines well in advance. Demonstrating calm composure, pristine physical documents, and punctual readiness signals maturity and operational reliability to interviewing partners.

## L0 Intuition

Imagine you are an Olympic 100-meter sprinter. Do you lift heavy maximum-weight deadlifts the evening before your race, or do you inspect your running spikes, stretch, review your block start visualization, and get a solid night of rest?

In the final 24 hours, **your skill level is fixed**. You cannot increase your mathematical intellect overnight, but poor sleep, forgotten documents, or tech panic can easily degrade your performance by 30%. The goal of the 24-hour checklist is not to add new skills; it is to guarantee that 100% of your existing preparation translates cleanly onto the screen.

## L1 Mechanics

### 1. The 24-Hour Countdown Timeline

$$\\begin{array}{lll}
\\hline
\\textbf{Time Window} & \\textbf{Primary Focus} & \\textbf{Key Activities} \\\\
\\hline
\\text{T - 24h to T - 16h} & \\text{Light Review} & \\text{Formula cheat sheets, Error Notebook top 20, 2 mock drills} \\\\
\\text{T - 16h to T - 12h} & \\text{Logistics Lockdown} & \\text{Iron suit, print 3 resumes, test webcam/mic/lighting, backup net} \\\\
\\text{T - 12h to T - 8h} & \\text{Verbal Dry Run} & \\text{Recite TMAY out loud twice, review STAR stories, light dinner} \\\\
\\text{T - 8h to T - 0h} & \\text{Cognitive Rest} & \\text{Strict screen cutoff 60 min before bed; 7.5-8.0 hours sleep} \\\\
\\hline
\\end{array}$$

### 2. Physical & Hardware Verification Matrix

$$\\begin{array}{|l|l|c|}
\\hline
\\textbf{Category} & \\textbf{Item Specification} & \\textbf{Verified} \\\\
\\hline
\\text{Attire} & \\text{Ironed navy/charcoal suit, formal shoes, clean grooming} & [\\checkmark] \\\\
\\text{Documents} & \\text{3 fresh resume prints (single-page), Govt ID, notepad, 2 pens} & [\\checkmark] \\\\
\\text{Hardware} & \\text{Laptop charger plugged in, external mouse, wired headset} & [\\checkmark] \\\\
\\text{Connectivity} & \\text{Home WiFi (50+ Mbps) + Phone 4G/5G Hotspot paired} & [\\checkmark] \\\\
\\text{Environment} & \\text{Key frontal lighting, webcam at eye line, zero clutter behind} & [\\checkmark] \\\\
\\hline
\\end{array}$$

## L2 Worked examples

<WorkedExample
  title="Example 1: Sleep Debt Impact Calculation"
  time="3 min"
  difficulty="medium"
>

A candidate normally requires 8.0 hours of sleep for peak cognitive performance. Before an OA, they stay up until 3:00 AM cramming and sleep only 4.5 hours. If cognitive processing speed drops by 4% per hour of sleep deficit below 8 hours, what is their cognitive performance efficiency percentage on test morning?

$$\\text{Deficit} = 8.0 - 4.5 = 3.5 \\text{ hours}$$
$$\\text{Drop} = 3.5 \\times 4\\% = 14.0\\%$$
$$\\text{Efficiency} = 100\\% - 14.0\\% = 86.0\\%$$

<Result expr="round(100 - (8.0 - 4.5) * 4, 1)" value={86.0} />

</WorkedExample>

<WorkedExample
  title="Example 2: Review Time Allocation"
  time="3 min"
  difficulty="medium"
>

In their final 6 hours of study before the evening cutoff, a candidate plans to divide time: 40% on Error Notebook review, 30% on formula sheets, and 30% on verbal STAR story rehearsal. How many minutes are allocated to Error Notebook review?

$$\\text{Error Review} = 6 \\times 60 \\times 0.40 = 360 \\times 0.40 = 144 \\text{ minutes}$$

<Result expr="int(6 * 60 * 0.40)" value={144} />

</WorkedExample>

<WorkedExample
  title="Example 3: Document Redundancy Rule"
  time="3 min"
  difficulty="medium"
>

A candidate prints 3 hard copies of their resume. If they meet a panel of 2 interviewers and 1 HR coordinator, what is the probability that every interviewer has their own physical copy in hand?

$$\\text{Interviewer count} = 3, \\quad \\text{Copies printed} = 3 \\implies \\text{Coverage} = 100\\%$$

<Result expr="100" value={100} />

</WorkedExample>

<WorkedExample
  title="Example 4: Internet Latency Buffer"
  time="3 min"
  difficulty="medium"
>

A virtual assessment platform requires a minimum stable ping below 50 ms. On primary fiber WiFi, ping is 12 ms with 0% packet loss. On mobile hotspot backup, ping is 38 ms with 0.5% packet loss. What is the ping differential between backup and primary?

$$\\Delta \\text{Ping} = 38 - 12 = 26 \\text{ ms}$$

<Result expr="38 - 12" value={26} />

</WorkedExample>

<WorkedExample
  title="Example 5: Caffeine Half-Life Timing"
  time="3 min"
  difficulty="medium"
>

Caffeine has an average elimination half-life of 5.0 hours in healthy adults. If an analyst consumes a 200 mg espresso at 4:00 PM, how many milligrams of active caffeine remain in their system at 9:00 PM (bedtime preparation)?

$$\\text{Elapsed} = 5.0 \\text{ hours} = 1 \\text{ half-life}$$
$$\\text{Remaining} = \\frac{200}{2^1} = 100 \\text{ mg}$$

<Result expr="int(200 / 2)" value={100} />

</WorkedExample>
## Common mistakes

| Mistake | Why it happens | Better practice |
| :--- | :--- | :--- |
| **All-Night Cramming** | Panic over unstudied topics; false belief that cramming helps. | Stop studying at 8:00 PM. Working memory and speed depend on sleep. |
| **Single-Point Tech Failure** | Relying solely on home broadband without testing mobile hotspot. | Pre-pair mobile hotspot to laptop before going to bed. |
| **Wrinkled / Unironed Attire** | Ironing shirt 15 minutes before the interview morning and burning fabric. | Hang fully ironed suit and polished shoes the evening before. |
| **Silent Rehearsal** | Reading STAR stories silently in your head. | Practice verbal delivery out loud to lock in vocal pacing and breathing. |

## Practice questions

<PracticeSet lesson="m12-final-24h-checklist" />

## Mini quiz

<MiniQuiz lesson="m12-final-24h-checklist" />

## L3 Interview angle

<InterviewAngle lesson="m12-final-24h-checklist" />

In final behavioral and fit rounds, interviewers notice preparation logistics immediately:
- Crisp, uncreased resume copies handed across the table without paperclips or dog-ears.
- Perfect camera framing and crisp microphone audio in remote rounds.
- Crisp verbal conciseness in the opening 2 minutes without rambling.

These non-verbal signals convey that you are a reliable, self-directed professional ready to interface directly with Preferred Square clients.

## Further reading

<FurtherReading items={[
  { link: "case-interview-vc", note: "Case interview and behavioral execution guides." },
  { link: "preplounge", note: "Consulting assessment and interview frameworks." }
]} />
'''

    practice_qs = [
        {"id": f"{lid}-p01", "module": mod, "topic": "cramming-cutoff", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why should you stop studying new, unfamiliar topics in the final 24 hours before an assessment?",
         "options": [
             "Attempting to learn new complex material induces anxiety, dilutes focus, and disrupts working memory retrieval of mastered topics",
             "Test algorithms detect if you studied late",
             "New topics are forbidden by corporate law",
             "Knowledge expires after 24 hours"
         ],
         "correctIndex": 0, "hint": "Learning new topics right before a test triggers panic and harms recall.",
         "solutionSteps": [
             "Last-minute cramming increases cortisol and interferes with memory consolidation.",
             "Reinforcing mastered material yields far higher test-day confidence and accuracy."
         ],
         "commonMistake": "Trying to learn advanced econometric formulas the night before the exam.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["mindset", "study-strategy"]},

        {"id": f"{lid}-p02", "module": mod, "topic": "sleep-target-hours", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the minimum recommended sleep duration in hours for the night immediately preceding a high-stakes analytical assessment?",
         "answer": 7.5, "check": "float(7.5)", "unit": "hours", "tolerance": 0.5,
         "hint": "Target 7.5 to 8.0 hours.",
         "solutionSteps": [
             "7.5 to 8.0 hours ensures complete REM and deep sleep cycles for cognitive restoration.",
             "Sleep directly governs executive function, speed math accuracy, and stress tolerance."
         ],
         "commonMistake": "Sleeping 4 hours to cram notes and arriving exhausted.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["sleep", "performance"]},

        {"id": f"{lid}-p03", "module": mod, "topic": "resume-print-count", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "How many clean, crisp physical copies of your single-page resume should you carry to an in-person corporate interview?",
         "answer": 3.0, "check": "float(3)", "unit": "copies", "tolerance": 1.0,
         "hint": "Carry at least 3 copies.",
         "solutionSteps": [
             "Interviews often include 2 interviewers plus 1 HR manager or unexpected panelist.",
             "Having 3-4 pristine copies in a folder ensures every interviewer has a document."
         ],
         "commonMistake": "Carrying zero copies assuming the interviewers printed it themselves.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["logistics", "resume"]},

        {"id": f"{lid}-p04", "module": mod, "topic": "caffeine-cutoff-time", "priority": "P0", "difficulty": "medium", "type": "numeric",
         "question": "Given caffeine's 5-hour half-life, at least how many hours before scheduled sleep should you cut off all coffee and energy drink consumption?",
         "answer": 6.0, "check": "float(6)", "unit": "hours", "tolerance": 1.0,
         "hint": "At least 6 to 8 hours before bed.",
         "solutionSteps": [
             "With a 5-hour half-life, caffeine consumed within 6 hours of sleep impairs deep sleep architecture.",
             "Stopping caffeine by 2:00 PM - 3:00 PM protects sleep quality."
         ],
         "commonMistake": "Drinking an energy drink at 8:00 PM and experiencing insomnia.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["nutrition", "sleep"]},

        {"id": f"{lid}-p05", "module": mod, "topic": "backup-internet-prep", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the mandatory internet contingency protocol for remote video assessments?",
         "options": [
             "Pre-configure and pair a mobile phone 4G/5G personal hotspot on your laptop, and confirm it connects seamlessly before test day",
             "Pray that home fiber never disconnects",
             "Ask neighbors for their WiFi password during the interview",
             "Use a dial-up modem"
         ],
         "correctIndex": 0, "hint": "Pre-pair and test mobile hotspot beforehand.",
         "solutionSteps": [
             "Home broadband can fail unexpectedly due to ISP maintenance or power cuts.",
             "A pre-paired mobile hotspot allows instant failover in under 15 seconds."
         ],
         "commonMistake": "Having no mobile hotspot configured when home WiFi drops mid-interview.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["hardware", "contingency"]},

        {"id": f"{lid}-p06", "module": mod, "topic": "screen-time-cutoff", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "How many minutes before bedtime should you disconnect completely from electronic screens (laptop, phone, TV) to promote natural melatonin release?",
         "answer": 60.0, "check": "float(60)", "unit": "minutes", "tolerance": 15.0,
         "hint": "At least 45 to 60 minutes.",
         "solutionSteps": [
             "Blue light from screens suppresses melatonin secretion and delays sleep onset.",
             "A 60-minute screen-free window facilitates rapid, restful sleep."
         ],
         "commonMistake": "Checking social media in bed until midnight.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["sleep-hygiene", "routine"]},

        {"id": f"{lid}-p07", "module": mod, "topic": "out-loud-rehearsal", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is practicing your STAR stories and TMAY out loud superior to reading them silently?",
         "options": [
             "Vocal delivery engages neuromuscular speech pathways, trains natural breath pacing, and identifies awkward verbal phrasing that silent reading misses",
             "Silent reading burns more calories",
             "Interviewers can tell if you read silently",
             "Talking to yourself is mandatory"
         ],
         "correctIndex": 0, "hint": "Speaking out loud trains actual verbal rhythm and phrasing.",
         "solutionSteps": [
             "What sounds smooth in your head often stumbles when spoken aloud.",
             "Vocal rehearsal builds muscle memory and executive vocal presence."
         ],
         "commonMistake": "Only reading interview notes silently without speaking.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["verbal-practice", "delivery"]},

        {"id": f"{lid}-p08", "module": mod, "topic": "pen-redundancy", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the minimum number of tested, smooth-writing black or blue pens you should pack in your folder?",
         "answer": 2.0, "check": "float(2)", "unit": "pens", "tolerance": 0.0,
         "hint": "Always carry at least 2 pens.",
         "solutionSteps": [
             "A single pen can run out of ink or fail unexpectedly.",
             "Carrying two tested pens eliminates an embarrassing scramble."
         ],
         "commonMistake": "Bringing a single dried-out pen or no pen at all.",
         "interviewFrequency": "medium", "estimatedSeconds": 10, "tags": ["logistics", "supplies"]},

        {"id": f"{lid}-p09", "module": mod, "topic": "ironing-timing", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "When should your interview attire (suit, shirt, trousers, tie, shoes) be inspected, ironed, and hung?",
         "options": [
             "The evening before (T-12 to T-16 hours)",
             "10 minutes before leaving home in the morning",
             "While walking out the door",
             "After arriving at the client office"
         ],
         "correctIndex": 0, "hint": "Prepare all clothing the evening before.",
         "solutionSteps": [
             "Ironing in the morning risks discovering stains, missing buttons, or scorch marks under severe time pressure.",
             "Evening preparation guarantees a calm, unhurried morning."
         ],
         "commonMistake": "Discovering a wrinkled or stained shirt 15 minutes before interview departure.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["grooming", "logistics"]},

        {"id": f"{lid}-p10", "module": mod, "topic": "error-notebook-top-focus", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "In the final 24-hour review block, you should focus on re-reading the top how many failure modes from your Error Notebook?",
         "answer": 20.0, "check": "float(20)", "unit": "rules", "tolerance": 5.0,
         "hint": "Top 15 to 20 failure modes.",
         "solutionSteps": [
             "Reviewing the top 20 recorded mistakes primes working memory against your most frequent traps.",
             "Attempting to re-read hundreds of entries leads to information overload."
         ],
         "commonMistake": "Trying to reread 300 pages of notes the evening before.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["error-notebook", "review"]},

        {"id": f"{lid}-p11", "module": mod, "topic": "pre-interview-dinner", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What type of dinner is recommended the evening before a major assessment day?",
         "options": [
             "A clean, balanced meal with complex carbohydrates and lean protein, avoiding overly greasy, spicy, or experimental street foods",
             "A heavy, extremely spicy biryani with street food snacks",
             "Zero food to stay hungry",
             "Three scoops of ice cream and soda"
         ],
         "correctIndex": 0, "hint": "Eat a familiar, clean, balanced dinner.",
         "solutionSteps": [
             "Greasy or unfamiliar spicy foods risk digestive distress on interview morning.",
             "A familiar, easily digestible meal supports uninterrupted sleep."
         ],
         "commonMistake": "Eating risky street food the night before an interview.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["nutrition", "health"]},

        {"id": f"{lid}-p12", "module": mod, "topic": "ps-fact-sheet-review", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Which corporate details regarding Preferred Square should be verified during the final 24-hour review?",
         "options": [
             "Gurugram HQ, core financial analytics and research offerings, founder background, and client service models",
             "The CEO's home address",
             "The brand of coffee machine in the pantry",
             "The stock price of competitor firms in 1995"
         ],
         "correctIndex": 0, "hint": "Review HQ location, core verticals, and firm background.",
         "solutionSteps": [
             "Interviewers expect basic corporate literacy about Preferred Square.",
             "Reviewing verified company facts prevents embarrassing factual blunders."
         ],
         "commonMistake": "Guessing facts about Preferred Square during the interview.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["ps-knowledge", "prep"]},

        {"id": f"{lid}-p13", "module": mod, "topic": "morning-alarm-redundancy", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "How many independent alarms (e.g., primary phone + secondary clock/family member) should be set for interview morning?",
         "answer": 2.0, "check": "float(2)", "unit": "alarms", "tolerance": 0.0,
         "hint": "Always set at least 2 alarms.",
         "solutionSteps": [
             "A phone battery can drain or update overnight, silencing single alarms.",
             "A secondary independent alarm provides foolproof redundancy."
         ],
         "commonMistake": "Setting a single alarm on a phone that runs out of battery overnight.",
         "interviewFrequency": "high", "estimatedSeconds": 10, "tags": ["logistics", "alarms"]},

        {"id": f"{lid}-p14", "module": mod, "topic": "study-block-cutoff-time", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "In a 24-hour countdown, by what hour in the evening (24-hour format, e.g., 20.0 for 8:00 PM) should all active analytical study officially stop?",
         "answer": 20.0, "check": "float(20)", "unit": "hour", "tolerance": 1.0,
         "hint": "8:00 PM (20:00).",
         "solutionSteps": [
             "Ending study by 8:00 PM allows 2-3 hours of evening decompression and dinner.",
             "This transition lowers adrenaline and facilitates natural sleep onset."
         ],
         "commonMistake": "Studying spreadsheets until 1:00 AM.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["schedule", "cutoff"]},

        {"id": f"{lid}-p15", "module": mod, "topic": "headset-preference", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is a wired USB/3.5mm headset preferred over wireless Bluetooth earbuds for high-stakes video interviews?",
         "options": [
             "Wired headsets eliminate battery depletion risks, Bluetooth pairing drops, and audio latency mid-sentence",
             "Bluetooth is forbidden by cybersecurity laws",
             "Wired headsets make your voice sound deeper",
             "Wireless earbuds block video signals"
         ],
         "correctIndex": 0, "hint": "Wired headsets eliminate battery drops and audio disconnection.",
         "solutionSteps": [
             "Wireless earbuds can run out of charge or drop Bluetooth connection during an interview.",
             "A wired connection provides rock-solid audio reliability."
         ],
         "commonMistake": "Having Bluetooth earbuds die midway through an executive interview.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["hardware", "audio"]}
    ]

    quiz_qs = [
        {"id": f"{lid}-q01", "module": mod, "topic": "t-24-core-goal", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the primary objective of the final 24-hour preparation window?",
         "options": [
             "Consolidating mastered material, locking down physical and technical logistics, and ensuring peak cognitive rest",
             "Learning 5 new statistical distribution formulas",
             "Taking four full-length mock tests",
             "Memorizing the dictionary"
         ],
         "correctIndex": 0, "hint": "Consolidate existing skills and ensure cognitive readiness.",
         "solutionSteps": [
             "The final 24 hours are for consolidation, logistics, and rest.",
             "Trying to cram new topics introduces cognitive friction and anxiety."
         ],
         "commonMistake": "Treating the final day as a crash course in new topics.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["strategy", "objectives"]},

        {"id": f"{lid}-q02", "module": mod, "topic": "morning-departure-buffer", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "How many minutes of traffic buffer should be added to estimated travel time when traveling to an in-person interview location?",
         "answer": 45.0, "check": "float(45)", "unit": "minutes", "tolerance": 15.0,
         "hint": "Add 30 to 45 minutes buffer.",
         "solutionSteps": [
             "Traffic in major business hubs (like Gurugram) is highly unpredictable.",
             "A 45-minute buffer ensures you arrive calm and collected even with road delays."
         ],
         "commonMistake": "Leaving with zero buffer and running through the lobby late.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["travel", "punctuality"]},

        {"id": f"{lid}-q03", "module": mod, "topic": "tmay-verbal-rehearsals", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "How many times should you practice your 90-second TMAY response out loud on the day before the interview?",
         "answer": 2.0, "check": "float(2)", "unit": "times", "tolerance": 1.0,
         "hint": "Twice out loud.",
         "solutionSteps": [
             "Two out-loud run-throughs lock in vocal pacing and natural breathing.",
             "Rehearsing 20 times causes vocal strain and makes the answer sound robotic."
         ],
         "commonMistake": "Over-rehearsing 50 times until you sound like a recorded tape.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["tmay", "rehearsal"]},

        {"id": f"{lid}-q04", "module": mod, "topic": "tech-audit-time", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What should be tested during the evening technical audit for a remote interview?",
         "options": [
             "Webcam framing and lighting, microphone clarity, internet speed on primary and backup hotspot, and closing all background applications",
             "Downloading video games",
             "Installing operating system updates 5 minutes before the test",
             "Testing laptop battery life while unplugged"
         ],
         "correctIndex": 0, "hint": "Test camera, mic, primary/backup internet, and close unnecessary apps.",
         "solutionSteps": [
             "Verifying hardware the evening before prevents sudden morning tech panics.",
             "Disabling background apps prevents CPU throttling and notification popups."
         ],
         "commonMistake": "Letting Windows auto-update 5 minutes before the interview starts.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["tech-audit", "hardware"]},

        {"id": f"{lid}-q05", "module": mod, "topic": "physical-document-carrier", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "In what type of carrier should your resumes and documents be transported to an in-person interview?",
         "options": [
             "A clean, rigid formal leather or leatherette document folder (padfolio)",
             "Folded in four and shoved into your trouser pocket",
             "Rolled into a tube held by a rubber band",
             "A plastic grocery bag"
         ],
         "correctIndex": 0, "hint": "Use a clean formal padfolio or document folder.",
         "solutionSteps": [
             "A formal folder keeps single-page resumes perfectly flat and crisp.",
             "Handing over a creased or folded resume creates an immediate negative impression."
         ],
         "commonMistake": "Pulling a crumpled resume out of a backpack.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["etiquette", "documents"]},

        {"id": f"{lid}-q06", "module": mod, "topic": "cramming-anxiety-link", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why does frantic late-night cramming cause test anxiety?",
         "options": [
             "It triggers elevated cortisol, which impairs the hippocampus and prefrontal cortex responsible for analytical reasoning and memory retrieval",
             "It makes the computer run slower",
             "Anxiety is caused by eating breakfast",
             "Late studying is prohibited"
         ],
         "correctIndex": 0, "hint": "Cramming spikes cortisol and impairs prefrontal cortex reasoning.",
         "solutionSteps": [
             "High cortisol directly shuts down complex analytical reasoning.",
             "Calm preparation promotes alpha-wave focus and fast working memory recall."
         ],
         "commonMistake": "Believing adrenaline from panic helps you calculate faster.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["neuroscience", "psychology"]},

        {"id": f"{lid}-q07", "module": mod, "topic": "screen-distance-target", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "In a remote webcam setup, approximately how many centimeters should your camera be from your face to achieve natural executive framing?",
         "answer": 60.0, "check": "float(60)", "unit": "cm", "tolerance": 15.0,
         "hint": "Roughly arm's length (50-70 cm).",
         "solutionSteps": [
             "An arm's length distance (50-70 cm) frames head and shoulders naturally.",
             "Sitting too close distorts facial features via wide-angle camera distortion."
         ],
         "commonMistake": "Sitting 20 cm away with your forehead filling the screen.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["webcam", "framing"]},

        {"id": f"{lid}-q08", "module": mod, "topic": "pre-interview-reading-material", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the best reading material for the final 2 hours before bed on T-24?",
         "options": [
             "A light, enjoyable non-fiction book or fiction that promotes relaxation, completely unrelated to finance or interviews",
             "A 500-page CFA Level 1 corporate finance curriculum",
             "Reading terrifying failure stories on internet forums",
             "Financial accounting regulations"
         ],
         "correctIndex": 0, "hint": "Read light, relaxing material unrelated to interviews.",
         "solutionSteps": [
             "Relaxing reading shifts brainwaves from stressful beta to calming alpha.",
             "Reading horror stories on forums spikes catastrophic anxiety."
         ],
         "commonMistake": "Scrolling through candidate rejection forums at midnight.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["mindset", "relaxation"]},

        {"id": f"{lid}-q09", "module": mod, "topic": "id-card-verification", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Which government identification should be placed in your interview bag the evening before?",
         "options": [
             "Original Aadhaar Card, Passport, or Voter ID along with a photocopy",
             "A college library card from 3 years ago",
             "A gym membership card",
             "A bus ticket"
         ],
         "correctIndex": 0, "hint": "Original government photo ID.",
         "solutionSteps": [
             "Corporate office security and test proctoring require valid official government ID.",
             "Having it packed in advance prevents morning panic at the security gate."
         ],
         "commonMistake": "Arriving at corporate reception without government photo ID.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["id", "logistics"]},

        {"id": f"{lid}-q10", "module": mod, "topic": "contingency-plan-mindset", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the core psychological benefit of completing the 24-hour checklist thoroughly?",
         "options": [
             "It externalizes operational worries, freeing 100% of conscious cognitive capacity for analytical thinking and executive presence",
             "It guarantees a job offer automatically",
             "It allows you to skip the interview",
             "It eliminates the need for math"
         ],
         "correctIndex": 0, "hint": "Externalizing logistics frees working memory for analytical performance.",
         "solutionSteps": [
             "Worrying about traffic, clothing, or pens consumes working memory.",
             "Locking down logistics creates deep psychological serenity and executive focus."
         ],
         "commonMistake": "Leaving logistics to chance and suffering mental friction.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["mindset", "executive-presence"]}
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "golden-rule-24h", "deck": "concept", "priority": "P0", "front": "What is the golden rule of T-24 hours?", "back": "Stop learning new topics; focus strictly on formula sheets, Error Notebook top 20, and vocal rehearsal."},
        {"id": f"{lid}-f02", "topic": "sleep-target", "deck": "concept", "priority": "P0", "front": "What is the non-negotiable sleep target on T-24?", "back": "7.5 to 8.0 hours of sleep; cognitive processing speed drops 4% per hour of sleep deficit."},
        {"id": f"{lid}-f03", "topic": "resume-redundancy", "deck": "concept", "priority": "P0", "front": "How many resume copies should you carry to in-person rounds?", "back": "3 pristine, single-page copies in a clean formal padfolio with two working pens."},
        {"id": f"{lid}-f04", "topic": "screen-cutoff", "deck": "concept", "priority": "P0", "front": "When should all screens be turned off before sleep?", "back": "At least 60 minutes before bed to allow melatonin release and deep sleep restoration."},
        {"id": f"{lid}-f05", "topic": "tech-contingency", "deck": "concept", "priority": "P0", "front": "What is the primary tech backup for remote interviews?", "back": "Pre-configured and paired mobile phone 4G/5G personal hotspot ready for instant failover."},
        {"id": f"{lid}-f06", "topic": "study-cutoff-time", "deck": "concept", "priority": "P0", "front": "By what time should active analytical study end on T-24?", "back": "8:00 PM (20:00) to allow dinner, decompression, and nervous system down-regulation."},
        {"id": f"{lid}-f07", "topic": "out-loud-practice", "deck": "concept", "priority": "P0", "front": "Why rehearse TMAY and STAR out loud on T-24?", "back": "Builds vocal muscle memory, trains breathing, and identifies awkward phrasing silent reading misses."},
        {"id": f"{lid}-f08", "topic": "caffeine-half-life", "deck": "concept", "priority": "P0", "front": "When should caffeine be stopped on T-24?", "back": "At least 6 hours before bed (caffeine half-life = 5.0 hours) to protect sleep architecture."},
        {"id": f"{lid}-f09", "topic": "audio-hardware", "deck": "concept", "priority": "P0", "front": "Why use wired headsets over Bluetooth earbuds?", "back": "Eliminates battery depletion, Bluetooth disconnects, and audio latency mid-sentence."},
        {"id": f"{lid}-f10", "topic": "ps-fact-check", "deck": "concept", "priority": "P0", "front": "What Preferred Square facts must be verified on T-24?", "back": "Gurugram HQ, core financial analytics and research offerings, founder background, and client service models."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "fit", "priority": "P0",
            "question": "How did you prepare yourself during the final 24 hours leading up to this interview today?",
            "whatInterviewerIsTesting": "Professional discipline, self-regulation, and executive maturity.",
            "modelAnswer": "In the final 24 hours, my focus shifted completely from intensive content cramming to logistical lockdown and cognitive priming. First, I conducted a focused review of high-leverage materials: I re-read my top 20 error rules from practice assessments, reviewed key financial valuation formulas, and rehearsed my core STAR project stories out loud twice to refine verbal conciseness. Second, I locked down all logistics: I ironed my formal attire, printed three pristine copies of my resume, and tested my technical setup with a backup mobile hotspot. Third, I prioritized cognitive recovery: I shut off all screens at 9:00 PM, ate a clean dinner, and secured 8 hours of sleep. Arriving today fully rested and logistically prepared ensures that 100% of my analytical capabilities are accessible and ready for client-level dialogue.",
            "followUps": [
                {"q": "What would you do if your primary laptop failed 30 minutes before a client meeting?", "a": "I always maintain redundant systems: my presentation slides and model sheets are synced to cloud storage, and I have a secondary device and pre-tested phone hotspot ready to connect immediately."}
            ],
            "commonMistakes": ["Bragging about staying up until 4:00 AM studying, which signals poor time management."]
        },
        {
            "id": f"{lid}-i02", "category": "fit", "priority": "P0",
            "question": "How do you manage stress and anxiety before high-stakes presentations or assessments?",
            "whatInterviewerIsTesting": "Emotional intelligence, composure under pressure, and stress management techniques.",
            "modelAnswer": "I manage pre-performance stress through structured operational routines. Anxiety usually stems from uncertainty and lack of control. By systematically controlling what is controllable—such as verifying hardware, preparing physical notes, and planning travel routes with a 45-minute buffer—I eliminate external friction. When internal nervousness arises, I use physiological tools: a 3-minute box-breathing cycle (4 seconds in, 4 seconds hold, 4 seconds out, 4 seconds hold) to lower heart rate and reduce adrenaline. Finally, I mentally reframe nervous energy as focused enthusiasm: feeling adrenaline simply means my body is primed to perform at its peak.",
            "followUps": [
                {"q": "How does this composure help when a client challenges your financial model assumptions aggressively?", "a": "It prevents defensive emotional reactions; I pause, breathe, acknowledge their perspective, and calmly walk them through the empirical sensitivity tables."}
            ],
            "commonMistakes": ["Claiming to never feel stressed or admitting to being overwhelmed by anxiety."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P0",
            "question": "What is your protocol when preparing for an important meeting with an unfamiliar corporate client?",
            "whatInterviewerIsTesting": "Client preparation discipline, corporate research methodology, and professional rigor.",
            "modelAnswer": "My client preparation protocol follows three steps: First, Corporate Intelligence: I research the client's business model, recent quarterly financial filings, leadership team, and industry tailwinds or headwinds. Second, Agenda and Deliverable Audit: I review the exact objective of the meeting, verify that all exhibits and financial models are cross-checked for mathematical integrity, and anticipate the top three tough questions they might ask. Third, Executive Rehearsal: I outline our core recommendation using the Pyramid Principle—leading with the answer first—and prepare backup exhibits for deep-dive technical questions. Entering the room with thorough research and anticipated answers builds immediate credibility.",
            "followUps": [
                {"q": "How do you handle a situation where a client asks a question you don't know the answer to?", "a": "I never bluff or guess; I state: 'I don't have that exact metric in front of me right now, but I will verify the data with our research team and follow up with a precise answer by 3:00 PM today.'"}
            ],
            "commonMistakes": ["Saying you just 'wing it' or prepare 5 minutes beforehand."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

# =============================================================================
# 4. m12-final-2h-checklist (P0)
# =============================================================================
def build_m12_final_2h_checklist():
    lid = "m12-final-2h-checklist"
    mod = "m12"

    mdx = '''---
id: m12-final-2h-checklist
module: m12
title: "Final 2-Hour Checklist"
priority: P0
estMinutes: 15
prerequisites: [m12-final-24h-checklist]
days: [13]
jd: "Execute the immediate 2-hour pre-interview countdown: vocal warm-up, mindset reset, physiological regulation, and in-room composure"
summary: "Final 120-minute operational protocol: punctual arrival buffers, the 5-minute cognitive warm-up, box-breathing to neutralize cortisol, executive posture calibration, and the psychological reset between interview rounds."
---

## TL;DR

<TLDR>

- **T - 120 Minutes (Travel & Arrival):** Arrive at the office lobby or enter your private testing room exactly $45$ to $60$ minutes before the scheduled start time. Settle in, use the restroom, check grooming in the mirror, and drink room-temperature water.
- **T - 60 Minutes (The 5-Minute Warm-Up Drill):**
  - Deliver your 90-second TMAY out loud once to warm up vocal cords.
  - Recite 5 core formulas from memory (WACC, DuPont ROE, CAGR, Enterprise Value, Break-Even).
  - Review the titles and punchlines of your 2 strongest STAR stories.
- **T - 30 Minutes (Physiological Regulation):** Practice **Box Breathing** ($4\\text{s in} - 4\\text{s hold} - 4\\text{s out} - 4\\text{s hold}$) for 3 minutes to activate the parasympathetic nervous system and lower resting heart rate.
- **T - 10 Minutes (Posture & Executive Presence):** Sit upright with spine straight, shoulders back, feet flat on the floor, hands visible resting calmly on the table.
- **Between Interview Rounds:** The **Amensia Rule**—completely forget the previous round. Whether you nailed it or stumbled on a question, carry zero emotional residue into the next partner's room.

</TLDR>

## Learning objectives

- Execute the final 120-minute countdown protocol with precise time management.
- Warm up vocal cords and working memory using the 5-Minute Cognitive Drill.
- Apply physiological regulation techniques (Box Breathing, posture grounding) to control acute stress.
- Calibrate executive presence and open body language before entering the interview room.
- Apply the psychological reset protocol between back-to-back interview rounds.

## Why this matters at PS

At Preferred Square Analytics, analysts represent the firm in high-stakes presentations before corporate CFOs and private equity partners. Entering a boardroom with flushed, frantic energy signals amateurism; entering with steady breathing, calm posture, and grounded composure commands immediate respect. How you manage yourself in the final 120 minutes dictates your presence in the first 60 seconds of the interview.

## L0 Intuition

Imagine a concert pianist stepping onto the stage at Carnegie Hall. Do they sprint through the stage door out of breath, hastily unpack their sheet music, and slam their hands onto the keys? Or do they stretch their fingers backstage, take three deep diaphragmatic breaths, adjust the piano bench calmly, and begin with serene precision?

The final 2 hours are your **backstage green room**. Everything you do in this window—your physical arrival, your water intake, your breathing, and your mental stillness—is designed to transition you from frantic preparation mode into serene executive execution.

## L1 Mechanics

### 1. The 120-Minute Pre-Interview Protocol

$$\\begin{array}{lll}
\\hline
\\textbf{Time} & \\textbf{Milestone} & \\textbf{Concrete Protocol} \\\\
\\hline
\\text{T - 120 to T - 60 min} & \\text{Punctual Arrival} & \\text{Arrive 45-60 min early; lobby check-in; mirror grooming check} \\\\
\\text{T - 60 to T - 30 min} & \\text{5-Minute Warm-Up} & \\text{Vocalize TMAY; review 5 formulas; sip 200 ml room-temp water} \\\\
\\text{T - 30 to T - 10 min} & \\text{Box Breathing} & \\text{3 min cyclic breathing (4s-4s-4s-4s); put away all notes} \\\\
\\text{T - 10 to T - 0 min} & \\text{Executive Grounding} & \\text{Feet flat, spine tall, shoulders relaxed, smile, eye contact ready} \\\\
\\hline
\\end{array}$$

### 2. The 5-Minute Cognitive Warm-Up Formula

1. **Vocal Warm-Up (90 seconds):** Recite TMAY out loud in a quiet space (stairwell or private room) at 120 words per minute.
2. **Formula Retrieval (90 seconds):** Write down or mentally recite:
   $$WACC = \\left(\\frac{E}{V}\\right) K_e + \\left(\\frac{D}{V}\\right) K_d (1 - t)$$
   $$\\text{DuPont ROE} = \\text{Net Margin} \\times \\text{Asset Turnover} \\times \\text{Equity Multiplier}$$
   $$\\text{Enterprise Value} = \\text{Equity Value} + \\text{Total Debt} - \\text{Cash} + \\text{Minority Interest} - \\text{Associates}$$
3. **STAR Anchor (60 seconds):** Mentally recall your top leadership story and your top data crisis story.
4. **Mindset Reset (60 seconds):** Close your eyes and visualize a calm, collaborative dialogue with the interviewer.

## L2 Worked examples

<WorkedExample
  title="Example 1: Punctual Arrival Buffer Timing"
  time="3 min"
  difficulty="medium"
>

An interview is scheduled for 10:00 AM at Preferred Square's Gurugram office. Normal travel time is 35 minutes. An analyst plans a 45-minute traffic buffer and targets arriving at the lobby 40 minutes before the interview. At what time should they depart home?

$$\\text{Target arrival} = 10:00 - 40 \\text{ min} = 9:20 \\text{ AM}$$
$$\\text{Departure} = 9:20 - (35 + 45) \\text{ min} = 9:20 - 80 \\text{ min} = 8:00 \\text{ AM}$$

<Result expr="8" value={8} />

</WorkedExample>

<WorkedExample
  title="Example 2: Box Breathing Cycles"
  time="3 min"
  difficulty="medium"
>

One box breathing cycle consists of 4 seconds inhale, 4 seconds hold, 4 seconds exhale, and 4 seconds hold (total 16 seconds). How many complete cycles are performed in a 3-minute physiological regulation session?

$$\\text{Total seconds} = 3 \\times 60 = 180 \\text{ seconds}$$
$$\\text{Cycle duration} = 4 + 4 + 4 + 4 = 16 \\text{ seconds}$$
$$\\text{Cycles} = \\frac{180}{16} = 11.25 \\text{ cycles}$$

<Result expr="round(180 / 16, 2)" value={11.25} />

</WorkedExample>

<WorkedExample
  title="Example 3: Hydration Volume Pacing"
  time="3 min"
  difficulty="medium"
>

A candidate drinks 250 ml of water at T-90 minutes and 150 ml at T-30 minutes. What is their total pre-interview hydration volume in milliliters?

$$\\text{Total Water} = 250 + 150 = 400 \\text{ ml}$$

<Result expr="250 + 150" value={400} />

</WorkedExample>

<WorkedExample
  title="Example 4: Words Per Minute Delivery Calibration"
  time="3 min"
  difficulty="medium"
>

A candidate's TMAY response contains 180 words. If delivered at an optimal, measured executive pace of 120 words per minute, exactly how many seconds will the response take?

$$\\text{Duration} = \\frac{180}{120} \\times 60 = 1.5 \\times 60 = 90.0 \\text{ seconds}$$

<Result expr="int(180 / 120 * 60)" value={90} />

</WorkedExample>

<WorkedExample
  title="Example 5: Inter-Round Psychological Reset Time"
  time="3 min"
  difficulty="medium"
>

Between Round 1 (Technical) and Round 2 (Partner Fit), there is a 15-minute transition window. The candidate spends 3 minutes on restroom/grooming, 4 minutes drinking water and box breathing, and 3 minutes reviewing partner names. How many minutes of pure mental stillness remain before the partner enters?

$$\\text{Stillness} = 15 - (3 + 4 + 3) = 15 - 10 = 5 \\text{ minutes}$$

<Result expr="15 - 3 - 4 - 3" value={5} />

</WorkedExample>
## Common mistakes

| Mistake | Why it happens | Better practice |
| :--- | :--- | :--- |
| **Frantic 11th-Hour Reading** | Reading notes in the lobby 2 minutes before your name is called. | Put away all notes 30 minutes before. Reading spikes cortisol and induces panic. |
| **Excessive Cold Water / Coffee** | Chugging iced coffee or ice water right before speaking. | Drink room-temperature water. Cold drinks constrict vocal cords; coffee spikes heart rate. |
| **Rushing Through the Door** | Running up stairs and entering the room sweating and out of breath. | Arrive 45 min early; sit calmly in the lobby for 15 minutes before the round starts. |
| **Carrying Emotional Residue** | Mourning a stumble from Round 1 during Round 2. | Adopt the Amnesia Rule: every round is a fresh, independent assessment with zero memory of the past. |

## Practice questions

<PracticeSet lesson="m12-final-2h-checklist" />

## Mini quiz

<MiniQuiz lesson="m12-final-2h-checklist" />

## L3 Interview angle

<InterviewAngle lesson="m12-final-2h-checklist" />

In the opening 60 seconds of any interview, executive interviewers subconsciously evaluate **poise and emotional grounding**:
- Does the candidate make warm, direct eye contact with a genuine smile?
- Is their handshake or greeting steady, unhurried, and confident?
- When asked the opening question, do they take a calm 2-second breath before answering, or do they blurt out nervous words immediately?

Mastering the final 2-hour countdown guarantees that you project unshakeable executive maturity from your very first word.

## Further reading

<FurtherReading items={[
  { link: "case-interview-vc", note: "Case interview and behavioral execution guides." },
  { link: "preplounge", note: "Consulting assessment and interview frameworks." }
]} />
'''

    practice_qs = [
        {"id": f"{lid}-p01", "module": mod, "topic": "arrival-buffer-time", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "How many minutes before your scheduled interview time should you arrive at the company reception lobby?",
         "answer": 45.0, "check": "float(45)", "unit": "minutes", "tolerance": 15.0,
         "hint": "Arrive 30 to 45 minutes early.",
         "solutionSteps": [
             "Arriving 30-45 minutes early buffers against security desk delays and elevator queues.",
             "It provides a vital window to check grooming, breathe, and center yourself."
         ],
         "commonMistake": "Arriving 2 minutes before the interview in a sweat.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["punctuality", "logistics"]},

        {"id": f"{lid}-p02", "module": mod, "topic": "notes-cutoff-time", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "How many minutes before the interview starts should you permanently close and pack away all study notes and cheat sheets?",
         "answer": 30.0, "check": "float(30)", "unit": "minutes", "tolerance": 5.0,
         "hint": "Put all notes away 30 minutes before.",
         "solutionSteps": [
             "Reviewing notes right outside the interview room induces acute anxiety and mental clutter.",
             "Closing notes 30 minutes prior allows working memory to settle into calm retrieval mode."
         ],
         "commonMistake": "Reading flashcards in the hallway as the interviewer opens the door.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["mindset", "timing"]},

        {"id": f"{lid}-p03", "module": mod, "topic": "box-breathing-cadence", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "In standard Box Breathing, how many seconds should each phase (inhale, hold, exhale, hold) last?",
         "answer": 4.0, "check": "float(4)", "unit": "seconds", "tolerance": 0.0,
         "hint": "4 seconds per phase.",
         "solutionSteps": [
             "The 4-4-4-4 rhythm is scientifically proven to activate the parasympathetic nervous system.",
             "It rapidly lowers heart rate and suppresses the acute cortisol response."
         ],
         "commonMistake": "Taking fast, shallow chest breaths that increase adrenaline.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["breathing", "physiology"]},

        {"id": f"{lid}-p04", "module": mod, "topic": "water-temperature", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why should you drink room-temperature water rather than ice water before speaking in an interview?",
         "options": [
             "Ice water constricts the vocal cords and throat muscles, causing vocal strain, pitch tightness, and throat-clearing",
             "Ice water causes instant memory loss",
             "Ice is considered unprofessional in consulting",
             "Room-temperature water tastes sweeter"
         ],
         "correctIndex": 0, "hint": "Cold water tightens vocal cords; room temperature relaxes them.",
         "solutionSteps": [
             "Cold liquids cause laryngeal constriction, leading to a shaky or raspy voice.",
             "Room-temperature water hydrates the vocal tract smoothly."
         ],
         "commonMistake": "Chugging iced water in the lobby right before speaking.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["vocal-health", "physiology"]},

        {"id": f"{lid}-p05", "module": mod, "topic": "amnesia-rule-definition", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the 'Amnesia Rule' between consecutive interview rounds?",
         "options": [
             "Completely resetting your mental state and carrying zero emotional baggage (neither euphoria nor regret) from the previous round into the next",
             "Forgetting your own name",
             "Forgetting all accounting formulas",
             "Pretending you have never met anyone"
         ],
         "correctIndex": 0, "hint": "Treat each round as a fresh, independent evaluation.",
         "solutionSteps": [
             "Each interviewer evaluates you with fresh eyes and an independent scorecard.",
             "Dwelling on a previous stumble ruins your presence in subsequent rounds."
         ],
         "commonMistake": "Looking depressed in Round 2 because of a stumble in Round 1.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["mindset", "resilience"]},

        {"id": f"{lid}-p06", "module": mod, "topic": "posture-grounding", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the optimal physical posture when seated at the interview table?",
         "options": [
             "Spine straight, shoulders relaxed and open, both feet flat on the floor, and hands resting naturally on the table",
             "Slouching back in the chair with arms crossed over your chest",
             "Leaning forward with your face 10 cm from the interviewer",
             "Resting your chin on your hands"
         ],
         "correctIndex": 0, "hint": "Upright spine, open shoulders, feet flat on the floor.",
         "solutionSteps": [
             "Feet flat on the floor grounds your physical balance and prevents chair swiveling.",
             "An open chest expands lung capacity, supporting steady, confident vocal projection."
         ],
         "commonMistake": "Slouching back or nervously swiveling the office chair.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["body-language", "presence"]},

        {"id": f"{lid}-p07", "module": mod, "topic": "vocal-pace-target", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What is the recommended verbal delivery speed in words per minute for calm, articulate executive communication?",
         "answer": 120.0, "check": "float(120)", "unit": "wpm", "tolerance": 15.0,
         "hint": "Roughly 110 to 130 words per minute.",
         "solutionSteps": [
             "Adrenaline tempts candidates to speak at 160-180 words per minute, sounding rushed.",
             "A measured pace of 120 wpm conveys authority, clarity, and executive control."
         ],
         "commonMistake": "Machine-gunning answers at 200 words per minute without breathing.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["speaking-pace", "communication"]},

        {"id": f"{lid}-p08", "module": mod, "topic": "opening-pause-seconds", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "When the interviewer finishes asking a question, how many seconds should you deliberately pause before speaking?",
         "answer": 2.0, "check": "float(2)", "unit": "seconds", "tolerance": 1.0,
         "hint": "Pause 2 to 3 seconds.",
         "solutionSteps": [
             "A 2-second pause demonstrates active listening and analytical composure.",
             "Blurting out an immediate reply signals impulsivity and superficial thinking."
         ],
         "commonMistake": "Interrupting or speaking the instant the interviewer stops talking.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["composure", "active-listening"]},

        {"id": f"{lid}-p09", "module": mod, "topic": "grooming-mirror-check", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What should be verified during the restroom mirror check upon arrival at the interview location?",
         "options": [
             "Tie straight, collar centered, jacket buttoned properly, hair neat, teeth clean, and jacket lint-free",
             "Whether the restroom has gold fixtures",
             "Taking a selfie for social media",
             "Practicing handshakes with the mirror"
         ],
         "correctIndex": 0, "hint": "Check tie, collar, hair, teeth, and attire alignment.",
         "solutionSteps": [
             "Wind or travel can dislodge ties, collars, or hair.",
             "A quick 60-second mirror check ensures flawless visual polish before entering."
         ],
         "commonMistake": "Walking into the interview room with an untucked shirt or crooked tie.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["grooming", "appearance"]},

        {"id": f"{lid}-p10", "module": mod, "topic": "warm-up-formula-count", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "In the 5-Minute Cognitive Warm-Up, how many foundational financial formulas should you mentally recite to activate analytical recall?",
         "answer": 5.0, "check": "float(5)", "unit": "formulas", "tolerance": 0.0,
         "hint": "5 core formulas (WACC, DuPont ROE, CAGR, EV, Break-Even).",
         "solutionSteps": [
             "Reciting 5 core formulas primes working memory for rapid mathematical retrieval.",
             "It transitions your brain from passive waiting to active quantitative sharpness."
         ],
         "commonMistake": "Staring blankly at your phone until the interview starts.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["warm-up", "formulas"]},

        {"id": f"{lid}-p11", "module": mod, "topic": "phone-silencing-protocol", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the proper protocol for your mobile phone during an in-person or remote interview?",
         "options": [
             "Set to completely silent (vibration OFF or powered off) and placed out of sight inside your zipped bag",
             "Left on vibrate on the table in front of you",
             "Set to loud so you don't miss calls from other recruiters",
             "Held in your hand"
         ],
         "correctIndex": 0, "hint": "Completely silent with vibration disabled, tucked away inside your bag.",
         "solutionSteps": [
             "A vibrating phone on a wooden table makes a loud buzzing noise that shatters focus.",
             "Disabling vibration completely eliminates interruptions."
         ],
         "commonMistake": "Leaving phone on vibrate on the table and having it buzz mid-answer.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["etiquette", "phone"]},

        {"id": f"{lid}-p12", "module": mod, "topic": "handshake-hygiene", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "If your hands tend to get clammy or cold from nervous adrenaline, what is the best immediate remedy before entering?",
         "options": [
             "Wash hands with warm water in the restroom, dry thoroughly with a towel, and keep them in your pockets with a clean tissue until entering",
             "Wipe your hands on your trousers while walking toward the interviewer",
             "Refuse to shake hands",
             "Wear wool winter gloves"
         ],
         "correctIndex": 0, "hint": "Warm water wash and thorough drying before entering.",
         "solutionSteps": [
             "Warm water restores peripheral circulation to cold, nervous hands.",
             "Drying thoroughly ensures a warm, confident, professional handshake."
         ],
         "commonMistake": "Offering a cold, damp, limp handshake.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["handshake", "presence"]},

        {"id": f"{lid}-p13", "module": mod, "topic": "eye-contact-ratio", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "What percentage of the time should you maintain natural, warm eye contact with the interviewer while speaking?",
         "answer": 75.0, "check": "float(75)", "unit": "%", "tolerance": 10.0,
         "hint": "Roughly 70% to 80% of the time.",
         "solutionSteps": [
             "Maintaining 70-80% eye contact signals honesty, confidence, and engagement.",
             "Brief natural breaks (looking down at notes) prevent an uncomfortable, unblinking stare."
         ],
         "commonMistake": "Staring at the ceiling or floor while speaking.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["eye-contact", "body-language"]},

        {"id": f"{lid}-p14", "module": mod, "topic": "pre-interview-sugar-crash", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why should you avoid eating a chocolate bar or sugary pastry 20 minutes before your interview?",
         "options": [
             "A rapid spike in blood glucose triggers an insulin surge, causing a severe energy and cognitive crash 30-45 minutes later during the interview",
             "Sugar breaks the interview rules",
             "Chocolate permanently stains teeth",
             "Sugar prevents speaking"
         ],
         "correctIndex": 0, "hint": "Sugary snacks cause an insulin spike followed by an acute cognitive crash.",
         "solutionSteps": [
             "Simple sugars cause blood glucose instability and mental brain fog.",
             "A small handful of almonds or slow-burning complex carbs provides stable glucose."
         ],
         "commonMistake": "Eating candy right before an interview and crashing mid-case.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["nutrition", "energy"]},

        {"id": f"{lid}-p15", "module": mod, "topic": "closing-question-prep", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "When the interviewer asks 'Do you have any questions for us?' at the end, what is the best approach?",
         "options": [
             "Ask 2 thoughtful, specific questions regarding Preferred Square's analytical methodology, recent market engagements, or team mentorship culture",
             "Say 'Nope, you answered everything!'",
             "Ask 'How much salary will you give me?'",
             "Ask 'What time can I go home every day?'"
         ],
         "correctIndex": 0, "hint": "Ask thoughtful questions about methodology, engagements, or mentorship.",
         "solutionSteps": [
             "Having zero questions signals lack of genuine interest in Preferred Square.",
             "Thoughtful inquiries about analytical workstreams leave a lasting executive impression."
         ],
         "commonMistake": "Saying you have no questions or asking immediately about vacation time.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["closing-questions", "impression"]}
    ]

    quiz_qs = [
        {"id": f"{lid}-q01", "module": mod, "topic": "arrival-time-window", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the recommended arrival window at the company building lobby?",
         "options": [
             "30 to 45 minutes before the scheduled interview time",
             "5 minutes after the interview starts",
             "3 hours early so you can sit in the lobby all morning",
             "Exactly on the second"
         ],
         "correctIndex": 0, "hint": "30 to 45 minutes early.",
         "solutionSteps": [
             "30-45 minutes accommodates building security and elevator queues comfortably.",
             "Arriving more than an hour early can make the front desk and interviewers feel pressured."
         ],
         "commonMistake": "Cutting arrival so close that any small elevator delay makes you late.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["timing", "etiquette"]},

        {"id": f"{lid}-q02", "module": mod, "topic": "box-breathing-duration", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "How many minutes of continuous box breathing are recommended to achieve measurable parasympathetic nervous system calm?",
         "answer": 3.0, "check": "float(3)", "unit": "minutes", "tolerance": 1.0,
         "hint": "Approximately 3 minutes.",
         "solutionSteps": [
             "3 minutes of controlled cyclic breathing lowers blood pressure and resting heart rate.",
             "It rapidly dampens the acute adrenaline surge before entering the room."
         ],
         "commonMistake": "Taking 2 quick breaths and declaring that breathing exercises don't work.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["breathing", "physiology"]},

        {"id": f"{lid}-q03", "module": mod, "topic": "amnesia-benefit", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is the Amnesia Rule critical for back-to-back consulting interview rounds?",
         "options": [
             "It prevents psychological contamination where negative self-talk from a minor error in Round 1 sabotages your performance in Round 2",
             "It helps you forget the interviewers' names",
             "It is required by testing standards",
             "It clears your computer memory"
         ],
         "correctIndex": 0, "hint": "Prevents error contamination across rounds.",
         "solutionSteps": [
             "Interview candidates often self-reject in Round 2 after an imperfect Round 1.",
             "In reality, interviewers frequently calibrate stumbles leniently if subsequent rounds excel."
         ],
         "commonMistake": "Carrying depression from an imperfect technical question into the partner fit round.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["mindset", "resilience"]},

        {"id": f"{lid}-q04", "module": mod, "topic": "warm-up-tmay-delivery", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "In the 5-minute pre-interview cognitive warm-up, how many seconds should your vocalized TMAY run-through take?",
         "answer": 90.0, "check": "float(90)", "unit": "seconds", "tolerance": 15.0,
         "hint": "Around 90 seconds (1.5 minutes).",
         "solutionSteps": [
             "A concise 90-second delivery primes vocal resonance and breath control.",
             "It ensures you don't ramble into a 5-minute biography during the actual opening."
         ],
         "commonMistake": "Letting TMAY wander into a 4-minute unstructured story.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["tmay", "warm-up"]},

        {"id": f"{lid}-q05", "module": mod, "topic": "handshake-firmness", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the professional standard for an in-person business handshake?",
         "options": [
             "Firm, web-to-web contact with 2 confident pumps, maintaining direct eye contact and a warm smile",
             "A bone-crushing grip designed to assert physical dominance",
             "A limp, two-finger 'dead fish' touch",
             "A fist bump"
         ],
         "correctIndex": 0, "hint": "Firm, web-to-web, 2 pumps with eye contact and a smile.",
         "solutionSteps": [
             "A proper web-to-web connection projects warmth, confidence, and executive equality.",
             "Extreme firmness or extreme limpness both project social awkwardness."
         ],
         "commonMistake": "Offering a limp fingertips-only handshake.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["handshake", "presence"]},

        {"id": f"{lid}-q06", "module": mod, "topic": "hydration-volume", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "Approximately how many milliliters of water should you sip 30 minutes before the interview to keep vocal cords hydrated without triggering an urgent bathroom need?",
         "answer": 150.0, "check": "float(150)", "unit": "ml", "tolerance": 50.0,
         "hint": "Roughly 150 ml (a small cup).",
         "solutionSteps": [
             "Sipping 100-150 ml coats the throat and moistens vocal cords.",
             "Gulping 500 ml right before the round triggers bathroom urges midway through a case."
         ],
         "commonMistake": "Chugging a whole 1-liter bottle 10 minutes before entering.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["hydration", "health"]},

        {"id": f"{lid}-q07", "module": mod, "topic": "pre-interview-caffeine-spike", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What happens if you drink a double espresso 15 minutes before walking into an interview room?",
         "options": [
             "Adrenaline compounds with caffeine, causing hand tremors, rapid heart rate, dry mouth, and scattered speech delivery",
             "You immediately gain 50 IQ points",
             "Your voice becomes magically hypnotic",
             "It slows down time"
         ],
         "correctIndex": 0, "hint": "Caffeine plus interview adrenaline triggers physical tremors and racing thoughts.",
         "solutionSteps": [
             "Pre-interview adrenaline already elevates your sympathetic nervous system.",
             "Adding high-dose caffeine causes severe physical jitters and rapid, breathless speaking."
         ],
         "commonMistake": "Using caffeine as a crutch right before high-stakes rounds.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["caffeine", "physiology"]},

        {"id": f"{lid}-q08", "module": mod, "topic": "in-room-water-glass", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "If the interviewer offers you a glass of water when you sit down, what should you do?",
         "options": [
             "Accept with a polite 'Thank you, I appreciate it' and place it within easy reach on the table",
             "Refuse aggressively to prove you are tough",
             "Chug the entire glass in one gulp immediately",
             "Inspect the glass with a magnifying glass"
         ],
         "correctIndex": 0, "hint": "Accept politely and place it within reach.",
         "solutionSteps": [
             "Accepting hospitality establishes natural rapport and conversational ease.",
             "Having water on the table gives you a natural tactical pause if your throat gets dry."
         ],
         "commonMistake": "Refusing water and then suffering a dry coughing fit during a case answer.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["etiquette", "rapport"]},

        {"id": f"{lid}-q09", "module": mod, "topic": "pre-interview-posture-recalibration", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "How many minutes before the interview should you calibrate your final seated executive posture?",
         "answer": 10.0, "check": "float(10)", "unit": "minutes", "tolerance": 3.0,
         "hint": "In the final 10 minutes.",
         "solutionSteps": [
             "Calibrating posture 10 minutes before embeds muscular alignment.",
             "It ensures you don't enter the room feeling stiff or awkward."
         ],
         "commonMistake": "Slouching over your phone until the exact second your name is called.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["posture", "presence"]},

        {"id": f"{lid}-q10", "module": mod, "topic": "interview-end-gratitude", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the proper concluding remark as you stand up at the end of an interview?",
         "options": [
             "Look the interviewer in the eye, smile, shake hands firmly, and say: 'Thank you for your time today, I really enjoyed learning more about Preferred Square's analytical work.'",
             "Ask 'Did I pass?'",
             "Sprint out of the room immediately",
             "Complain about how hard the questions were"
         ],
         "correctIndex": 0, "hint": "Thank them warmly, smile, shake hands, and express genuine appreciation.",
         "solutionSteps": [
             "A confident, warm departure cements a lasting positive impression.",
             "Desperation or anxiety at the exit destroys a previously strong performance."
         ],
         "commonMistake": "Awkwardly asking 'So how did I do?' or running out of the room.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["departure", "executive-presence"]}
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "arrival-buffer", "deck": "concept", "priority": "P0", "front": "When should you arrive for an interview?", "back": "Arrive 30 to 45 minutes early at the company reception lobby to buffer security and elevators."},
        {"id": f"{lid}-f02", "topic": "notes-cutoff", "deck": "concept", "priority": "P0", "front": "When do you permanently pack away all notes?", "back": "30 minutes before the interview; late cramming spikes cortisol and induces mental clutter."},
        {"id": f"{lid}-f03", "topic": "box-breathing", "deck": "concept", "priority": "P0", "front": "What is the Box Breathing protocol?", "back": "3 minutes of 4s inhale - 4s hold - 4s exhale - 4s hold to activate parasympathetic calm."},
        {"id": f"{lid}-f04", "topic": "room-temp-water", "deck": "concept", "priority": "P0", "front": "Why drink room-temperature water before speaking?", "back": "Ice water constricts vocal cords causing pitch tightness; room-temp water smoothly hydrates vocal cords."},
        {"id": f"{lid}-f05", "topic": "amnesia-rule", "deck": "concept", "priority": "P0", "front": "What is the Amnesia Rule between rounds?", "back": "Treat each round as a completely fresh evaluation; carry zero emotional residue from earlier rounds."},
        {"id": f"{lid}-f06", "topic": "executive-posture", "deck": "concept", "priority": "P0", "front": "What is seated executive posture?", "back": "Spine upright, shoulders open, feet flat on the floor, and hands resting naturally on the table."},
        {"id": f"{lid}-f07", "topic": "speaking-pace", "deck": "concept", "priority": "P0", "front": "What is optimal executive speaking speed?", "back": "120 words per minute; adrenaline tempts candidates to rush at 180 wpm."},
        {"id": f"{lid}-f08", "topic": "opening-pause", "deck": "concept", "priority": "P0", "front": "How long should you pause before answering a question?", "back": "A deliberate 2-second pause demonstrates composure and structured thinking."},
        {"id": f"{lid}-f09", "topic": "5min-warmup", "deck": "concept", "priority": "P0", "front": "What is the 5-Minute Cognitive Warm-Up?", "back": "90s vocalize TMAY out loud, 90s recite 5 core formulas, 60s recall top 2 STAR stories, 60s mental visualization."},
        {"id": f"{lid}-f10", "topic": "phone-discipline", "deck": "concept", "priority": "P0", "front": "What is the in-interview phone rule?", "back": "Set to 100% silent (vibration OFF or powered down) and stored inside your zipped bag."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "fit", "priority": "P0",
            "question": "Walk me through how you mentally prepare in the final 30 minutes before walking into a high-stakes interview or client pitch.",
            "whatInterviewerIsTesting": "Self-regulation, emotional maturity, and personal performance rituals.",
            "modelAnswer": "In the final 30 minutes, I follow a disciplined three-stage transition ritual: First, Cognitive Shutdown: At the 30-minute mark, I permanently close all notes and cheat sheets. Reviewing formulas at the last minute induces panic; trusting my preparation allows my working memory to settle into a receptive state. Second, Physiological Regulation: I find a quiet space and perform 3 minutes of Box Breathing—a 4-second inhale, 4-second hold, 4-second exhale, 4-second hold cycle. This lowers my resting heart rate, reduces cortisol, and prevents vocal shakiness. Third, Executive Posture Calibration: 10 minutes before entering, I sit with an upright spine, open shoulders, and feet flat on the floor, sip room-temperature water, and smile. This deliberate physical grounding ensures that when I enter the room, I project calm authority and warm presence from my opening greeting.",
            "followUps": [
                {"q": "What happens if the interview starts 20 minutes late and you are kept waiting in the lobby?", "a": "Delays happen frequently in consulting when partner meetings run over; I remain calm, maintain my seated posture, continue diaphragmatic breathing, and avoid impatiently checking my phone."}
            ],
            "commonMistakes": ["Admitting to frantically cramming notes in the lobby or showing impatience with delays."]
        },
        {
            "id": f"{lid}-i02", "category": "fit", "priority": "P0",
            "question": "Suppose you just finished a case interview round and you know you made a calculation error that the interviewer pointed out. How do you prepare for the partner round starting in 10 minutes?",
            "whatInterviewerIsTesting": "Resilience, cognitive compartmentalization, and emotional stamina.",
            "modelAnswer": "I apply what I call the 'Amnesia Rule.' In professional analytics, dwelling on a spilled variable while a new client meeting is starting is fatal. I take three immediate steps: First, I use the first 2 minutes in the restroom to wash my hands with cold water and physically reset. Second, I consciously compartmentalize: I tell myself, 'Round 1 is submitted and cannot be rewritten. This next partner has never seen my previous round and is evaluating me with a completely blank scorecard.' Third, I take four deep breaths, drink a sip of water, and enter Round 2 with 100% focused energy and zero defensive body language. Many candidates fail not because of an error in Round 1, but because they carry defeatist energy into Round 2. Maintaining unshakeable poise across rounds is the true test of executive maturity.",
            "followUps": [
                {"q": "What if the second interviewer asks how the first round went?", "a": "I answer with professional transparency and optimism: 'It was an engaging, challenging case! We tackled an M&A synergy model—I had to recalibrate one calculation mid-way, but we reached a solid recommendation, and I'm energized for our discussion now.'"}
            ],
            "commonMistakes": ["Pouting, looking defeated, or blaming the previous interviewer."]
        },
        {
            "id": f"{lid}-i03", "category": "fit", "priority": "P0",
            "question": "Why is pause discipline (waiting 2 seconds before speaking) so important in analytical client meetings?",
            "whatInterviewerIsTesting": "Executive presence, active listening, and impulse control.",
            "modelAnswer": "Pause discipline serves two critical executive functions: First, Psychological Signal: Blurting out an answer the instant a stakeholder stops speaking conveys nervous insecurity and suggests you were simply waiting to speak rather than actively listening. A calm 2-second pause demonstrates confidence, thoughtfulness, and comfort with silence. Second, Structural Quality: In financial consulting, top-of-mind impulsive answers are almost always unstructured. A 2-second pause gives your prefrontal cortex time to organize thoughts using the Pyramid Principle—formulating the governing conclusion first followed by three supporting rationale pillars. In client presentations, a deliberate 2-second pause transforms an ordinary answer into an authoritative recommendation.",
            "followUps": [
                {"q": "What do you do if you need more than 2 seconds to structure a complex quantitative response?", "a": "I explicitly ask for permission: 'That is a nuanced valuation question; let me take 30 seconds to structure our approach on scratch paper.' That turns silence into respected analytical rigor."}
            ],
            "commonMistakes": ["Thinking silence is awkward or filling every second with 'um' and 'uh'."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

if __name__ == '__main__':
    print("Building Module 12 Part 2...")
    build_m12_final_24h_checklist()
    build_m12_final_2h_checklist()
    print("Part 2 Complete!")
