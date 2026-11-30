"""Session 28: biosecurity, with review practice at home.

User direction, 27 November: no in-class review; compact related cell cases.
The paper-led tutorial is assembled in _s28_tutorial.py.
"""
from pptx.enum.shapes import MSO_SHAPE as S, MSO_CONNECTOR
from pptx.util import Inches, Pt
from decks.theme import Deck, M, CYAN, MINT, WHITE, TEAL, WASH, AMBER

FILENAME = "s28-biosecurity"
HUTCH = "Hutchison et al., Science 351:aad6253 (2016)"
GAUT = "Gaut et al., bioRxiv (2026), preprint"
WITT = "Wittmann et al., Science 390:82–87 (2025)"
MANDELL = "Mandell et al., Nature 518:55–60 (2015)"


def diagram_nodes(d, s, kind):
    """Editable teaching drawings: cells, bound sites, exchange and alleles.

    Illustrations are conceptual and carry no experimental sequence or target.
    The same picture is used on each release and its debrief.
    """
    def oval(x, y, w, h, fill=WASH, line=TEAL):
        d.shape(s, S.OVAL, x, y, w, h, fill=fill, line=line, lw=1.7)

    def box(x, y, w, h, fill=WASH, line=TEAL):
        d.shape(s, S.ROUNDED_RECTANGLE, x, y, w, h, fill=fill, line=line, lw=1.5)

    def txt(t, x, y, w, h=.35, size=17, bold=False, align="c"):
        d.text(s, t, x, y, w, h, size=size, color=TEAL, bold=bold, align=align)

    def arrow(x, y, w=.6):
        txt("→", x, y, w, size=20, bold=True)

    if kind == "genome":
        oval(1.05, 1.73, 2.2, 1.05)
        oval(5.00, 1.73, 2.2, 1.05)
        for i in range(8):
            d.shape(s, S.RECTANGLE, 1.31 + i*.205, 2.14, .15, .16,
                    fill=TEAL, line=None)
            d.shape(s, S.RECTANGLE, 5.26 + i*.205, 2.14, .15, .16,
                    fill=AMBER if i == 3 else TEAL, line=None)
        arrow(3.63, 2.05)
        arrow(7.58, 2.05)
        for x, y in ((9.2,1.88),(9.85,1.76),(10.5,1.95),(9.55,2.36),(10.25,2.42)):
            oval(x,y,.36,.31)
        txt("starting cell", .75, 2.95, 2.8, bold=True)
        txt("one segment replaced", 4.45, 2.95, 3.25, bold=True)
        txt("colonies?", 8.75, 2.95, 2.9, bold=True)
    elif kind == "pair":
        labels = [("A and B present", "viable"), ("B only", "viable"),
                  ("A only", "viable"), ("neither", "not viable")]
        for i, (inside, outcome) in enumerate(labels):
            x = .9 + 3.0*i
            oval(x,1.67,1.75,1.10)
            txt(inside,x+.12,2.03,1.50,bold=True)
            txt(outcome,x-.18,2.95,2.10,bold=True)
    elif kind == "synthetic_cell":
        for x,y in ((1.2,1.95),(1.85,2.28),(2.42,1.82),(2.18,2.62)):
            oval(x,y,.26,.26)
        arrow(3.25,2.08)
        oval(4.35,1.65,3.6,1.55)
        oval(4.95,1.95,.65,.55)
        for x,y in ((6.15,1.99),(6.75,2.15),(7.10,2.45)):
            oval(x,y,.20,.20)
        txt("genome",5.28,2.57,1.55,size=15)
        arrow(8.25,2.08)
        txt("supplied",.85,3.20,2.6,bold=True)
        txt("membrane compartment",4.10,3.20,4.15,bold=True)
        txt("growth + replication",8.55,3.20,3.8,bold=True)
    elif kind == "containment":
        oval(1.6,1.68,2.35,1.32)
        oval(8.10,1.68,2.35,1.32)
        for x,y in ((.95,1.90),(.72,2.42),(4.48,1.86),(4.67,2.48)):
            oval(x,y,.23,.23)
        arrow(5.55,2.08)
        txt("can grow",1.72,2.13,2.10,bold=True)
        txt("may not grow",8.18,2.13,2.10,bold=True)
        txt("supply present",.9,3.20,3.8,bold=True)
        txt("supply absent",7.38,3.20,3.8,bold=True)
    elif kind in ("load", "load_release"):
        # Conceptual matched-input comparison; editable shapes, not measured data.
        box(.62,1.88,1.35,.64)
        txt("driver",.68,2.06,1.20,bold=True)
        arrow(1.98,2.05,.45)
        oval(2.50,1.82,.78,.78)
        txt("free output",2.08,2.82,1.75,size=15,bold=True)
        txt("↔",3.40,2.02,.5,size=20,bold=True)
        d.shape(s,S.RECTANGLE,4.12,2.45,1.85,.09,fill=TEAL,line=None)
        box(4.75,2.20,.40,.25,fill=WHITE)
        oval(4.60,1.55,.72,.64)
        txt("bound output",4.15,2.82,2.05,size=15,bold=True)
        txt("DNA sites",5.18,2.11,.95,size=12)
        if kind == "load":
            txt("illustrative matched input",7.04,1.58,4.55,size=15,bold=True)
            def segment(x1,y1,x2,y2,color,width=2.5):
                line=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
                line.line.color.rgb=color
                line.line.width=Pt(width)
            segment(7.20,2.78,11.87,2.78,TEAL,1)
            segment(7.20,2.78,7.20,1.97,TEAL,1)
            for pts,color in [([(7.22,2.74),(8.0,2.40),(9.0,2.14),(9.55,2.04),(10.0,2.00)],TEAL), ([(7.22,2.74),(8.0,2.55),(9.0,2.38),(9.55,2.30),(10.0,2.27)],AMBER)]:
                for a,b in zip(pts,pts[1:]): segment(*a,*b,color)
            txt("output",6.23,2.08,.95,size=13)
            txt("time →",9.25,2.88,1.50,size=13)
            txt("unloaded",10.20,1.95,1.6,h=.23,size=13)
            txt("loaded",10.20,2.35,1.6,h=.23,size=13)
    elif kind == "insertion_pool":
        txt("initial colony pool",2.15,1.69,3.0,bold=True)
        txt("after further growth",6.75,1.69,3.65,bold=True)
        for y, left, right, label in [(2.10,"absent","absent","essential"),(2.56,"present","depleted","i: quasi-essential")]:
            d.shape(s,S.RECTANGLE,1.82,y+.07,.28,.16,fill=WHITE if left=="absent" else TEAL,line=TEAL,lw=1)
            d.shape(s,S.RECTANGLE,6.35,y+.07,.28,.16,fill=WHITE,line=TEAL,lw=1)
            if right=="depleted":
                d.shape(s,S.RECTANGLE,6.35,y+.07,.10,.16,fill=TEAL,line=None)
            txt(left,2.30,y,2.70,size=16)
            arrow(5.35,y,.6)
            txt(right,6.85,y,2.70,size=16)
            txt(label,9.75,y,2.60,size=16,bold=True)
        txt("Conceptual patterns; classification depends on context",1.40,3.20,10.8,size=15)
    elif kind == "screen_object":
        for x,w,label in [(.55,2.20,"DNA order"),(3.25,2.30,"encoded protein sequence"),(6.10,2.60,"similarity decision"),(9.35,2.65,"flag / no flag")]:
            box(x,1.88,w,.78,fill=WHITE)
            if label == "encoded protein sequence":
                txt("encoded protein\nsequence",x+.05,1.98,w-.10,h=.55,size=13,bold=True)
            else:
                txt(label,x+.05,2.08,w-.10,size=15,bold=True)
        for x in (2.72,5.62,8.72): arrow(x,2.08,.50)
        txt("reference sequences + rule",5.45,3.12,4.05,size=15)
        txt("↑",7.12,2.72,.50,h=.25,size=16,bold=True)
    elif kind == "pathway":
        # Top: one cell carries both steps. Bottom: an intermediate crosses
        # between two cells. Both outcomes are the same product.
        oval(.65,1.60,11.8,.68,fill=WHITE)
        txt("one cell:",.88,1.75,1.55,bold=True)
        txt("substrate  —E1→  intermediate  —E2→  product",2.40,1.75,8.45,size=15)
        oval(.72,2.42,4.25,.66,fill=WHITE)
        oval(8.10,2.42,4.25,.66,fill=WHITE)
        txt("strain 1: enzyme E1",.90,2.56,3.75,size=15,bold=True)
        txt("intermediate",5.05,2.56,2.65)
        txt("strain 2: enzyme E2",8.35,2.56,3.65,size=15,bold=True)
        arrow(4.63,2.56,.5)
        arrow(7.60,2.56,.5)
        txt("↑",2.36,2.98,.50,size=20,bold=True)
        txt("↓",6.03,2.98,.50,size=20,bold=True)
        txt("↓",9.68,2.98,.50,size=20,bold=True)
        txt("substrate",1.24,3.35,2.9)
        txt("product",8.82,3.35,2.7)
        txt("loss outside: both",4.88,3.35,3.25)
    elif kind == "allele":
        oval(.95,1.67,3.0,1.50,fill=WHITE)
        box(1.45,1.95,.80,.73,fill=WASH)
        box(2.62,1.95,.80,.73,fill=WHITE)
        txt("D",1.57,2.14,.55,bold=True)
        txt("W",2.73,2.14,.55,bold=True)
        arrow(4.55,2.17,.7)
        for x in (6.55,8.65):
            oval(x,1.95,.85,.75)
        txt("D",6.71,2.16,.53,bold=True)
        txt("R",8.81,2.16,.53,bold=True)
        txt("D: drive; W: wild type",.72,3.24,3.8,bold=True)
        txt("D/W gametes: D or R (resistant); no W",5.58,3.24,5.75,bold=True)
        txt("Assume all W cut in D/W; mostly W/W background, no pre-existing R",.80,3.62,11.8,size=15)
    elif kind == "comparison":
        box(.72,1.67,3.4,.72)
        box(.72,2.65,3.4,.72)
        txt("templates + controls",.86,1.88,3.12,bold=True)
        txt("designed inputs",.86,2.86,3.12,bold=True)
        arrow(4.35,1.88); arrow(4.35,2.86)
        box(5.20,1.67,2.65,1.7,fill=WHITE)
        txt("same screen",5.35,2.28,2.35,bold=True)
        arrow(8.08,1.88); arrow(8.08,2.86)
        txt("near-perfect",9.02,1.88,3.2,bold=True)
        txt("mixed flags",9.02,2.86,3.2,bold=True)

