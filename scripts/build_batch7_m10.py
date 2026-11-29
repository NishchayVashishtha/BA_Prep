"""
Builds Module 10 remaining lessons:
1. m10-ipo-process (P1)
2. m10-gst-banking-upi (P1)
3. m10-startups-funding-ma (P1)
4. m10-global-macro-ai-finance (P1)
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
# 1. m10-ipo-process (P1)
# =============================================================================
def build_m10_ipo_process():
    lid = "m10-ipo-process"
    mod = "m10"
    
    mdx = '''---
id: m10-ipo-process
module: m10
title: "IPO Process"
priority: P1
estMinutes: 30
prerequisites: [m10-regulators-exchanges]
days: []
jd: "Evaluate primary equity market offerings, regulatory filings (DRHP/RHP), pricing mechanisms, and allotment dynamics"
summary: "Master the Indian Initial Public Offering (IPO) lifecycle: Draft Red Herring Prospectus (DRHP) review, Book Building and price band mechanics, Anchor Investor allocation, ASBA process, investor quotas (QIB, NII, RII), and Grey Market Premium (GMP)."
---

## TL;DR

<TLDR>

- **IPO Lifecycle:** Board Approval $\\rightarrow$ Appointment of Merchant Bankers (BRLMs) $\\rightarrow$ Filing **DRHP** with SEBI $\\rightarrow$ Regulatory Comments $\\rightarrow$ Filing **RHP** with Registrar of Companies (RoC) $\\rightarrow$ Anchor Investor Bidding $\\rightarrow$ Public Issue Open (3 days) $\\rightarrow$ Basis of Allotment $\\rightarrow$ Listing on NSE/BSE ($T+3$ settlement).
- **Primary vs Secondary Issuance:** An IPO consists of a **Fresh Issue** (new shares issued, cash flows directly to company balance sheet) and/or an **Offer for Sale (OFS)** (existing promoters/PE funds sell existing shares, proceeds flow to selling shareholders).
- **Investor Allotment Quotas (SEBI ICDR):** For standard book-built issues:
  - **QIB (Qualified Institutional Buyers):** $50\\%$ of net issue (up to $60\\%$ of QIB portion can be allocated to Anchor Investors).
  - **NII (Non-Institutional Investors / HNIs):** $15\\%$ of net issue ($1/3$ for bids ₹2L-₹10L, $2/3$ for bids > ₹10L).
  - **RII (Retail Individual Investors):** $35\\%$ of net issue (individual bids up to ₹2,00,000).
- **Price Band Rule:** Under SEBI norms, the cap price cannot exceed $120\\%$ of the floor price (cap $\\le 1.20 \\times$ floor).
- **ASBA (Application Supported by Blocked Amount):** Investor funds remain blocked in their own bank accounts via UPI/net banking until final allotment; no money leaves the account if unallotted.

</TLDR>

## Learning objectives

- Map the chronological timeline and key regulatory milestones of an Indian IPO under SEBI ICDR Regulations.
- Differentiate between Fresh Issue capital expansion and Offer for Sale (OFS) promoter dilution.
- Calculate book building price bands, retail application lot sizes, and quota allocations.
- Evaluate the role of Anchor Investors and lock-in periods (30 days for 50%, 90 days for remaining 50%).
- Analyze subscription multiples, allotment probabilities, and Grey Market Premium (GMP) signaling.

## Why this matters at PS

At Preferred Square, analysts assist private equity sponsors with portfolio exit modeling and pre-IPO valuation memos. When an Indian portfolio company prepares to list on NSE/BSE, analysts evaluate peer IPO filings (DRHPs) to benchmark valuation multiples, assess offer sizes, and model post-issue dilution. Understanding the mechanics of fresh capital injection versus secondary PE exit is foundational to structuring exit returns (IRR and MoIC).

## L0 Intuition

Think of an IPO like a high-profile real estate development launching to the public:

- **The Architect's Blueprints (DRHP):** Before selling apartments, the builder submits detailed construction plans and financial disclosures to municipal regulators (SEBI) for review and public feedback.
- **The VIP Pre-Sale (Anchor Investors):** A day before the public launch, marquee institutional buyers (sovereign wealth funds, mutual funds) commit large blocks of capital at a fixed price to validate project credibility.
- **The Public Booking Window (Book Building):** For 3 days, retail homebuyers and high-net-worth investors submit bids within a designated price band.
- **Escrow Token Deposit (ASBA):** The bank locks the booking token in the buyer's account; if the apartment is not allotted in the lottery, the lock is instantly released.

## L1 Mechanics

### 1. Fresh Issue vs Offer for Sale (OFS)
- **Fresh Issue:**
  $$\\text{Post-Money Shares} = \\text{Pre-Money Shares} + \\frac{\\text{Fresh Issue Amount}}{\\text{Issue Price}}$$
  Proceeds fund capex, debt repayment, or organic growth on the balance sheet.
- **Offer for Sale (OFS):**
  $$\\text{Post-Money Shares} = \\text{Pre-Money Shares (no new shares created)}$$
  Selling promoters receive cash proceeds directly; company balance sheet cash is unaffected.

### 2. SEBI Book Building Price Band Rule
$$\\text{Cap Price} \\le 1.20 \\times \\text{Floor Price}$$
For example, if the Floor Price is ₹500, the Cap Price cannot exceed $500 \\times 1.20 = ₹600$.

### 3. Allotment Categories & Lot Sizing
- **Retail Minimum Lot Size:** Designed so that one minimum lot costs between ₹14,000 and ₹15,000.
  $$\\text{Lot Size} = \\left\\lfloor \\frac{15,000}{\\text{Cap Price}} \\right\\rfloor$$
- **Allotment in Oversubscribed Retail:** If retail is oversubscribed $10x$, allotment is conducted via an automated computer lottery where each winning applicant receives exactly one minimum lot.

### 4. Anchor Investor Lock-In Framework
- Anchors bid 1 day prior to public opening.
- **50% of Anchor Shares:** Locked in for 30 days post-listing.
- **Remaining 50% of Anchor Shares:** Locked in for 90 days post-listing (instituted to curb post-listing volatility).

## L2 Worked examples

<WorkedExample
  title="Calculating Post-IPO Equity Dilution from Fresh Issue"
  time="4 min"
  difficulty="medium"
>

A healthcare company has 80,000,000 pre-IPO shares outstanding.
It launches an IPO comprising:
- Fresh Issue: ₹300 Crore
- Offer for Sale (OFS): ₹200 Crore
- Final Issue Price: ₹150 per share

Calculate:
1. Number of new shares issued under the Fresh Issue.
2. Total post-IPO shares outstanding.
3. Percentage dilution experienced by pre-IPO shareholders.

**Step-by-step resolution:**
1. Number of fresh shares:
   $$\\text{Fresh Shares} = \\frac{₹3,000,000,000}{₹150} = 20,000,000 \\text{ shares}$$
2. Post-IPO shares outstanding:
   $$\\text{Total Shares} = 80,000,000 + 20,000,000 = 100,000,000 \\text{ shares}$$
   *(Note: OFS shares are existing shares transferred to the public and do not create new shares).*
3. Ownership percentage of original shareholders:
   $$\\text{Pre-IPO Shareholder Stake} = \\frac{80,000,000 - \\text{OFS Shares sold}}{100,000,000}$$
   OFS Shares sold:
   $$\\text{OFS Shares} = \\frac{₹2,000,000,000}{₹150} = 13,333,333 \\text{ shares}$$
   Retained shares = $80,000,000 - 13,333,333 = 66,666,667 \\text{ shares}$.
   Post-IPO ownership = $\\frac{66,666,667}{100,000,000} = 66.67\\%$.
   Total dilution = $100\\% - 66.67\\% = 33.33\\%$.

Total post-issue share count is exactly 100,000,000 shares (10.0 Crore shares).

<Result expr="100.0" value={100.0} />

</WorkedExample>

<WorkedExample
  title="SEBI Maximum Price Band Verification"
  time="3 min"
  difficulty="easy"
>

A merchant banker sets the Floor Price of an upcoming IPO at ₹450 per share.
Under SEBI ICDR Regulations, what is the maximum permissible Cap Price that can be established in the Red Herring Prospectus (in ₹)?

**Step-by-step resolution:**
1. SEBI price band cap rule:
   $$\\text{Maximum Cap Price} = \\text{Floor Price} \\times 1.20$$
2. Substitute values:
   $$\\text{Maximum Cap Price} = 450 \\times 1.20 = ₹540.0$$

The maximum allowable cap price is ₹540.0 per share.

<Result expr="540.0" value={540.0} />

</WorkedExample>

<WorkedExample
  title="Grey Market Premium (GMP) Listing Price Estimation"
  time="3 min"
  difficulty="easy"
>

An IPO has an issue price of ₹320 per share.
On the eve of listing, the unofficial Grey Market Premium (GMP) trades at ₹80 per share.
Calculate:
1. Expected listing price.
2. Implied percentage listing gain.

**Step-by-step resolution:**
1. Expected listing price:
   $$\\text{Expected Listing Price} = \\text{Issue Price} + \\text{GMP} = 320 + 80 = ₹400.0$$
2. Implied percentage gain:
   $$\\text{Listing Gain} = \\frac{80}{320} \\times 100 = 25.0\\%$$

The GMP signals an expected Day-1 listing gain of 25.0%.

<Result expr="25.0" value={25.0} />

</WorkedExample>

## Common mistakes

| Mistake | What Happens | Professional Practice |
| :--- | :--- | :--- |
| **Confusing Fresh Issue with OFS** | Assuming all IPO proceeds enter the company balance sheet. | Fresh Issue capital expands balance sheet cash; OFS proceeds flow directly to selling promoters/PE shareholders. |
| **Ignoring Anchor Lock-In Expiry** | Forecasting stable share prices 30 and 90 days post-listing. | Model supply overhang when the 30-day (50%) and 90-day (50%) anchor lock-ins expire. |
| **Treating GMP as a Formal Market Price** | Citing unregulated informal grey market quotes in statutory valuation reports. | GMP is an unofficial sentiment indicator with zero regulatory backing; use it strictly as a qualitative sentiment proxy. |
| **OFS Double-Counting Dilution** | Adding OFS shares to the company's total post-issue share count. | OFS represents a transfer of existing shares; only Fresh Issue shares increase total share count. |

## Practice questions

<PracticeSet lesson="m10-ipo-process" />

## Mini quiz

<MiniQuiz lesson="m10-ipo-process" />

## L3 Interview angle

<InterviewAngle lesson="m10-ipo-process" />

## Further reading

<FurtherReading items={[
  { link: "sebi-home", note: "SEBI (Issue of Capital and Disclosure Requirements) Regulations - ICDR." },
  { link: "nse-home", note: "NSE IPO platform, live bidding statistics, and listing requirements." }
]} />
'''

    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "drhp-rhp", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the critical difference between a Draft Red Herring Prospectus (DRHP) and a Red Herring Prospectus (RHP)?",
            "options": [
                "DRHP is submitted to SEBI for regulatory review and public comments without a price band; RHP contains the finalized price band and issue dates filed with the RoC",
                "DRHP is for debt issues; RHP is for equity issues",
                "DRHP is published after listing; RHP is published before listing",
                "DRHP does not disclose promoter shareholding"
            ],
            "correctIndex": 0,
            "hint": "DRHP is the draft for SEBI review; RHP has the operational price band.",
            "solutionSteps": [
                "DRHP is filed with SEBI for review, regulatory observations, and public feedback.",
                "RHP incorporates regulatory comments and contains the issue dates and price band filed with the Registrar of Companies."
            ],
            "commonMistake": "Thinking DRHP already contains the final public bidding price band.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["drhp", "rhp"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "price-band", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "If an issuer sets the Floor Price of an IPO at ₹200, what is the maximum permissible Cap Price under SEBI ICDR guidelines (in ₹)?",
            "answer": 240.0, "check": "float(200 * 1.20)", "unit": "₹", "tolerance": 0.01,
            "hint": "Cap Price <= Floor Price * 1.20.",
            "solutionSteps": [
                "SEBI mandate: Cap Price <= 120% of Floor Price.",
                "Max Cap Price = 200 * 1.20 = ₹240.0."
            ],
            "commonMistake": "Using a 25% or 30% band instead of the SEBI 20% limit.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["price-band", "sebi"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "fresh-vs-ofs", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "An IPO consists of a ₹500 Crore Fresh Issue and a ₹300 Crore Offer for Sale (OFS). How much incremental cash enters the company's balance sheet (excluding fees)?",
            "options": [
                "₹500 Crore",
                "₹800 Crore",
                "₹300 Crore",
                "₹200 Crore"
            ],
            "correctIndex": 0,
            "hint": "OFS proceeds flow directly to selling shareholders, not to the company.",
            "solutionSteps": [
                "Fresh Issue proceeds flow directly to the company balance sheet to fund operations.",
                "OFS proceeds flow entirely to the selling shareholders.",
                "Therefore, only the ₹500 Crore Fresh Issue enters the company."
            ],
            "commonMistake": "Summing Fresh Issue and OFS (₹800 Cr) as company cash.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["ofs", "balance-sheet"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "quotas", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "In a standard book-built Indian IPO, what percentage of the net offer is reserved for Retail Individual Investors (RII)?",
            "answer": 35.0, "check": "float(35.0)", "unit": "%", "tolerance": 0.01,
            "hint": "QIB = 50%, NII = 15%, RII = 35%.",
            "solutionSteps": [
                "Under standard SEBI book-building rules (profitability track record):",
                "QIB gets 50%, NII gets 15%, and Retail (RII) gets 35%."
            ],
            "commonMistake": "Confusing Retail quota (35%) with NII quota (15%).",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["quotas", "retail"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "anchor-lockin", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is the lock-in schedule for Anchor Investors in an Indian IPO under current SEBI rules?",
            "options": [
                "50% of shares locked for 30 days, and the remaining 50% locked for 90 days from the date of allotment",
                "100% of shares locked for 1 year",
                "Zero lock-in; anchors can sell on listing day",
                "50% locked for 10 days, 50% locked for 20 days"
            ],
            "correctIndex": 0,
            "hint": "SEBI introduced the 90-day lock-in for half the shares to stabilize post-listing trading.",
            "solutionSteps": [
                "Anchor investors face a two-tiered lock-in:",
                "50% of allocated shares have a 30-day lock-in, and the other 50% have a 90-day lock-in."
            ],
            "commonMistake": "Thinking all anchor shares unlock on Day 30.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["anchor-investors", "lock-in"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "asba", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "How does ASBA (Application Supported by Blocked Amount) protect retail IPO investors?",
            "options": [
                "Application money is merely blocked in the investor's own bank account and only debited upon successful allotment, eliminating refund delays",
                "It guarantees 100% allotment to all applicants",
                "It provides insurance against stock price declines on listing day",
                "It waives all capital gains taxes on IPO profits"
            ],
            "correctIndex": 0,
            "hint": "ASBA blocks money in the user's account until allotment.",
            "solutionSteps": [
                "ASBA keeps funds in the investor's account earning interest until allotment.",
                "If unallotted or partially allotted, funds are unblocked immediately without waiting for issuer refund cheques."
            ],
            "commonMistake": "Thinking ASBA guarantees allotment.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["asba", "banking"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "lot-size", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "An IPO has an issue price of ₹500 per share. If the minimum application amount must not exceed ₹15,000, what is the maximum number of shares in one minimum lot?",
            "answer": 30.0, "check": "float(15000 // 500)", "unit": "shares", "tolerance": 0.01,
            "hint": "15,000 / 500 = 30.",
            "solutionSteps": [
                "Lot Size = 15,000 / Issue Price.",
                "Lot Size = 15,000 / 500 = 30.0 shares."
            ],
            "commonMistake": "Calculating lot value in rupees rather than share count.",
            "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["lot-size", "retail"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "settlement-cycle", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is the standard listing timeline in India from the closure of the IPO issue (T-day)?",
            "options": [
                "T+3 business days",
                "T+6 business days",
                "T+10 business days",
                "T+30 business days"
            ],
            "correctIndex": 0,
            "hint": "SEBI reduced the listing timeline from T+6 to T+3 in 2023.",
            "solutionSteps": [
                "SEBI phased in a mandatory T+3 listing timeline in late 2023.",
                "Companies must list on the exchanges within 3 business days of issue closing."
            ],
            "commonMistake": "Citing the outdated T+6 listing timeline.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["listing-timeline", "sebi"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "gmp-calculation", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "An IPO has a cut-off price of ₹250. The grey market premium (GMP) is ₹50. What is the expected listing gain percentage?",
            "answer": 20.0, "check": "float(50 / 250 * 100)", "unit": "%", "tolerance": 0.01,
            "hint": "Listing Gain = GMP / Cut-off price * 100.",
            "solutionSteps": [
                "Gain = 50 / 250 = 0.20.",
                "Percentage = 0.20 * 100 = 20.0%."
            ],
            "commonMistake": "Dividing GMP by expected listing price (50 / 300).",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["gmp", "listing-gain"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "brlm-role", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is the primary statutory role of a Book Running Lead Manager (BRLM) in an IPO?",
            "options": [
                "Conducting legal and financial due diligence, drafting the offer document, managing roadshows, and pricing the issue in compliance with SEBI norms",
                "Guaranteed buying of all unsold shares at double the price",
                "Auditing the company's annual financial statements as statutory auditor",
                "Managing retail brokerage call centers"
            ],
            "correctIndex": 0,
            "hint": "BRLMs are registered investment banks managing the issuance process.",
            "solutionSteps": [
                "BRLMs (merchant bankers) structure the issue, perform statutory due diligence, interface with SEBI, and manage institutional roadshows.",
                "They cannot act as statutory auditors due to independence rules."
            ],
            "commonMistake": "Confusing merchant bankers with statutory auditors.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["brlm", "merchant-banking"]
        }
    ]

    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "ipo-timeline", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the chronological order of regulatory documents filed in an Indian IPO?",
            "options": [
                "DRHP (with SEBI) -> RHP (with RoC) -> Final Prospectus (with RoC post-pricing)",
                "RHP -> DRHP -> Final Prospectus",
                "Final Prospectus -> DRHP -> RHP",
                "DRHP -> Annual Report -> RHP"
            ],
            "correctIndex": 0,
            "hint": "Draft goes to SEBI first, then Red Herring to RoC, then Final Prospectus.",
            "solutionSteps": [
                "Step 1: DRHP filed with SEBI for review.",
                "Step 2: RHP filed with RoC before bidding opens.",
                "Step 3: Final Prospectus filed with RoC with final allotment price post-bidding."
            ],
            "commonMistake": "Reversing DRHP and RHP order.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["ipo-docs", "sequence"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "fresh-issue-effect", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What happens to the company's Book Value of Equity when a Fresh Issue is completed at a price significantly above existing book value?",
            "options": [
                "Book Value of Equity increases, and Book Value per Share typically increases",
                "Book Value of Equity drops to zero",
                "Retained earnings become negative",
                "Total share capital decreases"
            ],
            "correctIndex": 0,
            "hint": "Fresh cash expands equity through share capital and securities premium.",
            "solutionSteps": [
                "Fresh cash increases total equity (Share Capital + Securities Premium).",
                "Issuing shares above historical book value expands overall Book Value of Equity."
            ],
            "commonMistake": "Assuming new share issuance always reduces book value.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["fresh-issue", "book-value"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "retail-limit", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "What is the maximum investment amount (in ₹) for an application to qualify under the Retail Individual Investor (RII) category in an Indian IPO?",
            "answer": 200000.0, "check": "float(200000)", "unit": "₹", "tolerance": 0.01,
            "hint": "Up to ₹2 Lakh is Retail; above ₹2 Lakh is HNI/NII.",
            "solutionSteps": [
                "Under SEBI norms, retail individual investor applications are capped at ₹2,00,000.",
                "Applications exceeding ₹2 Lakh are categorized as Non-Institutional Investors (NII)."
            ],
            "commonMistake": "Confusing the retail limit (₹2 Lakh) with the small NII limit (₹10 Lakh).",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["rii-limit", "sebi"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "anchor-allocation", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "Under SEBI guidelines, what is the maximum percentage of the Qualified Institutional Buyer (QIB) portion that can be allocated to Anchor Investors?",
            "answer": 60.0, "check": "float(60.0)", "unit": "%", "tolerance": 0.01,
            "hint": "Up to 60% of the QIB quota can be allocated to anchors.",
            "solutionSteps": [
                "QIB portion accounts for 50% of the overall issue.",
                "Of this QIB quota, merchant bankers can allocate up to 60% to Anchor Investors."
            ],
            "commonMistake": "Thinking anchors can take 100% of the QIB portion.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["anchor-quota", "qib"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "gmp-risks", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Why is the Grey Market Premium (GMP) not a legally enforceable contract?",
            "options": [
                "It operates in an informal, unregulated cash market outside the clearing corporation and surveillance of SEBI/exchanges",
                "It is traded exclusively in foreign currency",
                "It requires approval from the Reserve Bank of India",
                "It is banned by the United Nations"
            ],
            "correctIndex": 0,
            "hint": "GMP is an unofficial over-the-counter sentiment signal without exchange clearing.",
            "solutionSteps": [
                "The grey market is an unofficial, informal OTC market.",
                "Trades are bilateral and lack legal enforceability through exchange clearing houses."
            ],
            "commonMistake": "Treating grey market quotes as legally binding exchange contracts.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["gmp", "regulation"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "price-band-rule", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "If a merchant banker proposes a Floor Price of ₹100 and a Cap Price of ₹130, does this comply with SEBI ICDR rules?",
            "options": [
                "No, because the Cap Price (₹130) exceeds 120% of the Floor Price (₹120)",
                "Yes, because any price band under ₹200 is permitted",
                "Yes, because merchant bankers have full discretion",
                "No, because price bands must be exactly ₹10 wide"
            ],
            "correctIndex": 0,
            "hint": "100 * 1.20 = 120. 130 > 120.",
            "solutionSteps": [
                "SEBI mandates Cap Price <= 1.20 * Floor Price.",
                "With Floor = 100, Cap cannot exceed 120. A cap of 130 violates the rule."
            ],
            "commonMistake": "Assuming there is no statutory limit on price band spread.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["price-band", "sebi-rules"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "t3-settlement", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "If an IPO closes for subscription on Monday (Day T), on which business day must the company list on the exchanges under the T+3 mandate?",
            "answer": 4.0, "check": "float(4)", "unit": "Day", "tolerance": 0.01,
            "hint": "T+1 Tuesday, T+2 Wednesday, T+3 Thursday (Day 4 of the week).",
            "solutionSteps": [
                "T = Monday.",
                "T+1 = Tuesday, T+2 = Wednesday, T+3 = Thursday.",
                "Listing occurs on Thursday (the 4th business day of the week)."
            ],
            "commonMistake": "Listing on Friday (T+4).",
            "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["t3", "settlement"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "retail-allotment-oversubscribed", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "When the retail category of an Indian IPO is oversubscribed 15x, how are shares allocated among applicants?",
            "options": [
                "Via an automated lottery system where each winning applicant receives exactly one minimum lot, ensuring the maximum number of unique retail holders",
                "Proportionally, where every applicant receives 1/15th of their applied shares",
                "All shares are given to the earliest applicants who bid on Day 1",
                "All shares are allocated to the highest bidder in rupees"
            ],
            "correctIndex": 0,
            "hint": "SEBI mandates lottery allotment of single lots to maximize unique retail participation.",
            "solutionSteps": [
                "Under SEBI rules, retail allotment in oversubscribed issues is not proportional.",
                "A computerized lottery awards one minimum lot per winning applicant until shares are exhausted."
            ],
            "commonMistake": "Assuming retail allotment is strictly proportional (pro-rata).",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["allotment", "lottery"]
        }
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "ipo-timeline", "deck": "concept", "priority": "P1", "front": "What is the regulatory sequence of an Indian IPO?", "back": "1. DRHP filed with SEBI.\n2. RHP with price band filed with RoC.\n3. Anchor bidding.\n4. Public issue (3 days).\n5. Listing on NSE/BSE under T+3."},
        {"id": f"{lid}-f02", "topic": "fresh-vs-ofs", "deck": "concept", "priority": "P1", "front": "What is the difference between Fresh Issue and OFS?", "back": "Fresh Issue: New shares created; cash enters company balance sheet.\nOFS: Existing shares transferred; cash goes to selling promoters/PE."},
        {"id": f"{lid}-f03", "topic": "sebi-price-band", "deck": "formula", "priority": "P1", "front": "What is the SEBI price band cap rule?", "back": "Cap Price <= 1.20 * Floor Price (maximum 20% spread between floor and cap)."},
        {"id": f"{lid}-f04", "topic": "quota-breakdown", "deck": "numbers", "priority": "P1", "front": "What are standard SEBI book-built IPO investor quotas?", "back": "QIB: 50% (up to 60% of QIB to Anchors).\nNII (HNI): 15%.\nRetail (RII): 35%."},
        {"id": f"{lid}-f05", "topic": "anchor-lockin", "deck": "concept", "priority": "P1", "front": "What is the Anchor Investor lock-in schedule?", "back": "50% of shares locked for 30 days post-allotment.\n50% of shares locked for 90 days post-allotment."},
        {"id": f"{lid}-f06", "topic": "asba-function", "deck": "concept", "priority": "P1", "front": "What is ASBA and its primary benefit?", "back": "Application Supported by Blocked Amount. Money stays in investor's bank account, debited only upon allotment."},
        {"id": f"{lid}-f07", "topic": "retail-limit", "deck": "numbers", "priority": "P1", "front": "What is the maximum bid amount for the Retail (RII) category?", "back": "₹2,00,000. Bids exceeding ₹2 Lakh are classified as Non-Institutional Investors (NII/HNI)."},
        {"id": f"{lid}-f08", "topic": "gmp-definition", "deck": "concept", "priority": "P1", "front": "What is Grey Market Premium (GMP)?", "back": "The unofficial over-the-counter premium over the issue price traded prior to listing. Expected Price = Issue Price + GMP."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P1",
            "question": "How do you evaluate whether an IPO's structure is attractive from a private equity investor's perspective versus a retail investor's perspective?",
            "whatInterviewerIsTesting": "Understanding capital structure incentives, balance sheet cash vs shareholder exit, and alignment of interest.",
            "modelAnswer": "I analyze the split between Fresh Issue and Offer for Sale (OFS). A Private Equity sponsor views an IPO primarily as a liquidity exit mechanism; their goal is to maximize OFS volume at premium valuation multiples to lock in fund MoIC and IRR, while retaining a sufficient stake to comply with promoter/pre-IPO lock-in rules (typically 6 months post-listing). Conversely, a retail investor or long-term fundamental analyst wants to see a substantial Fresh Issue component: fresh capital funds greenfield expansion, debt retirement, and R&D, directly expanding future earnings capacity. If an IPO is 100% OFS where the founders and PE investors cash out completely while zero capital enters the operating business, it raises governance red flags regarding whether insiders see limited future upside.",
            "followUps": [
                {"q": "Is 100% OFS always bad?", "a": "Not necessarily for asset-light, cash-generative businesses that have zero debt and need no capex (e.g., tech or consulting platforms); but in capital-intensive sectors, high OFS signals opportunistic cashing out."}
            ],
            "commonMistakes": ["Assuming OFS proceeds flow into company bank accounts to reduce corporate leverage."]
        },
        {
            "id": f"{lid}-i02", "category": "case", "priority": "P1",
            "question": "A newly listed stock surges 40% on Day 1, but drops 25% on Day 31. What market dynamic could explain this cliff?",
            "whatInterviewerIsTesting": "Market mechanics, institutional lock-in expiries, and liquidity overhang.",
            "modelAnswer": "This pattern is the classic 'Anchor Lock-In Expiry' cliff. Under SEBI regulations, 50% of the shares allocated to Anchor Investors are locked in for exactly 30 days post-listing. Anchor investors often include momentum hedge funds, mutual funds, or foreign portfolio investors who acquired large allocations at the issue price. When Day 30 passes, a massive supply of freely tradeable shares unlocks on Day 31. If the stock traded at a 40% premium, anchor investors rush to lock in profitable gains, dumping millions of shares into the secondary market. If retail and institutional daily trading volume cannot absorb this institutional block, the stock experiences sharp price compression. At Preferred Square, we model anchor lock-in expiry dates on all IPO monitoring dashboards to anticipate supply overhang.",
            "followUps": [
                {"q": "What happens on Day 91?", "a": "The remaining 50% of anchor shares unlock, creating a second potential supply overhang event."}
            ],
            "commonMistakes": ["Attributing the Day 31 drop solely to macro earnings news without checking regulatory lock-in schedules."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P1",
            "question": "Walk me through how a book-building process discovers the final cut-off price in an Indian IPO.",
            "whatInterviewerIsTesting": "Understanding cumulative demand aggregation and clearing price mechanics.",
            "modelAnswer": "The issuer and merchant bankers establish a price band (e.g., ₹200 to ₹240, where Cap <= 1.20 * Floor). Over the 3-day public bidding period, institutional and retail investors submit bids specifying quantity and bid price (or select 'Cut-off' to bid at whatever final price is chosen). Once the issue closes, the Book Running Lead Manager aggregates all bids into a cumulative demand curve: tallying total shares demanded at ₹240, ₹230, ₹220, down to ₹200. The cut-off price is the highest price at which total cumulative demand equals or exceeds the total number of shares offered. If the issue is heavily oversubscribed, the cut-off price is set at the Cap Price (₹240). All successful bidders pay this cut-off price, and bids below this price are rejected with funds unblocked via ASBA.",
            "followUps": [
                {"q": "Can retail investors bid below the Floor Price?", "a": "No, bids outside the designated price band are invalid and automatically rejected by the exchange order book."}
            ],
            "commonMistakes": ["Thinking cut-off price is an arithmetic average of all submitted bid prices."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

# =============================================================================
# 2. m10-gst-banking-upi (P1)
# =============================================================================
def build_m10_gst_banking_upi():
    lid = "m10-gst-banking-upi"
    mod = "m10"
    
    mdx = '''---
id: m10-gst-banking-upi
module: m10
title: "GST, Banking & UPI"
priority: P1
estMinutes: 30
prerequisites: []
days: []
jd: "Analyze Indian indirect taxation (GST), commercial banking credit cycles, NPA recognition, and digital payment ecosystems"
summary: "Comprehensive guide to Indian macroeconomic infrastructure: Goods & Services Tax (CGST, SGST, IGST) and Input Tax Credit (ITC) mechanics, commercial banking ratios (CRR, SLR, Repo rate), asset classification (SMA-0/1/2, Gross vs Net NPA), and UPI transaction volume dynamics."
---

## TL;DR

<TLDR>

- **GST Architecture:** India operates a dual GST model: **Intra-state sales** split equally into **CGST** (Central) and **SGST** (State); **Inter-state sales** levy **IGST** (Integrated GST).
- **Input Tax Credit (ITC):** Businesses subtract GST paid on input purchases from GST collected on sales, remitting only the net value-added tax to the government: $\\text{Net GST Payable} = \\text{Output GST} - \\text{Input Tax Credit (ITC)}$.
- **Monetary Policy Levers:**
  - **Repo Rate:** The benchmark interest rate at which RBI lends short-term liquidity to commercial banks against government securities.
  - **Cash Reserve Ratio (CRR):** Percentage of Net Demand and Time Liabilities (NDTL) banks must hold in cash reserves with RBI (earns 0% interest).
  - **Statutory Liquidity Ratio (SLR):** Mandatory percentage of NDTL invested in approved liquid assets (predominantly Central/State Government Securities, G-Secs).
- **Asset Quality & NPA Classification:** A loan becomes a **Non-Performing Asset (NPA)** when interest or principal remains overdue for $> 90$ days. Pre-NPA stress is tracked via **Special Mention Accounts**:
  - **SMA-0:** 1 to 30 days overdue.
  - **SMA-1:** 31 to 60 days overdue.
  - **SMA-2:** 61 to 90 days overdue.
- **UPI & Digital Rails:** Unified Payments Interface (built by NPCI) processes over 14 billion monthly transactions, driving digital commerce financialization and real-time cash flow underwriting for MSMEs.

</TLDR>

## Learning objectives

- Calculate net GST liability and trace Input Tax Credit (ITC) flow across multi-tier corporate supply chains.
- Analyze the impact of RBI monetary policy changes (Repo, CRR, SLR) on bank net interest margins (NIM).
- Differentiate between Gross NPA and Net NPA and compute provisioning coverage ratios (PCR).
- Classify credit stress using RBI's Special Mention Account (SMA-0, SMA-1, SMA-2) framework.
- Evaluate how digital payment rails (UPI, Account Aggregator) transform credit underwriting and corporate cash flows.

## Why this matters at PS

At Preferred Square, analysts review Indian corporate financial statements where GST compliance, working capital financing, and bank debt covenants intersect. An unverified GST Input Tax Credit discrepancy can trigger audit qualifications or working capital freezes by tax authorities. Furthermore, when analyzing financial sector clients (banks, NBFCs), analysts must dissect asset quality — evaluating whether reported loan book expansion is backed by solid provision coverage or masked by high SMA-2 delinquencies.

## L0 Intuition

Think of these three systems like the circulatory and nervous system of the Indian economy:

- **GST is the Tax Flow Meter:** It records every commercial value addition along the supply chain. If a steelmaker sells to an auto parts maker who sells to a car manufacturer, each player only pays tax on their incremental value addition, ensuring taxes don't cascade on top of taxes.
- **Banking is the Oxygen Pump:** The RBI acts as the central regulator, turning the Repo valve to inject or drain liquidity, while commercial banks channel capital to businesses through disciplined credit underwriting.
- **UPI is the High-Speed Fiber Rail:** It eliminates cash transaction friction, enabling billions of instantaneous digital settlements that generate transparent digital audit trails for credit scoring.

## L1 Mechanics

### 1. The Input Tax Credit (ITC) Equation
$$\\text{Net GST Payable to Govt} = \\text{Output Tax on Sales} - \\text{Input Tax Credit (ITC) on Purchases}$$
- If Output Tax ($₹180$) > Input Tax ($₹100$), the business remits $₹80$ cash to the government portal.
- If Input Tax > Output Tax, the excess carries forward as an electronic credit ledger balance.

### 2. Bank Balance Sheet Mechanics (NDTL)
$$\\text{NDTL} = \\text{Demand Liabilities (CASA)} + \\text{Time Liabilities (Fixed Deposits)} - \\text{Inter-bank Deposits}$$
- **CRR:** Held as physical cash balances with RBI.
- **SLR:** Held in sovereign G-Secs and Treasury Bills.
- **Lendable Resources:** $\\text{Lendable Funds} \\approx \\text{NDTL} \\times [1 - (\\text{CRR} + \\text{SLR})]$.

### 3. Net Interest Margin (NIM)
$$\\text{NIM} = \\frac{\\text{Interest Income Earned} - \\text{Interest Expense Paid}}{\\text{Average Total Earning Assets}} \\times 100$$
Healthy Indian private sector banks typically maintain NIM between $3.8\\%$ and $4.3\\%$.

### 4. Gross vs Net NPA & Provision Coverage Ratio (PCR)
- **Gross NPA Ratio:**
  $$\\text{Gross NPA (\\%)} = \\frac{\\text{Gross NPAs}}{\\text{Gross Advances}} \\times 100$$
- **Net NPA Ratio:**
  $$\\text{Net NPA (\\%)} = \\frac{\\text{Gross NPAs} - \\text{Provisions}}{\\text{Gross Advances} - \\text{Provisions}} \\times 100$$
- **Provision Coverage Ratio (PCR):**
  $$\\text{PCR} = \\frac{\\text{Cumulative Provisions Held}}{\\text{Gross NPAs}} \\times 100$$
  Conservative banks target $\\text{PCR} \\ge 75\\%$.

## L2 Worked examples

<WorkedExample
  title="Calculating Supply Chain GST Liability and ITC Flow"
  time="4 min"
  difficulty="medium"
>

A manufacturing chain operates within Maharashtra (18% GST rate: 9% CGST + 9% SGST):
- Supplier sells raw material to Manufacturer for ₹1,000 + 18% GST (₹180).
- Manufacturer adds value of ₹500 (total sale price = ₹1,500) and sells finished goods to Retailer + 18% GST.
- Retailer adds value of ₹300 (total sale price = ₹1,800) and sells to end consumer + 18% GST.

Calculate:
1. Output GST collected by the Manufacturer.
2. Input Tax Credit (ITC) claimed by the Manufacturer.
3. Net cash GST paid to the government by the Manufacturer.
4. Total cumulative tax collected by the government across the entire chain.

**Step-by-step resolution:**
1. Manufacturer's sale:
   $$\\text{Selling Price} = ₹1,500$$
   $$\\text{Output GST} = 1,500 \\times 0.18 = ₹270.0$$
2. Manufacturer's Input Tax Credit:
   The Manufacturer paid ₹180 GST on raw materials.
   $$\\text{ITC Available} = ₹180.0$$
3. Net GST paid by Manufacturer:
   $$\\text{Net Tax Paid} = \\text{Output GST} - \\text{ITC} = 270 - 180 = ₹90.0$$
   *(Note: This ₹90 exactly equals 18% on the ₹500 value addition: $500 \\times 0.18 = 90$).*
4. Total cumulative tax collected:
   - Supplier pays: ₹180
   - Manufacturer pays: ₹90
   - Retailer pays: $1,800 \\times 0.18 - 270 = 324 - 270 = ₹54$
   - Total = $180 + 90 + 54 = ₹324.0$ (which equals 18% of the final ₹1,800 retail price).

The Manufacturer pays net ₹90.0 to the government.

<Result expr="90.0" value={90.0} />

</WorkedExample>

<WorkedExample
  title="Bank Net NPA and Provision Coverage Ratio (PCR) Analysis"
  time="4 min"
  difficulty="medium"
>

An Indian commercial bank reports:
- Total Gross Advances: ₹100,000 Crore
- Gross Non-Performing Assets (GNPA): ₹4,000 Crore
- Specific Loan Loss Provisions Held: ₹3,000 Crore

Calculate:
1. Gross NPA ratio (in %).
2. Net NPA in ₹ Crore.
3. Provision Coverage Ratio (PCR in %).

**Step-by-step resolution:**
1. Gross NPA percentage:
   $$\\text{Gross NPA \\%} = \\frac{4,000}{100,000} \\times 100 = 4.0\\%$$
2. Net NPA in ₹ Crore:
   $$\\text{Net NPA} = \\text{Gross NPA} - \\text{Provisions} = 4,000 - 3,000 = ₹1,000.0 \\text{ Crore}$$
3. Provision Coverage Ratio:
   $$\\text{PCR} = \\frac{\\text{Provisions}}{\\text{Gross NPA}} \\times 100 = \\frac{3,000}{4,000} \\times 100 = 75.0\\%$$

The bank exhibits a conservative PCR of 75.0%, insulating its balance sheet against unexpected default write-offs.

<Result expr="75.0" value={75.0} />

</WorkedExample>

<WorkedExample
  title="Impact of CRR Hike on Bank Lendable Resources"
  time="3 min"
  difficulty="easy"
>

A commercial bank has Net Demand and Time Liabilities (NDTL) of ₹50,000 Crore.
Statutory Liquidity Ratio (SLR) is fixed at 18.0%.
The RBI increases the Cash Reserve Ratio (CRR) from 4.0% to 4.5%.

Calculate the exact reduction in the bank's lendable liquidity resources (in ₹ Crore).

**Step-by-step resolution:**
1. Incremental CRR hike:
   $$\\Delta \\text{CRR} = 4.5\\% - 4.0\\% = 0.5\\%$$
2. Reduction in lendable cash:
   $$\\text{Liquidity Drained} = \\text{NDTL} \\times \\Delta \\text{CRR}$$
   $$\\text{Liquidity Drained} = 50,000 \\times 0.005 = ₹250.0 \\text{ Crore}$$

The 50 bps CRR hike instantly drains ₹250.0 Crore of lendable cash from this bank.

<Result expr="250.0" value={250.0} />

</WorkedExample>

## Common mistakes

| Mistake | What Happens | Professional Practice |
| :--- | :--- | :--- |
| **Cascading Tax Assumption** | Calculating GST on the gross price without deducting input credits. | Apply the ITC formula: tax is paid only on value addition, eliminating tax cascading. |
| **Confusing Gross vs Net NPA** | Assessing bank credit health using Gross NPA while ignoring provisions. | Always examine Net NPA and PCR: a bank with 5% GNPA and 80% PCR is far safer than one with 3% GNPA and 30% PCR. |
| **Overlooking SMA-2 Early Warnings** | Believing credit health is fine because reported NPAs are low. | Monitor Special Mention Accounts (SMA-1 and SMA-2); loans overdue 61-90 days are leading indicators of future NPAs. |
| **Assuming CRR Earns Interest** | Modeling interest income on cash held with RBI under CRR. | Under RBI law, banks earn 0% interest on mandatory CRR cash balances. |

## Practice questions

<PracticeSet lesson="m10-gst-banking-upi" />

## Mini quiz

<MiniQuiz lesson="m10-gst-banking-upi" />

## L3 Interview angle

<InterviewAngle lesson="m10-gst-banking-upi" />

## Further reading

<FurtherReading items={[
  { link: "rbi-home", note: "Reserve Bank of India Master Circulars on Prudential Norms and Asset Classification." },
  { link: "gst-portal", note: "Official GST Council rates, input tax credit rules, and filing timelines." }
]} />
'''

    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "gst-split", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "When a software consultancy in Bangalore provides services to a client located in Bangalore at an 18% GST rate, how is the tax revenue split?",
            "options": [
                "9% CGST (Central Government) and 9% SGST (Karnataka State Government)",
                "18% IGST to the Central Government exclusively",
                "18% SGST to Karnataka Government exclusively",
                "10% CGST and 8% SGST"
            ],
            "correctIndex": 0,
            "hint": "Intra-state transactions split 50/50 into CGST and SGST.",
            "solutionSteps": [
                "Intra-state sales (within Karnataka) attract CGST and SGST in equal 50/50 proportion.",
                "An 18% headline rate splits into 9% CGST and 9% SGST."
            ],
            "commonMistake": "Applying IGST to intra-state transactions.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["gst", "tax-split"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "itc-calculation", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "A trading firm collects ₹45 Lakh in Output GST on sales. During the same tax period, it paid ₹32 Lakh in GST on input purchases. What is its net cash GST liability payable to the government (in ₹ Lakh)?",
            "answer": 13.0, "check": "float(45 - 32)", "unit": "₹ Lakh", "tolerance": 0.01,
            "hint": "Net GST = Output GST - Input Tax Credit.",
            "solutionSteps": [
                "Net Tax Payable = Output GST - Input Tax Credit (ITC).",
                "Net Tax = 45 - 32 = ₹13.0 Lakh."
            ],
            "commonMistake": "Adding output and input taxes together.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["itc", "gst"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "npa-definition", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "Under standard RBI prudential norms, after how many days of continuous interest or principal overdue does a commercial loan classify as a Non-Performing Asset (NPA)?",
            "answer": 90.0, "check": "float(90)", "unit": "days", "tolerance": 0.01,
            "hint": "The standard regulatory threshold is 90 days.",
            "solutionSteps": [
                "Under RBI master directions, an asset is classified as NPA if interest or principal installment remains overdue for more than 90 days.",
                "Prior to 90 days, the loan is tracked under SMA-0, SMA-1, or SMA-2."
            ],
            "commonMistake": "Confusing 90 days (NPA) with 60 days (SMA-2).",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["npa", "rbi-norms"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "sma-classification", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "If a corporate borrower's term loan installment is 68 days overdue, into which RBI Special Mention Account category does it fall?",
            "options": [
                "SMA-2 (61 to 90 days overdue)",
                "SMA-1 (31 to 60 days overdue)",
                "SMA-0 (1 to 30 days overdue)",
                "Substandard NPA"
            ],
            "correctIndex": 0,
            "hint": "SMA-0: 1-30 days; SMA-1: 31-60 days; SMA-2: 61-90 days.",
            "solutionSteps": [
                "SMA-0 covers 1-30 days overdue.",
                "SMA-1 covers 31-60 days overdue.",
                "SMA-2 covers 61-90 days overdue. At 68 days, the loan is in SMA-2."
            ],
            "commonMistake": "Classifying 68 days as an NPA before reaching the 90-day threshold.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["sma", "asset-quality"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "pcr-calculation", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "A bank has Gross NPAs of ₹6,000 Crore and holds specific provisions of ₹4,800 Crore against them. What is the Provision Coverage Ratio (PCR in %)?",
            "answer": 80.0, "check": "float(4800 / 6000 * 100)", "unit": "%", "tolerance": 0.01,
            "hint": "PCR = Provisions / Gross NPAs * 100.",
            "solutionSteps": [
                "PCR = Provisions / GNPA * 100.",
                "PCR = 4,800 / 6,000 * 100 = 80.0%."
            ],
            "commonMistake": "Dividing provisions by net advances.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["pcr", "banking"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "repo-rate-transmission", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "When the RBI Monetary Policy Committee (MPC) hikes the Repo Rate by 50 basis points, what is the immediate expected effect on Indian commercial banks?",
            "options": [
                "Borrowing costs from RBI increase, leading banks to raise external benchmark lending rates (EBLR/MCLR) and interest rates on fixed deposits",
                "Banks are forced to shut down automated teller machines (ATMs)",
                "Cash reserve requirements drop to zero",
                "Home loan EMIs decrease immediately"
            ],
            "correctIndex": 0,
            "hint": "Higher repo rate increases the cost of funds, driving lending rates upward.",
            "solutionSteps": [
                "Repo rate is the policy rate at which RBI lends short-term funds to banks.",
                "A repo hike increases bank marginal cost of funds, prompting banks to raise lending rates (raising EMIs) and deposit rates."
            ],
            "commonMistake": "Thinking repo rate hikes lower loan interest rates.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["repo-rate", "monetary-policy"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "crr-interest", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "What annual interest rate percentage does the Reserve Bank of India pay to commercial banks on mandatory Cash Reserve Ratio (CRR) deposits held with the central bank?",
            "answer": 0.0, "check": "float(0)", "unit": "%", "tolerance": 0.01,
            "hint": "CRR earns zero interest.",
            "solutionSteps": [
                "Under Section 42 of the RBI Act, RBI pays 0.0% interest on CRR cash balances.",
                "It represents pure non-interest-bearing reserve liquidity."
            ],
            "commonMistake": "Assuming banks earn the repo rate on CRR balances.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["crr", "interest"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "upi-npci", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Which institutional organization developed and operates the Unified Payments Interface (UPI) infrastructure in India?",
            "options": [
                "National Payments Corporation of India (NPCI)",
                "State Bank of India (SBI)",
                "Indian Banks' Association (IBA)",
                "Ministry of Electronics and Information Technology (MeitY)"
            ],
            "correctIndex": 0,
            "hint": "NPCI is the umbrella organization for retail payments in India.",
            "solutionSteps": [
                "NPCI (an initiative of RBI and IBA) operates UPI, IMPS, RuPay, and FASTag.",
                "It manages national payment settlement switches."
            ],
            "commonMistake": "Thinking UPI is operated directly by commercial banks or private tech firms.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["upi", "npci"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "nim-calculation", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A commercial bank earns ₹9,000 Crore in interest income and pays ₹5,000 Crore in interest expenses during the fiscal year. Its average interest-earning assets were ₹100,000 Crore. What is its Net Interest Margin (NIM in %)?",
            "answer": 4.0, "check": "float((9000 - 5000) / 100000 * 100)", "unit": "%", "tolerance": 0.01,
            "hint": "NII = 9000 - 5000 = 4000. NIM = 4000 / 100000 * 100.",
            "solutionSteps": [
                "Net Interest Income (NII) = ₹9,000 - ₹5,000 = ₹4,000 Crore.",
                "NIM = (NII / Average Earning Assets) * 100.",
                "NIM = (4,000 / 100,000) * 100 = 4.0%."
            ],
            "commonMistake": "Using total assets instead of interest-earning assets.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["nim", "profitability"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "account-aggregator", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is the primary function of the RBI-regulated Account Aggregator (AA) framework in Indian fintech and banking?",
            "options": [
                "Allowing customers to securely share digitally verified bank statements and financial data with lenders in real-time with explicit consent, replacing physical paperwork",
                "Merging multiple banks into a single public sector mega-bank",
                "Printing physical currency notes",
                "Forgiving bad agricultural debts automatically"
            ],
            "correctIndex": 0,
            "hint": "Account Aggregator enables consent-based digital financial data sharing.",
            "solutionSteps": [
                "Account Aggregator is a consent-driven data-sharing rail.",
                "It allows instant, tamper-proof sharing of bank statement data for cash-flow lending underwriting."
            ],
            "commonMistake": "Confusing Account Aggregator with corporate bank mergers.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["account-aggregator", "fintech"]
        }
    ]

    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "igst-application", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "When does Integrated Goods and Services Tax (IGST) apply?",
            "options": [
                "On all inter-state supplies of goods and services and import of goods/services into India",
                "Exclusively on sales within Mumbai city limits",
                "Only when goods are exported outside India",
                "Only on cash transactions above ₹50,000"
            ],
            "correctIndex": 0,
            "hint": "Inter-state trade and imports attract IGST.",
            "solutionSteps": [
                "IGST applies to inter-state commerce (between two different Indian states) and imports.",
                "It is collected by the Centre and apportioned between the Centre and destination State."
            ],
            "commonMistake": "Thinking IGST only applies to international trade.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["igst", "tax"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "slr-assets", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What type of assets primarily satisfy a commercial bank's Statutory Liquidity Ratio (SLR) requirements?",
            "options": [
                "Central and State Government Securities (G-Secs and State Development Loans)",
                "Equity shares in volatile startup companies",
                "Real estate land parcels",
                "Cryptocurrency tokens"
            ],
            "correctIndex": 0,
            "hint": "SLR requires sovereign-backed, highly liquid securities.",
            "solutionSteps": [
                "SLR mandates investment in approved liquid sovereign paper.",
                "Government of India bonds (G-Secs) and Treasury Bills constitute over 90% of bank SLR holdings."
            ],
            "commonMistake": "Assuming commercial real estate or corporate debt qualifies for SLR.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["slr", "g-secs"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "net-npa-formula", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the formula for Net NPA?",
            "options": [
                "Gross NPA minus Cumulative Provisions Held",
                "Gross NPA plus Accrued Interest",
                "Total Loans divided by Share Capital",
                "Net Profit minus Dividends"
            ],
            "correctIndex": 0,
            "hint": "Net NPA deducts provisions from Gross NPA.",
            "solutionSteps": [
                "Net NPA = Gross NPA - Provisions.",
                "It reflects the unhedged default risk remaining on the bank balance sheet."
            ],
            "commonMistake": "Dividing Gross NPA by Provisions.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["net-npa", "banking-ratios"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "sma-days-range", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "What is the overdue days threshold for a loan to be classified as Special Mention Account 1 (SMA-1) under RBI rules (lower bound in days)?",
            "answer": 31.0, "check": "float(31)", "unit": "days", "tolerance": 0.01,
            "hint": "SMA-1 covers 31 to 60 days.",
            "solutionSteps": [
                "SMA-0: 1 to 30 days.",
                "SMA-1 starts at Day 31 (covering 31 to 60 days overdue)."
            ],
            "commonMistake": "Starting SMA-1 at Day 1.",
            "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["sma-1", "credit-monitoring"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "casa-ratio", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Why do Indian private sector banks focus aggressively on increasing their CASA (Current Account Savings Account) ratio?",
            "options": [
                "CASA deposits are low-cost funds (0% on current accounts, ~3-3.5% on savings), lowering the bank's cost of funds and boosting Net Interest Margins",
                "CASA deposits are legally exempt from CRR",
                "CASA deposits cannot be withdrawn by customers",
                "RBI penalizes banks with high fixed deposits"
            ],
            "correctIndex": 0,
            "hint": "CASA represents the cheapest source of funding for a bank.",
            "solutionSteps": [
                "Current accounts pay zero interest; savings accounts pay low regulated rates.",
                "A high CASA ratio dramatically lowers the weighted average cost of deposits."
            ],
            "commonMistake": "Assuming CASA deposits carry higher interest expense than term deposits.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["casa", "funding-cost"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "itc-restriction", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Can a business claim Input Tax Credit (ITC) on goods purchased if the vendor failed to upload the invoice to the government GST portal (GSTR-1)?",
            "options": [
                "No, ITC is only available if the vendor's invoice appears in the buyer's auto-generated GSTR-2B statement on the GST portal",
                "Yes, any paper bill is legally sufficient for ITC",
                "Yes, as long as payment was made in cash",
                "Yes, if the buyer writes a letter to the tax officer"
            ],
            "correctIndex": 0,
            "hint": "GSTR-2B invoice matching is mandatory under Indian GST law.",
            "solutionSteps": [
                "Under revised GST rules, invoice matching in GSTR-2B is mandatory.",
                "If the supplier fails to report the invoice and pay tax, the buyer cannot claim ITC."
            ],
            "commonMistake": "Assuming physical invoices permit ITC without portal matching.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["itc", "gstr-2b"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "repo-reverse-repo", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the Standing Deposit Facility (SDF) rate in the RBI liquidity adjustment framework?",
            "options": [
                "The uncollateralized rate at which RBI absorbs surplus liquidity from commercial banks, set 25 bps below the Repo Rate",
                "The penalty rate for banks violating CRR",
                "The interest rate on agricultural loans",
                "The rate at which banks lend to retail customers"
            ],
            "correctIndex": 0,
            "hint": "SDF absorbs liquidity without requiring RBI to pledge G-Sec collateral.",
            "solutionSteps": [
                "SDF replaced the reverse repo rate as the floor of the liquidity corridor.",
                "It allows RBI to absorb excess bank liquidity without pledging government securities."
            ],
            "commonMistake": "Confusing SDF with penal bank rate.",
            "interviewFrequency": "medium", "estimatedSeconds": 25, "tags": ["sdf", "monetary-corridor"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "pcr-benchmark", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "What is the generally accepted institutional benchmark Provision Coverage Ratio (PCR) target for top-tier Indian banks (in %)?",
            "answer": 70.0, "check": "float(70.0)", "unit": "%", "tolerance": 5.0,
            "hint": "Regulators and analysts look for at least 70% to 75% coverage.",
            "solutionSteps": [
                "Institutional investors and RBI expect robust banks to maintain PCR >= 70-75%.",
                "70% ensures that bad loans are predominantly provisioned out of retained earnings."
            ],
            "commonMistake": "Assuming 30% or 40% coverage is sufficient.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["pcr-benchmark", "asset-quality"]
        }
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "gst-types", "deck": "concept", "priority": "P1", "front": "What is the difference between CGST, SGST, and IGST?", "back": "CGST + SGST apply to intra-state sales (split 50/50 between Centre and State).\nIGST applies to inter-state sales and imports."},
        {"id": f"{lid}-f02", "topic": "itc-formula", "deck": "formula", "priority": "P1", "front": "What is the Input Tax Credit (ITC) formula?", "back": "Net GST Payable = Output GST (on sales) - Input Tax Credit (on purchases). Taxes only value addition."},
        {"id": f"{lid}-f03", "topic": "repo-rate-definition", "deck": "concept", "priority": "P1", "front": "What is the Repo Rate?", "back": "The interest rate at which RBI lends short-term money to commercial banks against government securities (G-Secs)."},
        {"id": f"{lid}-f04", "topic": "crr-slr", "deck": "concept", "priority": "P1", "front": "What is the difference between CRR and SLR?", "back": "CRR: Cash held with RBI (earns 0% interest).\nSLR: Mandatory investment in approved liquid assets (G-Secs and T-Bills)."},
        {"id": f"{lid}-f05", "topic": "npa-threshold", "deck": "numbers", "priority": "P1", "front": "What is the regulatory timeline for NPA classification?", "back": "Overdue > 90 days = NPA.\nSMA-0: 1-30 days.\nSMA-1: 31-60 days.\nSMA-2: 61-90 days."},
        {"id": f"{lid}-f06", "topic": "pcr-formula", "deck": "formula", "priority": "P1", "front": "What is Provision Coverage Ratio (PCR)?", "back": "PCR = (Specific Provisions Held / Gross NPAs) * 100. Benchmark target is >= 70-75%."},
        {"id": f"{lid}-f07", "topic": "nim-formula", "deck": "formula", "priority": "P1", "front": "What is Net Interest Margin (NIM)?", "back": "NIM = (Interest Income - Interest Expense) / Average Earning Assets * 100. Benchmark is 3.5% to 4.3%."},
        {"id": f"{lid}-f08", "topic": "upi-operator", "deck": "concept", "priority": "P1", "front": "Who runs UPI and what are its key features?", "back": "National Payments Corporation of India (NPCI). Real-time 24/7 bank-to-bank settlement via mobile virtual IDs."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P1",
            "question": "How does an RBI Repo Rate hike transmit through the balance sheet of an Indian commercial bank?",
            "whatInterviewerIsTesting": "Understanding asset-liability management (ALM), transmission lags, and Net Interest Margins.",
            "modelAnswer": "Monetary transmission operates through asset-liability re-pricing lags. In India, retail and SME floating-rate loans are mandated to be linked to external benchmarks (predominantly the RBI Repo Rate via EBLR). Consequently, when RBI hikes the Repo Rate by 50 bps, lending rates on existing floating-rate home and business loans re-price upward almost immediately (within 30 to 45 days). However, bank liabilities (deposits) re-price much more slowly: existing fixed deposits remain locked at historical rates until maturity. In the initial 1 to 2 quarters following a rate hike, banks experience an expansion in Net Interest Margin (NIM) because asset yields rise faster than deposit costs. Eventually, as high-cost term deposits mature and re-price upward, and credit demand moderates due to higher borrowing costs, NIM compresses back to steady-state levels.",
            "followUps": [
                {"q": "What happens when RBI cuts the repo rate?", "a": "The mirror image occurs: loan yields drop immediately while deposit costs stay elevated for 6 months, compressing bank NIM in the short term."}
            ],
            "commonMistakes": ["Assuming bank deposit costs and loan yields re-price at the exact same speed."]
        },
        {
            "id": f"{lid}-i02", "category": "case", "priority": "P1",
            "question": "A mid-sized NBFC shows a low Gross NPA of 2.1%, but its SMA-2 book jumped from 0.8% to 3.5% in the last quarter. How would you interpret this as a credit analyst?",
            "whatInterviewerIsTesting": "Credit surveillance, early warning indicators, and asset quality skepticism.",
            "modelAnswer": "This is a significant credit quality red flag. Gross NPA is a lagging indicator: it only records loans that have already crossed 90 days of continuous non-payment. The SMA-2 bucket captures loans overdue between 61 and 90 days — loans that are literally 1 to 29 days away from becoming classified as official NPAs. A fourfold spike in SMA-2 to 3.5% indicates severe latent portfolio stress that has not yet flowed into the headline NPA number. If historical slippage from SMA-2 to NPA is 60%, the NBFC will likely see its Gross NPA surge from 2.1% to nearly 4.2% in the subsequent quarter. As an analyst, I would immediately check their collections efficiency, stress-test provision coverage, and discount management's optimistic credit cost guidance.",
            "followUps": [
                {"q": "Could the jump in SMA-2 be caused by technical delays?", "a": "Occasionally localized bank mandate transitions create temporary delays, but a 270 bps jump across an entire book is almost always fundamental borrower cash-flow distress."}
            ],
            "commonMistakes": ["Taking headline GNPA at face value and ignoring SMA early warning indicators."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P1",
            "question": "Why is the formalization of Indian MSMEs via GST and UPI transformative for SME working capital lending?",
            "whatInterviewerIsTesting": "Understanding flow-based lending vs collateral-based lending in India.",
            "modelAnswer": "Historically, Indian MSME lending was restricted by collateral: banks demanded residential or commercial property mortgages before extending term debt, which locked out millions of service providers and small traders. The integration of GST e-invoicing and UPI digital payments has created verifiable digital audit trails of real-time commercial transactions. Under the RBI's Account Aggregator framework, lenders no longer need to rely on unaudited paper tax returns. Instead, they underwrite loans using 'Flow-Based Lending': analyzing daily digital UPI cash inflows, GST invoice generation frequency, and verified customer payment cycles. This reduces loan underwriting turnaround from 3 weeks to 10 minutes and enables unsecured working capital financing backed by verified cash flow velocity rather than static brick-and-mortar collateral.",
            "followUps": [
                {"q": "What is the role of TReDS in this ecosystem?", "a": "TReDS (Trade Receivables Discounting System) allows MSMEs to auction their invoices accepted by large corporates to banks, unlocking instant cash flow without waiting 90 days."}
            ],
            "commonMistakes": ["Viewing GST and UPI merely as taxation and payment tools rather than as underwriting data infrastructure."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

# =============================================================================
# 3. m10-startups-funding-ma (P1)
# =============================================================================
def build_m10_startups_funding_ma():
    lid = "m10-startups-funding-ma"
    mod = "m10"
    
    mdx = '''---
id: m10-startups-funding-ma
module: m10
title: "Startups, Funding & M&A in India"
priority: P1
estMinutes: 30
prerequisites: [m3-investor-types]
days: []
jd: "Analyze venture capital cap tables, investment instruments (CCPS), liquidation preferences, and Indian M&A regulatory thresholds"
summary: "Comprehensive guide to the Indian venture ecosystem: Seed to Pre-IPO funding stages, Compulsorily Convertible Preference Shares (CCPS), 1x Non-Participating liquidation preferences, founder dilution mechanics, and Competition Commission of India (CCI) transaction thresholds."
---

## TL;DR

<TLDR>

- **Funding Stages:** Pre-Seed / Seed $\\rightarrow$ Series A (Product-Market Fit) $\\rightarrow$ Series B (Go-To-Market Scaling) $\\rightarrow$ Series C/D (Unit Economics & Expansion) $\\rightarrow$ Pre-IPO / Crossover $\\rightarrow$ Public Listing.
- **Preferred Investment Instrument in India:** Foreign and domestic venture capital investors almost exclusively use **Compulsorily Convertible Preference Shares (CCPS)** rather than common equity to secure senior liquidation preferences, anti-dilution rights, and negotiated conversion ratios.
- **Pre-Money vs Post-Money Valuation:**
  $$\\text{Post-Money} = \\text{Pre-Money} + \\text{Investment Amount}$$
  $$\\text{Investor Ownership (\\%)} = \\frac{\\text{Investment Amount}}{\\text{Post-Money Valuation}}$$
- **Liquidation Preferences:** Standard VC terms feature a **1x Non-Participating Liquidation Preference**. In an exit, investors choose whichever is higher: their initial investment capital ($1x$), OR their pro-rata share of common equity proceeds.
- **CCI Approval Thresholds:** Mergers and acquisitions in India require clearance from the **Competition Commission of India (CCI)** if combined assets or turnover exceed statutory limits, or under the **Deal Value Threshold (DVT)** of ₹2,000 Crore where the target has substantial business operations in India.

</TLDR>

## Learning objectives

- Calculate post-money valuations, investor ownership stakes, and founder dilution across sequential funding rounds.
- Evaluate the economic mechanics of Compulsorily Convertible Preference Shares (CCPS) and conversion ratios.
- Model exit waterfall distributions under 1x Non-Participating vs Participating liquidation preferences.
- Analyze employee stock option pool (ESOP) dilution impacts on pre-money vs post-money cap tables.
- Navigate regulatory clearance thresholds under the Competition Commission of India (CCI) and FDI guidelines.

## Why this matters at PS

At Preferred Square, analysts build cap table models, evaluate waterfall payout structures, and conduct financial due diligence on venture-backed and growth-stage corporate acquisitions. When an Indian consumer internet or enterprise SaaS company raises a growth round or prepares for an M&A buyout, analysts must model liquidation preference waterfalls to determine exactly how exit cash flows are divided between early angels, Series A VCs, late-stage growth funds, and founding management.

## L0 Intuition

Think of venture capital financing like building a multi-story skyscraper:

- **Seed Round:** The founders pour the foundation and prove the soil holds weight (validating customer demand).
- **Series A & B:** Structural steel columns go up (building the core sales and engineering engine).
- **CCPS Seniority (The Water Pressure):** Late-stage investors who inject ₹500 Crore negotiate priority rights. If the building ever burns down (a distress sale), water flows to the top-floor investors first before dripping down to earlier floors.
- **The Waterfall:** Liquidation preference ensures that late investors get their invested principal back before common equity holders (founders and employees) pocket a single rupee of surplus profit.

## L1 Mechanics

### 1. Sequential Round Dilution Mechanics
When an investor injects capital $I$ at pre-money valuation $V_{pre}$:
$$\\text{Investor Stake } S = \\frac{I}{V_{pre} + I}$$
Existing shareholders are diluted by factor $(1 - S)$:
$$\\text{New Founder Stake} = \\text{Old Founder Stake} \\times (1 - S)$$

### 2. ESOP Pool Dilution Timing
- **Pre-Money ESOP Expansion:** If an incoming VC demands a 10% unallocated ESOP pool created *prior* to their investment, the entire dilution is absorbed by existing founders.
- **Post-Money ESOP Expansion:** Dilution is shared pro-rata by both founders and the incoming investor.

### 3. Exit Waterfall: 1x Non-Participating Liquidation Preference
In an M&A exit at valuation $E$:
$$\\text{Investor Proceeds} = \\max\\left(1.0 \\times \\text{Invested Capital}, \\text{Investor Ownership (\\%)} \\times E\\right)$$
- If the company sells at a loss (below the valuation at which the VC invested), the VC exercises their $1x$ capital preference.
- If the company sells at a large gain, the VC converts to common shares and participates pro-rata in the equity upside.

### 4. Competition Commission of India (CCI) DVT Rule
Under the amended Competition Act:
- **Deal Value Threshold (DVT):** Any transaction where the total deal value exceeds ₹2,000 Crore ($~\\$240\\text{M}$) requires prior CCI notification if the target has "substantial business operations in India" (e.g., $\\ge 10\\%$ of global users or gross merchandise value in India).

## L2 Worked examples

<WorkedExample
  title="Sequential Dilution and Cap Table Progression"
  time="4 min"
  difficulty="medium"
>

Two founders start FinTech Alpha holding 100% equity (10,000,000 shares, 5,000,000 shares each).
The company executes two sequential financing rounds:
- **Round 1 (Seed):** Angel investor invests ₹5 Crore at a ₹20 Crore Pre-Money valuation.
- **Round 2 (Series A):** VC invests ₹25 Crore at a ₹75 Crore Pre-Money valuation.

Calculate:
1. Seed post-money valuation.
2. Angel ownership percentage after Seed.
3. Series A post-money valuation.
4. Total combined ownership percentage of the two founders after Series A.

**Step-by-step resolution:**
1. Seed Round:
   $$\\text{Post-Money} = 20 + 5 = ₹25.0 \\text{ Crore}$$
   $$\\text{Angel Stake} = \\frac{5}{25} = 20.0\\%$$
   $$\\text{Founders Stake} = 100\\% - 20\\% = 80.0\\%$$
2. Series A Round:
   $$\\text{Post-Money} = 75 + 25 = ₹100.0 \\text{ Crore}$$
   $$\\text{Series A VC Stake} = \\frac{25}{100} = 25.0\\%$$
3. Post-Series A Dilution factor:
   Existing shareholders dilute by $(1 - 0.25) = 0.75$:
   $$\\text{Founders Stake} = 80.0\\% \\times 0.75 = 60.0\\%$$
   $$\\text{Angel Stake} = 20.0\\% \\times 0.75 = 15.0\\%$$
   $$\\text{VC Stake} = 25.0\\%$$
   Total = $60\\% + 15\\% + 25\\% = 100.0\\%$.

The founders own a combined 60.0% of the company post-Series A.

<Result expr="60.0" value={60.0} />

</WorkedExample>

<WorkedExample
  title="Exit Waterfall with 1x Non-Participating Preference"
  time="4 min"
  difficulty="medium"
>

A Series A VC invested ₹30 Crore for a 30.0% equity stake in SaaS India with a 1x Non-Participating Liquidation Preference.
Founders own the remaining 70.0%.
Evaluate two exit scenarios:
- **Scenario A:** The company is sold in a distress sale for ₹50 Crore.
- **Scenario B:** The company is acquired for ₹200 Crore.

Calculate the VC's payout in Scenario A and Scenario B.

**Step-by-step resolution:**
1. Scenario A (Exit = ₹50 Crore):
   - Option 1 (1x Preference): ₹30 Crore.
   - Option 2 (30% Pro-rata): $0.30 \\times 50 = ₹15 \\text{ Crore}$.
   - The VC chooses $\\max(30, 15) = ₹30.0 \\text{ Crore}$.
   - Remaining for founders: $50 - 30 = ₹20.0 \\text{ Crore}$.
2. Scenario B (Exit = ₹200 Crore):
   - Option 1 (1x Preference): ₹30 Crore.
   - Option 2 (30% Pro-rata): $0.30 \\times 200 = ₹60 \\text{ Crore}$.
   - The VC chooses $\\max(30, 60) = ₹60.0 \\text{ Crore}$.
   - Remaining for founders: $200 - 60 = ₹140.0 \\text{ Crore}$.

In Scenario A, the VC takes ₹30.0 Crore; in Scenario B, the VC takes ₹60.0 Crore.

<Result expr="60.0" value={60.0} />

</WorkedExample>

<WorkedExample
  title="CCI Deal Value Threshold (DVT) Test"
  time="3 min"
  difficulty="easy"
>

A global technology firm agrees to acquire an Indian logistics software startup for a total transaction deal value of ₹2,800 Crore.
The statutory CCI Deal Value Threshold is ₹2,000 Crore.
The startup's Indian user base accounts for 18% of its total global users (statutory substantial business operations threshold is 10%).

Calculate the excess deal value over the CCI notification threshold (in ₹ Crore).

**Step-by-step resolution:**
1. Statutory DVT threshold: ₹2,000 Crore.
2. Actual deal value: ₹2,800 Crore.
3. Substantial business operations test: $18\\% \\ge 10\\%$ (Satisfied).
4. Excess over threshold:
   $$\\text{Excess} = 2,800 - 2,000 = ₹800.0 \\text{ Crore}$$

The transaction exceeds the CCI notification threshold by ₹800.0 Crore and mandates prior regulatory clearance.

<Result expr="800.0" value={800.0} />

</WorkedExample>

## Common mistakes

| Mistake | What Happens | Professional Practice |
| :--- | :--- | :--- |
| **Confusing Pre and Post Money** | Calculating investor ownership as $I / V_{pre}$ instead of $I / (V_{pre} + I)$. | Always add the new investment to pre-money to determine post-money valuation before calculating ownership. |
| **Assuming Participating Preference is Standard** | Modeling 1x liquidation preference + pro-rata participation automatically. | In mature Indian VC deals, 1x Non-Participating preference is the institutional standard; participating preferences are punitive. |
| **Ignoring ESOP Pre-Money Dilution** | Assuming founders and incoming VCs dilute equally when an unallocated option pool is created. | Term sheets usually mandate ESOP expansion occurs strictly *pre-money*, placing 100% of option dilution on existing founders. |
| **Overlooking CCI Deal Value Threshold** | Believing small asset-light startups are exempt from antitrust clearance. | Under the ₹2,000 Crore Deal Value Threshold, high-valuation asset-light tech acquisitions require mandatory CCI filing. |

## Practice questions

<PracticeSet lesson="m10-startups-funding-ma" />

## Mini quiz

<MiniQuiz lesson="m10-startups-funding-ma" />

## L3 Interview angle

<InterviewAngle lesson="m10-startups-funding-ma" />

## Further reading

<FurtherReading items={[
  { link: "case-interview-vc", note: "Venture capital deal terms, term sheets, and liquidation preference modeling." },
  { link: "cfi-resources", note: "Cap table mechanics, convertible notes, and exit waterfall modeling." }
]} />
'''

    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "valuation-formula", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "A venture fund invests ₹20 Crore into a startup at an agreed Pre-Money valuation of ₹80 Crore. What is the fund's post-money ownership percentage?",
            "answer": 20.0, "check": "float(20 / (80 + 20) * 100)", "unit": "%", "tolerance": 0.01,
            "hint": "Post-Money = 80 + 20 = 100. Ownership = 20 / 100 * 100.",
            "solutionSteps": [
                "Post-Money Valuation = Pre-Money + Investment = 80 + 20 = ₹100 Crore.",
                "Ownership = Investment / Post-Money = 20 / 100 = 20.0%."
            ],
            "commonMistake": "Dividing by Pre-Money (20 / 80 = 25%).",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["pre-money", "cap-table"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "instrument-ccps", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Why do institutional venture capital investors in India prefer investing via Compulsorily Convertible Preference Shares (CCPS) rather than common equity?",
            "options": [
                "CCPS provides senior liquidation preference in downside scenarios while preserving conversion rights to common equity in high-growth exits",
                "CCPS guarantees an annual 25% cash dividend mandated by the Reserve Bank of India",
                "CCPS is legally exempt from all Indian capital gains taxes",
                "Common equity is illegal for foreign institutional investors"
            ],
            "correctIndex": 0,
            "hint": "CCPS offers senior downside capital protection with full upside conversion.",
            "solutionSteps": [
                "CCPS ranks senior to common equity in capital return upon liquidation.",
                "It enables negotiated protective covenants, anti-dilution adjustments, and full equity participation."
            ],
            "commonMistake": "Assuming CCPS guarantees fixed debt-like coupon payments in venture deals.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["ccps", "deal-structuring"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "liquidation-preference", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "An investor owns 25% of a startup via CCPS with a 1x Non-Participating Liquidation Preference based on a ₹15 Crore investment. If the company is sold in a fire sale for ₹40 Crore, how much cash does the investor receive (in ₹ Crore)?",
            "answer": 15.0, "check": "float(max(15, 0.25 * 40))", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Compare 1x preference (15 Cr) with 25% pro-rata (10 Cr).",
            "solutionSteps": [
                "Option 1 (1x Liquidation Preference): ₹15 Crore.",
                "Option 2 (25% Pro-rata): 0.25 * 40 = ₹10 Crore.",
                "The investor chooses max(15, 10) = ₹15.0 Crore."
            ],
            "commonMistake": "Selecting pro-rata ₹10 Cr and surrendering the 1x preference.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["liquidation-preference", "waterfall"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "founder-dilution", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "Founders own 80% of a company. A new VC invests capital for a 20% post-money stake. Assuming no other share issuances, what is the founders' new combined ownership percentage?",
            "answer": 64.0, "check": "float(80 * (1 - 0.20))", "unit": "%", "tolerance": 0.01,
            "hint": "New Stake = Old Stake * (1 - 0.20).",
            "solutionSteps": [
                "Dilution factor = 1 - 0.20 = 0.80.",
                "New Founders Stake = 80% * 0.80 = 64.0%."
            ],
            "commonMistake": "Subtracting 20% directly from 80% (getting 60%).",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["dilution", "cap-table"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "cci-threshold", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "What is the Deal Value Threshold (DVT in ₹ Crore) introduced in the amended Indian Competition Act requiring mandatory prior approval from the Competition Commission of India (CCI)?",
            "answer": 2000.0, "check": "float(2000)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "The threshold is ₹2,000 Crore.",
            "solutionSteps": [
                "The amended Competition Act instituted a Deal Value Threshold of ₹2,000 Crore.",
                "Transactions exceeding this value with substantial Indian business operations mandate CCI review."
            ],
            "commonMistake": "Using outdated purely asset-based thresholds.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["cci", "dvt"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "esop-pool", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Why do venture capital term sheets typically mandate that an expansion of the Employee Stock Option Pool (ESOP) occur 'Pre-Money'?",
            "options": [
                "It shifts 100% of the dilution from creating the option pool onto existing founders, preserving the incoming investor's effective share price",
                "It eliminates all payroll taxes for employees",
                "It makes the shares tradeable on NSE immediately",
                "It guarantees high company valuation"
            ],
            "correctIndex": 0,
            "hint": "Pre-money ESOP forces existing shareholders to absorb all option dilution.",
            "solutionSteps": [
                "Creating the ESOP pool pre-money reduces the effective pre-money share price.",
                "The incoming investor gets their target ownership percentage without absorbing option dilution."
            ],
            "commonMistake": "Assuming option pool dilution is always split equally between founders and new investors.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["esop", "term-sheet"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "drag-along", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the purpose of a 'Drag-Along Right' in a venture capital shareholder agreement?",
            "options": [
                "It allows majority or specified preferred shareholders who accept an acquisition offer to force minority shareholders to sell their shares on the same terms",
                "It allows employees to sue the board of directors",
                "It forces suppliers to extend 90-day credit",
                "It allows minority shareholders to block all corporate sales indefinitely"
            ],
            "correctIndex": 0,
            "hint": "Drag-along prevents minority shareholders from blocking an acquisition.",
            "solutionSteps": [
                "A drag-along right enables majority shareholders to deliver 100% of the company to an acquirer.",
                "It prevents minority holdout shareholders from scuttling an attractive buyout deal."
            ],
            "commonMistake": "Confusing drag-along (forcing minority to sell) with tag-along (allowing minority to join).",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["drag-along", "governance"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "tag-along", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the primary function of a 'Tag-Along Right' (Co-Sale Right)?",
            "options": [
                "It protects minority shareholders by granting them the right to join a transaction if founders or major investors sell their shares to a third party",
                "It forces founders to sell their personal houses if the startup fails",
                "It requires all employees to attend company board meetings",
                "It entitles customers to receive free company equity"
            ],
            "correctIndex": 0,
            "hint": "Tag-along protects minority investors when founders exit.",
            "solutionSteps": [
                "Tag-along rights ensure minority investors are not left behind in a company with unfamiliar new owners.",
                "If founders sell their shares, minority investors can participate pro-rata on identical terms."
            ],
            "commonMistake": "Assuming tag-along forces founders to buy minority shares.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["tag-along", "minority-protection"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "down-round", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is a 'Down Round' in venture capital financing?",
            "options": [
                "A financing round where the company raises capital at a lower valuation per share than in its previous funding round",
                "A round raised exclusively in the southern states of India",
                "A debt financing from a commercial bank",
                "A round raised during a stock market trading holiday"
            ],
            "correctIndex": 0,
            "hint": "Down round means share price decreases compared to earlier rounds.",
            "solutionSteps": [
                "A down round occurs when share price drops relative to preceding rounds.",
                "It triggers anti-dilution clauses (broad-based weighted average) for earlier preferred investors."
            ],
            "commonMistake": "Defining down round as raising a smaller total rupee amount even if share price is higher.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["down-round", "anti-dilution"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "anti-dilution", "priority": "P1", "difficulty": "hard", "type": "mcq",
            "question": "Which anti-dilution protection mechanism is standard in institutional Indian venture capital agreements?",
            "options": [
                "Broad-Based Weighted Average Anti-Dilution",
                "Full Ratchet Anti-Dilution",
                "Narrow-Based Weighted Average Anti-Dilution",
                "Zero Anti-Dilution Protection"
            ],
            "correctIndex": 0,
            "hint": "Broad-based weighted average is the balanced institutional standard.",
            "solutionSteps": [
                "Broad-based weighted average adjusts conversion ratios based on the size and price of the down round relative to total capitalization.",
                "Full ratchet is considered draconian and is generally avoided in institutional rounds."
            ],
            "commonMistake": "Assuming Full Ratchet (adjusting price fully down to the new round) is standard.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["anti-dilution", "term-sheet"]
        }
    ]

    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "post-money-calc", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "If a startup has a Pre-Money Valuation of ₹60 Crore and an investor invests ₹15 Crore, what is the Post-Money Valuation (in ₹ Crore)?",
            "answer": 75.0, "check": "float(60 + 15)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "Post-Money = Pre-Money + Investment.",
            "solutionSteps": [
                "Post-Money = Pre-Money + Investment.",
                "Post-Money = 60 + 15 = ₹75.0 Crore."
            ],
            "commonMistake": "Subtracting investment from pre-money.",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["post-money", "valuation"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "liquidation-type", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "In a 'Participating Preferred' liquidation preference, what does the investor receive in an exit?",
            "options": [
                "Their initial 1x capital preference returned FIRST, PLUS their pro-rata share of all remaining proceeds alongside common equity",
                "Only their 1x capital preference and nothing more",
                "Only their pro-rata equity share",
                "Zero payout unless the founders approve"
            ],
            "correctIndex": 0,
            "hint": "Participating means 'double dipping': preference first, then pro-rata participation.",
            "solutionSteps": [
                "Participating preferred allows the investor to receive their 1x liquidation preference first.",
                "They then participate pro-rata in the remaining proceeds as if converted, taking double payout."
            ],
            "commonMistake": "Confusing participating preferred with non-participating preferred.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["liquidation-preference", "double-dip"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "convertible-ccps", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What does the 'Compulsorily' in Compulsorily Convertible Preference Shares (CCPS) signify under Indian foreign exchange (FEMA) regulations?",
            "options": [
                "The shares must convert into equity shares within a statutory period (cannot be redeemed as pure debt repayment to foreign investors)",
                "The founders are compelled to resign",
                "The company must list on an exchange within 12 months",
                "The investor must compulsory invest double the money"
            ],
            "correctIndex": 0,
            "hint": "Under FEMA, foreign investment cannot guarantee debt-like capital redemption without conversion.",
            "solutionSteps": [
                "RBI FEMA rules classify optionally convertible preference shares as foreign debt (ECB).",
                "To qualify as foreign direct equity investment (FDI), preference shares must be compulsorily convertible into equity."
            ],
            "commonMistake": "Thinking CCPS allows cash redemption like a corporate debenture.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["ccps", "fema"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "series-a-milestone", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What operational milestone is typically expected of an Indian startup before raising an institutional Series A round?",
            "options": [
                "Demonstrated Product-Market Fit (PMF) with repeatable unit economics and an initial paying customer base",
                "Immediate listing on the BSE main board",
                "Operating 5,000 retail storefronts",
                "Achieving ₹1,000 Crore in annual net profit"
            ],
            "correctIndex": 0,
            "hint": "Series A validates PMF and early distribution repeatability.",
            "solutionSteps": [
                "Seed capital funds product development and MVP testing.",
                "Series A requires demonstrated product-market fit and customer retention."
            ],
            "commonMistake": "Expecting Series A startups to show mature public-company scale profitability.",
            "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["series-a", "venture-milestones"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "waterfall-calculation", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "A VC invested ₹40 Crore for a 20% stake with a 1x Non-Participating preference. If the business is sold for ₹300 Crore, what is the VC's cash payout (in ₹ Crore)?",
            "answer": 60.0, "check": "float(max(40, 0.20 * 300))", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "20% of 300 = 60 Crore. Max(40, 60).",
            "solutionSteps": [
                "1x Preference = ₹40 Crore.",
                "20% Pro-rata = 0.20 * 300 = ₹60 Crore.",
                "The VC converts to common equity to claim ₹60.0 Crore."
            ],
            "commonMistake": "Capping the VC at ₹40 Crore.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["waterfall", "conversion"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "esop-pool-dilution", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "If founders own 100% and agree to create a 10% unallocated ESOP pool pre-money, what is the founders' remaining ownership percentage prior to the new investor's entry?",
            "answer": 90.0, "check": "float(100 - 10)", "unit": "%", "tolerance": 0.01,
            "hint": "100 - 10 = 90%.",
            "solutionSteps": [
                "Pre-money ESOP is carved directly out of founder shares.",
                "Founders retain 100% - 10% = 90.0%."
            ],
            "commonMistake": "Assuming the option pool has no effect until exercised.",
            "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["esop", "dilution"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "cci-role", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the primary regulatory objective of the Competition Commission of India (CCI) when reviewing M&A transactions?",
            "options": [
                "Preventing mergers that cause or are likely to cause an Appreciable Adverse Effect on Competition (AAEC) in relevant Indian markets",
                "Maximizing tax collection for the finance ministry",
                "Ensuring all employees receive stock options",
                "Setting the final transaction purchase price"
            ],
            "correctIndex": 0,
            "hint": "CCI ensures markets remain competitive and prevents monopoly abuses.",
            "solutionSteps": [
                "The CCI reviews mergers under Section 5 and 6 of the Competition Act.",
                "Its statutory goal is preventing Appreciable Adverse Effects on Competition (AAEC)."
            ],
            "commonMistake": "Believing CCI sets company valuations or deal prices.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["cci", "antitrust"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "information-rights", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What do 'Information Rights' in a venture capital term sheet entitle an institutional investor to receive?",
            "options": [
                "Regular audited annual and unaudited quarterly financial statements, annual operating budgets, and capitalization tables",
                "Access to the personal emails of all software engineers",
                "Free access to company products for life",
                "The right to disclose company secrets on social media"
            ],
            "correctIndex": 0,
            "hint": "Information rights guarantee financial and operational reporting transparency.",
            "solutionSteps": [
                "Information rights mandate monthly/quarterly financial reports and audited balance sheets.",
                "They enable institutional investors to monitor portfolio performance and audit fund valuations."
            ],
            "commonMistake": "Confusing information rights with full board voting control.",
            "interviewFrequency": "medium", "estimatedSeconds": 20, "tags": ["information-rights", "governance"]
        }
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "post-money-formula", "deck": "formula", "priority": "P1", "front": "What is the formula for Post-Money Valuation and Investor Stake?", "back": "Post-Money = Pre-Money + Investment Amount.\nInvestor Stake = Investment Amount / Post-Money Valuation."},
        {"id": f"{lid}-f02", "topic": "ccps-definition", "deck": "concept", "priority": "P1", "front": "Why is CCPS used in Indian venture capital?", "back": "Compulsorily Convertible Preference Shares provide senior liquidation preference in downside exits while converting to common equity in upsides."},
        {"id": f"{lid}-f03", "topic": "non-participating-lp", "deck": "concept", "priority": "P1", "front": "What is a 1x Non-Participating Liquidation Preference?", "back": "Investor receives max(1.0x Invested Capital, Pro-rata Common Equity Share). No double-dipping."},
        {"id": f"{lid}-f04", "topic": "esop-pre-money", "deck": "concept", "priority": "P1", "front": "Who absorbs dilution when an ESOP pool is created Pre-Money?", "back": "100% absorbed by existing founders/shareholders, preserving the incoming investor's target ownership percentage."},
        {"id": f"{lid}-f05", "topic": "drag-vs-tag", "deck": "concept", "priority": "P1", "front": "What is the difference between Drag-Along and Tag-Along rights?", "back": "Drag-Along: Majority forces minority to sell in a buyout.\nTag-Along: Minority has the right to join if majority/founders sell."},
        {"id": f"{lid}-f06", "topic": "dvt-threshold", "deck": "numbers", "priority": "P1", "front": "What is the CCI Deal Value Threshold (DVT)?", "back": "Transactions with deal value > ₹2,000 Crore require prior CCI approval if the target has substantial operations in India."},
        {"id": f"{lid}-f07", "topic": "anti-dilution-types", "deck": "concept", "priority": "P1", "front": "What is Broad-Based Weighted Average Anti-Dilution?", "back": "Adjusts conversion price in a down round proportionally based on new shares issued relative to total capitalization (institutional standard)."},
        {"id": f"{lid}-f08", "topic": "down-round-definition", "deck": "concept", "priority": "P1", "front": "What defines a Down Round?", "back": "A financing round where shares are priced lower than the preceding round, triggering anti-dilution adjustments."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P1",
            "question": "How does a 1x Non-Participating Liquidation Preference protect a venture capital investor in a down exit versus common equity holders?",
            "whatInterviewerIsTesting": "Waterfall modeling mechanics, cap table understanding, and investor risk asymmetry.",
            "modelAnswer": "A 1x Non-Participating Liquidation Preference establishes a downside capital return floor. In an exit, the preference gives the investor the option to choose whichever payout is higher: either getting 100% of their original investment capital returned first, OR converting to common equity and taking their pro-rata ownership percentage. If a VC invests ₹50 Crore for 25% of a company at a ₹200 Crore post-money valuation, and the company later suffers severe headwinds and sells for only ₹80 Crore: under pure common equity, the VC would receive 25% of ₹80 Crore = ₹20 Crore (a ₹30 Crore loss). But with a 1x preference, the VC exercises their liquidation right and takes ₹50 Crore off the top, leaving only ₹30 Crore for the founders and common shareholders. However, if the company sells for ₹500 Crore, the VC converts to common equity because 25% of ₹500 Crore (₹125 Crore) is far higher than the ₹50 Crore preference. It offers downside capital protection without capping upside.",
            "followUps": [
                {"q": "What happens in a Participating Preferred structure in that same ₹500 Crore exit?", "a": "In a participating structure, the VC double-dips: takes ₹50 Crore off the top, plus 25% of the remaining ₹450 Crore (₹112.5 Crore), receiving a total of ₹162.5 Crore."}
            ],
            "commonMistakes": ["Thinking non-participating means the investor never participates in common equity upside."]
        },
        {
            "id": f"{lid}-i02", "category": "case", "priority": "P1",
            "question": "A founder receives two competing Series A term sheets: Term Sheet A offers ₹40 Crore at ₹160 Crore Pre-Money with a 10% Pre-Money ESOP expansion. Term Sheet B offers ₹40 Crore at ₹180 Crore Pre-Money with a 15% Pre-Money ESOP expansion. Which is better for the founders?",
            "whatInterviewerIsTesting": "Cap table modeling, effective pre-money dilution calculation, and term sheet evaluation.",
            "modelAnswer": "To compare them objectively, we must calculate the effective founder ownership percentage after both ESOP creation and investor dilution. Let us model both: In Term Sheet A, the 10% pre-money ESOP leaves founders with 90% of the pre-money equity. The investment of ₹40 Crore on ₹160 Crore pre-money implies a post-money valuation of ₹200 Crore, meaning the new investor takes 40 / 200 = 20.0%. The founders' final post-money stake is 90% * (1 - 0.20) = 72.0%. In Term Sheet B, the headline valuation looks higher (₹180 Crore pre-money), but the 15% pre-money ESOP reduces founder pre-money equity to 85%. The post-money valuation is ₹180 + ₹40 = ₹220 Crore, giving the investor 40 / 220 = 18.18%. The founders' final post-money stake is 85% * (1 - 0.1818) = 69.55%. Despite the lower headline valuation, Term Sheet A is superior because the founders retain 72.0% equity versus only 69.55% in Term Sheet B. Headline pre-money valuations can be an optical illusion if option pool requirements are inflated.",
            "followUps": [
                {"q": "What if the company already had an existing 5% unallocated ESOP pool?", "a": "Then Term Sheet A only requires a 5% top-up, which increases the founder ownership gap even further in favor of Term Sheet A."}
            ],
            "commonMistakes": ["Selecting Term Sheet B purely because the headline ₹180 Crore valuation is higher."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P1",
            "question": "Why did the Competition Commission of India introduce the Deal Value Threshold (DVT), and how does it impact tech startup acquisitions?",
            "whatInterviewerIsTesting": "Understanding modern antitrust regulations, killer acquisitions, and asset-light tech dynamics.",
            "modelAnswer": "Historically, CCI merger notification thresholds were based exclusively on book assets and audited annual revenue (turnover). In the digital tech economy, high-growth platforms — such as AI software, social media, or e-commerce startups — often command multi-billion-dollar enterprise valuations despite having virtually zero tangible assets and negligible current revenue because their value resides in user network effects and intellectual property. Under the old rules, large dominant tech incumbents could execute 'killer acquisitions' — acquiring emerging disruptive startups for ₹3,000 Crore to eliminate future competition — without triggering any CCI filing because the target had under ₹350 Crore in book assets. To close this antitrust loophole, the amended Competition Act introduced the Deal Value Threshold: any transaction exceeding ₹2,000 Crore mandates prior CCI notification if the target has substantial business operations in India. This prevents anti-competitive market consolidation in asset-light tech sectors.",
            "followUps": [
                {"q": "What defines 'substantial business operations in India' under the DVT rules?", "a": "Having at least 10% of global active users, registered subscribers, or gross merchandise value originating from India."}
            ],
            "commonMistakes": ["Assuming antitrust regulations only apply to manufacturing companies with large physical factories."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

# =============================================================================
# 4. m10-global-macro-ai-finance (P1)
# =============================================================================
def build_m10_global_macro_ai_finance():
    lid = "m10-global-macro-ai-finance"
    mod = "m10"
    
    mdx = '''---
id: m10-global-macro-ai-finance
module: m10
title: "Global Macro & AI in Finance"
priority: P1
estMinutes: 30
prerequisites: [m10-regulators-exchanges]
days: []
jd: "Evaluate global macroeconomic transmission, currency dynamics (USD/INR), interest rate differentials, and AI in financial surveillance"
summary: "Macroeconomic linkages and advanced finance: US Federal Reserve vs RBI monetary transmission, USD/INR currency exchange mechanics and crude oil sensitivity, Foreign Portfolio Investment (FPI) flows, and institutional AI algorithmic trading and surveillance."
---

## TL;DR

<TLDR>

- **US Fed to RBI Transmission:** When the US Federal Reserve hikes interest rates, the US-India interest rate differential narrows. Global institutional capital flows back into US Dollar assets, creating downward depreciation pressure on the **Indian Rupee (USD/INR)**.
- **The Trilemma in India:** A central bank cannot simultaneously maintain:
  1. A fixed currency exchange rate,
  2. Free cross-border capital mobility, and
  3. Independent monetary policy.
  The RBI prioritizes independent domestic inflation management and managed float currency intervention, accepting managed capital flow volatility.
- **Crude Oil Sensitivity:** India imports $\\approx 85\\%$ of its domestic crude oil requirements. A $\\$10$ per barrel surge in Brent crude expands India's **Current Account Deficit (CAD)** by $\\approx 0.3-0.4\\%$ of GDP, widens domestic inflation (fuel input cascading), and weakens the Rupee.
- **Foreign Portfolio Investor (FPI) Flows:** FPIs hold significant equity stakes in Nifty 50 banking and IT giants. Sudden risk-off global episodes trigger rapid FPI selling, impacting domestic equity indices and FX liquidity.
- **AI in Financial Market Infrastructure:** Global and Indian institutional exchanges deploy AI/ML for:
  - Real-time market abuse and front-running surveillance (SEBI trade pattern anomaly detection).
  - Algorithmic high-frequency trading (HFT) and automated market making.
  - Credit sentiment extraction from central bank speeches and macroeconomic releases.

</TLDR>

## Learning objectives

- Analyze monetary policy transmission from the US Federal Reserve to the Reserve Bank of India.
- Calculate the economic impact of crude oil price shocks on India's Current Account Deficit (CAD) and inflation.
- Evaluate the mechanics of the USD/INR currency exchange rate and RBI foreign exchange reserve interventions.
- Explain the macroeconomic Trilemma (Impossible Trinity) in the context of emerging market monetary policy.
- Assess how institutional exchanges and regulators leverage AI for market surveillance and algorithmic risk mitigation.

## Why this matters at PS

At Preferred Square, analysts build valuation models and commercial due diligence memos that do not exist in a vacuum. A client company's cost of capital (WACC) is heavily anchored to the 10-year Indian Government Bond yield, which fluctuates with global macro flows. If the US Fed holds rates higher for longer, emerging market debt spreads widen, raising domestic corporate borrowing costs. Furthermore, for import-dependent manufacturing or IT export clients, forecasting currency fluctuations (USD/INR) and crude oil input prices is essential to building realistic 5-year operating margin forecasts.

## L0 Intuition

Think of global finance like connected reservoirs of water at different elevations:

- **The US Economy is the Grand Reservoir:** When the US Federal Reserve raises interest rates, it pumps more water into its reservoir, creating a strong gravitational pull that sucks global capital out of smaller surrounding pools (emerging markets like India).
- **The USD/INR Valve:** To prevent the Indian pool from draining too fast, the RBI uses its massive foreign exchange reserves (over $\\$650$ Billion) to sell Dollars and buy Rupees, dampening extreme currency turbulence.
- **Crude Oil is the Fuel Pump:** Because India imports almost all of its oil in US Dollars, every spike in global oil prices acts like an unavoidable energy tax that automatically drains dollars from India's current account.

## L1 Mechanics

### 1. Interest Rate Parity (IRP) Approximation
In foreign exchange markets, the forward exchange rate premium approximately reflects the nominal interest rate differential between two economies:
$$\\frac{F - S}{S} \\approx r_{INR} - r_{USD}$$
Where:
- $S$ = Current Spot USD/INR rate
- $F$ = 1-Year Forward USD/INR rate
- $r_{INR}$ = Indian risk-free interest rate (~7.0%)
- $r_{USD}$ = US risk-free interest rate (~4.5%)
Because Indian inflation and interest rates are structurally higher than US rates, the forward Rupee trades at a discount (~2.5% annualized depreciation).

### 2. India's Twin Deficit Dynamics
1. **Current Account Deficit (CAD):** $\\text{Imports of Goods \\& Services} - \\text{Exports of Goods \\& Services} - \\text{Net Transfers}$.
   - Heavily driven by crude oil, gold imports, and electronics.
   - Offset by software service exports and NRI remittances.
2. **Fiscal Deficit:** $\\text{Total Govt Expenditure} - \\text{Total Govt Revenue (excluding debt borrowings)}$.

### 3. Crude Oil Sensitivity Rule of Thumb
- A $\\$10/\\text{barrel}$ sustained increase in Brent crude:
  - Expands India's Current Account Deficit by $\\approx \\$12-14 \\text{ Billion}$ ($~0.3-0.4\\%$ of GDP).
  - Depreciates the Rupee against the US Dollar by $\\approx 0.5-0.8\\%$.
  - Adds $\\approx 30-40 \\text{ bps}$ to Consumer Price Index (CPI) inflation.

### 4. AI in Market Surveillance (SEBI Framework)
Regulators and institutional trading desks deploy automated ML models on tick-level order book data:
- **Circular Trading & Layering:** Identifying coordinated clusters of demat accounts submitting and cancelling non-genuine bids to manipulate liquidity.
- **Mule Account Anomaly Detection:** Graph neural networks (GNNs) detecting structured fund transfers across synthetic retail accounts to bypass insider trading monitoring.

## L2 Worked examples

<WorkedExample
  title="Calculating Forward Currency Rate using Interest Rate Parity"
  time="4 min"
  difficulty="medium"
>

An analyst models foreign exchange exposure for an IT services client:
- Spot rate ($S$): ₹83.00 per USD
- 1-Year Indian G-Sec interest rate ($r_{INR}$): 7.0%
- 1-Year US Treasury yield ($r_{USD}$): 4.5%

Calculate the theoretical 1-Year Forward USD/INR exchange rate ($F$) using covered interest rate parity ($F = S \\times \\frac{1 + r_{INR}}{1 + r_{USD}}$).

**Step-by-step resolution:**
1. Ratio of gross interest rates:
   $$\\frac{1 + r_{INR}}{1 + r_{USD}} = \\frac{1 + 0.07}{1 + 0.045} = \\frac{1.07}{1.045} \\approx 1.023923$$
2. Theoretical 1-Year Forward rate:
   $$F = 83.00 \\times 1.023923 = ₹84.9856 \\approx ₹84.99 \\text{ per USD}$$
3. Implied annualized Rupee depreciation:
   $$\\text{Depreciation} = \\frac{84.9856 - 83.00}{83.00} \\times 100 = 2.39\\%$$

The forward market prices the Rupee at ₹84.99 per USD, reflecting a 2.39% interest differential discount.

<Result expr="84.99" value={84.99} />

</WorkedExample>

<WorkedExample
  title="Macro Sensitivity: Crude Oil Spike Impact on CAD"
  time="3 min"
  difficulty="easy"
>

India's annual crude oil import volume is approximately 1.5 billion barrels.
Global geopolitical disruption causes the average annual Brent crude oil price to surge by $\\$12$ per barrel.
Assuming no immediate change in physical consumption volume, calculate the direct incremental increase in India's annual oil import bill (in $\\$$ Billion).

**Step-by-step resolution:**
1. Annual import volume: $1.5 \\text{ billion barrels}$.
2. Price increase per barrel: $\\$12.0$.
3. Incremental annual import bill:
   $$\\text{Incremental Bill} = 1.5 \\times 12 = \\$18.0 \\text{ Billion}$$

India's Current Account Deficit expands by $\\$18.0 Billion due directly to the crude oil price shock.

<Result expr="18.0" value={18.0} />

</WorkedExample>

<WorkedExample
  title="FPI Equity Flow Impact on Market Capitalization"
  time="3 min"
  difficulty="easy"
>

During a global 'risk-off' week, Foreign Portfolio Investors (FPIs) execute net cash equity sales of ₹12,000 Crore in Indian stock markets.
Domestic Institutional Investors (DIIs, led by mutual fund SIPs) absorb ₹9,500 Crore in net purchases.
Calculate the net institutional capital outflow from the cash equity segment (in ₹ Crore).

**Step-by-step resolution:**
1. FPI outflow: ₹12,000 Crore.
2. DII inflow: ₹9,500 Crore.
3. Net institutional outflow:
   $$\\text{Net Outflow} = 12,000 - 9,500 = ₹2,500.0 \\text{ Crore}$$

The market experienced a net institutional liquidity deficit of ₹2,500.0 Crore.

<Result expr="2500.0" value={2500.0} />

</WorkedExample>

## Common mistakes

| Mistake | What Happens | Professional Practice |
| :--- | :--- | :--- |
| **Ignoring the Trilemma** | Assuming RBI can fix the USD/INR exchange rate, cut interest rates to zero, and allow free capital flows. | A central bank can pick only two of the three legs of the Impossible Trinity; RBI operates a managed float with independent monetary policy. |
| **Treating Rupee Depreciation as Pure Weakness** | Viewing USD/INR depreciation as a unilateral disaster for all Indian firms. | Moderate, predictable currency depreciation benefits IT services and pharmaceutical exporters while increasing landed costs for oil and electronics importers. |
| **Confusing Current Account with Fiscal Deficit** | Mixing up national trade balances (CAD) with the government's budget tax deficit. | CAD is cross-border trade and remittances; Fiscal Deficit is government budget borrowing. |
| **Believing High Crude Only Hurts Petrol Prices** | Assuming oil spikes only affect individual motorists. | Crude is a fundamental industrial input; higher fuel costs cascade into truck freight, packaging plastics, and agricultural fertilizer costs, driving core inflation. |

## Practice questions

<PracticeSet lesson="m10-global-macro-ai-finance" />

## Mini quiz

<MiniQuiz lesson="m10-global-macro-ai-finance" />

## L3 Interview angle

<InterviewAngle lesson="m10-global-macro-ai-finance" />

## Further reading

<FurtherReading items={[
  { link: "rbi-home", note: "RBI Monetary Policy Committee (MPC) resolutions and macro reports." },
  { link: "sebi-home", note: "SEBI algorithms, co-location norms, and automated market surveillance guidelines." }
]} />
'''

    practice_qs = [
        {
            "id": f"{lid}-p01", "module": mod, "topic": "trilemma", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "According to the 'Impossible Trinity' (Macroeconomic Trilemma), which three policy objectives cannot be maintained simultaneously by a central bank?",
            "options": [
                "Fixed foreign exchange rate, Free cross-border capital mobility, and Independent monetary policy",
                "High GDP growth, Zero unemployment, and Zero income tax",
                "High corporate profits, Zero government debt, and Low interest rates",
                "High imports, Zero exports, and High foreign reserves"
            ],
            "correctIndex": 0,
            "hint": "Mundell-Fleming trilemma: Exchange rate stability, Capital mobility, Monetary autonomy.",
            "solutionSteps": [
                "The Impossible Trinity proves an economy can pick at most two of: Fixed exchange rate, Free capital mobility, Independent monetary policy.",
                "India chooses independent monetary policy and managed float exchange rate, managing capital flow volatility."
            ],
            "commonMistake": "Thinking central banks can control exchange rates and interest rates while allowing open capital flows.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["trilemma", "macroeconomics"]
        },
        {
            "id": f"{lid}-p02", "module": mod, "topic": "crude-sensitivity", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "If a $10 increase in Brent crude oil expands India's Current Account Deficit by $14 Billion, by how much would a $15 increase in crude oil expand the deficit (assuming linear scaling in $ Billion)?",
            "answer": 21.0, "check": "float(14 * (15 / 10))", "unit": "$ Billion", "tolerance": 0.01,
            "hint": "14 * 1.5 = 21.",
            "solutionSteps": [
                "Scaling factor = 15 / 10 = 1.5.",
                "Deficit expansion = 14 * 1.5 = $21.0 Billion."
            ],
            "commonMistake": "Adding 15 to 14 directly.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["crude-oil", "cad"]
        },
        {
            "id": f"{lid}-p03", "module": mod, "topic": "fed-hike-impact", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "When the US Federal Reserve aggressively raises interest rates while the RBI pauses, what is the primary transmission effect on Indian financial markets?",
            "options": [
                "The narrowing interest rate differential attracts capital toward US Dollar assets, leading to FPI equity outflows and downward pressure on the Rupee",
                "The Indian Rupee appreciates dramatically against the US Dollar",
                "Indian gold imports immediately drop to zero",
                "US companies cancel all IT outsourcing contracts"
            ],
            "correctIndex": 0,
            "hint": "Capital flows toward higher risk-adjusted yields in the reserve currency (USD).",
            "solutionSteps": [
                "Narrowing interest rate differentials makes US Treasuries more attractive relative to emerging market assets.",
                "Global institutional investors sell emerging market equities, repatriating capital and weakening local currencies."
            ],
            "commonMistake": "Assuming US rate hikes cause the Rupee to appreciate.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["fed-rate", "fpi-flows"]
        },
        {
            "id": f"{lid}-p04", "module": mod, "topic": "forward-rate", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "If Spot USD/INR is ₹82.00 and 1-Year Forward USD/INR is ₹84.05, what is the forward premium percentage of the US Dollar?",
            "answer": 2.5, "check": "float((84.05 - 82.00) / 82.00 * 100)", "unit": "%", "tolerance": 0.01,
            "hint": "(84.05 - 82.00) / 82.00 * 100.",
            "solutionSteps": [
                "Forward Premium = (Forward - Spot) / Spot * 100.",
                "Premium = (84.05 - 82.00) / 82.00 = 2.05 / 82.00 = 0.025 -> 2.5%."
            ],
            "commonMistake": "Dividing by the forward rate instead of the spot rate.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["irp", "forward-premium"]
        },
        {
            "id": f"{lid}-p05", "module": mod, "topic": "rbi-forex-intervention", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "How does the RBI intervene in the spot foreign exchange market to prevent excessive, disorderly depreciation of the Rupee?",
            "options": [
                "By selling US Dollars from its foreign exchange reserves and buying Indian Rupees in the interbank market",
                "By printing more Indian Rupee paper notes",
                "By borrowing US Dollars from retail bank customers",
                "By shutting down the stock market for a week"
            ],
            "correctIndex": 0,
            "hint": "Selling dollars increases dollar supply in the market, supporting the Rupee.",
            "solutionSteps": [
                "To defend against speculative currency depreciation, RBI sells USD from its reserves.",
                "This absorbs excess Rupee liquidity and injects Dollar liquidity into interbank markets."
            ],
            "commonMistake": "Thinking RBI buys dollars to stop Rupee depreciation.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["fx-reserves", "rbi-intervention"]
        },
        {
            "id": f"{lid}-p06", "module": mod, "topic": "cad-composition", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is the single largest structural counterweight that offsets India's merchandise trade deficit in its Current Account balance?",
            "options": [
                "Software and IT service exports, combined with inbound remittances from the Indian diaspora",
                "Export of crude oil to the Middle East",
                "Foreign tourists buying Indian clothing",
                "Revenue from cricket tournaments"
            ],
            "correctIndex": 0,
            "hint": "Services exports and NRI remittances generate massive dollar inflows.",
            "solutionSteps": [
                "India runs a merchandise trade deficit (oil, electronics, gold).",
                "This is heavily counterbalanced by a massive surplus in software services (~$150B+) and secondary remittances (~$120B+)."
            ],
            "commonMistake": "Assuming agricultural goods export is India's largest dollar earner.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["cad", "services-export"]
        },
        {
            "id": f"{lid}-p07", "module": mod, "topic": "dii-absorption", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "Monthly Systematic Investment Plan (SIP) inflows into Indian mutual funds reach ₹20,000 Crore. Over a 12-month period at this steady rate, how much domestic retail capital flows into equity/hybrid funds via SIPs (in ₹ Crore)?",
            "answer": 240000.0, "check": "float(20000 * 12)", "unit": "₹ Crore", "tolerance": 0.01,
            "hint": "20,000 * 12 = 240,000.",
            "solutionSteps": [
                "Monthly SIP inflow = ₹20,000 Crore.",
                "Annualized SIP Inflow = ₹20,000 * 12 = ₹240,000.0 Crore (₹2.4 Lakh Crore)."
            ],
            "commonMistake": "Dividing by 12 instead of multiplying.",
            "interviewFrequency": "medium", "estimatedSeconds": 15, "tags": ["sip", "dii-flows"]
        },
        {
            "id": f"{lid}-p08", "module": mod, "topic": "ai-surveillance", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "How do market regulators like SEBI deploy Machine Learning in algorithmic surveillance of Indian stock exchanges?",
            "options": [
                "By training anomaly detection models on tick-by-tick order placement data to detect circular trading, spoofing, and insider front-running patterns",
                "By using AI to predict which stock will double tomorrow",
                "By automatically banning all foreign investors from trading",
                "By deleting losing trades from retail demat accounts"
            ],
            "correctIndex": 0,
            "hint": "ML identifies abnormal order book manipulation patterns in real time.",
            "solutionSteps": [
                "Modern exchange surveillance analyzes microsecond order book dynamics.",
                "ML pattern recognition flags coordinated spoofing, pump-and-dump networks, and anomalous pre-earnings positioning."
            ],
            "commonMistake": "Believing regulatory AI is used to make stock price predictions.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["surveillance", "market-integrity"]
        },
        {
            "id": f"{lid}-p09", "module": mod, "topic": "hft-definition", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is High-Frequency Trading (HFT) in institutional financial markets?",
            "options": [
                "Algorithmic trading strategies that execute thousands of orders in sub-millisecond speeds using co-located exchange servers to capture fractional price discrepancies",
                "Day traders placing 5 orders an hour on a mobile app",
                "Long-term 10-year value investing",
                "Manual floor trading using paper hand signals"
            ],
            "correctIndex": 0,
            "hint": "HFT relies on ultra-low latency algorithms and co-location.",
            "solutionSteps": [
                "HFT leverages automated algorithmic models operating in microseconds.",
                "Firms co-locate servers at NSE/BSE data centers to minimize latency and provide continuous market making."
            ],
            "commonMistake": "Confusing retail day trading with institutional HFT.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["hft", "market-microstructure"]
        },
        {
            "id": f"{lid}-p10", "module": mod, "topic": "bond-yield-wacc", "priority": "P1", "difficulty": "medium", "type": "numeric",
            "question": "An analyst models a company's Cost of Equity using CAPM: Ke = Rf + Beta * ERP. The 10-year Indian Government Bond yield (Rf) rises from 6.8% to 7.3%. If Beta is 1.20 and Equity Risk Premium (ERP) is 5.5%, calculate the new Cost of Equity percentage.",
            "answer": 13.9, "check": "float(7.3 + 1.20 * 5.5)", "unit": "%", "tolerance": 0.01,
            "hint": "Ke = 7.3 + (1.20 * 5.5) = 7.3 + 6.6.",
            "solutionSteps": [
                "Cost of Equity = Rf + (Beta * ERP).",
                "Ke = 7.3% + (1.20 * 5.5%) = 7.3% + 6.6% = 13.9%."
            ],
            "commonMistake": "Forgetting to multiply Beta by ERP.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["capm", "cost-of-equity"]
        }
    ]

    quiz_qs = [
        {
            "id": f"{lid}-q01", "module": mod, "topic": "trilemma-india", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "Which combination of the Impossible Trinity does India currently operate under?",
            "options": [
                "Independent Monetary Policy and Managed Float Exchange Rate (with managed/monitored capital flows)",
                "Fixed Exchange Rate and 100% Free Capital Mobility",
                "Zero Interest Rate Policy and Fixed Dollar Peg",
                "Complete closure to all foreign capital"
            ],
            "correctIndex": 0,
            "hint": "India runs an independent inflation-targeting policy and allows the Rupee to float within bounds.",
            "solutionSteps": [
                "RBI targets domestic CPI inflation independently.",
                "It maintains a managed floating exchange rate, intervening only to curb excessive volatility."
            ],
            "commonMistake": "Assuming the Indian Rupee is pegged to the US Dollar at a fixed rate.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["trilemma", "india-policy"]
        },
        {
            "id": f"{lid}-q02", "module": mod, "topic": "oil-import-share", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "Approximately what percentage of India's domestic crude oil consumption is met through international imports?",
            "answer": 85.0, "check": "float(85)", "unit": "%", "tolerance": 5.0,
            "hint": "India imports roughly 85% of its crude oil requirements.",
            "solutionSteps": [
                "India is structurally dependent on foreign oil, importing approximately 85% of its crude needs.",
                "This creates structural sensitivity to global Brent oil price shocks."
            ],
            "commonMistake": "Assuming domestic production covers 50% or more of oil needs.",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["crude-oil", "macro-stats"]
        },
        {
            "id": f"{lid}-q03", "module": mod, "topic": "rupee-depreciation-impact", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Which Indian business sector benefits most directly in operating margins from a depreciating Rupee (USD/INR rising from 82 to 85)?",
            "options": [
                "IT services exporters billing clients in US Dollars with domestic Rupee salary costs",
                "Aviation companies importing jet fuel and leasing aircraft in USD",
                "Crude oil refining companies selling petrol domestically in rupees",
                "Smartphone manufacturers importing components from abroad"
            ],
            "correctIndex": 0,
            "hint": "Companies with USD revenue and INR expenses gain operating margin.",
            "solutionSteps": [
                "IT firms bill global clients in USD while paying engineer salaries in INR.",
                "A weaker Rupee expands their converted rupee revenue without raising domestic cost structures."
            ],
            "commonMistake": "Assuming all companies are hurt equally by Rupee depreciation.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["fx-exposure", "it-services"]
        },
        {
            "id": f"{lid}-q04", "module": mod, "topic": "irp-concept", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "Why does the forward USD/INR exchange rate consistently trade at a premium to the spot rate?",
            "options": [
                "Because India's nominal interest rates and inflation are structurally higher than US interest rates and inflation",
                "Because the US government forces India to discount its currency",
                "Because currency traders prefer trading dollars",
                "Because forward contracts have higher stamp duty"
            ],
            "correctIndex": 0,
            "hint": "Higher inflation/interest currencies trade at a forward discount.",
            "solutionSteps": [
                "Interest Rate Parity dictates that currencies with higher nominal interest rates depreciate in forward markets.",
                "Since Indian risk-free yields exceed US yields, the forward Rupee trades at an annual discount."
            ],
            "commonMistake": "Thinking the forward premium implies an imminent financial crisis.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["irp", "forward-markets"]
        },
        {
            "id": f"{lid}-q05", "module": mod, "topic": "dii-cushion", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "How has the rapid growth of retail SIP inflows altered the vulnerability of Indian equity markets to Foreign Portfolio Investor (FPI) sell-offs?",
            "options": [
                "Domestic Institutional Investor (DII) SIP inflows provide a structural buying counterweight, absorbing foreign selling and significantly reducing market volatility",
                "It has caused foreign investors to leave India permanently",
                "It has made Indian markets 10x more volatile than US markets",
                "It has forced the RBI to ban foreign stock ownership"
            ],
            "correctIndex": 0,
            "hint": "Domestic retail mutual fund flows now rival or exceed foreign capital flows.",
            "solutionSteps": [
                "Monthly domestic SIP inflows of ~₹20,000+ Crore provide consistent demand.",
                "This institutional liquidity cushion buffers Indian markets from sharp foreign capital flight."
            ],
            "commonMistake": "Assuming Indian markets remain 100% dependent on foreign capital flows.",
            "interviewFrequency": "high", "estimatedSeconds": 25, "tags": ["dii", "market-structure"]
        },
        {
            "id": f"{lid}-q06", "module": mod, "topic": "ai-frontrunning", "priority": "P1", "difficulty": "medium", "type": "mcq",
            "question": "What is 'Front-Running' and how does surveillance AI detect it in exchange order books?",
            "options": [
                "Trading on advance non-public knowledge of an impending large client order; AI flags correlated personal trades placed immediately before institutional block executions",
                "Running physically faster than other brokers on the trading floor",
                "Placing orders at the beginning of the trading day",
                "Trading on public newspaper headlines"
            ],
            "correctIndex": 0,
            "hint": "Front-running exploits advance knowledge of large block orders.",
            "solutionSteps": [
                "Front-running is an illegal market manipulation practice.",
                "Surveillance algorithms cross-reference timestamps of private orders against subsequent institutional block trades to detect correlations."
            ],
            "commonMistake": "Confusing legal algorithmic market making with illegal front-running.",
            "interviewFrequency": "high", "estimatedSeconds": 30, "tags": ["front-running", "surveillance"]
        },
        {
            "id": f"{lid}-q07", "module": mod, "topic": "fiscal-vs-cad", "priority": "P1", "difficulty": "easy", "type": "mcq",
            "question": "What is the key distinction between India's Fiscal Deficit and its Current Account Deficit?",
            "options": [
                "Fiscal Deficit measures government budget shortfall (borrowings), whereas Current Account Deficit measures the net external trade and transfer gap of the nation",
                "Fiscal Deficit is measured in dollars, while CAD is measured in rupees",
                "Fiscal Deficit is managed by SEBI, while CAD is managed by the police",
                "There is no difference; they are two names for the same number"
            ],
            "correctIndex": 0,
            "hint": "Fiscal is government budget; Current Account is cross-border trade.",
            "solutionSteps": [
                "Fiscal deficit is the government's budgetary revenue-expenditure gap.",
                "Current account deficit is the nation's balance of payments trade deficit with the rest of the world."
            ],
            "commonMistake": "Using Fiscal Deficit and Current Account Deficit interchangeably.",
            "interviewFrequency": "high", "estimatedSeconds": 20, "tags": ["twin-deficits", "macro"]
        },
        {
            "id": f"{lid}-q08", "module": mod, "topic": "fx-reserves-size", "priority": "P1", "difficulty": "easy", "type": "numeric",
            "question": "Approximately what scale of foreign exchange reserves does the Reserve Bank of India maintain to safeguard against external balance of payments shocks (approximate benchmark in $ Billion)?",
            "answer": 650.0, "check": "float(650)", "unit": "$ Billion", "tolerance": 50.0,
            "hint": "India's FX reserves hover around $650 to $700 Billion.",
            "solutionSteps": [
                "India maintains one of the world's largest foreign exchange reserve buffers, typically between $650B and $700B.",
                "This covers more than 10-12 months of projected imports."
            ],
            "commonMistake": "Assuming India has under $50 Billion in reserves (as in the 1991 crisis).",
            "interviewFrequency": "high", "estimatedSeconds": 15, "tags": ["fx-reserves", "macro-benchmarks"]
        }
    ]

    cards = [
        {"id": f"{lid}-f01", "topic": "trilemma-definition", "deck": "concept", "priority": "P1", "front": "What is the Macroeconomic Trilemma (Impossible Trinity)?", "back": "An economy can achieve at most 2 of: 1. Fixed exchange rate, 2. Free capital mobility, 3. Independent monetary policy."},
        {"id": f"{lid}-f02", "topic": "interest-rate-parity", "deck": "formula", "priority": "P1", "front": "What is the Interest Rate Parity approximation formula?", "back": "(Forward - Spot) / Spot approx r_domestic - r_foreign. Forward premium reflects the interest rate differential."},
        {"id": f"{lid}-f03", "topic": "crude-oil-impact", "deck": "numbers", "priority": "P1", "front": "What is the rule-of-thumb impact of a $10 oil spike on India?", "back": "Expands CAD by $12-14 Billion (~0.3-0.4% GDP), depreciates Rupee by 0.5-0.8%, and adds 30-40 bps to CPI inflation."},
        {"id": f"{lid}-f04", "topic": "twin-deficits", "deck": "concept", "priority": "P1", "front": "What are India's 'Twin Deficits'?", "back": "1. Fiscal Deficit (Government spending > revenue).\n2. Current Account Deficit (Import of goods/services > exports + remittances)."},
        {"id": f"{lid}-f05", "topic": "fed-transmission", "deck": "concept", "priority": "P1", "front": "How do US Fed rate hikes impact the Indian Rupee?", "back": "Narrowing interest differentials attract capital to US Dollar assets, driving FPI outflows and weakening the Rupee (USD/INR rises)."},
        {"id": f"{lid}-f06", "topic": "rbi-forex-defense", "deck": "concept", "priority": "P1", "front": "How does the RBI curb sharp Rupee depreciation?", "back": "RBI sells US Dollars from its foreign exchange reserves (~$650B buffer) and buys Indian Rupees in the interbank market."},
        {"id": f"{lid}-f07", "topic": "dii-sip-cushion", "deck": "concept", "priority": "P1", "front": "Why are domestic SIP flows critical to Indian market stability?", "back": "Monthly mutual fund SIP inflows of ~₹20,000+ Crore absorb foreign institutional selling, reducing market volatility."},
        {"id": f"{lid}-f08", "topic": "ai-surveillance", "deck": "concept", "priority": "P1", "front": "How does SEBI use AI in market surveillance?", "back": "Machine learning pattern recognition on tick-by-tick order data to detect circular trading, spoofing, and front-running networks."}
    ]

    interview_qs = [
        {
            "id": f"{lid}-i01", "category": "technical", "priority": "P1",
            "question": "How does a prolonged 'higher-for-longer' interest rate policy by the US Federal Reserve impact the valuation of Indian equities?",
            "whatInterviewerIsTesting": "Connecting global macro rates to domestic equity valuation models and discount rates.",
            "modelAnswer": "A higher-for-longer US Fed rate impacts Indian equity valuations through three interrelated channels: First, Cost of Capital (Discount Rate): US Treasuries at 4.5% establish a high global risk-free floor. To prevent massive capital outflows, Indian sovereign G-Sec yields stay elevated (~7.0-7.3%). In a DCF or CAPM model, a higher risk-free rate directly increases the Weighted Average Cost of Capital (WACC), which depresses the present value of future cash flows, compressing equity valuation multiples. Second, Currency and Import Inflation: elevated US rates strengthen the US Dollar, putting depreciation pressure on the Rupee. A weaker Rupee inflates the landed cost of crude oil and industrial imports, compressing operating margins for domestic manufacturers. Third, Foreign Liquidity: global macro funds reallocate capital away from emerging market equities toward safe, high-yielding dollar cash and short-term US paper, dampening institutional liquidity on Dalal Street.",
            "followUps": [
                {"q": "Which sector is insulated from this dynamic?", "a": "Export-oriented IT services and specialized pharmaceutical manufacturers often act as a hedge, as their dollar revenues expand when the rupee weakens."}
            ],
            "commonMistakes": ["Failing to link macroeconomic bond yields to the WACC denominator in DCF valuation."]
        },
        {
            "id": f"{lid}-i02", "category": "case", "priority": "P1",
            "question": "Brent crude oil spikes from $75 to $95 per barrel over two weeks. If you are analyzing a portfolio of Indian companies, which sectors do you downgrade and which do you upgrade?",
            "whatInterviewerIsTesting": "Industry sector sensitivity to macroeconomic input shocks.",
            "modelAnswer": "An oil spike to $95 represents an immediate input cost shock and consumer wallet drain. I would downgrade three sectors: First, Aviation: Aviation Turbine Fuel (ATF) constitutes 35-40% of operating expenses; airlines cannot immediately pass on a 25% fuel hike without dampening passenger demand. Second, Paints, Adhesives, and Specialty Chemicals: crude derivatives (monomers, solvents, titanium dioxide) represent 50% of raw material costs; margins compress severely with a 1-quarter lag. Third, Tyre Manufacturers: synthetic rubber and carbon black are petroleum derivatives. Conversely, I would upgrade or overweight: Upstream Oil & Gas Producers (e.g., ONGC, Oil India), which realize higher net crude realization per barrel on domestic output; and Oilfield Service Providers. For downstream oil marketing companies (OMCs like IOCL, BPCL), performance depends on retail fuel price deregulation; if the government caps retail petrol prices to curb election inflation, OMCs suffer severe marketing margin losses.",
            "followUps": [
                {"q": "What is the secondary impact on consumer discretionary spending?", "a": "Higher retail fuel prices act as a direct tax on household disposable income, reducing discretionary spending on apparel, dining, and electronics."}
            ],
            "commonMistakes": ["Assuming downstream oil marketing companies automatically benefit from high crude oil prices."]
        },
        {
            "id": f"{lid}-i03", "category": "technical", "priority": "P1",
            "question": "How do you explain the growing importance of algorithmic and AI trading in Indian stock markets to a client?",
            "whatInterviewerIsTesting": "Understanding modern market microstructure, liquidity provision, and co-location.",
            "modelAnswer": "Algorithmic and High-Frequency Trading (HFT) now accounts for over 50% of daily equity and derivatives turnover on the National Stock Exchange (NSE). In institutional markets, algorithmic trading is not about predicting future stock prices; it is about automated liquidity provision and execution efficiency. Proprietary trading desks co-locate high-speed servers directly inside the exchange data center, using quantitative statistical arbitrage algorithms to capture bid-ask spreads across futures, options, and cash equities in microseconds. For corporate clients and institutional investors, this provides deep, continuous liquidity and significantly narrows bid-ask spreads, drastically reducing the transaction execution costs of buying or selling large blocks of shares. Simultaneously, regulators like SEBI deploy sophisticated machine learning algorithms on the exchange order feed to monitor order-to-trade ratios and detect abusive spoofing patterns in real time.",
            "followUps": [
                {"q": "What is co-location?", "a": "Placing trading servers in the exact same physical room as the exchange matching engine to eliminate fiber-optic transit latency."}
            ],
            "commonMistakes": ["Describing algorithmic trading as retail day trading using charting indicators."]
        }
    ]

    write_lesson(mod, lid, mdx)
    write_questions(mod, lid, practice_qs, quiz_qs)
    write_flashcards(mod, lid, cards)
    write_interview(mod, lid, interview_qs)

if __name__ == "__main__":
    print("Building Module 10 finish lessons...")
    build_m10_ipo_process()
    build_m10_gst_banking_upi()
    build_m10_startups_funding_ma()
    build_m10_global_macro_ai_finance()
    print("Module 10 complete!")
