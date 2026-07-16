from pathlib import Path
path = Path('css/style.css')
text = path.read_text()
text = text.replace('#4d07294d', '#4d5e7056')
text = text.replace('#07294d', '#5e7056')
text = text.replace('#ffc600', '#d6ae70')
path.write_text(text)
print('done')