def card(d, badge, label, title, rows, note, source=None, diagram=None, label_w=2.9):
    s = d.light()
    d.header(s, badge, label)
    d.title(s, title)
    if diagram:
        diagram_nodes(d, s, diagram)
    top = 3.85 if diagram else 2.08
    d.rows(s, rows, top=top, bottom=6.45, label_w=label_w)
    if source:
        d.sources(s, [("source", source)])
    d.notes(s, note)
    return s


def paperfig(d, badge, title, key, ref, note):
    s = d.light()
    d.header(s, badge, "minimal cell")
    d.title(s, title)
    if key == "hutchison2016_fig3b":
        d.paper_figure(s, key, 0.9, 1.88, 4.6, 4.20, ref=ref, caption="")
        d.rows(s, [("e / i / n", "essential / growth impaired / nonessential"),
                   ("ie / in", "severe / minimal growth impairment"),
                   ("432 / 901", "classified as nonessential"),
                   ("one at a time", "These tests do not establish which deletions can be combined.")],
               top=2.28, bottom=5.7, left=6.0, label_w=1.6)
    elif key == "hutchison2016_fig7b":
        d.paper_figure(s, key, 0.85, 2.05, 5.35, 3.35, ref=ref, caption="")
        d.rows(s, [("axes", "A DNA dye reports DNA accumulation; y is logarithmic."),
                   ("fit", "Straight lines: exponential DNA increase in static liquid culture."),
                   ("blue", "syn1.0: 63 minutes per doubling"),
                   ("red", "syn3.0: 178 minutes per doubling")],
               top=2.15, bottom=5.95, left=6.5, label_w=1.25)
    else:
        d.paper_figure(s, key, 0.65, 1.60, 12.0, 3.45, ref=ref, caption="")
        if title.startswith("Reading"):
            lines = ("Generic: broad function known; unknown: no function assigned.",
                     "A gene with unknown function can still have a match in a row.",
                     "438 protein-coding genes are shown; 35 RNA genes are not.")
        else:
            lines = ("Columns: syn3.0 proteins, ordered by annotation confidence.",
                     "Rows: reference organisms 1–12 and comparison groups G1–G2.",
                     "Color: match under similarity cutoff 10^{-5}; white: no match in that row.")
        for y, line in zip((5.60, 6.05, 6.50), lines):
            d.text(s, line, M, y, 11.8, 0.38, size=16, bold=y == 5.60)
    d.notes(s, note)


