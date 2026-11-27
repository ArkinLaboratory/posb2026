"""Extract the original Tool 1 count insets from Wittmann Fig. 3.

Only the two count boxes are used: the lecture compares aggregate decisions,
not the scatter, target classes or predicted-structure metrics. Fractions are
relative to the complete PDF page; source remains private.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
from PIL import Image
ROOT=Path(__file__).resolve().parent.parent
PDF=ROOT/'private/readings/Session 28 - wittmann-2025-biosecurity-screening-generative-protein-design.pdf'
OUT=ROOT/'private/paper-figures'
BOXES={'wittmann2025_tool1_before_counts':(.261,.196,.325,.220),
       'wittmann2025_tool1_after_counts':(.464,.196,.529,.220),
       'wittmann2025_flag_legend':(.140,.765,.248,.793)}
with TemporaryDirectory(prefix='posb28-source-') as tmp:
    base=Path(tmp)/'p3'
    subprocess.run(['pdftoppm','-r','600','-png','-f','3','-l','3','-singlefile',str(PDF),str(base)],check=True)
    im=Image.open(str(base)+'.png');w,h=im.size
    for key,box in BOXES.items():
        crop=im.crop(tuple(round(v*(w if i%2==0 else h)) for i,v in enumerate(box)))
        crop.save(OUT/(key+'.png'))
        print(key,crop.size)
