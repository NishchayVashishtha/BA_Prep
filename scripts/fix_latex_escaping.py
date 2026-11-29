import glob
import re

def fix_dollar_escaping():
    for f in glob.glob('src/content/lessons/**/*.mdx', recursive=True):
        txt = open(f, encoding='utf-8').read()
        changed = False

        # If someone wrote $\$, replace with $ or \$ appropriately
        # E.g. `$\$10/\text{barrel}\$` -> `\$10 / barrel` or `$\$10$` -> `\$10`
        if '$\\$' in txt:
            print("Found in", f)
            # Replace $\$\10 with \$10
            txt = txt.replace('$\\$10/\\text{barrel}\\$', '\\$10/barrel')
            txt = txt.replace('$\\$', '\\$')
            changed = True

        # In m10-global-macro-ai-finance.mdx:
        # Check lines with \text{barrel}
        if '\\text{barrel}' in txt and '$$' not in txt:
            txt = txt.replace('\\text{barrel}', 'barrel')
            changed = True
        if '\\text{ billion barrels}' in txt:
            txt = txt.replace('\\text{ billion barrels}', ' billion barrels')
            changed = True

        # In m10-startups-funding-ma.mdx:
        # Check line 68
        if '{ Crore}' in txt:
            txt = txt.replace('{ Crore}', ' Crore')
            changed = True

        # General: replace any lone \text{word} outside display math
        # If line has \text{...} without $$
        lines = txt.splitlines()
        new_lines = []
        for line in lines:
            if '$$' not in line:
                # check for \text{...}
                line_new = re.sub(r'\\text\{([^}]+)\}', r'\1', line)
                if line_new != line:
                    changed = True
                    line = line_new
            new_lines.append(line)
        txt = '\n'.join(new_lines) + '\n'

        if changed:
            with open(f, 'w', encoding='utf-8') as fp:
                fp.write(txt)
            print("Fixed:", f)

if __name__ == '__main__':
    fix_dollar_escaping()
