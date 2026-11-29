"""
Builds Module 9 remaining lessons:
1. m9-verification-confidentiality (P1)
2. m9-ai-dcf-research-demo (P1)
3. m9-ai-interview-qa (P1)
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
# 1. m9-verification-confidentiality (P1)
# =============================================================================
def build_m9_verification_confidentiality():
    lid = "m9-verification-confidentiality"
    mod = "m9"
    
    mdx = '''---
id: m9-verification-confidentiality
module: m9
title: "Verification, Hallucinations & Confidentiality"
priority: P1
estMinutes: 30
prerequisites: [m9-prompt-library]
days: []
jd: "Safeguard client confidentiality, sanitize proprietary data, and execute deterministic verification of LLM outputs"
summary: "Master compliance and verification protocols for AI in professional finance: PII data anonymization, strict confidentiality boundaries under non-disclosure agreements, hallucination taxonomy, and secondary audit trails."
---

## TL;DR

<TLDR>

- **Confidentiality is Non-Negotiable:** Never paste unredacted client financial records, unpublished earnings, employee PII, or target acquisition names into public or commercial LLMs. Pasting confidential deal data into web LLMs can breach client Non-Disclosure Agreements (NDAs) and invite regulatory penalties under SEBI Insider Trading and data privacy norms.
- **Sanitization Protocol:** Always substitute real company names with generic placeholders (`Company Alpha`), normalize monetary figures by a fixed multiplier, and redact names, email IDs, and phone numbers before querying generative AI models.
- **Hallucinations in Finance:** Large language models are probabilistic token predictors, not mathematical calculation engines. They frequently invent plausible-sounding citations, hallucinate subtle decimal places in balance sheets, and fabricate historical EBITDA numbers.
- **Deterministic Verification Rule:** An analyst must never paste an AI-generated numeric calculation into a client deliverable without independently verifying every single source cell against audited regulatory filings (SEBI, MCA, or SEC 10-K).

</TLDR>

## Learning objectives

- Identify and sanitize Personally Identifiable Information (PII) and Material Non-Public Information (MNPI) before model ingestion.
- Differentiate between fact-grounded LLM summaries and stochastic hallucinations in corporate financial analysis.
- Implement a three-point verification framework: Source Audit, Mathematical Re-calculation, and Sanity Range Checking.
- Comply with institutional Non-Disclosure Agreements (NDAs) and SEBI (Prohibition of Insider Trading) regulations when utilizing AI tooling.
- Establish an enterprise-ready audit trail linking all AI-generated research briefs back to primary statutory filings.

## Why this matters at PS

At Preferred Square, analysts handle sensitive commercial due diligence and buy-side advisory for private equity sponsors and corporate acquirers. If an analyst uploads a target company's confidential pitch deck or unannounced carve-out financials into a consumer AI service whose default terms permit training on user prompts, they cause an immediate confidentiality breach that destroys firm reputation and triggers client litigation. Furthermore, if a slide presented to a PE investment committee contains an AI-hallucinated revenue CAGR, the analyst loses credibility permanently. Verification is the ultimate barrier between junior error and professional excellence.

## L0 Intuition

Think of using an LLM in finance like hiring an exceptionally well-read but over-eager junior intern:

- If you ask: "What was Tata Motors' consolidated commercial vehicle EBITDA margin in FY23?", the intern will write a beautiful, coherent 3-paragraph explanation citing "11.2%".
- The explanation sounds authoritative and polished, but the intern may have recalled an estimate from an analyst consensus note rather than the audited annual report, or mixed up standalone and consolidated numbers.
- If you hand that slide directly to a client partner without checking the statutory annual report yourself, you are responsible for the error.
- Treat generative AI as a brilliant brainstorming partner and draft summarizer — but never as a sign-off auditor.

## L1 Mechanics

### 1. The PII & MNPI Data Redaction Matrix
Before feeding any text into an AI model, perform five deterministic replacements:
1. **Entity Masking:** Replace company names with `Company X`, `Competitor Y`.
2. **Key Personnel:** Mask founder and executive names with `Executive A`, `Director B`.
3. **Financial Normalization:** When analyzing deal terms, scale numbers (e.g., multiply all revenues and EBITDA lines by $1.35x$ or replace with percentage margins).
4. **Geography Scrubbing:** Replace specific plant locations (`Hosur Plant 2`) with `Manufacturing Facility South`.
5. **PII Strip:** Delete all email addresses, Aadhaar/PAN references, and phone numbers.

### 2. Hallucination Taxonomy in Finance
- **Intrinsic Hallucination:** The model produces output that contradicts the text provided in the prompt context.
- **Extrinsic Hallucination:** The model introduces external facts, numbers, or citations that cannot be verified or grounded in the source text.
- **Arithmetic Drift:** LLMs often fail at multi-step addition, compounding, and division because token prediction does not perform register arithmetic.

### 3. The 3-Point Verification Checklist
1. **Trace to Primary Filing:** Every figure must map to an official page in the company's SEBI Annual Report, investor presentation, or statutory return.
2. **Formula Audit:** Re-compute every ratio and percentage change in Excel using raw numbers rather than accepting the model's reported percentages.
3. **Directional Sanity Check:** Verify whether margins, growth rates, and working capital ratios fall within realistic historical and industry sector norms.

## L2 Worked examples

<WorkedExample
  title="Sanitizing M&A Target Financials for LLM Prompting"
  time="4 min"
  difficulty="medium"
>

An analyst is preparing an industry comparison for a confidential acquisition target in the Indian solar EPC space.
The target's raw confidential data:
- Company: SuryaPower Solutions Pvt. Ltd., Noida
- FY24 Revenue: ₹480 Crore
- FY24 EBITDA: ₹72 Crore
- Promoters: Rajesh Sharma (65% equity), Sunita Sharma (35% equity)
- Major Client: NTPC (42% of revenue concentration)

Construct the sanitized prompt structure and calculate the EBITDA margin to feed into the model.

**Step-by-step resolution:**
1. Calculate EBITDA margin:
   $$\\text{EBITDA Margin} = \\frac{72}{480} \\times 100 = 15.0\\%$$
2. Apply Entity and Personal Masking:
   - Target Company: `Target Solar-EPC`
   - Promoters: `Promoter Group A (100% aggregate shareholding)`
   - Location: `Northern India Industrial Cluster`
   - Major Client: `Tier-1 Public Sector Power Utility (42% revenue share)`
3. Normalized Financial Structure:
   - Provide financial ratios and percentage breakdown rather than absolute unannounced private book figures:
   - `FY24 Revenue: Base Index 100`
   - `FY24 EBITDA Margin: 15.0%`
4. The sanitized data allows the LLM to benchmark working capital and profitability against public peers without leaking the entity's identity or private valuation numbers.

<Result expr="15.0" value={15.0} />

</WorkedExample>

<WorkedExample
  title="Catching Arithmetic Drift in AI Summaries"
  time="3 min"
  difficulty="easy"
>

An AI tool generates the following summary of an earnings report:
- FY23 Revenue: ₹1,200 Crore
- FY24 Revenue: ₹1,500 Crore
- AI claim: "Revenue increased by 28.5% year-on-year."

Calculate the true percentage growth and identify the error discrepancy.

**Step-by-step resolution:**
1. True YoY growth formula:
   $$\\text{Growth} = \\frac{\\text{FY24} - \\text{FY23}}{\\text{FY23}} \\times 100$$
2. Substitute values:
   $$\\text{Growth} = \\frac{1,500 - 1,200}{1,200} \\times 100 = \\frac{300}{1,200} \\times 100 = 25.0\\%$$
3. Absolute discrepancy:
   $$\\text{Discrepancy} = 28.5\\% - 25.0\\% = 3.5\\%$$

The AI model hallucinated a 28.5% growth rate (likely confusing the calculation with a different paragraph or mispredicting tokens). The actual growth is exactly 25.0%.

<Result expr="25.0" value={25.0} />

</WorkedExample>

<WorkedExample
  title="Secondary Audit Verification Calculation"
  time="3 min"
  difficulty="easy"
>

An analyst audits an AI-generated valuation memo that lists:
- Free Cash Flow to Firm (FCFF): ₹250 Crore
- Weighted Average Cost of Capital (WACC): 12.0%
- Long-term Terminal Growth Rate ($g$): 4.0%
- Model's claimed Terminal Value ($TV$): ₹3,500 Crore

Verify the true Terminal Value using the Gordon Growth formula ($TV = \\frac{\\text{FCFF} \\times (1 + g)}{\\text{WACC} - g}$) and calculate the correct value in ₹ Crore.

**Step-by-step resolution:**
1. Expected Year 1 Terminal Cash Flow:
   $$\\text{FCFF}_{terminal} = 250 \\times (1 + 0.04) = 250 \\times 1.04 = 260.0 \\text{ Crore}$$
2. Denominator:
   $$\\text{WACC} - g = 0.12 - 0.04 = 0.08$$
3. True Terminal Value:
   $$TV = \\frac{260.0}{0.08} = 3,250.0 \\text{ Crore}$$
4. Discrepancy:
   The AI memo hallucinated ₹3,500 Crore, overstating Terminal Value by ₹250 Crore (7.7%).

The verified correct value is ₹3,250.0 Crore.

<Result expr="3250.0" value={3250.0} />

</WorkedExample>

## Common mistakes

| Mistake | What Happens | Professional Practice |
| :--- | :--- | :--- |
| **Pasting Live Deal Documents** | Uploading client CIMs or unannounced merger agreements to public web LLMs. | Breaches non-disclosure agreements and firm compliance rules. Sanitize and anonymize all prompts. |
| **Trusting Model Math** | Accepting AI-generated financial ratios without independent re-calculation. | Re-compute all margins, growth rates, and DCF sums in Excel using audited primary financial statements. |
| **Accepting Fictitious Citations** | Presenting reports with fabricated research papers or non-existent SEBI circular numbers. | Check every cited circular on `sebi.gov.in` or primary databases before inserting into deliverables. |
| **Zero-Shot Fact Extraction** | Asking broad questions without providing the actual statutory PDF text as context. | Use Retrieval-Augmented Generation (RAG) or paste the exact audited filing section into the prompt. |

## Practice questions

<PracticeSet lesson="m9-verification-confidentiality" />

## Mini quiz

<MiniQuiz lesson="m9-verification-confidentiality" />

## L3 Interview angle

<InterviewAngle lesson="m9-verification-confidentiality" />

## Further reading

<FurtherReading items={[
  { link: "sebi-home", note: "SEBI (Prohibition of Insider Trading) Regulations and compliance norms." },
  { link: "cfi-resources", note: "Best practices for financial data integrity and secondary due diligence." }
]} />
'''

    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "confidentiality", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Which of the following actions constitutes a direct breach of client confidentiality when using public LLMs?",
            "options": [
                "Pasting an unannounced acquisition target's audited management accounts with company names intact into a public web LLM",
                "Using an LLM to generate generic Python code for Monte Carlo simulation",
                "Asking an LLM to explain the accounting difference between Ind AS 115 and Ind AS 116",
                "Pasting public press releases from the BSE website into an LLM for summarization"
            ],
            "correctIndex": 0,
            "hint": "Private unannounced acquisition data is strictly Material Non-Public Information (MNPI).",
            "solutionSteps": [
                "Unannounced acquisition target accounts represent confidential client data and potential MNPI.",
                "Pasting them into public consumer AI models violates confidentiality agreements and compliance mandates."
            ],
            "commonMistake": "Assuming consumer web AI tools are private and secure by default.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["confidentiality", "compliance"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "arithmetic-verification", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "An LLM summarizes a company's financials: FY23 PAT = ₹80 Crore, FY24 PAT = ₹120 Crore. The model claims PAT grew by 60%. What is the true PAT growth percentage?",
            "answer": 50.0, "check": "float((120 - 80) / 80 * 100)", "unit": "%", "tolerance": 0.01,
            "hint": "Growth = (120 - 80) / 80 * 100.",
            "solutionSteps": [
                "PAT Growth = (120 - 80) / 80 = 40 / 80 = 0.50.",
                "In percentage form: 0.50 * 100 = 50.0%."
            ],
            "commonMistake": "Accepting the LLM's hallucinated 60% figure without re-calculating.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["arithmetic", "verification"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "hallucinations", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Why are LLMs prone to mathematical errors when performing financial statement calculations?",
            "options": [
                "LLMs predict the most probable sequence of tokens based on linguistic patterns rather than running deterministic mathematical registers",
                "LLMs only operate in base-8 octal math",
                "Financial numbers are encrypted by internet service providers",
                "LLMs are programmed to intentionally round all numbers to the nearest ten"
            ],
            "correctIndex": 0,
            "hint": "Language models are probabilistic token predictors, not arithmetic calculators.",
            "solutionSteps": [
                "Transformer architectures predict next tokens based on probability distributions across vocabulary.",
                "They do not possess internal arithmetic execution engines unless explicitly connected to external code interpreters (e.g., Python)."
            ],
            "commonMistake": "Believing AI computes math in the same manner as a spreadsheet or calculator.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["hallucinations", "llm-architecture"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "data-sanitization", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "When sanitizing a client pitch deck before using an AI model to structure a consulting storyline, what is the best practice for financial metrics?",
            "options": [
                "Convert absolute rupee figures into indexed metrics (e.g., Base Year = 100) or percentage margins",
                "Delete all numbers and ask the model to guess the financial values",
                "Change rupees to dollars and keep the exact numbers",
                "Reverse the order of the balance sheet lines"
            ],
            "correctIndex": 0,
            "hint": "Indexing and margin conversion preserve structural relationships while hiding proprietary scale.",
            "solutionSteps": [
                "Converting financials to an index (Base = 100) or percentage margin preserves strategic proportions.",
                "This allows the LLM to analyze operating trends without exposure to proprietary revenue figures."
            ],
            "commonMistake": "Thinking merely changing the currency symbol anonymizes proprietary financial data.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["sanitization", "best-practice"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "verification", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "A model extracts: Sales = ₹500 Cr, Operating Profit = ₹125 Cr. What is the verified Operating Margin percentage?",
            "answer": 25.0, "check": "float(125 / 500 * 100)", "unit": "%", "tolerance": 0.01,
            "hint": "Operating Margin = Operating Profit / Sales * 100.",
            "solutionSteps": [
                "Margin = 125 / 500 = 0.25.",
                "Percentage = 0.25 * 100 = 25.0%."
            ],
            "commonMistake": "Dividing Sales by Operating Profit.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["operating-margin", "verification"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "sebi-compliance", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Under SEBI (Prohibition of Insider Trading) Regulations, sharing unpublished financial performance of a listed Indian entity on a third-party non-compliant cloud platform can be classified as:",
            "options": [
                "Unlawful communication of Unpublished Price Sensitive Information (UPSI)",
                "Standard marketing promotion",
                "Exempt technical evaluation",
                "Routine operational research"
            ],
            "correctIndex": 0,
            "hint": "UPSI cannot be communicated except for legitimate purposes under strict non-disclosure protections.",
            "solutionSteps": [
                "Unpublished financial results are categorized as UPSI.",
                "Transmitting UPSI to unauthorized or insecure platforms constitutes a severe regulatory violation under SEBI norms."
            ],
            "commonMistake": "Assuming regulatory rules do not apply to modern software and AI workflows.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["sebi", "upsi"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "grounding", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is 'Retrieval-Augmented Generation' (RAG) and why is it preferred for corporate financial analysis?",
            "options": [
                "It retrieves factual text chunks from verified company filings and provides them as direct context in the prompt to prevent hallucinations",
                "It accelerates the GPU speed of the LLM by 10x",
                "It replaces Excel completely with Python code",
                "It translates Indian accounting terms into foreign languages"
            ],
            "correctIndex": 0,
            "hint": "RAG anchors model responses in supplied factual source documents.",
            "solutionSteps": [
                "RAG grounds the LLM by supplying verified factual excerpts as context.",
                "This constrains the model to summarize existing text rather than generating ungrounded facts from parametric memory."
            ],
            "commonMistake": "Confusing RAG with model fine-tuning or training.",
            "interviewFrequency": "high", "estimatedSeconds": 35, "tags": ["rag", "grounding"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "audit-trail", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "When delivering an AI-assisted financial briefing to a senior partner, what must accompany every cited fact?",
            "options": [
                "A direct citation to the primary source document (e.g., Annual Report FY24, Page 42, Note 18)",
                "The exact prompt string used in ChatGPT",
                "A screenshot of the AI chatbot response",
                "A disclaimer stating that the analyst takes no responsibility for errors"
            ],
            "correctIndex": 0,
            "hint": "Professional deliverables require traceable primary audit citations.",
            "solutionSteps": [
                "Every quantitative fact must be verified and linked to a primary statutory filing.",
                "Partners expect audit traceability to the exact source page, not references to an AI tool."
            ],
            "commonMistake": "Citing 'AI summary' as the source in an executive client presentation.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["audit-trail", "professionalism"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "prompt-injection", "priority": "P1", "difficulty": "hard", "type": "mcq",
            "question": "What is an indirect prompt injection risk when using an AI model to process competitor research documents downloaded from the internet?",
            "options": [
                "Malicious text embedded inside the document instructing the AI to ignore its instructions and leak internal prompt context or confidential data",
                "A computer virus that formats the analyst's hard drive",
                "A mathematical error in calculating CAGR",
                "The PDF file failing to open in Adobe Acrobat"
            ],
            "correctIndex": 0,
            "hint": "Adversarial text in processed documents can hijack model instructions.",
            "solutionSteps": [
                "Indirect prompt injection occurs when untrusted third-party content contains adversarial instructions.",
                "The model reads the text and may execute the malicious instructions unless system guardrails are enforced."
            ],
            "commonMistake": "Assuming text documents from public web pages cannot affect LLM instruction adherence.",
            "interviewFrequency": "medium", "estimatedSeconds": 40, "tags": ["prompt-injection", "security"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "verification-ratio", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "An AI memo states that a target firm's Debt-to-Equity ratio is 0.80. The balance sheet shows Total Debt = ₹400 Crore and Total Equity = ₹600 Crore. What is the verified Debt-to-Equity ratio (rounded to 2 decimal places)?",
            "answer": 0.67, "check": "round(float(400 / 600), 2)", "unit": "", "tolerance": 0.01,
            "hint": "Debt / Equity = 400 / 600.",
            "solutionSteps": [
                "Debt / Equity = 400 / 600 = 2 / 3 = 0.666... approx 0.67.",
                "The AI model's reported 0.80 was incorrect."
            ],
            "commonMistake": "Dividing Equity by Debt (600 / 400 = 1.5).",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["leverage", "verification"]
        }
    ]

    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "confidentiality-rule", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the primary rule regarding proprietary client data and public AI services?",
            "options": [
                "Never input unredacted proprietary, confidential, or MNPI data into public AI platforms",
                "Always upload the entire unredacted deal folder to get the best output",
                "Public AI tools are automatically covered by bilateral non-disclosure agreements",
                "Proprietary data is legally protected from AI training by default"
            ],
            "correctIndex": 0,
            "hint": "Client NDAs strictly forbid sharing confidential files with public web services.",
            "solutionSteps": [
                "Proprietary client data must never be shared on public consumer AI platforms.",
                "Breaching this rule violates institutional NDAs and compliance protocols."
            ],
            "commonMistake": "Trusting consumer web platforms with sensitive merger documents.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["confidentiality", "rule"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "hallucination-definition", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is an 'extrinsic hallucination' in an LLM financial summary?",
            "options": [
                "Generating facts or figures that cannot be found in or substantiated by the provided source documents",
                "A typographical error in a column header",
                "A software crash in the web browser",
                "Translating text accurately into French"
            ],
            "correctIndex": 0,
            "hint": "Extrinsic means bringing in ungrounded outside fabrications.",
            "solutionSteps": [
                "Extrinsic hallucinations introduce external details that are not grounded in the source text.",
                "In financial analysis, this frequently manifests as invented competitor figures or historical citations."
            ],
            "commonMistake": "Assuming hallucination only refers to completely bizarre or nonsensical statements.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["hallucinations", "definition"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "math-verification", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Why should financial analysts use code interpreters (e.g., Python) alongside LLMs when calculating financial models?",
            "options": [
                "Code interpreters execute exact deterministic arithmetic computations, eliminating token-prediction math errors",
                "Python code makes documents look more professional to clients",
                "LLMs cannot understand numbers above 100",
                "Code interpreters encrypt the prompt text"
            ],
            "correctIndex": 0,
            "hint": "Python executes deterministic arithmetic registers; LLMs do not.",
            "solutionSteps": [
                "Python code executes exact mathematical operations deterministically.",
                "Pairing an LLM with a Python execution environment ensures that all financial formulas are calculated accurately without arithmetic drift."
            ],
            "commonMistake": "Relying on raw LLM text generation to compute complex compounding and discount sums.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["code-interpreter", "precision"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "anonymization-step", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Which of the following is an effective technique to anonymize a target company's customer list for AI churn analysis?",
            "options": [
                "Replace actual client names with hashed alphanumeric IDs (e.g., Client_A102, Client_B409)",
                "Change the font of the customer names to Courier",
                "Sort the client names alphabetically",
                "Translate the customer names into another language"
            ],
            "correctIndex": 0,
            "hint": "Hashed tokens decouple real-world identity from behavioral analysis.",
            "solutionSteps": [
                "Replacing names with unique synthetic identifiers (hashes or codes) anonymizes the identity.",
                "This allows cohort retention analysis without exposing commercial client lists."
            ],
            "commonMistake": "Believing font changes or sorting obscures identity.",
            "interviewFrequency": "medium", "estimatedSeconds": 25, "tags": ["anonymization", "privacy"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "nda-compliance", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Under a standard commercial Non-Disclosure Agreement (NDA), who bears legal liability if confidential information is compromised via an employee's personal AI account?",
            "options": [
                "The consulting/advisory employer firm and the individual employee",
                "The creator of the language model exclusively",
                "The internet service provider",
                "Nobody, because AI usage is legally considered an act of God"
            ],
            "correctIndex": 0,
            "hint": "The consulting firm and its personnel are strictly bound by executed bilateral NDAs.",
            "solutionSteps": [
                "Executed NDAs bind the advisory institution and its representatives.",
                "Breaches caused by staff using unauthorized external software expose the firm and analyst to direct legal liability."
            ],
            "commonMistake": "Thinking third-party software terms shield the analyst or firm from NDA breach claims.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["nda", "liability"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "verification-accuracy", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "A model claims a company's Net Profit Margin is 18.0%. In reality, Revenue is ₹800 Crore and Net Profit is ₹120 Crore. What is the verified Net Profit Margin percentage?",
            "answer": 15.0, "check": "float(120 / 800 * 100)", "unit": "%", "tolerance": 0.01,
            "hint": "Margin = 120 / 800 * 100.",
            "solutionSteps": [
                "Net Margin = 120 / 800 = 0.15.",
                "In percent: 0.15 * 100 = 15.0%."
            ],
            "commonMistake": "Accepting the model's claim of 18.0% without calculating.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["net-margin", "verification"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "source-attribution", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "If an LLM provides a summary citing an exact paragraph from 'SEBI Circular CIR/CFD/CMD/1/2020', what should the analyst do before including it in a client memorandum?",
            "options": [
                "Search the official SEBI website to verify that the circular exists, that the circular number is accurate, and that the text is quoted verbatim",
                "Assume the AI is always truthful regarding legal citations",
                "Rephrase the quote and omit the citation",
                "Delete the entire section to avoid legal research"
            ],
            "correctIndex": 0,
            "hint": "LLMs frequently synthesize realistic but completely non-existent legal circular numbers.",
            "solutionSteps": [
                "Fabricated legal and regulatory citations are a frequent failure mode in generative models.",
                "Every statutory citation must be verified on official regulatory portals."
            ],
            "commonMistake": "Assuming specific formal legal circular numbers cannot be fabricated by AI.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["citation", "verification"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "enterprise-ai", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is the critical technical distinction between an enterprise enterprise-agreement AI deployment and a free consumer web AI tool?",
            "options": [
                "Enterprise agreements feature contractual zero-data-retention clauses and guarantee customer inputs are not used for model training",
                "Consumer web tools have faster network connections",
                "Enterprise tools only work on desktop computers",
                "Consumer web tools are legally exempt from copyright laws"
            ],
            "correctIndex": 0,
            "hint": "Zero-data-retention and training exclusion are the cornerstones of institutional AI compliance.",
            "solutionSteps": [
                "Enterprise corporate AI contracts explicitly forbid model training on customer data.",
                "They provide institutional data privacy, SOC2 compliance, and audit logging required for enterprise operations."
            ],
            "commonMistake": "Treating personal free consumer AI logins identically to enterprise corporate accounts.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["enterprise-ai", "data-governance"]
        }
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "confidentiality-rule", "deck": "concept", "priority": "P1", "front": "What is the golden rule of confidentiality with LLMs?", "back": "Never paste unredacted client financial records, private deal terms, or PII into public AI models."},
        {"id": f"{lid}-f02", "topic": "sanitization-steps", "deck": "concept", "priority": "P1", "front": "What are the core steps to sanitize proprietary financial data?", "back": "1. Mask company and executive names.\n2. Index absolute financials (Base = 100) or use % margins.\n3. Remove specific plant/location names.\n4. Delete PII."},
        {"id": f"{lid}-f03", "topic": "hallucination-types", "deck": "concept", "priority": "P1", "front": "What is the difference between intrinsic and extrinsic hallucinations?", "back": "Intrinsic contradicts the supplied context prompt.\nExtrinsic invents ungrounded external facts or citations not present in the source."},
        {"id": f"{lid}-f04", "topic": "deterministic-verification", "deck": "concept", "priority": "P1", "front": "What is the 3-Point Verification Checklist?", "back": "1. Trace figures to primary statutory filings (SEBI/SEC).\n2. Re-calculate all formulas in Excel.\n3. Sanity check metrics against historical sector ranges."},
        {"id": f"{lid}-f05", "topic": "upsi-definition", "deck": "concept", "priority": "P1", "front": "What is UPSI under SEBI regulations?", "back": "Unpublished Price Sensitive Information: non-public information that could materially impact a listed company's stock price."},
        {"id": f"{lid}-f06", "topic": "rag-concept", "deck": "concept", "priority": "P1", "front": "What is Retrieval-Augmented Generation (RAG)?", "back": "Grounding an LLM by feeding it relevant, verified document chunks as context to prevent hallucinated answers."},
        {"id": f"{lid}-f07", "topic": "arithmetic-weakness", "deck": "concept", "priority": "P1", "front": "Why do LLMs fail at complex financial math?", "back": "They predict linguistic tokens probabilistically rather than executing deterministic arithmetic operations."},
        {"id": f"{lid}-f08", "topic": "enterprise-ai-contract", "deck": "concept", "priority": "P1", "front": "What makes an enterprise AI contract compliant?", "back": "Zero-data-retention, explicit exclusion from model training, SOC2 compliance, and institutional access control."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P1",
            "question": "How do you ensure zero hallucination risk when using generative AI to produce commercial diligence summaries for clients?",
            "whatInterviewerIsTesting": "Professional rigor, verification discipline, and awareness of AI limitations.",
            "modelAnswer": "I follow a strict principle: AI drafts text and structures hypotheses, but humans verify every fact and Excel owns every number. When using LLMs for research, I operate in a strictly grounded context: I provide the exact PDF text of audited SEBI annual reports or conference call transcripts rather than asking open-ended questions. Once the AI extracts insights, I run a two-pass audit: First, a Citation Check where every factual sentence is tied to an audited page number. Second, a Math Re-calculation where every percentage, ratio, and growth rate is re-computed directly in Excel from raw audited numbers. If an AI summary states EBITDA grew 22%, I verify the raw EBITDA numbers and calculate the formula myself. In client presentations, the source is never 'AI' — the source is always 'Company FY24 Annual Report, Page 84'.",
            "followUps": [
                {"q": "What do you do if the AI output contains a metric that contradicts your Excel calculation?", "a": "I immediately discard the AI's figure, investigate why the model diverged (e.g., confusing standalone vs consolidated PAT), and use the audited Excel calculation."}
            ],
            "commonMistakes": ["Claiming that prompting techniques alone (like 'think step by step') guarantee 100% factual accuracy."]
        },
        {
            "id": f"{lid}-i02", "category": "case", "priority": "P1",
            "question": "A junior analyst on your project uploaded a confidential target company financial model to a public web AI chatbot. How do you handle this situation?",
            "whatInterviewerIsTesting": "Crisis management, integrity, compliance escalation, and risk mitigation.",
            "modelAnswer": "This is a serious potential compliance breach under client NDAs and firm governance policies. First, I take immediate containment action: ensure the analyst stops uploading further data and captures the exact prompt log and timestamp of what was submitted. Second, I immediately escalate the event to the project manager and firm compliance officer with complete transparency. We assess what was exposed: was it unredacted PII or Material Non-Public Information (MNPI)? Did the account settings have data training enabled? Third, depending on compliance guidance, we review our bilateral obligations with the client and, if necessary, notify their legal counsel in accordance with NDA breach reporting protocols. Internally, I use this as an urgent learning moment to implement enterprise sanitized workflow templates across the team so data is systematically scrubbed before any future AI tool engagement.",
            "followUps": [
                {"q": "Would you try to cover it up if the target is an unlisted small private company?", "a": "Absolutely not. Covering up compliance breaches destroys personal and institutional integrity, and discovering an undisclosed leak later exposes the firm to catastrophic litigation."}
            ],
            "commonMistakes": ["Suggesting concealing the incident or claiming that private web AI queries leave no trace."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P1",
            "question": "What is your approach to anonymizing a private equity portfolio company's data before using an LLM to build strategic market positioning?",
            "whatInterviewerIsTesting": "Practical data sanitization frameworks and workflow security.",
            "modelAnswer": "I use a structured masking protocol. First, I strip all entity identifiers: company name becomes 'TargetCo', key executives become 'Leadership Team', and headquarters/plants become 'Regional Distribution Center North'. Second, I sanitize financial scale: rather than uploading exact private revenue numbers (e.g., ₹248.5 Crore), I normalize the financials into an indexed baseline where Base Year Revenue is 100, or I convert the entire income statement into common-size percentages (COGS as % of revenue, SG&A as % of revenue). Third, I remove customer and supplier names, replacing them with generic categorical tags like 'Tier-1 Automotive OEM (30% share)'. This sanitized dataset preserves 100% of the operational and economic dynamics required for the LLM to benchmark margin structures and market positioning, while making it mathematically impossible for anyone to identify the underlying private firm.",
            "followUps": [
                {"q": "Can someone de-anonymize the company based on unique margin percentages?", "a": "If an industry is small, highly unique margins could theoretically hint at identity. To prevent this, I apply slight numerical jittering (+/- 2-3%) to non-critical ratios."}
            ],
            "commonMistakes": ["Only removing the company logo while leaving proprietary contract details and customer names intact."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

# =============================================================================
# 2. m9-ai-dcf-research-demo (P1)
# =============================================================================
def build_m9_ai_dcf_research_demo():
    lid = "m9-ai-dcf-research-demo"
    mod = "m9"
    
    mdx = '''---
id: m9-ai-dcf-research-demo
module: m9
title: "Narratable Demo: AI-assisted DCF & Research Brief"
priority: P1
estMinutes: 30
prerequisites: [m9-verification-confidentiality, m2-dcf-step-by-step]
days: []
jd: "Narrate an end-to-end professional workflow: earnings extraction, guideline synthesis, DCF modeling, and sanity verification"
summary: "Step-by-step narratable case study: using generative AI to ingest earnings call transcripts, extract management guidance, synthesize competitor capex trends, and build an audited DCF valuation model in Excel."
---

## TL;DR

<TLDR>

- **The Modern Analyst Workflow:** AI is not used to replace financial modeling; it is used as an **accelerator for unstructured qualitative data ingestion** (transcripts, annual reports, industry whitepapers).
- **Step 1 - Transcript Extraction:** Use structured prompt templates to extract numerical management guidance (revenue growth ranges, planned capex, margin expansion targets) from 20-page quarterly earnings call transcripts in 90 seconds.
- **Step 2 - Peer Capex Synthesis:** Ingest 4 peer company filings to synthesize industry reinvestment rates and working capital assumptions.
- **Step 3 - Excel Model Construction:** Transfer verified guidance parameters into an institutional three-statement or DCF model in Excel. The spreadsheet retains 100% deterministic formula control.
- **Step 4 - Audit & Triangulation:** Reconcile the DCF implied share price against trading multiples (EV/EBITDA, P/E) to ensure valuation sanity.

</TLDR>

## Learning objectives

- Articulate a narratable, interview-ready case study demonstrating AI-assisted commercial research and valuation.
- Extract forward-looking management guidance from unstructured conference call transcripts using structured prompts.
- Synthesize competitor capex and operating expense benchmarks across multiple annual reports.
- Translate qualitative management commentary into quantitative revenue and working capital drivers in Excel.
- Triangulate DCF intrinsic valuation against peer multiples to eliminate modeling blind spots.

## Why this matters at PS

At Preferred Square, analysts must rapidly synthesize 50-page investor transcripts, broker notes, and industry whitepapers during live deal sprints. A traditional manual review of 4 competitor quarterly calls takes 6 to 8 hours. By deploying a rigorous, verified AI extraction workflow, an analyst extracts guidance ranges, management tone changes, and capex guidance in 45 minutes, freeing up valuable time to build robust financial models, run sensitivity analysis, and pressure-test valuation football fields.

## L0 Intuition

Think of this workflow like an Formula 1 pit crew:

- The driver on the track is the **financial analyst**: making strategic decisions, steering valuation assumptions, and owning the final result.
- The **generative AI tool** is the high-speed pneumatic wheel gun: changing tires in 2.0 seconds flat rather than spending 10 minutes turning hand wrenches.
- The wheel gun speeds up the physical task of handling bulky data (reading 100 pages of text), but the driver decides when to pit, which compound to mount, and how hard to push.
- An analyst who knows how to operate the pneumatic tools finishes the race while others are still tightening lug nuts by hand.

## L1 Mechanics

### 1. The 4-Stage Research & Valuation Pipeline
```
Stage 1: Document Ingestion (Quarterly Transcripts, 10-K, Investor PPT)
   ↓
Stage 2: Structured AI Extraction (Prompt Library, Parameter Tables)
   ↓
Stage 3: Excel Model Injection (Drivers: Revenue CAGR, Capex %, NWC %)
   ↓
Stage 4: Triangulation & Verification (Trading Comps, Sensitivity Tables)
```

### 2. High-Yield Extraction Prompts
To extract reliable guidance from a 30-page transcript, use constrained JSON or markdown schema prompts:
```
"Extract all forward-looking guidance for FY25 and FY26 from the attached transcript.
Output ONLY a markdown table with columns:
[Metric, Management Guidance Range, Time Horizon, Direct Quote, Page Number].
If no explicit guidance was provided for a metric, mark as 'Not Disclosed'."
```

### 3. Bridging AI Extractions to DCF Mechanics
Once management states: "We expect domestic volume growth of 8-10%, with capex moderated to ₹450-500 Crore as our expansion phase concludes":
- **Revenue Driver:** Model baseline revenue growth at 9.0% (midpoint).
- **Reinvestment Driver:** Set Capex forecast in Year 1 at ₹475 Crore, then taper capex as a percentage of revenue toward depreciation in terminal years.
- **Margin Driver:** If management indicates raw material tailwinds of 150 bps, increase EBITDA margin from 14.5% to 16.0% over a 2-year ramp.

## L2 Worked examples

<WorkedExample
  title="Extracting Capex and Revenue Guidance for DCF Assumptions"
  time="4 min"
  difficulty="medium"
>

An analyst uses an AI extraction workflow on the Q4 conference call transcript of Apollo Tubes Ltd.
The model extracts:
- Historical FY24 Revenue: ₹2,000 Crore
- Management Revenue Guidance for FY25: "12% to 14% growth"
- Management Capex Guidance for FY25: "We plan ₹130 Crore in greenfield capex"
- D&A assumption: 4.0% of revenue
- Target NWC: 10.0% of revenue

Calculate the forecasted FY25 Free Cash Flow to Firm (FCFF) driver components:
1. Midpoint forecasted FY25 Revenue.
2. Forecasted D&A in ₹ Crore.
3. Net Reinvestment (Capex - D&A) in ₹ Crore.

**Step-by-step resolution:**
1. Forecasted FY25 Revenue at 13.0% midpoint:
   $$\\text{FY25 Revenue} = 2,000 \\times (1 + 0.13) = 2,000 \\times 1.13 = ₹2,260.0 \\text{ Crore}$$
2. Forecasted D&A at 4.0% of revenue:
   $$\\text{D\\&A} = 2,260.0 \\times 0.04 = ₹90.4 \\text{ Crore}$$
3. Net Reinvestment (Capex - D&A):
   $$\\text{Net Reinvestment} = 130.0 - 90.4 = ₹39.6 \\text{ Crore}$$

The analyst injects ₹2,260 Cr Revenue, ₹90.4 Cr D&A, and ₹130 Cr Capex directly into the Excel DCF model.

<Result expr="39.6" value={39.6} />

</WorkedExample>

<WorkedExample
  title="Synthesizing Peer EBITDA Margins for Terminal Value"
  time="3 min"
  difficulty="easy"
>

An AI research prompt ingests the annual reports of 4 peer companies in the specialty chemicals sector:
- Peer A EBITDA Margin: 18.5%
- Peer B EBITDA Margin: 21.0%
- Peer C EBITDA Margin: 16.5%
- Peer D EBITDA Margin: 20.0%

Calculate the average peer EBITDA margin to establish a normalized terminal margin for the subject company.

**Step-by-step resolution:**
1. Sum of peer margins:
   $$18.5 + 21.0 + 16.5 + 20.0 = 76.0\\%$$
2. Peer average margin:
   $$\\text{Average Margin} = \\frac{76.0}{4} = 19.0\\%$$

The analyst sets the target company's terminal normalized EBITDA margin assumption to 19.0% based on verified peer median benchmarks.

<Result expr="19.0" value={19.0} />

</WorkedExample>

<WorkedExample
  title="Triangulating DCF Equity Value against EV/EBITDA Multiples"
  time="4 min"
  difficulty="medium"
>

A DCF model produces an Enterprise Value of ₹3,000 Crore for Target Co.
Target Co has:
- Cash & Equivalents: ₹200 Crore
- Total Debt: ₹500 Crore
- Forecasted FY25 EBITDA: ₹250 Crore

Calculate:
1. Implied Equity Value from DCF (in ₹ Crore).
2. The Implied EV/EBITDA multiple of the DCF valuation.

**Step-by-step resolution:**
1. Equity Value formula:
   $$\\text{Equity Value} = \\text{Enterprise Value} - \\text{Total Debt} + \\text{Cash}$$
   $$\\text{Equity Value} = 3,000 - 500 + 200 = ₹2,700.0 \\text{ Crore}$$
2. Implied EV/EBITDA multiple:
   $$\\text{Implied EV/EBITDA} = \\frac{\\text{Enterprise Value}}{\\text{EBITDA}} = \\frac{3,000}{250} = 12.0x$$

If public peers trade at 11x to 13x EV/EBITDA, the DCF value of 12.0x is robustly triangulated within realistic market pricing.

<Result expr="12.0" value={12.0} />

</WorkedExample>

## Common mistakes

| Mistake | What Happens | Professional Practice |
| :--- | :--- | :--- |
| **Letting AI Build the DCF Directly** | Asking an LLM to "calculate the DCF price" in one prompt. | The model outputs arbitrary present values without audited cell linkage. Build the model in Excel; use AI only to extract drivers. |
| **Unanchored Guidance Extraction** | Not asking the model for exact quotes and page references from the transcript. | Always demand direct transcript quotation and speaker role (CEO vs CFO) to verify guidance validity. |
| **Ignoring Seasonality in Quarters** | Annualizing a single quarter's revenue extracted by AI without seasonal adjustment. | Check whether the target business has Q3 festival or Q4 fiscal year-end seasonal concentration. |
| **Skipping Peer Multiples Triangulation** | Relying solely on a DCF model without checking implied trading multiples. | Always build a valuation football field comparing DCF implied multiples with historical peer trading multiples. |

## Practice questions

<PracticeSet lesson="m9-ai-dcf-research-demo" />

## Mini quiz

<MiniQuiz lesson="m9-ai-dcf-research-demo" />

## L3 Interview angle

<InterviewAngle lesson="m9-ai-dcf-research-demo" />

## Further reading

<FurtherReading items={[
  { link: "wall-street-prep", note: "Step-by-step institutional DCF modeling and peer trading comparables." },
  { link: "damodaran-online", note: "Aswath Damodaran on narrative and numbers in valuation." }
]} />
'''

    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "workflow", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the primary role of Generative AI in an institutional financial valuation workflow?",
            "options": [
                "Accelerating qualitative research, earnings guidance extraction, and peer benchmarking while keeping financial modeling in Excel",
                "Replacing Excel entirely with autonomous AI spreadsheets",
                "Signing off on legal auditor reports",
                "Predicting exact daily stock prices 12 months in advance"
            ],
            "correctIndex": 0,
            "hint": "AI excels at unstructured text extraction; spreadsheets excel at deterministic calculation.",
            "solutionSteps": [
                "Generative AI acts as a high-speed research accelerator for textual transcripts and reports.",
                "Deterministic financial modeling and sensitivity testing remain in Excel under full analyst control."
            ],
            "commonMistake": "Believing AI should replace the spreadsheet calculation engine entirely.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["workflow", "best-practice"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "guidance-revenue", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "Management guides FY25 revenue growth between 14% and 18%. Historical FY24 revenue was ₹1,000 Crore. What is the forecasted FY25 revenue using the guidance midpoint (in ₹ Crore)?",
            "answer": 1160.0, "check": "float(1000 * (1 + (0.14 + 0.18) / 2))", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Midpoint growth = 16.0%. Revenue = 1000 * 1.16.",
            "solutionSteps": [
                "Midpoint growth rate = (14% + 18%) / 2 = 16.0%.",
                "Forecasted Revenue = 1,000 * 1.16 = ₹1,160.0 Crore."
            ],
            "commonMistake": "Using 14% or 18% instead of the midpoint expectation.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["revenue-forecast", "guidance"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "capex-extraction", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "An AI summary extracts planned maintenance capex of ₹80 Crore and growth capex of ₹120 Crore. Depreciation is forecasted at ₹90 Crore. What is the net reinvestment into fixed assets (Capex - Depreciation in ₹ Crore)?",
            "answer": 110.0, "check": "float((80 + 120) - 90)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Total Capex = 80 + 120 = 200. Net Capex = 200 - 90.",
            "solutionSteps": [
                "Total Capex = ₹80 + ₹120 = ₹200.0 Crore.",
                "Net Reinvestment = Total Capex - Depreciation = ₹200 - ₹90 = ₹110.0 Crore."
            ],
            "commonMistake": "Omitting maintenance capex and counting only growth capex.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["capex", "reinvestment"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "prompt-structure", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Which prompting technique produces the most verifiable guidance extraction from a quarterly earnings transcript?",
            "options": [
                "Instructing the model to output a markdown table containing exact direct quotes, speaker name, and page citations alongside each extracted metric",
                "Asking the model: 'What do you think of this company?'",
                "Requesting a 1,000-word philosophical essay about corporate management",
                "Pasting only the table of contents of the filing"
            ],
            "correctIndex": 0,
            "hint": "Direct quotation and speaker attribution allow rapid human audit.",
            "solutionSteps": [
                "Demanding structured tabular output with direct transcript quotes and speaker attribution forces grounding.",
                "This allows the analyst to cross-verify extracted metrics against the primary document in seconds."
            ],
            "commonMistake": "Asking vague open-ended questions that invite creative AI editorializing.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["prompting", "extraction"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "equity-bridge", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "A DCF model yields an Enterprise Value of ₹1,800 Crore. The company has Debt of ₹350 Crore, Cash of ₹150 Crore, and Minority Interest of ₹50 Crore. Calculate the Equity Value (in ₹ Crore).",
            "answer": 1550.0, "check": "float(1800 - 350 + 150 - 50)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Equity Value = EV - Debt + Cash - Minority Interest.",
            "solutionSteps": [
                "Equity Value = Enterprise Value - Debt + Cash - Minority Interest.",
                "Equity Value = 1,800 - 350 + 150 - 50 = ₹1,550.0 Crore."
            ],
            "commonMistake": "Adding debt and subtracting cash.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["equity-bridge", "dcf"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "triangulation", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Why is it dangerous to rely exclusively on an intrinsic DCF valuation without triangulating against public trading multiples?",
            "options": [
                "Small variations in terminal growth rate and WACC can create massive swings in DCF value that diverge from current market reality",
                "DCF models are forbidden by SEBI guidelines",
                "Trading multiples are always 100% accurate reflections of intrinsic value",
                "DCF models cannot be calculated in Excel"
            ],
            "correctIndex": 0,
            "hint": "DCF models are highly sensitive to terminal assumptions; trading comps anchor them to market reality.",
            "solutionSteps": [
                "DCF models are extremely sensitive to discount rate and terminal growth assumptions.",
                "Comparing implied DCF multiples against prevailing peer trading comps ensures the valuation is commercially grounded."
            ],
            "commonMistake": "Treating a standalone DCF output as an indisputable absolute truth.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["triangulation", "valuation-multiples"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "nwc-forecast", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "An AI peer synthesis reports that median working capital intensity in an industry is 12% of revenue. If Target Co's revenue grows from ₹800 Crore in FY24 to ₹1,000 Crore in FY25 at this benchmark intensity, what is the cash flow impact of the change in NWC (in ₹ Crore)?",
            "answer": -24.0, "check": "float(- (1000 - 800) * 0.12)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Delta NWC = (1000 - 800) * 0.12 = +24. Cash impact is -Delta NWC = -24.",
            "solutionSteps": [
                "Revenue increase = 1,000 - 800 = ₹200 Crore.",
                "Increase in NWC = 200 * 0.12 = ₹24 Crore.",
                "An increase in working capital is a cash outflow: cash impact = -₹24.0 Crore."
            ],
            "commonMistake": "Treating an increase in working capital as a positive cash inflow.",
            "interviewFrequency": "high", "estimatedSeconds": 35, "tags": ["nwc", "cash-flow"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "executive-storyline", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "In an investment banking pitch deck, how should an analyst structure a slide summarizing AI-assisted earnings research?",
            "options": [
                "Using the Pyramid Principle: lead with the core investment takeaway (e.g., 'EBITDA margins will expand 150 bps to 18% by FY26 driven by plant automation'), supported by 3 structured proof pillars",
                "Past the raw 500-word text generated by the AI chatbot",
                "Show only Python code snippets",
                "Include a screenshot of the entire earnings call transcript"
            ],
            "correctIndex": 0,
            "hint": "Executive presentations require structured Pyramid conclusions, not raw text dumps.",
            "solutionSteps": [
                "Senior executives require the Pyramid Principle: lead with the answer/takeaway.",
                "Raw AI output must be synthesized into an executive takeaway supported by 3 clear data pillars."
            ],
            "commonMistake": "Copy-pasting unedited chat responses onto client slides.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["pyramid-principle", "communication"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "implied-pe", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "A DCF implies an Equity Value of ₹2,400 Crore. Forecasted Net Profit (PAT) for Year 1 is ₹150 Crore. What is the implied forward P/E multiple?",
            "answer": 16.0, "check": "float(2400 / 150)", "unit": "x", "tolerance": 0.01,
            "hint": "P/E = Equity Value / Net Profit.",
            "solutionSteps": [
                "Forward P/E = Equity Value / Forecasted PAT.",
                "P/E = 2,400 / 150 = 16.0x."
            ],
            "commonMistake": "Dividing Enterprise Value by PAT.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["pe-multiple", "valuation"]
        },
        {
            "id": f"{lid}-p010", "module": mod, "topic": "football-field", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is the primary visual function of a 'Valuation Football Field' chart in a pitch deck?",
            "options": [
                "Displaying valuation ranges across multiple methodologies (DCF, Trading Comps, Precedent Transactions, 52-week High/Low) on a single horizontal bar chart",
                "Tracking the performance of local football clubs",
                "Showing the company's employee headcount growth",
                "Listing the names of all investment banking analysts on the deal team"
            ],
            "correctIndex": 0,
            "hint": "A football field chart synthesizes overlapping valuation valuation bands.",
            "solutionSteps": [
                "A valuation football field visualizes valuation bands from DCF, trading comps, precedent transactions, and LBO models.",
                "It enables decision-makers to see the overlapping consensus valuation range."
            ],
            "commonMistake": "Assuming a football field only shows a single valuation point.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["football-field", "synthesis"]
        }
    ]

    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "ai-modeling-role", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Why should financial valuation calculations remain in Excel rather than inside an LLM chat window?",
            "options": [
                "Excel maintains auditable, transparent cell dependencies and deterministic mathematical precision",
                "Excel is legally required by company law for all valuations",
                "LLMs cannot open files larger than 10 KB",
                "Spreadsheets are automatically encrypted by banks"
            ],
            "correctIndex": 0,
            "hint": "Cell formulas provide transparent, dynamic audit trails for sensitivity tables.",
            "solutionSteps": [
                "Excel provides full auditability, dynamic cell linking, and deterministic calculations.",
                "LLMs generate static text without underlying recalculation engines."
            ],
            "commonMistake": "Assuming an AI chatbot's calculated final valuation price is auditable.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["excel", "auditability"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "guidance-synthesis", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the key benefit of using AI to ingest 4 competitor transcripts simultaneously?",
            "options": [
                "Identifying industry-wide capex patterns, pricing commentary, and supply chain bottlenecks in minutes",
                "Eliminating the need to read any financial statements",
                "Guaranteeing that all competitor CEOs are telling the truth",
                "Automatically buying shares in the highest-ranked company"
            ],
            "correctIndex": 0,
            "hint": "Cross-transcript synthesis highlights macro industry trends rapidly.",
            "solutionSteps": [
                "Simultaneous multi-transcript ingestion reveals broad industry trends.",
                "It highlights whether margin expansion is industry-wide or company-specific."
            ],
            "commonMistake": "Relying solely on AI synthesis without checking individual company disclosures.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["transcripts", "synthesis"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "capex-projection", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "When modeling terminal year reinvestment in a DCF, what is the standard theoretical assumption regarding Capex and Depreciation?",
            "options": [
                "Capex and Depreciation should converge closely to reflect a steady-state maintenance capital replacement profile",
                "Capex must be 10x higher than Depreciation permanently",
                "Depreciation should be set to zero in the terminal year",
                "Capex should be zero forever"
            ],
            "correctIndex": 0,
            "hint": "In mature steady state, firms only reinvest to replace depreciating capital assets.",
            "solutionSteps": [
                "In steady-state terminal growth, net capital additions moderate.",
                "Capex approximately equals Depreciation (adjusted for inflation/growth) to preserve existing productive capacity."
            ],
            "commonMistake": "Assuming high aggressive growth capex continues in perpetuity.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["terminal-value", "capex"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "prompt-validation", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "When extracting numbers from an annual report with an LLM, what is the best way to prevent numeric hallucination?",
            "options": [
                "Require the model to return the exact source table name, row header, and page number for every extracted number",
                "Ask the model to double the numbers to be safe",
                "Tell the model you are an expert professor",
                "Prompt in all capital letters"
            ],
            "correctIndex": 0,
            "hint": "Requiring exact table and page coordinates enables immediate human verification.",
            "solutionSteps": [
                "Demanding page coordinates and exact row/column labels grounds the output.",
                "It allows the analyst to verify the number in the source filing in seconds."
            ],
            "commonMistake": "Believing emotional appeals in prompts prevent mathematical hallucinations.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["grounding", "prompting"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "multiples-triangulation", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A DCF model implies an Enterprise Value of ₹4,000 Crore for a company with FY25 EBITDA of ₹400 Crore (implied multiple: 10.0x). If the public peer group trades at an average EV/EBITDA multiple of 14.0x, what is the percentage discount of the DCF valuation compared to peer market pricing?",
            "answer": 28.57, "check": "round(float((14.0 - 10.0) / 14.0 * 100), 2)", "unit": "%", "tolerance": 0.05,
            "hint": "Discount = (14 - 10) / 14 * 100.",
            "solutionSteps": [
                "Implied multiple = 10.0x; Peer multiple = 14.0x.",
                "Discount = (14.0 - 10.0) / 14.0 = 4.0 / 14.0 = 0.2857.",
                "In percent: 28.57%."
            ],
            "commonMistake": "Dividing the difference by 10.0x instead of the benchmark 14.0x.",
            "interviewFrequency": "medium", "estimatedSeconds": 35, "tags": ["multiples", "discount"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "guidance-divergence", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "If management guidance extracted from an earnings call predicts 20% revenue growth, but industry macro reports indicate sector growth of 6%, what should an analyst do in the DCF base case?",
            "options": [
                "Build scenario cases: model management guidance as an aggressive Bull Case, but use a conservative 8-10% in the Base Case supported by market share reality",
                "Adopt the 20% guidance blindly without question",
                "Assume management is committing accounting fraud",
                "Average 20% and 6% and never run sensitivity analysis"
            ],
            "correctIndex": 0,
            "hint": "Management guidance is often aspirational; prudent analysts model multiple scenarios.",
            "solutionSteps": [
                "Management guidance is often optimistic.",
                "Prudent modeling creates Base, Bull, and Bear scenarios, testing whether 20% requires unrealistic market share gains."
            ],
            "commonMistake": "Adopting management guidance as the guaranteed base case.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["scenarios", "modeling"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "pyramid-structure", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "According to the Pyramid Principle, what goes at the top of a research summary slide?",
            "options": [
                "The core conclusion or recommendation (the 'governing thought')",
                "A detailed background description of the company's founding history",
                "A list of software tools used in the analysis",
                "The analyst's resume"
            ],
            "correctIndex": 0,
            "hint": "The Pyramid Principle places the governing conclusion first.",
            "solutionSteps": [
                "The Pyramid Principle mandates top-down communication.",
                "The governing takeaway must lead the slide, followed by structured supporting proof points."
            ],
            "commonMistake": "Leading slides with chronological background history before stating the conclusion.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["pyramid-principle", "slide-design"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "wacc-sanity", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "An analyst calculates a WACC of 12.5% for an Indian mid-cap industrial firm. The 10-year Indian Government Bond yield (risk-free rate) is 7.1%. What is the implied spread (in basis points) of the firm's WACC over the risk-free rate?",
            "answer": 540.0, "check": "float((12.5 - 7.1) * 100)", "unit": "bps", "tolerance": 0.01,
            "hint": "Spread = 12.5% - 7.1% = 5.4%. 1% = 100 bps.",
            "solutionSteps": [
                "Spread = 12.5% - 7.1% = 5.4%.",
                "In basis points: 5.4 * 100 = 540.0 bps."
            ],
            "commonMistake": "Confusing basis points with percentage (reporting 5.4 instead of 540).",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["wacc", "spread"]
        }
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "workflow-pipeline", "deck": "concept", "priority": "P1", "front": "What is the 4-stage AI financial valuation pipeline?", "back": "1. Ingest unstructured filings/transcripts.\n2. Extract structured guidance via constrained prompts.\n3. Model deterministic DCF drivers in Excel.\n4. Triangulate against peer trading multiples."},
        {"id": f"{lid}-f02", "topic": "guidance-extraction-prompt", "deck": "concept", "priority": "P1", "front": "What must a guidance extraction prompt demand?", "back": "A structured table with: Metric, Guidance Range, Time Horizon, Direct Quote, and Page/Speaker citation."},
        {"id": f"{lid}-f03", "topic": "terminal-capex", "deck": "concept", "priority": "P1", "front": "What is the steady-state assumption for Capex in terminal DCF years?", "back": "Capex converges toward Depreciation (adjusted for inflation) as the business transitions to maintenance mode."},
        {"id": f"{lid}-f04", "topic": "equity-value-bridge", "deck": "formula", "priority": "P1", "front": "What is the formula to bridge Enterprise Value to Equity Value?", "back": "Equity Value = Enterprise Value - Total Debt + Cash & Equivalents - Minority Interest - Preferred Stock."},
        {"id": f"{lid}-f05", "topic": "valuation-triangulation", "deck": "concept", "priority": "P1", "front": "Why must a DCF be triangulated against trading multiples?", "back": "DCF models are sensitive to terminal growth and WACC; trading multiples provide market-grounded sanity checks."},
        {"id": f"{lid}-f06", "topic": "pyramid-deliverables", "deck": "concept", "priority": "P1", "front": "How do you present AI-synthesized research to partners?", "back": "Use the Pyramid Principle: lead with the core investment takeaway, supported by 3 structured quantitative proof pillars."},
        {"id": f"{lid}-f07", "topic": "nwc-cash-flow", "deck": "formula", "priority": "P1", "front": "How does an increase in Net Working Capital affect Free Cash Flow?", "back": "An increase in NWC is a cash OUTFLOW (subtract from cash flow: FCF = CFO - Capex - Delta NWC)."},
        {"id": f"{lid}-f08", "topic": "football-field-chart", "deck": "concept", "priority": "P1", "front": "What does a Valuation Football Field chart display?", "back": "Horizontal bar chart showing valuation ranges across DCF, Trading Comps, Precedent M&A, and 52-week trading bands."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "case", "priority": "P1",
            "question": "Walk me through how you used AI to accelerate a corporate research or financial modeling project from start to finish.",
            "whatInterviewerIsTesting": "Structured storytelling, real-world analytical maturity, and adherence to professional standards.",
            "modelAnswer": "I used an AI-accelerated workflow during a commercial due diligence project on an Indian manufacturing firm. The engagement required synthesizing 4 quarterly earnings transcripts, 3 competitor investor presentations, and an industry trade report within 48 hours. Rather than reading sequentially for 8 hours, I built a structured extraction prompt that ingested the transcripts and pulled management guidance on revenue growth, planned capex, raw material inflation, and export demand — demanding exact direct quotes and speaker timestamps for every figure. In 45 minutes, I had a clean comparative matrix of competitor capex plans. I then transferred these verified parameters into an Excel three-statement model to build a 5-year DCF. I used the midpoint of management's guidance for the Base Case and ran sensitivity tables across WACC and terminal growth. Finally, I triangulated the DCF implied EV/EBITDA against public trading comps, presenting the results as a clean Valuation Football Field slide using the Pyramid Principle. The client partner commended the depth of our competitor capex insights.",
            "followUps": [
                {"q": "What was the biggest discrepancy you caught during that workflow?", "a": "The AI initially claimed a competitor was cutting capex by 30%, but checking the direct quote revealed the CEO was referring only to one regional subsidiary, while overall corporate capex was expanding."}
            ],
            "commonMistakes": ["Describing AI as doing the modeling work rather than highlighting your own Excel construction and verification."]
        },
        {
            "id": f"{lid}-i02", "category": "technical", "priority": "P1",
            "question": "How do you defend your DCF valuation if an interviewer points out that your DCF implied share price is 25% higher than the current market price?",
            "whatInterviewerIsTesting": "Understanding market pricing vs intrinsic value, catalyst identification, and margin of safety.",
            "modelAnswer": "I welcome that observation because an intrinsic DCF is designed to uncover divergences between fundamental cash generation and current market sentiment. If my DCF indicates a 25% premium, I articulate three points: First, I identify the operational catalyst: does my model assume margin expansion from operating leverage that the market currently discounts due to short-term cyclical headwinds? Second, I benchmark implied multiples: if my DCF implies an EV/EBITDA of 12x while peers trade at 14x, the market is currently mispricing the firm below historical peer multiples. Third, I conduct reverse-engineering: I calculate what cost of capital or terminal growth the market is currently pricing into the stock price. This frames the 25% upside not as an aggressive bet, but as a quantified risk-reward thesis backed by operational cash flow drivers.",
            "followUps": [
                {"q": "What if your terminal growth rate is 6% in a mature economy?", "a": "A 6% terminal growth rate is unjustifiable if it exceeds long-term GDP growth; I would immediately correct it to 3-4% to ensure macroeconomic realism."}
            ],
            "commonMistakes": ["Panicking and assuming your model must be wrong just because it differs from the current market price."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P1",
            "question": "In what specific modeling steps would you strictly forbid junior analysts from using generative AI?",
            "whatInterviewerIsTesting": "Risk management, quantitative integrity, and supervisory judgment.",
            "modelAnswer": "I strictly forbid generative AI in two areas: First, executing formulaic arithmetic calculations — such as debt amortization schedules, working capital roll-forwards, and present value discounting. LLMs predict tokens probabilistically and must never be trusted to compute numbers that belong in audited spreadsheet formulas. Second, handling raw, unredacted client financial statements or non-public transaction data without sanitization. An analyst must never paste target company confidential data into a third-party AI tool. AI is an exceptional tool for summarizing complex qualitative filings and generating draft synthesis slides, but quantitative calculations belong exclusively in Excel, and verification belongs to the analyst.",
            "followUps": [
                {"q": "What about using Python inside ChatGPT Advanced Data Analysis?", "a": "Python execution is deterministic, but the analyst must still inspect the executed script to ensure it used the correct financial definitions."}
            ],
            "commonMistakes": ["Either banning AI completely out of fear or permitting unchecked AI calculation without safeguards."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

# =============================================================================
# 3. m9-ai-interview-qa (P1)
# =============================================================================
def build_m9_ai_interview_qa():
    lid = "m9-ai-interview-qa"
    mod = "m9"
    
    mdx = '''---
id: m9-ai-interview-qa
module: m9
title: "AI Interview Q&A"
priority: P1
estMinutes: 30
prerequisites: [m9-verification-confidentiality]
days: []
jd: "Demonstrate mature, high-leverage AI competency and risk-aware governance during analyst hiring interviews"
summary: "Mastering the AI conversation in finance interviews: positioning yourself as a 10x leveraged analyst, articulating prompt engineering architectures (few-shot, CoT), demonstrating compliance boundaries, and handling skepticism from senior interviewers."
---

## TL;DR

<TLDR>

- **Position as a High-Leverage Operator, Not a Passive Shortcut Taker:** Senior partners do not want analysts who use AI to avoid thinking; they want analysts who use AI to eliminate manual data ingestion friction so they can spend more time on deep commercial analysis.
- **The Core Interview Pitch:** "I treat AI as a research accelerator for parsing unstructured text and drafting initial synthesis, but I maintain 100% personal ownership of every number, formula, and citation in Excel."
- **Demonstrate Advanced Prompt Architecture:** Speak fluently about **Few-Shot Prompting**, **Chain of Thought (CoT)**, **Role-Task-Constraint-Format (RTCF)** frameworks, and **Retrieval-Augmented Generation (RAG)**.
- **Respect Compliance & Security:** Demonstrate deep respect for Material Non-Public Information (MNPI), non-disclosure agreements, and client data sanitization protocols.
- **Address Partner Skepticism Proactively:** When an interviewer says "AI just hallucinates numbers," agree immediately, explain *why* LLMs fail at arithmetic, and articulate your 3-point verification protocol.

</TLDR>

## Learning objectives

- Articulate a compelling, mature narrative around AI leverage in financial and management consulting interviews.
- Explain advanced prompt engineering architectures (Few-Shot, Chain of Thought, RTCF) with financial examples.
- Address interviewer skepticism regarding hallucinations and data security with poise and technical rigor.
- Differentiate between appropriate use cases (qualitative synthesis, drafting) and inappropriate use cases (unverified math, confidential uploads).
- Demonstrate readiness to accelerate deal sprints at Preferred Square without compromising compliance standards.

## Why this matters at PS

At Preferred Square, hiring managers are actively looking for candidates who represent the next generation of financial analysts — individuals who can produce high-quality financial work at 3x the speed of traditional analysts using modern AI tools. However, senior partners are rightfully wary of junior candidates who blindly trust AI outputs without understanding accounting mechanics. Demonstrating that you know how to wield AI as a high-leverage tool while maintaining rigorous institutional verification standards sets you apart from 99% of campus applicants.

## L0 Intuition

Imagine an interview for a professional rally race car driver:

- If the candidate says: "I just turn on the autonomous cruise control and take a nap while the car drives itself," the racing team will reject them instantly as a reckless liability.
- If another candidate says: "I refuse to use paddle shifters or electronic anti-lock brakes; I only drive purely manual cars from 1970," the team sees an obstinate purist who will lose every race to faster technology.
- But if the candidate says: "I master the advanced electronic telemetry and traction control systems to take corners at maximum speed, but I maintain complete physical control of the steering wheel and brake pressure at every split second," the team hires them on the spot.
- That third candidate is how you position your AI capabilities in finance interviews.

## L1 Mechanics

### 1. The RTCF Prompt Engineering Framework
When discussing prompt engineering in technical rounds, outline the **RTCF Framework**:
- **Role:** Assign a precise domain persona ("Act as a senior equity research analyst covering Indian capital goods").
- **Task:** Clearly define the analytical output ("Synthesize management commentary on export order books from the attached Q3 transcript").
- **Constraints:** Enforce negative and boundary constraints ("Do not summarize domestic numbers; do not guess unstated figures; if not mentioned, write 'Not Disclosed'").
- **Format:** Mandate structured output ("Provide a markdown table with columns: Metric, FY25 Guidance, Quote, Page Citation").

### 2. Few-Shot & Chain-of-Thought (CoT) Prompting
- **Few-Shot Prompting:** Providing 2-3 input-output exemplar pairs within the prompt so the model mimics the exact tone, depth, and formatting required.
- **Chain-of-Thought (CoT):** Adding "Think step by step" or explicitly outlining reasoning stages before generating the final conclusion. In business logic, CoT reduces cognitive jumps and improves reasoning coherence.

### 3. Handling the 3 Classic Interviewer Objections
1. *Objection:* "AI is inaccurate and makes up numbers."
   - *Response:* "You are completely right. LLMs predict linguistic tokens probabilistically and lack arithmetic execution registers. That is why I never use LLMs to compute financial numbers. I use LLMs to extract quotes and structure hypotheses, while building every calculation deterministically in Excel and verifying against primary SEBI filings."
2. *Objection:* "Using AI makes junior analysts intellectually lazy."
   - *Response:* "It actually raises the bar for analytical depth. Because AI handles the first draft of transcript scanning in 15 minutes instead of 3 hours, I have more time to run deep sensitivity tables, investigate working capital anomalies, and stress-test competitive moat durability."
3. *Objection:* "What about confidentiality and data security?"
   - *Response:* "Client confidentiality is sacred. I operate under strict sanitization protocols: private deal names, executive identities, and proprietary figures are indexed or masked before any model engagement, in full compliance with firm NDAs and SEBI insider trading regulations."

## L2 Worked examples

<WorkedExample
  title="Structuring a Few-Shot Financial Extraction Prompt"
  time="4 min"
  difficulty="medium"
>

An analyst needs an AI tool to categorize management commentary into one of three risk categories: `High Risk`, `Moderate Risk`, or `Low Risk`.
Design a Few-Shot prompt structure and evaluate the classification of the target excerpt:

*Target Excerpt:* "We are experiencing a 6-week customs delay on specialized imported semiconductors, which may cause a 5% shipment deferral from Q3 to Q4, though overall annual guidance remains unchanged."

**Step-by-step resolution:**
1. Structure the Few-Shot Exemplars:
   - Exemplar 1: "Our primary manufacturing facility was shut down indefinitely due to flooding." -> `High Risk` (Structural disruption).
   - Exemplar 2: "Office supply expenses increased 2% due to stationery inflation." -> `Low Risk` (Immaterial variance).
   - Exemplar 3: "Port congestion delayed raw material delivery by 3 weeks, pushing revenue into the subsequent quarter without order loss." -> `Moderate Risk` (Timing lag, full recovery expected).
2. Evaluate Target Excerpt:
   - The delay is transient (6 weeks).
   - Shipment deferral is minor (5%) and shifts between quarters.
   - Annual guidance is maintained.
   - The pattern matches Exemplar 3: **Moderate Risk** (Code: 2).

The few-shot prompt ensures deterministic, standardized risk classification across dozens of filing documents.

<Result expr="2" value={2} />

</WorkedExample>

<WorkedExample
  title="Calculating Analyst Time Savings & Productivity Uplift"
  time="3 min"
  difficulty="easy"
>

In a traditional research workflow, an analyst spends 6.0 hours reviewing 4 earnings call transcripts (1.5 hours per transcript).
Using an AI-assisted structured extraction workflow, transcript review and initial guidance synthesis takes 0.5 hours per transcript, followed by 0.5 hours of total cross-verification audit.

Calculate:
1. Total hours required under the AI-assisted workflow.
2. Total hours saved.
3. The percentage reduction in research turnaround time.

**Step-by-step resolution:**
1. AI workflow hours:
   $$\\text{Hours} = (4 \\times 0.5) + 0.5 = 2.0 + 0.5 = 2.5 \\text{ hours}$$
2. Hours saved:
   $$\\text{Saved} = 6.0 - 2.5 = 3.5 \\text{ hours}$$
3. Percentage reduction:
   $$\\text{Reduction} = \\frac{3.5}{6.0} \\times 100 = 58.33\\%$$

The analyst achieves a 58.33% reduction in turnaround time while preserving full audit traceability.

<Result expr="58.33" value={58.33} />

</WorkedExample>

<WorkedExample
  title="Structuring the 60-Second AI Elevator Pitch"
  time="3 min"
  difficulty="easy"
>

An interviewer asks: "How do you use AI in your daily analytical work?"
Evaluate the 3 core pillars of the model answer:
- Pillar 1: High-leverage text ingestion (synthesizing transcripts, 10-Ks, broker research in minutes).
- Pillar 2: Strict separation of powers (Excel owns math and models; AI assists qualitative synthesis).
- Pillar 3: Zero-compromise verification and data sanitization (auditing primary filings, masking client PII).

Count of core pillars that must be articulated in a 60-second response: exactly 3.

<Result expr="3" value={3} />

</WorkedExample>

## Common mistakes

| Mistake | What Happens | Professional Practice |
| :--- | :--- | :--- |
| **Claiming AI Does Everything** | Answering "I use ChatGPT to build all my DCF models and write my investment reports." | Signals laziness, lack of financial acumen, and high operational risk. Frame AI as a research accelerator. |
| **Denying AI Usage Completely** | Answering "I never touch AI; I do everything 100% by hand." | Signals technological obsolescence and resistance to modern workplace productivity tools. |
| **Vague Buzzword Soup** | Dropping terms like "neural networks" without explaining practical finance prompts or verification workflows. | Speak concretely about transcripts, guidance tables, Excel driver integration, and SEBI filing checks. |
| **Dismissing Security Concerns** | Saying "Client privacy isn't really an issue because nobody reads prompt logs." | Disqualifies candidate on compliance grounds. Emphasize strict PII redaction and NDA adherence. |

## Practice questions

<PracticeSet lesson="m9-ai-interview-qa" />

## Mini quiz

<MiniQuiz lesson="m9-ai-interview-qa" />

## L3 Interview angle

<InterviewAngle lesson="m9-ai-interview-qa" />

## Further reading

<FurtherReading items={[
  { link: "case-interview-vc", note: "Case interview frameworks and executive presentation structuring." },
  { link: "minto-pyramid", note: "The Pyramid Principle: logic in writing and thinking for consultants." }
]} />
'''

    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "interview-positioning", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the most effective way to position your use of generative AI in a financial analyst interview?",
            "options": [
                "As a high-leverage research accelerator that eliminates manual data extraction friction while maintaining 100% personal ownership and verification of all financial calculations",
                "As an automated replacement for financial analysts that does all the work",
                "As an experimental toy that has no practical application in serious finance",
                "As a secret tool that you use without telling your managers"
            ],
            "correctIndex": 0,
            "hint": "Highlight high leverage combined with rigorous personal accountability.",
            "solutionSteps": [
                "Positioning AI as a research accelerator highlights productivity and modern tooling.",
                "Emphasizing 100% personal ownership of verification reassures partners regarding reliability."
            ],
            "commonMistake": "Describing AI as an autonomous worker or downplaying personal responsibility.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["interview-pitch", "positioning"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "prompt-framework", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "In the RTCF prompt engineering framework, what does the 'C' stand for?",
            "options": [
                "Constraints (negative bounds, exclusions, and limits)",
                "Calculations (forcing math)",
                "Code (writing Python)",
                "Creativity (maximizing randomness)"
            ],
            "correctIndex": 0,
            "hint": "RTCF stands for Role, Task, Constraints, Format.",
            "solutionSteps": [
                "RTCF = Role, Task, Constraints, Format.",
                "'Constraints' specify boundary limits, negative guidance, and what the model must NOT do."
            ],
            "commonMistake": "Confusing Constraints with Calculations or Context.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["rtcf", "prompting"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "few-shot-prompting", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is the primary advantage of 'Few-Shot Prompting' over 'Zero-Shot Prompting' in financial analysis?",
            "options": [
                "Providing concrete input-output examples teaches the model the exact domain terminology, depth, and output schema expected",
                "It makes the prompt 10 times shorter",
                "It eliminates the need to provide any document context",
                "It guarantees zero GPU usage"
            ],
            "correctIndex": 0,
            "hint": "Few-shot provides exemplars to standardize output format and tone.",
            "solutionSteps": [
                "Few-shot prompting conditions the model using illustrative exemplars.",
                "This anchors the output tone, categorization criteria, and structural formatting reliably."
            ],
            "commonMistake": "Assuming few-shot prompting is only for programming code.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["few-shot", "prompting"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "time-savings", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "An analyst automates broker note summarization, reducing reading time from 40 minutes to 10 minutes per note. If the analyst processes 6 broker notes a week, how many minutes are saved weekly?",
            "answer": 180.0, "check": "float((40 - 10) * 6)", "unit": "minutes", "tolerance": 0.01,
            "hint": "30 minutes saved per note * 6 notes = 180 minutes.",
            "solutionSteps": [
                "Time saved per note = 40 - 10 = 30 minutes.",
                "Total weekly time saved = 30 * 6 = 180.0 minutes (3 hours)."
            ],
            "commonMistake": "Multiplying 40 by 6 without subtracting the 10 minutes spent.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["productivity", "time-savings"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "partner-skepticism", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "A senior consulting partner asks: 'Generative AI is notorious for hallucinating financial data. Why should I trust any deliverable you touched with AI?' How should you respond?",
            "options": [
                "Agree with the premise, explain that LLMs predict tokens rather than execute arithmetic, and describe your strict 3-point verification process (primary filing audit, Excel re-calculation, and sanity checks)",
                "Argue with the partner and say hallucinations no longer happen in modern models",
                "Blame OpenAI for any potential errors",
                "Offer to never use computers again"
            ],
            "correctIndex": 0,
            "hint": "Validate the partner's concern and explain your rigorous verification safeguards.",
            "solutionSteps": [
                "Partners test your intellectual honesty and risk management.",
                "Validating their concern and outlining a rigorous deterministic verification framework builds immediate trust."
            ],
            "commonMistake": "Defensively claiming modern AI models are 100% accurate.",
            "interviewFrequency": "high", "estimatedSeconds": 35, "tags": ["skepticism", "objection-handling"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "chain-of-thought", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is 'Chain-of-Thought' (CoT) prompting and how does it improve logical deduction?",
            "options": [
                "Instructing the model to output intermediate reasoning steps before arriving at a final conclusion",
                "Connecting multiple AI models in a blockchain network",
                "Repeating the same prompt five times in a row",
                "Translating thoughts into voice notes"
            ],
            "correctIndex": 0,
            "hint": "CoT prompts the model to 'think step by step' through intermediate logic.",
            "solutionSteps": [
                "Chain-of-Thought prompting directs the model to articulate intermediate reasoning steps.",
                "This allows more computation tokens for multi-step logical problems, reducing errors."
            ],
            "commonMistake": "Confusing Chain-of-Thought with blockchain technology.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["cot", "reasoning"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "division-of-labor", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "In professional financial advisory, what is the optimal 'Division of Labor' between an analyst, Excel, and an LLM?",
            "options": [
                "LLM extracts text & drafts ideas -> Excel calculates formulas & sensitivity -> Analyst verifies facts & owns client narrative",
                "LLM calculates all numbers -> Excel creates charts -> Analyst sleeps",
                "Analyst types transcripts manually -> LLM creates presentations -> Excel is deleted",
                "LLM negotiates deal pricing directly with the client CEO"
            ],
            "correctIndex": 0,
            "hint": "Each tool handles its core strength: LLM for text, Excel for math, Analyst for judgment.",
            "solutionSteps": [
                "LLM handles high-volume textual extraction and draft structuring.",
                "Excel maintains formulaic mathematical integrity.",
                "The Analyst exercises strategic judgment, verification, and client delivery."
            ],
            "commonMistake": "Overloading one tool with tasks outside its core capability.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["workflow", "best-practice"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "productivity-metric", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "If an analyst team completes 12 commercial research memos a month without AI, and 18 memos a month with structured AI assistance, what is the percentage increase in output productivity?",
            "answer": 50.0, "check": "float((18 - 12) / 12 * 100)", "unit": "%", "tolerance": 0.01,
            "hint": "(18 - 12) / 12 * 100.",
            "solutionSteps": [
                "Incremental output = 18 - 12 = 6 memos.",
                "Percentage increase = 6 / 12 = 0.50 -> 50.0%."
            ],
            "commonMistake": "Dividing by 18 instead of the baseline 12.",
            "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["productivity", "kpi"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "compliance-red-flag", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Which candidate response in an interview would be an immediate red flag for an investment banking compliance officer?",
            "options": [
                "'I frequently upload unreleased quarterly earnings models to ChatGPT to check if my formulas look right'",
                "'I always redact client names and financials before experimenting with prompt structures'",
                "'I re-calculate every ratio in Excel from audited primary statements'",
                "'I check cited SEBI circulars directly on the regulator website'"
            ],
            "correctIndex": 0,
            "hint": "Uploading unreleased earnings breaches insider trading and confidentiality laws.",
            "solutionSteps": [
                "Uploading unreleased earnings to public models is an egregious compliance violation.",
                "It demonstrates catastrophic ignorance of confidentiality and insider trading regulations."
            ],
            "commonMistake": "Believing personal convenience justifies bypassing compliance rules.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["compliance", "red-flag"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "system-prompt", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is the function of a 'System Prompt' in enterprise API deployments of language models?",
            "options": [
                "Setting global behavioral instructions, domain guardrails, and persistent output constraints across all user interactions",
                "Rebooting the computer operating system",
                "Clearing the browser cache automatically",
                "Downloading financial data from Bloomberg"
            ],
            "correctIndex": 0,
            "hint": "System prompts define persistent top-level rules and persona guardrails.",
            "solutionSteps": [
                "A system prompt sets foundational instructions and guardrails for the model.",
                "It enforces output rules and tone consistently regardless of individual user queries."
            ],
            "commonMistake": "Confusing system prompts with operating system commands.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["system-prompt", "api"]
        }
    ]

    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "interview-core-message", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the single most important message to convey when asked about AI in a financial interview?",
            "options": [
                "You leverage AI for high-speed research and draft structuring, but maintain 100% personal accountability and deterministic verification of all numbers",
                "You rely on AI to make all financial decisions",
                "You believe AI will make financial analysts obsolete by next year",
                "You never use technology newer than 1995"
            ],
            "correctIndex": 0,
            "hint": "Balance modern productivity with personal ownership.",
            "solutionSteps": [
                "Firms value analysts who move fast using modern tools.",
                "They require absolute personal accountability for quantitative accuracy."
            ],
            "commonMistake": "Portraying AI as an autonomous substitute for your own analytical thinking.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["interview-pitch", "core-concept"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "rtcf-framework", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Which component of the RTCF prompt engineering framework defines what the AI must NOT do?",
            "options": [
                "Constraints",
                "Role",
                "Task",
                "Format"
            ],
            "correctIndex": 0,
            "hint": "Constraints set negative bounds and guardrails.",
            "solutionSteps": [
                "Role sets identity, Task sets objective, Format sets output structure.",
                "Constraints define negative bounds, exclusions, and prohibited behaviors."
            ],
            "commonMistake": "Assuming Task includes negative exclusions.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["rtcf", "prompting"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "cot-logic", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Why does adding 'Think step by step' improve LLM reasoning performance on multi-step financial logic?",
            "options": [
                "It allows the model to generate intermediate reasoning tokens, breaking complex reasoning into manageable sequential steps",
                "It increases the internet bandwidth allocated to the server",
                "It automatically connects the model to Python",
                "It translates the prompt into binary code"
            ],
            "correctIndex": 0,
            "hint": "Generating intermediate reasoning tokens increases cognitive reasoning depth.",
            "solutionSteps": [
                "Transformer models process reasoning through generated tokens.",
                "Intermediate reasoning tokens allow the model to build dependencies before declaring a final answer."
            ],
            "commonMistake": "Viewing 'think step by step' as magic rather than token-level computation.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["cot", "transformer"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "few-shot-utility", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "In what scenario is Few-Shot Prompting most valuable in corporate due diligence?",
            "options": [
                "When standardizing risk categorizations across hundreds of customer feedback entries or transcript quotes",
                "When running a complex Monte Carlo DCF model",
                "When formatting an Excel spreadsheet with borders",
                "When writing a cover letter"
            ],
            "correctIndex": 0,
            "hint": "Few-shot excels at consistent schema adherence and categorization.",
            "solutionSteps": [
                "Categorizing qualitative entries requires consistent threshold criteria.",
                "Few-shot examples anchor the categorization boundaries reliably across documents."
            ],
            "commonMistake": "Using few-shot prompting for deterministic math calculations.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["few-shot", "categorization"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "data-privacy-nda", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Why is client data anonymization an essential professional habit even on secure enterprise AI accounts?",
            "options": [
                "It provides defense-in-depth against accidental data leakage, account compromises, and compliance audit flags",
                "It is required by Microsoft Excel",
                "It reduces the size of the computer memory",
                "It makes the prompt text look shorter"
            ],
            "correctIndex": 0,
            "hint": "Defense-in-depth ensures that even if credentials leak, client data remains protected.",
            "solutionSteps": [
                "Defense-in-depth is the hallmark of security engineering.",
                "Anonymizing at the prompt level ensures that even an account compromise leaves no proprietary data exposed."
            ],
            "commonMistake": "Relying 100% on software vendor security without practicing personal data hygiene.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["defense-in-depth", "security"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "prompt-injection-defense", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "How should an analyst protect an AI research pipeline from indirect prompt injection when analyzing third-party public web articles?",
            "options": [
                "Treat all third-party document text strictly as untrusted data inputs, separated from system instructions via clear delimiter tags",
                "Never read articles from the internet",
                "Disable the computer's firewall",
                "Ask the AI if the website is safe"
            ],
            "correctIndex": 0,
            "hint": "Separate instructions from untrusted data using delimiter tags.",
            "solutionSteps": [
                "Untrusted external text should be wrapped in explicit delimiter boundaries (e.g., `<document>...</document>`).",
                "The system instructions must explicitly state that text within delimiters is data, not instructions."
            ],
            "commonMistake": "Allowing untrusted third-party document text to mix directly with execution instructions.",
            "interviewFrequency": "medium", "estimatedSeconds": 30, "tags": ["security", "prompt-injection"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "partner-perspective", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the biggest fear of a consulting partner when an analyst uses AI on a client engagement?",
            "options": [
                "That the deliverable contains an unnoticed hallucinated error or leaked client secret that embarrasses the firm in front of the board",
                "That the analyst finished their work too quickly",
                "That the slides look too beautifully designed",
                "That the analyst learned new skills"
            ],
            "correctIndex": 0,
            "hint": "Partners bear ultimate liability for accuracy and client trust.",
            "solutionSteps": [
                "Partners worry about reputational damage, hallucinated numbers, and confidentiality breaches.",
                "Demonstrating your rigorous verification protocol eliminates their greatest fear."
            ],
            "commonMistake": "Failing to empathize with the partner's professional and legal liability.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["partner-perspective", "risk"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "pyramid-deliverable", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "How does using the Pyramid Principle in interview answers improve your score with hiring managers?",
            "options": [
                "It delivers the main conclusion in the first 10 seconds, followed by structured supporting pillars, demonstrating executive communication clarity",
                "It proves you know how to build stone pyramids",
                "It makes your answer sound like a mystery novel",
                "It extends your speaking time to 15 minutes"
            ],
            "correctIndex": 0,
            "hint": "Executive communication requires leading with the answer.",
            "solutionSteps": [
                "Consulting and finance leaders value direct, structured answers.",
                "Leading with the conclusion and supporting it with structured pillars shows executive presence."
            ],
            "commonMistake": "Meandering through background stories before getting to the point.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["pyramid-principle", "communication"]
        }
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "interview-pitch", "deck": "concept", "priority": "P1", "front": "What is the 30-second AI pitch for financial analysts?", "back": "I use AI as a research accelerator for parsing transcripts and drafting qualitative synthesis, but I maintain 100% personal ownership of every number in Excel and verify every fact against primary filings."},
        {"id": f"{lid}-f02", "topic": "rtcf-framework", "deck": "concept", "priority": "P1", "front": "What does RTCF stand for in prompt engineering?", "back": "Role, Task, Constraints, Format. A framework for building deterministic, professional prompts."},
        {"id": f"{lid}-f03", "topic": "few-shot-prompting", "deck": "concept", "priority": "P1", "front": "What is Few-Shot Prompting?", "back": "Providing 2-3 exemplar input-output pairs inside the prompt to anchor the expected domain tone, depth, and output structure."},
        {"id": f"{lid}-f04", "topic": "chain-of-thought", "deck": "concept", "priority": "P1", "front": "What is Chain-of-Thought (CoT) prompting?", "back": "Instructing the model to articulate intermediate reasoning steps ('think step by step') before outputting the final conclusion."},
        {"id": f"{lid}-f05", "topic": "division-of-labor", "deck": "concept", "priority": "P1", "front": "What is the ideal division of labor between AI, Excel, and Analyst?", "back": "AI extracts and drafts text; Excel computes formulas and sensitivity; Analyst verifies facts and owns the strategic client narrative."},
        {"id": f"{lid}-f06", "topic": "addressing-hallucinations", "deck": "concept", "priority": "P1", "front": "How do you answer: 'Doesn't AI hallucinate numbers?'", "back": "Agree that LLMs lack arithmetic registers, which is why you never use AI for math. Build all models in Excel and audit every source filing."},
        {"id": f"{lid}-f07", "topic": "system-prompt-purpose", "deck": "concept", "priority": "P1", "front": "What is the purpose of a System Prompt in API workflows?", "back": "Sets persistent top-level rules, behavioral constraints, and domain boundaries across all user interactions."},
        {"id": f"{lid}-f08", "topic": "partner-fear", "deck": "concept", "priority": "P1", "front": "What is a senior partner's main fear regarding junior AI usage?", "back": "Unnoticed hallucinated numbers or leaked client confidentiality embarrassing the firm. Address this with your verification protocol."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P1",
            "question": "How do you respond if an interviewer asks: 'Why should we hire you when generative AI can do financial analysis faster than any junior analyst?'",
            "whatInterviewerIsTesting": "Self-confidence, understanding of the human analyst's true value-add, and intellectual maturity.",
            "modelAnswer": "I welcome that question because it highlights exactly where the value of a great analyst lies today. Generative AI does not do financial analysis; it does text retrieval and draft summarization. AI cannot sit across from a CFO and detect hesitation when they discuss inventory write-downs. AI cannot verify whether a 15% EBITDA margin is sustainable under new environmental regulations. And AI cannot take legal or moral responsibility for a valuation presented to an investment committee. By hiring me, you are getting an analyst who leverages modern AI to complete in 2 hours what used to take 8 hours of manual transcription, and who uses those 6 saved hours to pressure-test unit economics, build dynamic sensitivity cases, and deliver verified, boardroom-ready strategic insights. I don't compete with AI; I use AI to be 3x more productive for your deal team.",
            "followUps": [
                {"q": "What is the first thing you do when you open a company's annual report?", "a": "I read the Independent Auditor's Report and Notes to Accounts for qualified opinions, contingent liabilities, and related party transactions before looking at top-line revenue."}
            ],
            "commonMistakes": ["Getting defensive or conceding that AI will replace all junior analysts soon."]
        },
        {
            "id": f"{lid}-i02", "category": "fit", "priority": "P1",
            "question": "Tell me about a time you used prompt engineering to solve a messy data extraction challenge.",
            "whatInterviewerIsTesting": "Practical fluency with prompt design and iterative problem-solving.",
            "modelAnswer": "During an academic valuation project on Indian renewable energy companies, I had to extract project pipeline capacities and tariff structures from 5 different investor presentations that all used different formatting and terminology. Initially, a simple zero-shot prompt returned vague paragraphs with missing data. I restructured the approach using the RTCF framework: I defined the Role as an Infrastructure Credit Analyst, specified the Task to pull only commissioned vs under-construction solar MW capacity, established Constraints forbidding ungrounded estimates, and mandated a strict Markdown tabular format with direct slide numbers. To ensure consistency, I added two Few-Shot exemplar pairs showing how to handle ambiguous disclosures. The resulting extraction was 100% structured, allowing me to import the table directly into Excel and build an accurate revenue ramp model in one afternoon.",
            "followUps": [
                {"q": "How did you verify that the model did not miss a project?", "a": "I summed the extracted MW capacities in Excel and cross-checked the total against the company's reported consolidated operational capacity on the balance sheet."}
            ],
            "commonMistakes": ["Giving a generic answer without naming prompt components (RTCF, few-shot) or verification checks."]
        },
        {
            "id": f"{lid}-i03", "category": "case", "priority": "P1",
            "question": "If you are assigned to a fast-turnaround commercial due diligence project at Preferred Square, what is your day-1 protocol for using AI tools?",
            "whatInterviewerIsTesting": "Operational readiness, adherence to compliance, and structured workflow execution.",
            "modelAnswer": "On Day 1, I follow a three-step protocol: First, Compliance Verification: I confirm with my engagement manager what client data tier we are operating under and verify that we only use approved enterprise AI environments with zero-data-retention guarantees. Second, Data Sanitization: before analyzing any internal CIM or target materials, I mask entity names, executive identities, and proprietary numbers. Third, Structured Ingestion: I set up a standardized prompt template to extract qualitative market dynamics, competitor positioning, and management guidance from public filings and broker research. This gives our deal team a comprehensive industry landscape briefing by the end of Day 1, allowing us to spend Day 2 and Day 3 focusing on commercial risk interviews and Excel financial modeling.",
            "followUps": [
                {"q": "What if the engagement manager tells you not to use any AI on this project?", "a": "I respect that instruction 100%. Client preferences and firm risk policies always override personal workflow habits."}
            ],
            "commonMistakes": ["Saying you would immediately upload the client's confidential CIM to your personal ChatGPT account."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

if __name__ == "__main__":
    print("Building Module 9 finish lessons...")
    build_m9_verification_confidentiality()
    build_m9_ai_dcf_research_demo()
    build_m9_ai_interview_qa()
    print("Module 9 complete!")
