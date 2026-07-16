import re
from pathlib import Path

root = Path(r'c:\Users\user\Desktop\edubin-education-html-template')
html_files = list(root.glob('*.html'))

replacements = [
    (re.compile(r'\bApply Now\b', re.IGNORECASE), 'Enroll Now'),
    (re.compile(r'\bGet Started\b', re.IGNORECASE), 'Start Learning'),
    (re.compile(r'\bRead More\b', re.IGNORECASE), 'Learn More'),
    (re.compile(r'\bStart Trial now\b', re.IGNORECASE), 'Start Learning'),
    (re.compile(r'\bStart Trial Now\b', re.IGNORECASE), 'Start Learning'),
    (re.compile(r'Apply for fall 2019', re.IGNORECASE), 'Apply for Upcoming NIMTA Batch'),
    (re.compile(r'Apply for scholarship', re.IGNORECASE), 'Apply for NIMTA Scholarship'),
]

changed_files = []
for f in html_files:
    text = f.read_text(encoding='utf-8')
    original = text
    for pattern, repl in replacements:
        text = pattern.sub(repl, text)
    if text != original:
        f.write_text(text, encoding='utf-8')
        changed_files.append(f.name)

print('Modified files:')
for name in changed_files:
    print('-', name)
print('Done')
