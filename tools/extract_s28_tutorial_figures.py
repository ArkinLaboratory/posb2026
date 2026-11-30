"""Extract unaltered original S28 result panels; see FIGURE-PROVENANCE.md."""
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'private/paper-figures'
SOURCES = ROOT / '_scratch/s28-tutorial-20261127/sources'
PDF_PANELS = {
 's28tutorial_andersen_decay': ('Session 05 - andersen-1998-unstable-gfp-ssra-degradation-tags.pdf',6,(0.135,0.087,0.461,0.423)),
 's28tutorial_mandell_escape': ('Session 28 - mandell-2015-biocontainment-synthetic-protein-design-INSTRUCTOR.pdf',2,(0.505,0.133,0.931,0.459)),
 's28tutorial_hutchison_growth': ('Session 28 - hutchison-2016-minimal-genome.pdf',8,(0.493,0.327,0.850,0.497)),
 's28tutorial_gaut_microscopy': ('Session 28 - gaut-2026-chemically-defined-synthetic-cell-OPTIONAL.pdf',17,(0.797,0.389,0.931,0.580)),
 's28tutorial_gaut_reporter': ('Session 28 - gaut-2026-chemically-defined-synthetic-cell-OPTIONAL.pdf',17,(0.660,0.782,0.774,0.895)),
 's28tutorial_gaut_legend': ('Session 28 - gaut-2026-chemically-defined-synthetic-cell-OPTIONAL.pdf',17,(0.792,0.153,0.945,0.343)),
 's28tutorial_gaut_newdna': ('Session 28 - gaut-2026-chemically-defined-synthetic-cell-OPTIONAL.pdf',17,(0.123,0.647,0.219,0.781)),
 's28tutorial_wittmann_workflow': ('Session 28 - wittmann-2025-biosecurity-screening-generative-protein-design.pdf',2,(0.055,0.038,0.945,0.322)),
 's28tutorial_wittmann_metrics': ('Session 28 - wittmann-2025-biosecurity-screening-generative-protein-design.pdf',2,(0.500,0.530,0.925,0.865)),
 's28tutorial_mandell_design': ('Session 28 - mandell-2015-biocontainment-synthetic-protein-design-INSTRUCTOR.pdf',2,(0.055,0.058,0.500,0.265)),
 's28tutorial_mandell_structure': ('Session 28 - mandell-2015-biocontainment-synthetic-protein-design-INSTRUCTOR.pdf',2,(0.055,0.265,0.500,0.340)),
 's28tutorial_hutchison_classes': ('Session 28 - hutchison-2016-minimal-genome.pdf',5,(0.055,0.050,0.650,0.245)),
 's28tutorial_gibson_assembly': ('science.1190719.pdf',3,(0.360,0.552,0.945,0.800)),
 's28tutorial_gaut_cycle': ('Session 28 - gaut-2026-chemically-defined-synthetic-cell-OPTIONAL.pdf',13,(0.113,0.292,0.865,0.885)),
}
def extract(keys=None):
 """Render only selected rectangles, keeping temporary storage small."""
 import math
 import re
 OUT.mkdir(parents=True,exist_ok=True)
 with TemporaryDirectory(prefix='s28-original-panels-') as temp:
  for key,(filename,page,box) in PDF_PANELS.items():
   if keys is not None and key not in keys: continue
   source=ROOT/filename if '/' in filename else ROOT/'private/readings'/filename
   info=subprocess.check_output(['pdfinfo','-f',str(page),'-l',str(page),str(source)],text=True)
   match=re.search(r'Page\s+(?:\d+\s+)?size:\s+([\d.]+) x ([\d.]+) pts',info)
   if not match: raise ValueError('Missing PDF page dimensions: '+str(source))
   w,h=(math.ceil(float(v)*600/72) for v in match.groups())
   bounds=tuple(round(v*(w if i%2==0 else h)) for i,v in enumerate(box))
   x,y,right,bottom=bounds
   base=Path(temp)/key
   subprocess.run(['pdftoppm','-r','600','-png','-f',str(page),'-l',str(page),'-singlefile','-x',str(x),'-y',str(y),'-W',str(right-x),'-H',str(bottom-y),str(source),str(base)],check=True)
   with Image.open(str(base)+'.png') as im:
    im.save(OUT/f'{key}.png')
    print(key,im.size,'page',page,'bounds',bounds)
   Path(str(base)+'.png').unlink()
IMAGE_PANELS = {
 's28tutorial_gibson_microscopy': ('gibson-figure-a8-5.jpg', (399,188,797,493)),
}

def extract_images():
 for key,(filename,bounds) in IMAGE_PANELS.items():
  im=Image.open(SOURCES/filename)
  im.crop(bounds).save(OUT/f'{key}.png')
  print(key,im.crop(bounds).size,'original pixel bounds',bounds)

if __name__=='__main__':
 extract()
 extract_images()
