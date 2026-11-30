"""Entry for make.fun: Funniest Robot Vacuum Dating Bio. Writes the entry to /output/entry.txt."""
import os
ENTRY = "Night owl with a dustbin heart: I map your flat, eat your crumbs, and beep when I am full. Swipe right if you own a charger."
os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
    fh.write(ENTRY)
print('wrote', len(ENTRY), 'characters')
