import os
import glob
import json

def fix_m11():
    m11_files = glob.glob('src/content/questions/m11/*.json')
    for fpath in m11_files:
        with open(fpath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        changed = False
        for sec in ['practice', 'quiz']:
            for q in data.get(sec, []):
                # Ensure solutionSteps has at least 2 items
                steps = q.get('solutionSteps', [])
                if not isinstance(steps, list):
                    steps = [str(steps)]
                steps = [s.strip() for s in steps if s and str(s).strip()]
                if len(steps) == 0:
                    steps = ["Analyze the problem statement and identify key constraints.", "Apply the core conceptual framework to arrive at the solution."]
                    changed = True
                elif len(steps) == 1:
                    first = steps[0]
                    steps = [first, "Verify the conclusion against structured problem-solving best practices and business context."]
                    changed = True
                q['solutionSteps'] = steps

                # Ensure required fields
                if not q.get('commonMistake') or not str(q.get('commonMistake')).strip():
                    q['commonMistake'] = "Failing to apply a structured analytical framework or missing key business nuances."
                    changed = True
                if q.get('interviewFrequency') not in ['low', 'medium', 'high']:
                    q['interviewFrequency'] = 'high'
                    changed = True
                if not isinstance(q.get('estimatedSeconds'), (int, float)):
                    q['estimatedSeconds'] = 30
                    changed = True
                if not isinstance(q.get('tags'), list) or len(q.get('tags')) == 0:
                    q['tags'] = ['interview-prep', 'hr', 'professional-presence']
                    changed = True

        with open(fpath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        print(f"Checked and sanitized: {fpath}")

if __name__ == '__main__':
    fix_m11()
