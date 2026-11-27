"""Extract outcome panels from Wittmann Fig. 3 for a guided figure reading.

No target-specific panels or design workflow are reproduced. Each output is
the complete Tool 1 scatter panel plus the original shared x tick strip and
flag legend. Axis titles are restated in the slide's native text. The original
plotted data, summary marks and counts are unchanged. Crop assembly is disclosed.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / 'private/readings/Session 28 - wittmann-2025-biosecurity-screening-generative-protein-design.pdf'
OUT = ROOT / 'private/paper-figures'

def crop(im, box):
    w, h = im.size
    return im.crop(tuple(round(v * (w if i % 2 == 0 else h)) for i, v in enumerate(box)))

with TemporaryDirectory(prefix='posb28-tutorial-screen-') as tmp:
    base = Path(tmp) / 'p3'
    subprocess.run(['pdftoppm', '-r', '450', '-png', '-f', '3', '-l', '3',
                    '-singlefile', str(PDF), str(base)], check=True)
    im = Image.open(str(base) + '.png').convert('RGB')
    # Same x limits and tick geometry for every row; the original figure
    # prints x tick labels only on the bottom row. Include those shared ticks.
    for label, x0, x1 in [('before', .108, .326), ('after', .333, .530)]:
        panel = crop(im, (x0, .048, x1, .224))
        ticks = crop(im, (x0, .704, x1, .720))
        if label == 'after':
            # Y tick labels are shared across the original row. Reassemble
            # their original strip beside the second panel, not adjacent data.
            ylabels = crop(im, (.108, .048, .132, .224))
            assembled = Image.new('RGB', (panel.width + ylabels.width, panel.height), 'white')
            assembled.paste(ylabels, (0, 0))
            assembled.paste(panel, (ylabels.width, 0))
            panel = assembled
            xticks = Image.new('RGB', (panel.width, ticks.height), 'white')
            xticks.paste(ticks, (ylabels.width, 0))
            ticks = xticks
        legend = crop(im, (.139, .765, .248, .793))
        gap = round(im.height * .006)
        canvas = Image.new('RGB', (panel.width, panel.height + ticks.height + legend.height + 2 * gap), 'white')
        canvas.paste(panel, (0, 0))
        canvas.paste(ticks, (0, panel.height))
        canvas.paste(legend, ((panel.width - legend.width) // 2, panel.height + ticks.height + gap))
        path = OUT / f's28tutorial_wittmann_tool1_{label}.png'
        canvas.save(path)
        print(path.relative_to(ROOT), canvas.size)