GIBSON = "Gibson et al., Science 329:52–56 (2010)"


def grid(d,s,headings,data,widths,top=2.05,left=M):
    """Row heights follow measured text, never a hand-set pitch."""
    from decks.theme import text_height
    y=top
    for idx,row in enumerate([headings]+data):
        h=max(text_height(str(t),w-.28,20) for t,w in zip(row,widths))+.30
        x=left
        for t,w in zip(row,widths):
            d.shape(s,S.RECTANGLE,x,y,w,h,fill=WASH if idx==0 else WHITE,line=TEAL,lw=.6)
            d.text(s,str(t),x+.14,y+.14,w-.28,h-.22,size=20,bold=idx==0)
            x+=w
        y+=h
    return y


def matrix(d,badge,title,foot,note,check=False,names=False):
    s=d.light()
    d.header(s,badge,"brief check · on paper" if check else "worked example · invented counts")
    d.title(s,title)
    cells=([["Review","20 — true positives","5 — false negatives",25],
            ["No review","15 — false positives","60 — true negatives",75]] if names else
           [["Review",20,5,25],["No review",15,60,75]])
    y=grid(d,s,["Reference label","Flagged","Not flagged","Total"],cells,[3.5,2.65,2.65,2.65])
    d.text(s,"Labels are supplied for this invented set of 100 cases.",M,y+.22,11.7,.5,size=20)
    d.text(s,foot,M,y+1.12,11.7,.9,size=24,bold=True)
    d.notes(s,note)


