"""Extract Hutchison 2016 teaching panels at 300 dpi.

The source is the corrected, locally held 2016 paper. Output remains private.
Run: python tools/extract_s28_panels.py
"""
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / 'private/readings/Session 28 - hutchison-2016-minimal-genome.pdf'
OUT = ROOT / 'private/paper-figures'
BOXES = {
    'hutchison2016_fig3b': (5, (0.451, 0.060, 0.642, 0.230)),
    'hutchison2016_fig5': (6, (0.059, 0.061, 0.920, 0.266)),
    'hutchison2016_fig7b': (8, (0.495, 0.327, 0.85, 0.497)),
}
OUT.mkdir(parents=True, exist_ok=True)
with TemporaryDirectory(prefix='posb28-crops-') as tmp:
    for key, (page, box) in BOXES.items():
        base = Path(tmp) / key
        subprocess.run(['pdftoppm', '-r', '300', '-png', '-f', str(page), '-l', str(page), '-singlefile', str(PDF), str(base)], check=True)
        im = Image.open(str(base) + '.png')
        w, h = im.size
        crop = im.crop(tuple(round(v * (w if i % 2 == 0 else h)) for i, v in enumerate(box)))
        if key == 'hutchison2016_fig5':
            # Preserve the colored matrix and functional classes, but replace
            # every organism name with a neutral row number. The last two
            # aggregate rows are labeled G1 and G2. Source: Fig. 5.
            crop = crop.convert('RGB')
            draw = ImageDraw.Draw(crop)
            cw, ch = crop.size
            draw.rectangle((0, 0, int(cw * 0.146), int(ch * 0.895)), fill='white')
            font = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 27)
            for idx in range(14):
                label = str(idx + 1) if idx < 12 else f'G{idx - 11}'
                draw.text((int(cw * 0.137), int(37 + 40 * idx)), label,
                          font=font, fill='black', anchor='rm')
        crop.save(OUT / (key + '.png'))
        print(key, 'from corrected paper page', page)
