import json

curr = json.load(open('src/data/curriculum.json', encoding='utf-8'))
for mod in curr['modules']:
    if mod['id'] in ['m11', 'm12']:
        for l in mod['lessons']:
            print(f"{mod['id']:4} | {l['id']:35} | {l.get('priority'):2} | {l.get('title')}")
            print(f"   Summary: {l.get('summary', '')}")
            print(f"   Prereqs: {l.get('prerequisites', [])}")
            print(f"   JD: {l.get('jd', '')}")
