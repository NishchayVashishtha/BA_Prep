import re

def fix_lesson_content(path):
    with open(path, 'r', encoding='utf-8') as f:
        txt = f.read()

    # 1. Fix FurtherReading links to valid links from links.json
    # Replace m12, m11, m5 link references
    txt = re.sub(r'\{ link: "m12-[^"]+", note: "[^"]*" \}', '{ link: "case-interview-vc", note: "Case interview and behavioral execution guides." }', txt)
    txt = re.sub(r'\{ link: "m5-[^"]+", note: "[^"]*" \}', '{ link: "khan-stats", note: "Probability and statistical decision frameworks." }', txt)
    txt = re.sub(r'\{ link: "m11-[^"]+", note: "[^"]*" \}', '{ link: "preplounge", note: "Consulting assessment and interview frameworks." }', txt)

    # 2. Add <InterviewAngle lesson="..." /> under ## L3 Interview angle
    def repl_interview(m):
        heading = m.group(1)
        # determine lesson id from context or match
        return f"{heading}\n\n<InterviewAngle lesson=\"{lid}\" />\n"

    # We can do lesson-specific fixes
    lessons = [
        "m12-oa-strategy",
        "m12-mock-analysis-method",
        "m12-final-24h-checklist",
        "m12-final-2h-checklist"
    ]

    for lid in lessons:
        # Wrap worked examples
        we_pattern = rf'(id: {lid}.*?## L2 Worked examples\n\n)(.*?)(?=\n## Common mistakes)'
        def wrap_we(m):
            prefix = m.group(1)
            body = m.group(2)
            if '<WorkedExample' in body:
                return m.group(0)
            parts = re.split(r'### (Example \d+:[^\n]+)', body)
            wrapped = []
            for i in range(1, len(parts), 2):
                title = parts[i].strip()
                content = parts[i+1].strip()
                wrapped.append(f'<WorkedExample\n  title="{title}"\n  time="3 min"\n  difficulty="medium"\n>\n\n{content}\n\n</WorkedExample>')
            return prefix + '\n\n'.join(wrapped)

        txt = re.sub(we_pattern, wrap_we, txt, flags=re.S)

        # Fix Interview angle
        ia_pattern = rf'(id: {lid}.*?## L3 Interview angle\n\n)(.*?)(?=\n## Further reading)'
        def wrap_ia(m):
            prefix = m.group(1)
            body = m.group(2)
            if f'<InterviewAngle lesson="{lid}" />' in body:
                return m.group(0)
            return f'{prefix}<InterviewAngle lesson="{lid}" />\n\n{body}'

        txt = re.sub(ia_pattern, wrap_ia, txt, flags=re.S)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(txt)
    print("Fixed:", path)

if __name__ == '__main__':
    fix_lesson_content('scripts/build_m12_part1.py')
    fix_lesson_content('scripts/build_m12_part2.py')
