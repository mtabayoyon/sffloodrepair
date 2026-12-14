#!/usr/bin/env python3
# Adds the FixAFlood Verified badge to the footer of every page on sanfranciscofloodrepair.com
# Run from the ROOT of your repo:  python3 add_badge.py
import os

BADGE = (
'<div style="text-align:center;padding:16px 0 4px">'
'<a href="https://fixaflood.com/directory/california/petaluma/allied-restoration-company/" '
'target="_blank" rel="noopener" '
'title="Allied Restoration Company is a FixAFlood Verified Pro">'
'<img src="https://fixaflood.com/assets/badge/fixaflood-verified.svg" '
'width="240" height="80" '
'alt="FixAFlood Verified water damage restoration company" '
'loading="lazy" style="height:56px;width:auto"></a></div>\n'
)

changed = skipped = 0
for root, dirs, files in os.walk('.'):
    if '.git' in dirs:
        dirs.remove('.git')
    for name in files:
        if name != 'index.html':
            continue
        path = os.path.join(root, name)
        try:
            with open(path, encoding='utf-8') as fh:
                s = fh.read()
        except Exception:
            continue
        if 'fixaflood.com/directory/california/petaluma/allied-restoration-company' in s:
            skipped += 1   # already has the badge
            continue
        if s.count('</footer>') != 1:
            skipped += 1   # unusual footer, leave it alone
            continue
        s = s.replace('</footer>', BADGE + '</footer>', 1)
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(s)
        changed += 1

print(f"Badge added to {changed} pages. Skipped {skipped}.")
