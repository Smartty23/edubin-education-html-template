from pathlib import Path
import re

root = Path(r'c:\Users\user\Desktop\edubin-education-html-template')
files = list(root.glob('index*.html')) + list(root.glob('*.html'))
files = list(dict.fromkeys(files))  # unique

changes = []

nimta_h1 = 'NAOWA Institute of Technology and Management (NIMTA)'
nimta_p = 'Apply for the upcoming Youth Empowerment Batch. NIMTA provides practical training and candidate screening for short, job-ready programs in digital skills, programming, cybersecurity, and creative arts.'
category_h2 = 'NIMTA — Youth Empowerment & Technical Training'

for f in files:
    text = f.read_text(encoding='utf-8')
    original = text
    # Slider h1
    text = re.sub(r"<h1[^>]*>\s*Choose the right theme for education\s*</h1>", f'<h1 data-animation="bounceInLeft" data-delay="1s">{nimta_h1}</h1>', text)
    # Slider paragraph
    text = re.sub(r"<p[^>]*>\s*Donec vitae sapien ut libearo venenatis faucibus[\s\S]*?</p>", f'<p data-animation="fadeInUp" data-delay="1.3s">{nimta_p}</p>', text)
    # Category h2
    text = re.sub(r"<h2>\s*Best platform to learn everything\s*</h2>", f'<h2>{category_h2}</h2>', text)

    if text != original:
        f.write_text(text, encoding='utf-8')
        changes.append(f.name)

print('Updated files:')
for c in changes:
    print('-', c)
print('Done')