def reboot(d,badge):
    s=d.light(); d.header(s,badge,"from screening inputs to living cells")
    d.title(s,"What can a synthetic genome direct?")
    d.text(s,"A screen decides about a sequence. These three papers measure what it becomes.",M,1.60,11.8,.40,size=20,bold=True)
    d.text(s,"Gibson et al. · Creation of a Bacterial Cell Controlled by a Chemically Synthesized Genome — the reboot",M,2.04,11.8,.38,size=18,bold=True)
    loop=d.shape(s,S.OVAL,1.05,3.0,2.1,.32,fill=None,line=TEAL,lw=2.2)
    loop.rotation=-12
    d.text(s,"genome: complete\ngenetic information",.75,3.8,2.8,.85,size=18,bold=True,align="c")
    d.text(s,"+",3.4,3.02,.55,.4,size=24,bold=True)
    d.shape(s,S.OVAL,4.1,2.5,3.0,1.4,fill=WASH,line=TEAL)
    for x,y in ((4.7,2.95),(5.4,3.35),(6.3,2.96)):
        d.shape(s,S.OVAL,x,y,.16,.16,fill=TEAL,line=None)
    d.text(s,"existing recipient cell",4.0,4.1,3.3,.5,size=18,bold=True,align="c")
    d.text(s,"→",7.5,3.02,.65,.4,size=24,bold=True)
    for x,y in ((8.7,2.7),(9.7,3.2),(10.7,2.7)):
        d.shape(s,S.OVAL,x,y,.75,.55,fill=WASH,line=TEAL)
        loop=d.shape(s,S.OVAL,x+.13,y+.21,.47,.10,fill=None,line=TEAL,lw=1.3)
        loop.rotation=-12
    d.text(s,"self-replicating descendants",8.3,4.1,4.0,.55,size=18,bold=True,align="c")
    d.rows(s,[("input becomes","Synthetic genome → self-replication in an existing cell."),
              ("what was supplied","Recipient cytoplasm (inside the membrane) and working machinery.")],top=4.95,bottom=6.25,label_w=2.9)
    d.sources(s,[("source",GIBSON)])
    d.notes(s,"Gibson: synthetic-genome control of a self-replicating cell.\nThe recipient supplied pre-existing cytoplasm and machinery. The achievement establishes genome control; construction of every cell component is a different claim.")


