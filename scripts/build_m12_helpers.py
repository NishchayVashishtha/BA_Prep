"""
Module 12: Online Assessment Strategy & Final Preparation
All 4 Lessons (P0):
1. m12-oa-strategy (P0)
2. m12-mock-analysis-method (P0)
3. m12-final-24h-checklist (P0)
4. m12-final-2h-checklist (P0)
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

def write_interview(mod, lid, interview_qs):
    p = f"src/content/interview/{mod}/{lid}.json"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump({
            "lesson": lid,
            "module": mod,
            "questions": interview_qs
        }, f, indent=2, ensure_ascii=False)
    print(f"Wrote interview: {p}")

print("Module 12 writer helper loaded.")
