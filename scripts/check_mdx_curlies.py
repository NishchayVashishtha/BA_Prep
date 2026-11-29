import glob
import re

def check_mdx_prose_curlies():
    for f in glob.glob('src/content/lessons/**/*.mdx', recursive=True):
        txt = open(f, encoding='utf-8').read()
        # strip code blocks
        stripped = re.sub(r'```.*?```', '', txt, flags=re.S)
        # strip inline code
        stripped = re.sub(r'`[^`]*`', '', stripped)
        # strip display math $$...$$
        stripped = re.sub(r'\$\$.*?\$\$', '', stripped, flags=re.S)
        # strip inline math $...$
        stripped = re.sub(r'\$[^\$]*\$', '', stripped)

        lines = stripped.splitlines()
        for idx, line in enumerate(lines, 1):
            line_s = line.strip()
            if not line_s or line_s.startswith('<') or line_s.startswith('import') or line_s.startswith('export'):
                continue
            # find any { ... }
            matches = re.findall(r'\{[^\}]+\}', line)
            # filter out jsx attributes like items={[...]}
            bad = []
            for m in matches:
                if m.startswith('{[') or m.endswith(']}') or 'link:' in m:
                    continue
                if m in ['{true}', '{false}', '{null}', '{0}', '{1}', '{2}', '{3}', '{4}', '{5}', '{6}', '{7}', '{8}', '{9}']:
                    continue
                bad.append(m)
            if bad:
                print(f"{f}:{idx}: {bad} -> {line_s[:100]}")

if __name__ == '__main__':
    check_mdx_prose_curlies()