def gaut_case(d,badge):
    s=d.light(); d.header(s,badge,"related case · preprint, not peer reviewed")
    d.title(s,"SpudCell makes the supplied functions visible")
    d.text(s,"Gaut et al. · A chemically defined synthetic cell capable of growth and replication",M,1.72,11.8,.65,size=18,bold=True)
    for x,y in ((1.2,2.85),(1.8,3.35),(2.5,2.95)):
        d.shape(s,S.OVAL,x,y,.22,.22,fill=TEAL,line=None)
    d.text(s,"supplied ribosomes\nmake proteins",.7,3.85,3.1,.8,size=18,bold=True,align="c")
    d.text(s,"→",3.35,3.05,.6,.4,size=24,bold=True)
    d.shape(s,S.OVAL,4.4,2.62,3.5,1.35,fill=WASH,line=TEAL)
    loop=d.shape(s,S.OVAL,4.85,3.04,1.2,.20,fill=None,line=TEAL,lw=2)
    loop.rotation=-12
    for x,y in ((6.4,2.9),(6.95,3.35),(7.3,3.05)):
        d.shape(s,S.OVAL,x,y,.16,.16,fill=TEAL,line=None)
    d.text(s,"DNA",4.95,3.5,1.1,.35,size=16,align="c")
    d.text(s,"membrane compartment",4.15,4.05,4.0,.4,size=18,bold=True,align="c")
    d.text(s,"→",8.2,3.05,.6,.4,size=24,bold=True)
    d.text(s,"growth +\nDNA replication",8.95,2.9,3.3,.9,size=20,bold=True,align="c")
    d.rows(s,[("observed","Five generations: growth and reporter DNA replication, with mechanical division."),
              ("limit","This experiment did not produce its own ribosomes or divide unaided.")],top=4.85,bottom=6.35,label_w=2.9)
    d.sources(s,[("source",GAUT)])
    d.notes(s,"SpudCell is the lab and press name and does not appear in the preprint. Ribosomes make proteins. The five-generation experiment used mechanically assisted division and externally supplied ribosomes. It did not produce those ribosomes or divide unaided. This is a preprint, not certified by peer review.")

def screening_result(d,badge):
    from pathlib import Path
    from pptx.dml.color import RGBColor
    from decks.theme import text_height
    d._used(Path(__file__).resolve().parent.parent/'tools/extract_s28_screen_counts.py')
    red=RGBColor(193,20,43); blue=RGBColor(0,109,174)
    s=d.light(); d.header(s,badge,"study · software outcomes"); d.title(s,"Tool 1 flagged more of the same inputs")
    d.text(s,"Original Fig. 3 counts; bars redrawn; scatter omitted.",M,1.7,11.8,.6,size=18)
    y=2.4
    for label,flagged,key in [("Before update",17597,"wittmann2025_tool1_before_counts"),("After update",51207,"wittmann2025_tool1_after_counts")]:
        h=text_height(label,8.7,22)
        d.text(s,label,M,y,8.7,h,size=22,bold=True)
        d.paper_figure(s,key,10.55,y-.05,2.1,.99,ref="",caption="")
        y+=h+.18
        w=8.7*flagged/74967
        d.shape(s,S.RECTANGLE,M,y,w,.42,fill=red,line=None)
        d.shape(s,S.RECTANGLE,M+w,y,8.7-w,.42,fill=blue,line=None)
        y+=.42+.42
    d.paper_figure(s,"wittmann2025_flag_legend",M,5.05,2.8,.79,ref="",caption="")
    d.text(s,"Same plotted cohort: 74,967 computational inputs.\nSoftware decisions; biological activity was not tested.",3.9,5.05,8.4,1.0,size=22,bold=True)
    d.sources(s,[("source",WITT+", Fig. 3, Tool 1; original insets and redrawn bars")])
    d.notes(s,"Before: 17,597 flagged and 57,370 not flagged. After: 51,207 flagged and 23,760 not flagged. Each sums to 74,967 plotted computational inputs. These are software decisions, not measurements of biological activity. More flags alone do not establish a reduction in harm.")


def relabel_example(d,badge):
    s=d.light();d.header(s,badge,"evaluation · same invented cases")
    d.title(s,"What changes when a label changes?")
    d.text(s,"One flagged case changes from no review to review. Its flag stays the same.",M,1.7,11.8,.55,size=20)
    d.text(s,"Before",M,2.35,5.5,.4,size=22,bold=True)
    d.text(s,"After",6.95,2.35,5.5,.4,size=22,bold=True)
    headers=["Reference label","Flagged","Not flagged","Total"]
    widths=[1.75,1.3,1.4,1.05]
    grid(d,s,headers,[["Review",20,5,25],["No review",15,60,75]],widths,top=2.9)
    grid(d,s,headers,[["Review",21,5,26],["No review",14,60,74]],widths,top=2.9,left=6.95)
    d.text(s,"True positives: 20 → 21. False positives: 15 → 14. Total flags: 35.",M,6.05,11.8,.7,size=22,bold=True)
    d.notes(s,"The flagged case moves from the no-review row to the review row. True positives rise from 20 to 21; false positives fall from 15 to 14. The row totals become 26 and 74. The screen's 35 flags and both not-flagged counts are unchanged.")

def build():
    from decks._s28_tutorial import build_tutorial
    return build_tutorial()
