"""Bundle the four WAVs in a single offline HTML file. Requires Python 3."""
from pathlib import Path
import base64

root = Path(__file__).resolve().parent
page = (root / 'index.html').read_text(encoding='utf-8')
for sound in (root / 'sounds').glob('*.wav'):
    data = base64.b64encode(sound.read_bytes()).decode('ascii')
    page = page.replace('sounds/' + sound.name, 'data:audio/wav;base64,' + data)
Path('ReelTones-Sampler.html').write_text(page, encoding='utf-8')
