"""
Batch 8 Part 1: Module 11 (Interview Readiness)
7 Lessons (All P0):
1. m11-ps-research-checklist
2. m11-ctc-clarification
3. m11-internship-cgpa-cs-finance
4. m11-hr-bank-star
5. m11-tmay-why-answers
6. m11-story-bank
7. m11-etiquette-logistics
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
# 1. m11-ps-research-checklist (P0)
# =============================================================================
def build_m11_ps_research_checklist():
    lid = "m11-ps-research-checklist"
    mod = "m11"

    mdx = '''---
id: m11-ps-research-checklist
module: m11
title: "PS Research Checklist"
priority: P0
estMinutes: 45
prerequisites: [m11-jd-decoder]
days: [2]
jd: "Conduct institutional company research on Preferred Square Analytics to tailor interview narratives and technical framing"
summary: "Systematic company research checklist for Preferred Square Analytics: corporate overview, service delivery verticals, leadership profiles, client segments, Gurugram office operations, and high-impact questions for the Pre-Placement Talk."
---

## TL;DR

<TLDR>

- **Company Identity:** Preferred Square Analytics Pvt. Ltd. is a specialized research, analytics, and business consulting advisory firm based in Sector 48, Gurugram (Haryana).
- **Core Value Proposition:** PS acts as an extended analytical workbench for global investment funds, private equity sponsors, management consultancies, and corporate M&A teams.
- **Service Verticals:**
  1. **Financial Modeling & Valuation:** DCF, LBO, three-statement integration, and trading comparables.
  2. **Commercial Due Diligence (CDD):** Market sizing, competitor benchmarking, and industry landscape decks.
  3. **Portfolio Monitoring & BI:** KPI tracking, dashboard automation (Power BI / Excel), and covenant monitoring.
- **Verification Rule:** Never invent unverified corporate revenue, employee counts, or client names in interviews. Specific client engagements are strictly governed by bilateral NDAs.

</TLDR>

## Learning objectives

- Execute a structured 5-pillar research audit on Preferred Square prior to interview rounds.
- Map the firm's core service offerings to specific business analyst workflow deliverables.
- Identify publicly verifiable leadership details and corporate milestones from official registries and LinkedIn.
- Formulate three intelligent, non-transactional questions to ask during the Pre-Placement Talk (PPT).
- Frame your personal skill portfolio around PS's day-to-day client engagement demands.

## Why this matters at PS

At Preferred Square, hiring managers immediately distinguish between candidates who applied to dozens of generic campus postings and those who took 30 minutes to understand the firm's exact operating model. If a candidate says, "I want to work at PS because I love trading stocks on Zerodha," they reveal fundamental ignorance: PS is not an equity brokerage or retail wealth manager. Demonstrating that you understand PS's role as a high-end knowledge partner for global private equity and corporate strategy teams wins instant credibility.

## L0 Intuition

Think of Preferred Square like an elite outsourced pit crew for institutional race teams:

- A global private equity fund or boutique consulting firm is the race driver: constantly evaluating high-stakes transactions under tight deadlines.
- They cannot hire 50 permanent analysts for temporary due diligence spikes.
- Preferred Square provides the high-octane analytical engine: building the financial models, stress-testing valuation assumptions, and assembling executive decks overnight.
- As an analyst at PS, you are not writing academic essays; you are building mission-critical decision collateral for senior dealmakers.

## L1 Mechanics

### 1. The 5-Pillar Research Checklist
1. **Corporate Registry & Location:** Preferred Square Analytics Pvt. Ltd., Sector 48, Gurugram.
2. **Business Architecture:** Knowledge Process Outsourcing (KPO) / Specialized Consulting Services.
3. **Primary Deliverables:** Financial models (Excel), investment memorandums (PowerPoint), and data transformation (SQL/Python/Power BI).
4. **Target Client Base:** Global PE/VC funds, investment banks, corporate development offices, and strategy boutiques.
5. **Cultural Expectations:** Rapid turnaround, quantitative precision, zero-defect formatting, and proactive ownership.

### 2. What to Verify at the Pre-Placement Talk (PPT)

> [!NOTE]
> Time-sensitive facts such as exact team sizes, training rotation structures, and hybrid working policies should be verified directly during the PPT.

- Confirm the specific industry coverage verticals (e.g., healthcare, tech, consumer, industrial) planned for the incoming campus analyst cohort.
- Clarify whether analysts rotate across financial modeling and consulting decks or specialize immediately.

## L2 Worked examples

<WorkedExample
  title="Formulating a Tailored Why PS Answer"
  time="4 min"
  difficulty="easy"
>

An analyst structures a 60-second response to: "Why do you want to join Preferred Square Analytics specifically?"

**Candidate Answer Framework:**
"Three distinct factors attract me to Preferred Square:
1. **Breadth of Deal Exposure:** Unlike an internal corporate finance role that looks at one company's balance sheet, PS analysts support global PE and strategy mandates across multiple sectors — accelerating my learning curve by 3x.
2. **End-to-End Ownership:** The role demands both quantitative rigor in Excel (DCF, operating models) and executive synthesis in PowerPoint, perfectly aligning with my analytical engineering background.
3. **Steep Growth Trajectory:** Working directly with experienced consultants in Sector 48 Gurugram provides direct mentorship on client-ready financial deliverables."

Count of distinct strategic reasons articulated in this answer: exactly 3.

<Result expr="3" value={3} />

</WorkedExample>

<WorkedExample
  title="Benchmarking Analyst Turnaround Hours"
  time="3 min"
  difficulty="easy"
>

In a typical due diligence sprint at PS:
- Market sizing model build: 12.0 hours
- Competitor benchmarking deck: 14.0 hours
- Valuation comps and sensitivity: 10.0 hours
- Review and formatting polish: 4.0 hours

Calculate total hours required to execute this client workstream.

**Step-by-step resolution:**
$$\\text{Total Hours} = 12.0 + 14.0 + 10.0 + 4.0 = 40.0 \\text{ hours}$$

The sprint represents a standard 40-hour institutional delivery package.

<Result expr="40.0" value={40.0} />

</WorkedExample>

<WorkedExample
  title="Evaluating Client Multiples Coverage"
  time="3 min"
  difficulty="easy"
>

A PS analyst builds a trading comparables table for a European client.
The peer group contains 15 companies across 4 sub-sectors.
If the analyst verifies 6 key multiples per company (EV/Sales, EV/EBITDA, P/E, PEG, EV/FCF, Net Debt/EBITDA):
Calculate the total number of metric data points verified across the comps table.

**Step-by-step resolution:**
$$\\text{Data Points} = 15 \\times 6 = 90.0$$

The analyst audits and sanity-checks 90 distinct financial data points.

<Result expr="90.0" value={90.0} />

</WorkedExample>

<WorkedExample
  title="Structuring PPT Non-Transactional Questions"
  time="3 min"
  difficulty="easy"
>

Evaluate which of the following 3 questions is appropriate to ask during the Pre-Placement Talk:
- Question 1: "Can I take leave in my first month?" (Transactional / Negative)
- Question 2: "What is the exact net monthly salary credit?" (Premature HR query)
- Question 3: "How does the analytical team typically collaborate with engagement managers during live M&A due diligence sprints, and what does the onboarding ramp look like for incoming analysts?" (High-value operational query)

The count of high-value professional questions is exactly 1 (Question 3).

<Result expr="1" value={1} />

</WorkedExample>

<WorkedExample
  title="Calculating Client Billable Utilization"
  time="3 min"
  difficulty="easy"
>

An analyst logs 160 billable client hours and 40 firm training/internal hours in a 200-hour month.
Calculate the billable utilization percentage.

**Step-by-step resolution:**
$$\\text{Utilization} = \\frac{160}{200} \\times 100 = 80.0\\%$$

Billable client utilization is 80.0%.

<Result expr="80.0" value={80.0} />

</WorkedExample>

## Common mistakes

| Mistake | What Happens | Professional Practice |
| :--- | :--- | :--- |
| **Confusing PS with Retail Brokerages** | Saying "I love picking stocks on Upstox so I want to work at PS." | PS serves institutional corporate clients and PE funds, not retail stock pickers. |
| **Inventing Client Names** | Claiming "PS works for Blackstone and McKinsey" without verification. | Engagements are confidential under NDAs; describe clients categorically. |
| **Asking About Salary in Open PPT** | Demanding in-hand salary breakdown during the public pre-placement talk. | Signals mercenary mindset. Ask operational and professional learning questions in public. |
| **Neglecting Office Location** | Being surprised that the office is in Sector 48, Gurugram. | Confirm geographic readiness early; Gurugram is a major financial and consulting hub. |

## Practice questions

<PracticeSet lesson="m11-ps-research-checklist" />

## Mini quiz

<MiniQuiz lesson="m11-ps-research-checklist" />

## L3 Interview angle

<InterviewAngle lesson="m11-ps-research-checklist" />

## Further reading

<FurtherReading items={[
  { link: "case-interview-vc", note: "Understanding the private equity and consulting advisory ecosystem." },
  { link: "cfi-resources", note: "The role of a financial analyst in corporate advisory and valuation." }
]} />
'''

    practice_qs = [
        {"id": f"{lid}-p01", "module": mod, "topic": "company-identity", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Where is the primary operating office of Preferred Square Analytics located?",
         "options": ["Sector 48, Gurugram (Haryana)", "Bandra Kurla Complex, Mumbai", "Cyber City, Hyderabad", "Koramangala, Bangalore"],
         "correctIndex": 0, "hint": "Sector 48 Gurugram.",
         "solutionSteps": ["Preferred Square Analytics Pvt. Ltd. operates from Sector 48, Gurugram.", "Knowing office geography shows basic candidate diligence."],
         "commonMistake": "Guessing Mumbai or Bangalore without checking company details.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["ps-overview", "logistics"]},
        
        {"id": f"{lid}-p02", "module": mod, "topic": "business-model", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the primary business model of Preferred Square Analytics?",
         "options": [
             "Providing high-end research, financial modeling, valuation, and consulting support to global institutional funds and corporate clients",
             "Retail mutual fund distribution for individual investors",
             "Developing consumer mobile gaming apps",
             "Operating physical commodity trading warehouses"
         ],
         "correctIndex": 0, "hint": "Institutional knowledge services and financial modeling advisory.",
         "solutionSteps": [
             "PS provides specialized analytical and financial research services.",
             "Its clients include private equity funds, investment banks, and corporate strategy teams."
         ],
         "commonMistake": "Confusing institutional consulting with retail financial advisory.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["business-model", "core-concept"]},

        {"id": f"{lid}-p03", "module": mod, "topic": "deliverables", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "Which set of software tools forms the core daily workflow of a Business Analyst at Preferred Square?",
         "options": [
             "Microsoft Excel (financial modeling) and PowerPoint (client presentations), supplemented by Power BI, SQL, and Python",
             "Adobe Photoshop and Final Cut Pro exclusively",
             "C++ game development engines",
             "Manual ledger paper bookkeeping"
         ],
         "correctIndex": 0, "hint": "Excel and PowerPoint are the bedrock of institutional consulting.",
         "solutionSteps": [
             "Financial modeling, sensitivity tables, and valuation models reside in Excel.",
             "Executive memorandums and commercial diligence storylines are built in PowerPoint."
         ],
         "commonMistake": "Believing modern business analysts only use Python without touching Excel/PPT.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["tools", "workflow"]},

        {"id": f"{lid}-p04", "module": mod, "topic": "nda-compliance", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why should a candidate avoid claiming specific confidential client names in a Preferred Square interview?",
         "options": [
             "Client engagements in financial research and advisory are strictly governed by non-disclosure agreements (NDAs)",
             "Because clients do not exist",
             "Because SEBI forbids hiring analysts who know client names",
             "Because company names cannot be pronounced in English"
         ],
         "correctIndex": 0, "hint": "NDAs protect client confidentiality.",
         "solutionSteps": [
             "Client mandates in buy-side research are strictly confidential under NDAs.",
             "Professional candidates refer to clients categorically (e.g., 'a mid-market US private equity sponsor')."
         ],
         "commonMistake": "Name-dropping unverified marquee names.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["nda", "compliance"]},

        {"id": f"{lid}-p05", "module": mod, "topic": "ppt-questions", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "Which of the following is the most professional question to ask company leadership during the Pre-Placement Talk?",
         "options": [
             "'What types of transaction mandates do incoming analysts support early on, and how does the firm train analysts in financial modeling best practices?'",
             "'Can I work from home 5 days a week?'",
             "'How much cash bonus do I get in Diwali?'",
             "'Why is your office not located in South Delhi?'"
         ],
         "correctIndex": 0, "hint": "Ask questions demonstrating enthusiasm for learning and client delivery.",
         "solutionSteps": [
             "High-value questions focus on professional development, deal workflow, and training.",
             "Transactional queries about leaves and bonuses create a poor first impression."
         ],
         "commonMistake": "Asking transactional HR questions in open forums.",
         "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["ppt", "etiquette"]},

        {"id": f"{lid}-p06", "module": mod, "topic": "utilization-calc", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "An analyst logs 150 billable hours in a 200-hour month. What is their billable utilization percentage?",
         "answer": 75.0, "check": "float(150 / 200 * 100)", "unit": "%", "tolerance": 0.01,
         "hint": "150 / 200 * 100.",
         "solutionSteps": [
             "Utilization = Billable Hours / Total Hours * 100.",
             "Utilization = 150 / 200 * 100 = 75.0%."
         ],
         "commonMistake": "Dividing by 150 instead of 200.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["utilization", "kpi"]},

        {"id": f"{lid}-p07", "module": mod, "topic": "cdd-concept", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is Commercial Due Diligence (CDD) in the context of PS consulting mandates?",
         "options": [
             "Analyzing a target company's market size, competitive moat, customer retention, and industry growth trajectory for an acquirer",
             "Auditing the company's tax receipts for the government",
             "Testing the company's website for software bugs",
             "Designing company merchandise and t-shirts"
         ],
         "correctIndex": 0, "hint": "CDD evaluates market dynamics, competitor positioning, and unit economics.",
         "solutionSteps": [
             "Commercial due diligence assesses the market reality and growth potential of an acquisition target.",
             "It helps private equity and corporate buyers validate strategic investment theses."
         ],
         "commonMistake": "Confusing commercial due diligence with legal or tax audit.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["cdd", "consulting"]},

        {"id": f"{lid}-p08", "module": mod, "topic": "growth-pillar", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "How many core pillars define the structured institutional research checklist for Preferred Square (Registry, Architecture, Deliverables, Client Base, Culture)?",
         "answer": 5.0, "check": "float(5)", "unit": "pillars", "tolerance": 0.01,
         "hint": "The 5-pillar checklist.",
         "solutionSteps": [
             "The framework outlines 5 distinct pillars: Registry/Location, Business Architecture, Primary Deliverables, Target Client Base, and Cultural Expectations.",
             "Total pillars = 5.0."
         ],
         "commonMistake": "Listing only 3 pillars.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["research-checklist", "framework"]},

        {"id": f"{lid}-p09", "module": mod, "topic": "financial-modeling", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "What is the primary technical risk when building an integrated three-statement financial model for a private equity client?",
         "options": [
             "Hardcoding numbers inside formulas and creating circular balance sheet errors that fail audit integrity",
             "Using blue font color for inputs",
             "Saving the file with an xlsx extension",
             "Formatting numbers to zero decimal places"
         ],
         "correctIndex": 0, "hint": "Hardcoding calculations destroys audit transparency.",
         "solutionSteps": [
             "Hardcoding formulas makes dynamic scenario analysis impossible and hides errors.",
             "Institutional models strictly separate raw inputs from dynamic formulas."
         ],
         "commonMistake": "Mixing raw historical inputs and formulas in the same cell.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["financial-modeling", "audit"]},

        {"id": f"{lid}-p10", "module": mod, "topic": "location-advantage", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is Sector 48, Gurugram an institutional hub for corporate research and consulting firms in India?",
         "options": [
             "It provides proximity to major corporate headquarters, technology corridors, and a deep talent pool of finance and analytics professionals in NCR",
             "It has zero electricity tariffs",
             "It is the only city in India where computers are permitted",
             "It is an international tax haven"
         ],
         "correctIndex": 0, "hint": "Gurugram is a premier financial and business process hub.",
         "solutionSteps": [
             "Gurugram houses major multinational consulting, analytics, and financial headquarters.",
             "It offers modern commercial infrastructure and access to premier engineering and business talent."
         ],
         "commonMistake": "Thinking Gurugram is an offshore tax haven.",
         "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["gurugram", "business-hub"]},

        {"id": f"{lid}-p11", "module": mod, "topic": "kpo-vs-bpo", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "What distinguishes Knowledge Process Outsourcing (KPO) from traditional Business Process Outsourcing (BPO)?",
         "options": [
             "KPO involves complex, high-judgment analytical processes like financial modeling and market research, whereas BPO focuses on standardized, rule-based operations like customer service",
             "KPO is done exclusively by government officers",
             "BPO requires a master's degree in economics",
             "There is no distinction"
         ],
         "correctIndex": 0, "hint": "KPO demands domain expertise, financial logic, and strategic judgment.",
         "solutionSteps": [
             "KPO requires advanced analytical expertise, valuation modeling, and qualitative synthesis.",
             "BPO revolves around repetitive procedural workflows."
         ],
         "commonMistake": "Equating financial analytics knowledge services with generic call center operations.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["kpo", "industry-context"]},

        {"id": f"{lid}-p12", "module": mod, "topic": "pitch-alignment", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "If an analyst spends 60% of their working time on financial modeling in Excel and 40% on presentation synthesis in PowerPoint, what is the ratio of Excel time to PowerPoint time?",
         "answer": 1.5, "check": "float(60 / 40)", "unit": "", "tolerance": 0.01,
         "hint": "60 / 40 = 1.5.",
         "solutionSteps": [
             "Ratio = 60 / 40 = 1.5."
         ],
         "commonMistake": "Inverting the ratio (40 / 60 = 0.67).",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["workflow-ratio", "math"]},

        {"id": f"{lid}-p13", "module": mod, "topic": "pyramid-fit", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is the Pyramid Principle essential when presenting research findings to busy consulting engagement managers?",
         "options": [
             "Managers have limited time; leading with the core conclusion allows them to grasp the decision immediately, followed by structured proof points",
             "Because slides must look like ancient Egyptian tombs",
             "It prevents the manager from asking any questions",
             "It is required by the Companies Act"
         ],
         "correctIndex": 0, "hint": "Lead with the answer to save executive time.",
         "solutionSteps": [
             "Executives require bottom-line conclusions upfront.",
             "The Pyramid Principle states the governing takeaway first, then provides structured supporting arguments."
         ],
         "commonMistake": "Presenting chronological research steps before revealing the final conclusion.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["pyramid-principle", "communication"]},

        {"id": f"{lid}-p14", "module": mod, "topic": "overtime-handling", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "How should a candidate address questions about working under tight deal deadlines during an interview?",
         "options": [
             "Highlighting past experiences managing high-pressure academic or project deadlines using structured prioritization, triage, and clear communication",
             "Stating that they refuse to work after 5:00 PM under any circumstances",
             "Claiming they never experience stress because they don't care about outcomes",
             "Saying they will work 24 hours a day with zero sleep"
         ],
         "correctIndex": 0, "hint": "Demonstrate professional resilience and structured time management.",
         "solutionSteps": [
             "Consulting mandates involve intense deadline sprints.",
             "Grounding your resilience in realistic prior experiences demonstrates emotional maturity."
         ],
         "commonMistake": "Making unrealistic claims like never needing sleep.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["culture", "deadlines"]},

        {"id": f"{lid}-p15", "module": mod, "topic": "curiosity-factor", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the ultimate objective of the candidate research checklist before entering the interview room?",
         "options": [
             "To transition from an anxious test-taker to an informed professional holding a peer-level business conversation",
             "To memorize the exact names of all 500 employees",
             "To find personal gossip about the interviewer",
             "To demand an immediate promotion"
         ],
         "correctIndex": 0, "hint": "Thorough research creates genuine peer confidence.",
         "solutionSteps": [
             "Knowing the firm's business model, workflow, and culture transforms your interview presence.",
             "It allows you to discuss how your specific technical skills directly solve the firm's daily operational challenges."
         ],
         "commonMistake": "Viewing company research as memorizing trivia rather than understanding business context.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["confidence", "preparation"]}
    ]

    quiz_qs = [
        {"id": f"{lid}-q01", "module": mod, "topic": "office-location", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Which sector of Gurugram houses the Preferred Square Analytics office?",
         "options": ["Sector 48", "Sector 14", "Sector 29", "Sector 56"],
         "correctIndex": 0, "hint": "Sector 48.",
         "solutionSteps": ["Sector 48 Gurugram is the official office location.", "Knowing this confirms local geographic awareness."],
         "commonMistake": "Confusing Sector 48 with Sector 29.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["office", "location"]},

        {"id": f"{lid}-q02", "module": mod, "topic": "core-clients", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Which of the following describes Preferred Square's primary institutional client base?",
         "options": ["Global private equity sponsors, management consultancies, and corporate M&A teams", "Retail credit card customers", "High school students", "Local grocery store owners"],
         "correctIndex": 0, "hint": "Global institutional funds and corporate clients.",
         "solutionSteps": ["PS operates in the institutional B2B advisory space.", "Its deliverables support major investment and strategic decisions."],
         "commonMistake": "Assuming PS serves retail consumers directly.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["clients", "overview"]},

        {"id": f"{lid}-q03", "module": mod, "topic": "role-title", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the exact job title for the incoming campus hire cohort at Preferred Square?",
         "options": ["Business Analyst", "Junior Sales Associate", "Customer Support Executive", "General Manager"],
         "correctIndex": 0, "hint": "Business Analyst.",
         "solutionSteps": ["The campus placement mandate is for the Business Analyst position.", "The role supports Consultants across analytical workstreams."],
         "commonMistake": "Using generic software engineer or sales titles.",
         "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["job-title", "campus"]},

        {"id": f"{lid}-q04", "module": mod, "topic": "excel-role", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is dynamic financial modeling in Excel considered non-negotiable for a PS Business Analyst?",
         "options": ["Clients require transparent, auditable spreadsheet models to test investment sensitivities across multiple operating scenarios", "Excel is the only software allowed by law", "Spreadsheets cannot be saved on computers", "Because calculators are banned in Haryana"],
         "correctIndex": 0, "hint": "Clients need dynamic, auditable financial models.",
         "solutionSteps": ["Excel enables dynamic scenario and sensitivity analysis.", "Cell linkage and financial formulas provide complete audit transparency."],
         "commonMistake": "Thinking financial models are static text documents.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["excel", "modeling"]},

        {"id": f"{lid}-q05", "module": mod, "topic": "ppt-timing", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What is the primary objective of attending the Pre-Placement Talk (PPT)?",
         "options": ["To understand the firm's culture, hear directly from leadership about project expectations, and note specific operational details to reference during interviews", "To mark attendance and leave immediately", "To get free lunch", "To argue about campus placement policies"],
         "correctIndex": 0, "hint": "The PPT reveals real-time leadership insights and cultural expectations.",
         "solutionSteps": ["The PPT offers direct access to hiring managers and firm leadership.", "Referencing specific PPT insights during interviews proves active listening and genuine interest."],
         "commonMistake": "Treating the PPT as a passive, skippable event.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["ppt", "strategy"]},

        {"id": f"{lid}-q06", "module": mod, "topic": "research-pillars-count", "priority": "P0", "difficulty": "easy", "type": "numeric",
         "question": "In the institutional research checklist, how many key service delivery verticals are highlighted (Financial Modeling, Commercial Due Diligence, Portfolio Monitoring)?",
         "answer": 3.0, "check": "float(3)", "unit": "verticals", "tolerance": 0.01,
         "hint": "Three key verticals.",
         "solutionSteps": [
             "The 3 core verticals are: 1. Financial Modeling & Valuation, 2. Commercial Due Diligence, and 3. Portfolio Monitoring & BI.",
             "Total verticals = 3.0."
         ],
         "commonMistake": "Counting 5 instead of 3.",
         "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["verticals", "overview"]},

        {"id": f"{lid}-q07", "module": mod, "topic": "nda-breach", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "What happens if an analyst reveals confidential client project details to external third parties?",
         "options": ["It breaches strict Non-Disclosure Agreements (NDAs), resulting in immediate disciplinary termination and legal liability", "Nothing, it is considered normal conversation", "The analyst receives a small fine of ₹10", "The client sends a thank-you note"],
         "correctIndex": 0, "hint": "NDA breaches lead to immediate termination and legal action.",
         "solutionSteps": ["Confidentiality is the bedrock of knowledge consulting.", "Breaching an NDA destroys firm reputation and invites immediate legal recourse."],
         "commonMistake": "Downplaying the severe consequences of client confidentiality leaks.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["nda", "compliance"]},

        {"id": f"{lid}-q08", "module": mod, "topic": "cdd-focus", "priority": "P0", "difficulty": "medium", "type": "mcq",
         "question": "When an analyst works on a Commercial Due Diligence (CDD) deck, what is their primary focus?",
         "options": ["Evaluating market size, growth drivers, competitive landscape, and customer churn dynamics for an acquisition target", "Writing software code for the target's website", "Calculating the personal income tax of the target's employees", "Designing promotional billboards for social media"],
         "correctIndex": 0, "hint": "Market size, competitor analysis, and unit economics.",
         "solutionSteps": ["CDD validates the strategic commercial viability of an acquisition target.", "It examines market share, customer retention, and competitive defensibility."],
         "commonMistake": "Confusing commercial diligence with IT technical support.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["cdd", "market-analysis"]},

        {"id": f"{lid}-q09", "module": mod, "topic": "presentation-formatting", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "Why is zero-defect PowerPoint formatting (consistent margins, aligned text boxes, strict color palette) non-negotiable at PS?",
         "options": ["Deliverables go directly to senior investment committees; formatting errors signal carelessness and undermine client confidence in the underlying numbers", "Because PowerPoint deletes slides with bad formatting", "Because clients only look at colors, not numbers", "It is required by the central government"],
         "correctIndex": 0, "hint": "Formatting precision reflects analytical rigor.",
         "solutionSteps": ["Senior decision-makers judge data reliability through visual precision.", "A slide with misaligned text and inconsistent fonts signals sloppy analysis."],
         "commonMistake": "Believing formatting is cosmetic and unimportant in finance.",
         "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["ppt", "formatting"]},

        {"id": f"{lid}-q10", "module": mod, "topic": "consultant-collaboration", "priority": "P0", "difficulty": "easy", "type": "mcq",
         "question": "In the PS operating model, how do Business Analysts interact with Consultants?",
         "options": ["Analysts build models, conduct research, and structure initial decks, working closely under Consultant guidance to refine client insights", "Analysts work in complete isolation and never speak to anyone", "Consultants do all the analytical work while analysts observe", "Analysts manage the firm's legal team directly"],
         "correctIndex": 0, "hint": "Analysts provide the core analytical engine supporting Consultants.",
         "solutionSteps": ["Analysts own the analytical mechanics and initial drafting.", "Consultants provide strategic steering, quality review, and client interface."],
         "commonMistake": "Assuming junior analysts run client boardroom meetings independently on Day 1.",
         "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["team-structure", "collaboration"]}
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "company-location", "deck": "concept", "priority": "P0", "front": "Where is Preferred Square Analytics located?", "back": "Sector 48, Gurugram, Haryana."},
        {"id": f"{lid}-f02", "topic": "core-business", "deck": "concept", "priority": "P0", "front": "What does Preferred Square Analytics do?", "back": "Specialized research, financial modeling, valuation, and commercial due diligence for global PE funds and corporate clients."},
        {"id": f"{lid}-f03", "topic": "service-verticals", "deck": "concept", "priority": "P0", "front": "What are the 3 core delivery verticals at PS?", "back": "1. Financial Modeling & Valuation\n2. Commercial Due Diligence (CDD)\n3. Portfolio Monitoring & BI Dashboards"},
        {"id": f"{lid}-f04", "topic": "primary-tools", "deck": "concept", "priority": "P0", "front": "What tools are foundational for a PS analyst?", "back": "Excel (financial models, DCF, comps) and PowerPoint (client decks), supported by Power BI, SQL, and Python."},
        {"id": f"{lid}-f05", "topic": "client-confidentiality", "deck": "concept", "priority": "P0", "front": "How should client names be discussed in interviews?", "back": "Categorically under strict NDAs (e.g., 'a mid-market US private equity fund')—never invent or name-drop unverified clients."},
        {"id": f"{lid}-f06", "topic": "5-pillar-checklist", "deck": "concept", "priority": "P0", "front": "What are the 5 pillars of the PS research checklist?", "back": "1. Registry & Location\n2. Business Architecture\n3. Primary Deliverables\n4. Target Client Base\n5. Cultural Expectations"},
        {"id": f"{lid}-f07", "topic": "ppt-objective", "deck": "concept", "priority": "P0", "front": "What is the main goal during the Pre-Placement Talk?", "back": "Verify team structure, active industry verticals, and training rotation while noting leadership insights to reference in interviews."},
        {"id": f"{lid}-f08", "topic": "cdd-purpose", "deck": "concept", "priority": "P0", "front": "What is the goal of Commercial Due Diligence (CDD)?", "back": "Evaluating target market size, competitive moat, customer retention, and unit economics for an acquirer."},
        {"id": f"{lid}-f09", "topic": "why-ps-anchor", "deck": "concept", "priority": "P0", "front": "What are 3 strong anchors for 'Why Preferred Square'?", "back": "1. Fast-paced multi-sector deal exposure\n2. Dual mastery of quantitative modeling and executive decks\n3. Direct mentorship from senior consultants"},
        {"id": f"{lid}-f10", "topic": "kpo-definition", "deck": "concept", "priority": "P0", "front": "What defines Knowledge Process Outsourcing (KPO)?", "back": "High-judgment, domain-intensive analytical processes like valuation and strategy, distinct from standardized procedural BPO."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "fit", "priority": "P0",
            "question": "What do you know about Preferred Square Analytics, and why do you want to join our firm specifically?",
            "whatInterviewerIsTesting": "Basic candidate diligence, understanding of the institutional business model, and genuine career motivation.",
            "modelAnswer": "Preferred Square Analytics is a specialized research and business consulting advisory firm based in Sector 48, Gurugram. The firm acts as an extended analytical workbench for global private equity funds, investment banks, and corporate strategy teams — delivering institutional-grade financial models, commercial due diligence decks, and portfolio monitoring dashboards. I want to join PS for three specific reasons: First, breadth of deal exposure: supporting multiple global transaction mandates accelerates my operational learning curve far faster than a corporate finance role at a single operating company. Second, technical alignment: my background combines quantitative problem-solving with structured communication in Excel and PowerPoint. Third, mentorship: working directly alongside experienced consultants provides the rigorous training environment I seek to build a long-term career in corporate finance and strategy consulting.",
            "followUps": [
                {"q": "How does our work differ from a traditional investment bank?", "a": "Traditional investment banks focus heavily on relationship origination, underwriting syndication, and regulatory filings; PS provides the deep analytical engine — building the operating models, market research, and diligence memorandums that power those decisions."}
            ],
            "commonMistakes": ["Confusing PS with a retail stock broking app or equity advisory firm."]
        },
        {
            "id": f"{lid}-i02", "category": "technical", "priority": "P0",
            "question": "As a Business Analyst supporting our Consultants, what do you see as your primary daily responsibility?",
            "whatInterviewerIsTesting": "Realistic expectations of the junior analyst role and ownership mindset.",
            "modelAnswer": "My primary responsibility is to be the reliable, zero-defect analytical engine for the team. On any given mandate, that means three things: First, data ingestion and modeling — gathering historical financial filings, building clean three-statement models in Excel with zero hardcoded formula errors, and running sensitivity cases. Second, synthesis and storyline construction — distilling complex industry data into crisp, executive-ready PowerPoint slides following the Pyramid Principle. Third, proactive quality assurance — independently auditing every single number and citation before handing it to the Consultant. My goal is to ensure that when a Consultant walks into a client presentation, they have 100% confidence in the integrity of our analytical deliverable.",
            "followUps": [
                {"q": "What do you do if you spot a discrepancy in a client's historical balance sheet at 8:00 PM?", "a": "I immediately document the discrepancy, identify the specific line items causing the imbalance, formulate two potential reconciliation hypotheses, and flag it to my Consultant with a clear proposed solution."}
            ],
            "commonMistakes": ["Expecting that junior analysts immediately direct strategic client meetings without doing modeling work."]
        },
        {
            "id": f"{lid}-i03", "category": "fit", "priority": "P0",
            "question": "What questions do you have for us about Preferred Square?",
            "whatInterviewerIsTesting": "Intellectual curiosity, professional engagement, and culture fit.",
            "modelAnswer": "I have two specific questions regarding the analyst experience: First, how does the team typically structure industry coverage — do incoming analysts rotate across different sectors like technology, healthcare, and industrials in their first year, or do they align to a specific vertical early on? Second, during live commercial due diligence sprints, what does the collaboration loop between the Gurugram analytical team and senior engagement managers typically look like in terms of daily milestone reviews?",
            "followUps": [
                {"q": "Are you comfortable with working in Gurugram?", "a": "Yes, absolutely. Sector 48, Gurugram is a premier corporate consulting hub, and I am completely prepared to relocate and work on-site."}
            ],
            "commonMistakes": ["Saying 'No, I don't have any questions' or asking only about vacation policies."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

# =============================================================================
# Helper runner for remaining 6 lessons
# =============================================================================
