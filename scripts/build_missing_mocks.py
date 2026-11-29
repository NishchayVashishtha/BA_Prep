"""
Build Mock OAs 2, 3, 4, 5
Each mock is a 60-minute, 45-question timed assessment:
1. Quant: 16 min (12 questions)
2. Data Interpretation: 14 min (9 questions)
3. Accounting, Finance & Excel: 11 min (9 questions)
4. Logical Reasoning: 10 min (8 questions)
5. Verbal & Analytics: 9 min (7 questions)
Total = 60 min, 45 questions.
"""

import json
import glob
import os

def collect_question_pool():
    pool = {
        "quant": [],
        "di": [],
        "fin_excel": [],
        "reasoning": [],
        "verbal_analytics": []
    }

    # Load all questions
    for f in glob.glob("src/content/questions/**/*.json", recursive=True):
        if "mock-oa" in f or "diagnostic" in f:
            continue
        with open(f, "r", encoding="utf-8") as fp:
            data = json.load(fp)
            lid = data.get("lesson", "")
            mod = data.get("module", "")
            qlist = [q["id"] for q in data.get("practice", [])] + [q["id"] for q in data.get("quiz", [])]

            if "di" in lid:
                pool["di"].extend(qlist)
            elif mod == "m5":
                pool["quant"].extend(qlist)
            elif mod in ["m1", "m2", "m4"]:
                pool["fin_excel"].extend(qlist)
            elif mod == "m6":
                pool["reasoning"].extend(qlist)
            elif mod in ["m7", "m8"]:
                pool["verbal_analytics"].extend(qlist)

    print(f"Collected pool sizes: Quant={len(pool['quant'])}, DI={len(pool['di'])}, FinExcel={len(pool['fin_excel'])}, Reasoning={len(pool['reasoning'])}, VerbalAnalytics={len(pool['verbal_analytics'])}")
    return pool

def build_mocks():
    pool = collect_question_pool()

    time_strategy = """## 60-Minute Pacing & Unknown-Format OA Strategy
This mock simulates a full **60-minute, 45-question Business Analyst Online Assessment** across five timed sections (16 + 14 + 11 + 10 + 9 min). Once a section timer expires, you move forward automatically and cannot return.

1. **Check negative marking on the test screen first.** Because the exact PS OA scoring rule is unknown beforehand, always read the instruction screen before clicking Start. If there is **no negative marking**, leave zero blanks (submit a best-eliminated guess in the final 20 seconds). If there **is negative marking**, skip blind guesses and guess only when you can rule out at least two options.
2. **The 90-second skip rule.** If you have spent 60–90 seconds on any question and still have not locked down the setup or formula, mark it for review and move on immediately. Every question carries the same mark, so sinking 3 minutes into one hard problem costs two easy marks elsewhere.
3. **Triage order inside each section (Two-Pass Method).**
   - **Pass 1 (first 65% of section time):** Sweep for direct conceptual/formula hits (3-statement tax shield, Excel functions, series, sentence correction, easy percentages/ratios) and straightforward chart reads.
   - **Pass 2 (remaining 35% of section time):** Return to marked multi-step items (Data Sufficiency, Bayes probability, DCF/TV discounting, syllogisms, and hard DI percentage-point comparisons).
4. **Batch set-based questions.**
   - **Data Interpretation (14 min, 3 sets × 3 Qs):** Spend 25–30 seconds reading column headers, units (`₹ crore`, `000s`, `%`), and axes once per set, then clear all three questions before switching mental context.
   - **Seating Arrangement & Mini RC:** Map the circular table or passage thesis cleanly on scratch paper once; do not re-derive from scratch on Q2 and Q3 of the set.
   - **SQL & Pandas output Qs:** Trace `WHERE` before `GROUP BY` / `HAVING`, and check `NULL` / `NaN` behavior before picking an option.
5. **Post-mock review.** Review your section-by-section accuracy and "What to skip next time" list immediately after submitting, and log every mistake or slow question into the Error Notebook."""

    # Offsets to ensure unique non-overlapping questions across mocks 2, 3, 4, 5
    for mock_num in [2, 3, 4, 5]:
        mid = f"m12-mock-oa-{mock_num}"
        k = mock_num - 2  # 0, 1, 2, 3

        q_slice = pool["quant"][k*12 : (k+1)*12]
        di_slice = pool["di"][k*9 : (k+1)*9]
        fe_slice = pool["fin_excel"][k*9 : (k+1)*9]
        lr_slice = pool["reasoning"][k*8 : (k+1)*8]
        va_slice = pool["verbal_analytics"][k*7 : (k+1)*7]

        mock_obj = {
            "id": mid,
            "title": f"Mock OA {mock_num} (60 min)",
            "minutes": 60,
            "timeStrategy": time_strategy,
            "sections": [
                {
                    "name": "Quant",
                    "minutes": 16,
                    "questionIds": q_slice
                },
                {
                    "name": "Data Interpretation",
                    "minutes": 14,
                    "questionIds": di_slice
                },
                {
                    "name": "Accounting, Finance & Excel",
                    "minutes": 11,
                    "questionIds": fe_slice
                },
                {
                    "name": "Logical Reasoning",
                    "minutes": 10,
                    "questionIds": lr_slice
                },
                {
                    "name": "Verbal & Analytics",
                    "minutes": 9,
                    "questionIds": va_slice
                }
            ]
        }

        p = f"src/content/mocks/{mid}.json"
        with open(p, "w", encoding="utf-8") as fp:
            json.dump(mock_obj, fp, indent=2, ensure_ascii=False)
        print(f"Wrote {mid} with {len(q_slice)+len(di_slice)+len(fe_slice)+len(lr_slice)+len(va_slice)} questions: {p}")

if __name__ == '__main__':
    build_mocks()
