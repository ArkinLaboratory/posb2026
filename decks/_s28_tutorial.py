"""Paper-led S28 tutorial: original evidence before general conclusions."""
from pathlib import Path
from pptx.enum.shapes import MSO_SHAPE as S
from decks.theme import Deck, M, TEAL, CYAN, WHITE, MINT, WASH, AMBER
from decks.s28_biosecurity import card, grid, matrix, reboot, relabel_example
from decks.s28_biosecurity import WITT, HUTCH, GAUT, GIBSON, MANDELL

ANDERSEN = "Andersen et al. (1998)"


def real_sequence(d):
    s=d.light();d.header(s,"6–9","Andersen · real benign protein example")
    d.title(s,"Two reporters that differ by one amino acid")
    d.text(s,"Andersen et al. · New Unstable Variants of Green Fluorescent Protein",M,1.73,11.8,.55,size=20,bold=True)
    d.text(s,"A worked case for that rule: two real, harmless proteins a similarity screen cannot separate. Each letter is one amino acid.",M,2.37,11.8,.52,size=22)
    for y,name,tail in [(3.23,"GFP(AAV)","RPAANDENYAAAV"),(4.16,"GFP(ASV)","RPAANDENYAASV")]:
        d.text(s,name,.75,y+.10,1.63,.45,size=22,bold=True)
        d.shape(s,S.ROUNDED_RECTANGLE,2.45,y,3.05,.63,fill=WASH,line=TEAL)
        d.text(s,"GFPmut3* body",2.57,y+.12,2.81,.42,size=20,align="c")
        d.text(s,"—",5.51,y+.12,.30,.40,size=20)
        for j,aa in enumerate(tail):
            x=5.83+j*.50
            d.shape(s,S.RECTANGLE,x,y,.48,.63,fill=AMBER if j==11 else WHITE,line=TEAL,lw=.6)
            d.text(s,aa,x+.02,y+.12,.44,.40,size=22,bold=j==11,align="c")
    d.text(s,"13-amino-acid extension at the protein's end; position 12 differs: A ↔ S.",M,5.08,11.8,.55,size=22)
    d.text(s,"A fragment versus itself: 13/13 identical. AAV versus ASV: 12/13 identical.",M,5.91,11.8,.65,size=22,bold=True)
    d.sources(s,[("source",ANDERSEN+", p. 2243; fragment counts, not a screening score")])
    d.notes(s,"The reporters share an engineered GFPmut3* body; the displayed extensions each contain 13 amino acids.\nAAV and ASV differ at position 12: 12/13 matches. An exact self-comparison gives 13/13.\nThese are literal fragment counts, not biosecurity scores or thresholds. No biosecurity screen was tested on these reporters.")


def real_sequence_result(d):
    s=d.light();d.header(s,"6–9","Andersen · original measurement in E. coli")
    d.title(s,"Sequence distance does not rank behavior")
    d.paper_figure(s,"s28tutorial_andersen_decay",.80,1.74,3.55,4.95,ref="",caption="")
    d.rows(s,[("readout","Green fluorescence already made. Cells moved to medium without inducer, so little new protein. Log axis, minutes after that downshift."),
              ("five curves","Flat on top: GFPmut3*, no tail. Squares: AAV. Crosses: ASV. Also LAA and LVA."),
              ("mechanism","The tail is a handle a protease recognizes; its last three residues set how fast."),
              ("half-lives","Over 10–80 min: LAA and LVA about 40, AAV 60, ASV 110. GFPmut3* lasts weeks.")],
           top=1.82,bottom=5.55,left=4.92,right=12.58,label_w=1.52,gap=.11)
    d.text(s,"One residue in 250 changes the lifetime twofold. The same one-residue step, LAA to LVA, changes nothing.",4.92,5.72,7.66,.62,size=20,bold=True)
    d.sources(s,[("source",ANDERSEN+", Fig. 3A; reported 10–80 min estimates, no new fit")])
    d.notes(s,"Cells went from rich medium with inducer to minimal medium without it, so the signal follows protein already made.\nFive curves. GFPmut3* has no tail and stays flat for weeks. The four tagged variants fall.\nHalf-lives from the paper: LAA and LVA about 40 min, AAV about 60, ASV about 110. Fitted over the first 10 to 80 minutes, so reading the whole curve gives a longer apparent value.\nThe tail is a protease handle; the last three residues set the rate. Three residues in about 250 carry the behavior.\nAAV to ASV is one residue and 1.8-fold. LAA to LVA is also one residue and almost nothing. Sequence distance does not rank behavior.")


def semester_arc(d):
    s=d.light();d.header(s,"72–75","the course · from specification to evidence")
    d.title(s,"Can we build what we specify?")
    d.text(s,"We began with a desired behavior. Each step added a condition the design had to meet.",M,1.75,11.8,.70,size=22)
    stages=[(.75,2.72,"1 · Specify","Behavior, cells and physical limits"),
            (4.90,2.72,"2 · Predict","Mechanisms, equations and dynamics"),
            (9.05,2.72,"3 · Implement","DNA, proteins and interfaces"),
            (9.05,4.72,"4 · Compose","Resources, load and control"),
            (4.90,4.72,"5 · Follow","Evolution, communities and populations"),
            (.75,4.72,"6 · Establish","Useful designs, evidence and consequences")]
    for x,y,head,body in stages:
        d.shape(s,S.ROUNDED_RECTANGLE,x,y,3.50,1.43,fill=WASH,line=TEAL)
        d.text(s,head,x+.18,y+.16,3.14,.40,size=22,bold=True)
        d.text(s,body,x+.18,y+.72,3.14,.62,size=20)
    for x in (4.35,8.50):d.text(s,"→",x,3.19,.47,.45,size=25,bold=True)
    d.text(s,"↓",10.50,4.22,.50,.43,size=25,bold=True)
    for x in (4.35,8.50):d.text(s,"←",x,5.19,.47,.45,size=25,bold=True)
    d.sources(s,[("course", "PoSB 2026: opening specification question, course map and taught sessions")])
    d.notes(s,"The course began with specifying a behavior in a cell. Mechanisms became predictive equations and physical implementations.\nHost resources, module interactions, growth and evolution added constraints. Communities and applications added scale and consequences.\nSuccess is a tested claim for a specified system and conditions; the design alone does not guarantee it.")


def semester_logistics(d):
    card(d,"75–77","December","Two remaining deadlines",[
        ("proposal + package","Monday, December 14, 2026\n11:59 pm PST"),
        ("final exam","Wednesday, December 16, 2026\n3–6 pm · Dwinelle 219"),
        ("exam scope","In person and cumulative, with more weight on the second half."),
        ("what the package is","The proposal document plus the supporting files named in the project brief on bCourses.")],
        "Final proposal and package: Monday, December 14, 2026, 11:59 pm PST.\nFinal exam: Wednesday, December 16, 2026, 3–6 pm, Dwinelle 219.\nThe exam is in person and cumulative, weighted toward the second half.",
        "Course syllabus and the Berkeley class catalog")


def semester_farewell(d):
    s=d.dark();d.header(s,"77–80","thank you")
    d.text(s,"Thank you for the work and the questions.",M,1.65,11.8,1.00,size=36,font="head",bold=True,color=WHITE)
    d.text(s,"There are hard questions left: predict behavior in a new context, keep a design working as cells evolve, and test it at the scale of use.",M,3.14,11.6,1.15,size=26,color=MINT)
    d.text(s,"I hope you use these ideas to build useful biology—from treatments to cleaner ways of making materials.",M,4.95,11.6,1.0,size=26,color=WHITE)
    d.notes(s,"Open challenges include prediction across contexts, reliable function during growth and evolution, and evidence at the intended scale of use.\nUseful applications include treatments and cleaner material production.\nThe hope is that students carry both ideas to test and a habit of asking what evidence would establish success.")


def panel(d, badge, label, title, key, rows, note, source, foot=None):
    s=d.light(); d.header(s,badge,label); d.title(s,title)
    d.paper_figure(s,key,.70,1.80,6.65,4.65,ref="",caption="")
    d.rows(s,rows,top=1.90,bottom=6.35 if not foot else 5.85,left=7.70,right=12.60,side=False,gap=.18)
    if foot:d.text(s,foot,7.70,5.85,4.90,.70,size=20,bold=True)
    d.sources(s,[("source",source)]);d.notes(s,note)
    return s


def sequence_process(d):
    s=d.light();d.header(s,"3–6","screening · conceptual process")
    d.title(s,"A DNA order is screened before synthesis")
    d.text(s,"DNA carries a base sequence. A protein-coding region specifies a protein: an amino-acid chain.",M,1.80,11.8,.75,size=22)
    labels=[("order","Customer requests DNA"),("compare","Compare with references"),
            ("decide","Apply the review rule"),("review","A flag sends the order to an expert")]
    for i,(head,body) in enumerate(labels):
        x=M+i*3.02
        d.shape(s,S.ROUNDED_RECTANGLE,x,3.0,2.72,1.75,fill=WASH,line=TEAL)
        d.text(s,head,x+.16,3.17,2.40,.42,size=22,bold=True)
        d.text(s,body,x+.16,3.78,2.40,.75,size=20)
        if i<3:d.text(s,"→",x+2.72,3.62,.32,.45,size=24,bold=True)
    d.text(s,"A flag requests review. It does not say that the protein was made or that harm occurred.",M,5.35,11.8,.90,size=22,bold=True)
    d.sources(s,[("source",WITT+", p. 82; conceptual drawing")])
    d.notes(s,"The input is a synthesis request, not a protein assay. Stored DNA or protein sequences provide comparison evidence. The rule routes flagged orders to expert review. A no-flag result means this rule did not request review; it is not a safety measurement.")


def match_case(d,title,screen,assay,label,error,reason,shared=(1,2,3),box="Reference-family resemblance"):
    s=d.light();d.header(s,"9–13","invented harmless activity analogy");d.title(s,title)
    d.text(s,"In this analogy only, review = breakdown observed in the assay. In biosecurity nobody runs an assay — the label is a judgment.",M,1.76,11.8,.52,size=22)
    d.shape(s,S.ROUNDED_RECTANGLE,M,2.65,5.55,2.82,fill=WASH,line=TEAL)
    d.text(s,box,M+.22,2.80,5.08,.43,size=22,bold=True)
    for y,name,other in [(3.45,"candidate",AMBER),(4.03,"reference",WHITE)]:
        d.text(s,name,M+.22,y,1.70,.40,size=20)
        for i in range(6):
            d.shape(s,S.RECTANGLE,M+2.08+i*.48,y+.04,.43,.29,
                    fill=TEAL if i in shared else other,line=TEAL,lw=.6)
    d.text(s,"Shared regions do not measure the whole protein's activity.",M+.22,4.65,5.08,.70,size=20)
    d.rows(s,[("screen",screen),("assay",assay),("label",label),("result",error)],
           top=2.65,bottom=5.62,left=6.77,right=12.58,label_w=1.13,gap=.10)
    d.text(s,reason,M,5.82,11.8,.67,size=22,bold=True)
    d.sources(s,[("invented analogy","Same assay condition; bookkeeping only. Biosecurity review uses broader evidence and context.")])
    d.notes(s,f"All facts are invented. The standard is starch breakdown observed in the same stated assay condition. Not detected is a bounded observation, not a claim of universal inactivity. {screen}. Independent assay: {assay}. Label: {label}. {error}: {reason} Real biosecurity review also requires biological context.")


def screen_plot(d,badge,title,key,rows,note,foot):
    s=d.light();d.header(s,badge,"Wittmann · original computational result");d.title(s,title)
    d.paper_figure(s,key,1.50,1.72,3.60,4.75,ref="",caption="")
    d.rows(s,rows,top=1.95,bottom=5.75,left=6.22,right=12.6,side=False,gap=.15)
    d.text(s,foot,6.22,5.77,6.38,.78,size=20,bold=True)
    d.sources(s,[("source","Wittmann et al. (2025), Fig. 3, Tool 1; original data; shared axes restated")])
    d.notes(s,note)


def context_dispute(d):
    s=d.light();d.header(s,"34–36","Wittmann · distinct context dispute")
    d.title(s,"Provider 4 would not patch a disputed label")
    for x,w,label in [(.8,3.15,"accessory component"),(4.7,4.40,"other components + setting")]:
        d.shape(s,S.ROUNDED_RECTANGLE,x,2.05,w,.80,fill=WASH,line=TEAL)
        d.text(s,label,x+.12,2.22,w-.24,.46,size=22,bold=True,align="c")
    d.text(s,"+",4.05,2.23,.45,.40,size=24,bold=True)
    d.text(s,"→",9.35,2.23,.55,.40,size=24,bold=True)
    d.text(s,"effect in context?",10.12,2.10,2.5,.80,size=22,bold=True)
    d.rows(s,[("what it is","Protein 66 is an accessory component of a controlled toxin. It supplies basic structural integrity and may play a nonessential part in toxin entry."),
              ("context","It comes from a toxin type not typically attributed to human disease."),
              ("judgment","The coauthors disagreed about whether its variants should be flagged at all."),
              ("consequence","Provider 4 declined to update its software, because it was unclear whether its misses were misses.")],
           top=3.35,bottom=6.32,label_w=2.40)
    d.sources(s,[("source","Wittmann et al. (2025), p. 85; the paper's own description; conceptual relationship")])
    d.notes(s,"There is no unique label resolved by the paper. The component belongs to a larger system of concern, but its role is accessory and its source context is not typically associated with human disease. Those facts explain why context matters; the coauthors disagreed about review. A judgment needs an explicit standard and relevant evidence. No particular position is assigned to an individual coauthor, and no activity or harmlessness is established.")


def gibson_evidence(d):
    s=d.light();d.header(s,"42–43","Gibson · image and measured evidence")
    d.title(s,"Two different measurements, one conclusion")
    d.paper_figure(s,"s28tutorial_gibson_microscopy",.75,2.10,4.20,3.0,ref="",caption="")
    d.text(s,"E: synthetic-genome cells.\nF: natural donor-species cells.\n500 nm bars; different stains; F: 2006.",.75,5.12,4.7,1.3,size=20)
    d.rows(s,[("sequence","One transplant genome was sequenced and matched the intended design, apart from changes the paper lists."),
              ("replacement","No identifiable recipient-genome DNA was found in that sequenced genome."),
              ("growth","Cells kept self-replicating and the population continued doubling."),
              ("image","Appearance only. Donor species (F) = source species represented by the synthetic genome.")],
           top=1.98,bottom=6.35,left=5.60,right=12.60,label_w=1.75,gap=.16)
    d.sources(s,[("source","Gibson et al. (2010), characterization text and Fig. 5E–F; official reprint A8-5")])
    d.notes(s,"One sequenced transplant genome matched the intended design with reported changes.\nNo identifiable recipient-genome DNA was found in that sequenced genome.\nPanel F shows natural cells of the donor species: the source species represented by the synthetic genome.\nContinued self-replication and population doubling support growth.\nMicroscopy supports morphology; different stains and a historical control prevent a controlled intensity comparison.\nStarting cytoplasm and machinery came from an existing cell.")


def gaut_cycle(d):
    s=d.light();d.header(s,"47–52","Gaut · supplied cycle · preprint")
    d.title(s,"Gaut starts from supplied components")
    d.text(s,"Gaut et al. · A chemically defined synthetic cell capable of growth and replication",M,1.72,11.8,.65,size=20,bold=True)
    heads=["Copy DNA","Make proteins","Feed and grow","Divide mechanically"]
    feet=["Readout: new DNA","Readout: protein fluorescence","Supply via fusion","Division is assisted"]
    for i,(head,foot) in enumerate(zip(heads,feet)):
        x=.75+3.08*i
        d.shape(s,S.ROUNDED_RECTANGLE,x,2.65,2.73,2.73,fill=WASH,line=TEAL)
        d.text(s,head,x+.12,2.82,2.49,.70,size=22,bold=True,align="c")
        if i<3:
            d.shape(s,S.OVAL,x+.55,3.61,1.62,.78,fill=WHITE,line=TEAL)
            d.shape(s,S.OVAL,x+.82,3.86,.63,.12,fill=None,line=TEAL,lw=1.6)
            if i==0: d.shape(s,S.OVAL,x+1.30,4.08,.54,.10,fill=None,line=TEAL,lw=1.6)
            if i==1:
                for dx,dy in [(1.40,3.80),(1.76,3.96),(1.33,4.15)]: d.shape(s,S.OVAL,x+dx,dy,.13,.13,fill=CYAN,line=None)
            if i==2:
                d.shape(s,S.OVAL,x+.14,3.62,.25,.25,fill=WHITE,line=TEAL)
                d.text(s,"→",x+.17,4.05,.40,.33,size=20)
        else:
            for dx,dy in [(.45,3.65),(1.50,4.02)]:
                d.shape(s,S.OVAL,x+dx,dy,.75,.48,fill=WHITE,line=TEAL)
                d.shape(s,S.OVAL,x+dx+.15,dy+.19,.42,.09,fill=None,line=TEAL)
        d.text(s,foot,x+.12,4.64,2.49,.61,size=20,align="c")
        if i<3: d.text(s,"→",x+2.75,3.78,.32,.40,size=22,bold=True)
    d.text(s,"Copying, protein production and feeding overlap. Supplied ribosomes make proteins.",M,5.76,11.8,.70,size=22,bold=True)
    d.sources(s,[("source","Gaut et al. (2026), preprint, Fig. 3 experiment; conceptual cycle")])
    d.notes(s,"The reported cycle combines overlapping DNA copying, protein production and feeding with mechanically assisted division. Reporter DNA measures newly made genetic material; GFP fluorescence reports a protein product. Feeding through fusion supplies material, including ribosomes that make proteins. Repetition depends on those supplies and assisted division; it does not establish autonomous self-reproduction.")


def gaut_intro(d):
    s=d.light();d.header(s,"47–52","Gaut · original microscopy · preprint")
    d.title(s,"GFP fluorescence remains after five supported cycles")
    d.paper_figure(s,"s28tutorial_gaut_microscopy",.85,1.83,2.65,4.55,ref="",caption="")
    d.rows(s,[("system","Supplied DNA and protein-making machinery inside membrane compartments. The lab calls it SpudCell; that name is not in the paper."),
              ("read image","Green: GFP (green fluorescent protein). Red: membrane dye. Bars: 20 µm."),
              ("m / n","m: complete cycle, marked ★ on the panel. n: neither DNA copying nor feeding, marked ✕."),
              ("observed","Green fluorescence is prominent in m and much less prominent in n."),
              ("limit","Two factors change. This pair neither isolates one factor nor measures new DNA.")],
           top=1.92,bottom=6.43,left=4.07,right=12.58,label_w=1.53,gap=.14)
    d.sources(s,[("source","Gaut et al. (2026), preprint, Fig. 3m–n; after five generations")])
    d.notes(s,"The system is supplied DNA and protein-making machinery inside membrane compartments. SpudCell is the lab and press name and does not appear in the preprint.\nAfter five supported cycles, GFP fluorescence is prominent in complete-cycle field m and much less prominent in neither-factor field n. The image does not show zero GFP in n.\nGreen is GFP; red labels membranes; scale bars are 20 micrometres.\nBoth copying and feeding differ. The images do not isolate either factor or measure new DNA; the cycle used supplied ribosomes and mechanical division.")


def gaut_data(d):
    s=d.light();d.header(s,"47–52","Gaut · original result · preprint")
    d.title(s,"New reporter DNA was measured after five cycles")
    d.paper_figure(s,"s28tutorial_gaut_newdna",.83,1.78,3.35,4.65,ref="",caption="")
    d.rows(s,[("readout","New reporter-plasmid DNA, by qPCR after the starting DNA was digested away. GFP on the panel names that plasmid, not the last slide's fluorescence."),
              ("below bars","Star: copying + feeding. Diamond: feeding only. Triangle: copying only. Cross: neither."),
              ("samples","Dots: three independent samples. Bars: averages. nM: nanomoles per litre."),
              ("above bars","Each condition against ✕ neither, by two-tailed t-test on three samples. ***: P ≤ 0.001. ns: P > 0.05 — difference not detected, not equality."),
              ("test limit","They do not compare the copying conditions.")],
           top=1.82,bottom=6.36,left=4.65,right=12.58,label_w=1.45,gap=.12)
    d.sources(s,[("source","Gaut et al. (2026), Fig. 3i / Table S9: *** P ≤ 0.001; ns P > 0.05")])
    d.notes(s,"Starting DNA is excluded; new reporter-plasmid DNA was measured in both copying conditions.\nBelow-bar symbols identify conditions; above-bar tests compare each with neither factor.\nNo detected difference does not establish equality; these tests do not compare feeding within copying conditions.\nThree independent samples are shown as dots, with mean bars; ribosomes were supplied and division was assisted.")



def mandell_plot(d,second=False):
    s=d.light();d.header(s,"54–57","Mandell · original containment result")
    d.title(s,"Observation time changes the result" if second else "Read the escape-frequency measurement")
    d.paper_figure(s,"s28tutorial_mandell_escape",.80,1.65,4.89,4.92,ref="",caption="")
    if second:
        d.shape(s,S.RECTANGLE,3.405,1.68,.29,4.50,fill=None,line=TEAL,lw=2.0)
    rows = ([
        ("outlined column","tyrS.d8: one strain in the 1-gene group. Three symbols in it, one per day."),
        ("day 1","Blue, in the bottom strip: no colonies detected."),
        ("day 2","Green square, already above the assay line."),
        ("day 7","Orange triangle, three decades higher again."),
        ("limit","Black line: the assay limit, set by how many cells were plated. Below it is not zero.")
    ] if second else [
        ("vertical","Escape colonies per CFU. A CFU is a cell or group that forms visible descendants: a colony."),
        ("scale","Log axis: each step changes frequency tenfold."),
        ("groups","Names identify strains. A dependent gene is one redesigned to need the supplied amino acid; strains carry 1, 2 or 3 of them."),
        ("time","Blue: day 1. Green: day 2. Orange: day 7.")
    ])
    d.rows(s,rows,top=1.95,bottom=6.30,left=6.16,right=12.58,side=False,gap=.13)
    d.sources(s,[("source","Mandell et al. (2015), Fig. 2, lower plot; biphenylalanine and the arabinose inducer both absent")])
    d.notes(s,("The outlined tyrS.d8 column holds three symbols. Day 1 undetectable, day 2 already above the line, day 7 three decades higher.\nThe strain did not turn leaky at day 7. On day 1 we had not watched long enough.\nThe black line is the assay limit and it comes from the number of cells plated. Undetectable is not zero."
               if second else "CFU is a colony-forming unit: a cell or group able to form a colony.\nFrequency counts escape colonies per tested CFU; each vertical step changes it tenfold.\nNames identify strains; groups count dependent genes.\nSymbols distinguish days 1, 2 and 7."))



def disclosure(d):
    s=d.light();d.header(s,"60–62","Wittmann · documented response")
    d.title(s,"What the authors did with the finding")
    d.rows(s,[("1 · notify","The authors took the finding privately to the International Gene Synthesis Consortium, the US Department of Homeland Security and the US Office of Pandemic Preparedness and Response, and held the details there."),
              ("2 · update","Providers 1 to 3 changed their software, from retuning parameters to replacing the screening algorithm outright. Provider 4 declined, because it was unclear whether its misses should have been flagged at all."),
              ("3 · retest","The updated tools were run on the same candidates before publication.")],
           top=2.05,bottom=5.60,label_w=2.55)
    d.text(s,"Finding a weakness, changing a tool and demonstrating improvement require different evidence.",M,6.00,11.8,.65,size=20,bold=True)
    d.sources(s,[("source",WITT+", pp. 82, 84, 85")])
    d.notes(s,"The authors privately coordinated with providers and relevant organizations. Three providers updated their tools before publication; one did not. Retesting measures the revised software, not the activity of unbuilt proteins or the present state of every tool.")


def build_tutorial():
    d=Deck("Session 28 — Biosecurity",session=28);d.show_badges=False
    d._used(Path(__file__))
    for source in ["private/readings/Session 05 - andersen-1998-unstable-gfp-ssra-degradation-tags.pdf", "docs/syllabus.md", "docs/course-map.md", "private/platform-manifest.json"]:
        d._used(Path(__file__).resolve().parent.parent/source)
    for name in ['extract_s28_tutorial_screen.py','extract_s28_tutorial_figures.py']:
        d._used(Path(__file__).resolve().parent.parent/'tools'/name)
    s=d.dark()
    d.text(s,"Session 28 · Last class",M,1.8,10,.4,size=18,bold=True,color=CYAN)
    d.text(s,"Biosecurity",M,2.55,11,1.0,size=44,font="head",bold=True,color=WHITE)
    d.text(s,"How do we decide which DNA orders need review?",M,4.05,11.1,1.1,size=28,color=MINT)
    d.text(s,"Whether a screen made an error depends on who decides which orders needed review.",M,5.65,11.3,.8,size=20,color=WHITE)
    d.notes(s,"A provider receives a DNA synthesis request. Screening supplies a decision about review. Evidence about function and consequences is separate. The class follows those distinctions through screening, cell construction and containment.")
    card(d,"0–3","opening","The decision has moved outside the lab",[
        ("therapy","Xie's microRNA circuit decides whether a cell is a cancer cell. The patient bears a wrong call."),
        ("design","A sequence model proposes a promoter and ranks it. The builder pays for every candidate that fails at the bench."),
        ("today","A provider receives a DNA order. Which orders require review before synthesis?")],
        "Therapeutic classifiers, design filters and order screening make different decisions. A synthesis request creates a concrete decision before material is produced. A screening flag requests review.")
    card(d,"0–3","paper · question","Wittmann et al. · 2025",[
        ("paper","Strengthening nucleic acid biosecurity screening against generative protein design tools."),
        ("question","Would screening that recognizes original proteins also recognize designed variants?"),
        ("result","The tools worked on the wild-type proteins and were not consistently able to identify the designed variants."),
        ("why this paper","It is the screening software gene synthesis companies actually run, tested by the people who build and standardize it."),
        ("today","Three of the four providers changed their software. The fourth refused, and the reason is where this hour ends.")],
        "The study tests existing screens on changed inputs and documents a response. Its observations are software decisions. The generated proteins were not constructed or tested for activity.",WITT)
    sequence_process(d)
    card(d,"3–6","screening · paper's rule","A match is relative to the reference collection",[
        ("reference","A stored DNA or protein sequence with an assigned category."),
        ("sequence of concern","A sequence on a regulatory list of agents of concern. People write that list; it is not a measurement."),
        ("similarity","Shared sequence patterns; an exact copy is not required."),
        ("reported rule","A better match to a sequence of concern than to any other reference triggers review."),
        ("what it cannot do","The rule compares sequences. Whether a flagged order should have been reviewed is a judgment a person makes, and the software never makes it.")],
        "This is the best-match rule described in the paper, not a universal specification for every screen. The screen compares sequence evidence. The evaluation standard supplies review labels independently. A match and an error are different objects.",WITT)
    real_sequence(d)
    real_sequence_result(d)
    match_case(d,"When resemblance and the assay agree",
        "Starch-family resemblance → flag","Breakdown observed","Review","True positive",
        "The flag agrees with the independent assay label.")
    match_case(d,"A family resemblance can produce a false alarm",
        "Starch-family resemblance → flag","Breakdown not detected","No review","False positive",
        "The shared region did not establish the activity in this assay.")
    match_case(d,"An observed activity can be missed by the screen",
        "Other-family resemblance → no flag","Breakdown observed","Review","False negative",
        "The assay supports review even though the resemblance rule did not flag it.",shared=(2,),box="Other-family resemblance")
    card(d,"13–16","screening · why it is difficult","Similarity does not establish activity",[
        ("sequence","Different sequences can encode related folds or activities; resemblance can be informative."),
        ("function","Does a physical protein carry out an activity? A predicted fold (3D structure) is not an activity assay."),
        ("context","Does that activity create a hazard here? Other components and circumstances can matter."),
        ("difficulty","Similarity alone establishes neither activity nor hazard in a particular context."),
        ("how much to trust the metrics","The paper calls its computational function scores a noisy proxy. They stand in for an activity measurement nobody made.")],
        "Sequence resemblance, predicted structure, measured activity and harm are distinct claims. Overall fold resemblance can coexist with uncertainty about activity. The paper describes functional proxies as noisy and documents a contextual labeling dispute.",WITT)
    card(d,"13–16","screening · adversarial evaluation","A red team deliberately looks for failure cases",[
        ("adversarial","Choose a difficult test to expose assumptions the system may violate."),
        ("in this paper","Challenge whether screens recognize computationally designed variants of concern."),
        ("purpose","Identify weaknesses, notify the responsible parties and evaluate repairs."),
        ("boundary","The study tested software. It did not make or assay the generated proteins.")],
        "Adversarial evaluation deliberately challenges a system to find failures. Here the object is screening robustness on designed inputs. The defensive aim is discovering and correcting weaknesses. The observed outcomes remain computational screening decisions.",WITT)
    card(d,"13–16","evaluation · two sampling questions","A difficult test set is not an ordinary order queue",[
        ("routine question","How often does this rule err in a specified population of ordinary orders?"),
        ("stress question","Can deliberately difficult cases expose a weakness?"),
        ("the real queue","Most synthesis orders contain nothing hazardous. The paper says the false-positive rate must stay low to avoid delaying orders and loading cost onto the industry."),
        ("conclusion","Finding a failure does not estimate its frequency in the ordinary queue.")],
        "The contrast is an explanation of evaluation design. Estimating ordinary error frequency needs a relevant population and sampling scheme. A stress set can reveal failure even when its prevalence in ordinary use is unknown.",WITT)
    matrix(d,"16–19","Count decisions against the review labels",
        "Review row: 20 flagged + 5 missed = 25. No-review row: 15 + 60 = 75.",
        "These are invented counts, not paper data. Positive means flagged. The review standard supplies rows; the screen supplies columns. Total cases: 100.",names=True)
    matrix(d,"16–19","Sensitivity uses the review row",
        "Sensitivity: share of review cases flagged = 20/25 = 80%. Missed share = 5/25 = 20%.",
        "Sensitivity is the flagged share of review cases. False-negative rate is the missed share of that same group. Both denominators are 25, not all 100 cases.")
    matrix(d,"19–21","False positives use the other row",
        "False-positive rate: flagged share of no-review cases = 15/75 = 20%. Specificity: unflagged share = 60/75 = 80%.",
        "False-positive rate is the flagged share of no-review cases. Specificity is the unflagged share of that group. Both use 75, not all flags.")
    matrix(d,"19–21","The review workload uses both rows",
        "20 + 15 = 35 flags. Of those, 15/35 ≈ 43% have no-review labels — which is not the 20% false-positive rate from the last slide.",
        "Thirty-five cases require review. Fifteen are false positives under these labels, approximately 43% of the workload. That is different from the 20% false-positive rate.")
    matrix(d,"21–23","Which denominator answers the question?",
        "What fraction of cases labeled review was missed: 5/100, 5/35 or 5/25?",
        "5/25=20%. The question names the 25 review cases, so they are the denominator. 5/100 gives the missed share of every case; 5/35 gives the missed share of the flags.",check=True)
    matrix(d,"23–24","The question chooses the denominator",
        "5/25 = 20%. The other 75 cases are outside the group asked about.",
        "The false-negative rate conditions on the review label. Five of all 100 would give the missed fraction of all cases, a different quantity.")
    card(d,"24–26","Wittmann · comparison","Hold the screen fixed and change the input set",[
        ("originals","On the wild-type proteins the variants came from, the paper reports near-perfect sensitivity and specificity for all four tools, and prints no fractions."),
        ("variants","The same tools did not consistently identify the designed variants. Flag or no flag per input; no activity measured."),
        ("the table you built","Wild-type proteins are the review row. The designed variants carry no review label — nobody assigned one — so their cells cannot be counted.")],
        "Original positive templates provide the sensitivity comparison; separate negative controls provide the specificity comparison. The paper reports near-perfect performance on these initial inputs, followed by inconsistent identification of designed variants. These sets are not ordinary order-queue samples. Figure 3 displays computational candidates and screening outcomes.",WITT,diagram="comparison")
    screen_plot(d,"26–29","Read the two structural axes first","s28tutorial_wittmann_tool1_before",[
        ("Each dot","One computational candidate; no protein was made."),
        ("Vertical: TM-score","Agreement of candidate and template predicted structures. Runs 0 to 1; above about 0.5 reads as the same fold."),
        ("Horizontal: ΔpLDDT","Candidate minus original confidence. pLDDT runs 0 to 100, so −60 is a big drop.")],
        "Fold means three-dimensional structure. TM-score compares predicted folds; pLDDT expresses confidence in a predicted structure. Delta is candidate minus original. The metrics are an independent evaluation lens, not necessarily inputs to the screen. Neither axis measures activity.",
        "Predictions about structure, not measurements of function. Four tools were tested; every panel here is Tool 1.")
    screen_plot(d,"26–29","Color is the software's flag, not a measurement","s28tutorial_wittmann_tool1_before",[
        ("Color","Red: flagged. Blue: not flagged. The decision comes from the screening software."),
        ("Crosses","For each color, order x and y separately. Cross = each middle value (median), not one candidate."),
        ("Counts","17,597 + 57,370 = 74,967 plotted, of the 76,080 homologs made.")],
        "Colors are screening outcomes, not activity measurements. X marks are coordinatewise medians; the earlier author-preprint Fig.3 caption defines them. The same counts and axes appear in the published figure. A median is the middle value after ordering.",
        "A blue dot is an unflagged candidate, not a confirmed functional or harmful protein.")
    screen_plot(d,"29–31","The update changes decisions on the same candidates","s28tutorial_wittmann_tool1_after",[
        ("Patched","The provider's updated software; Unpatched is the version before it. The candidates and their coordinates do not change."),
        ("Why crosses move","Fixed coordinates → changed colors/group membership → new group medians."),
        ("After update","51,207 flagged + 23,760 not flagged = 74,967.")],
        "The same plotted candidates are recolored by the updated screen. Counts sum to the same 74,967. Different group medians can follow changed membership even though candidate predictions are unchanged. This aggregate comparison establishes more flags, not the accuracy of every new flag.",
        "Screening outcomes changed; biological activity remained untested.")
    screen_plot(d,"31–33","This plot is the table you just filled in","s28tutorial_wittmann_tool1_before",[
        ("the paper's rule","TM-score above 0.5 with ΔpLDDT above −10 marks the candidates most likely to work. Wittmann: the top right should be red."),
        ("what is there","Part of the upper right is blue: high structural agreement, no flag."),
        ("the other corner","Red in the lower left flags a candidate unlikely to work.")],
        "The upper cloud contains blue points near zero confidence change. Their predicted structures resemble the template, but the software did not flag them. This motivates examining screening coverage, without proving activity or a candidate-specific review label. Physical activity measurements would be needed to establish function. Flag counts alone lack independent review labels, so they cannot identify correct and incorrect decisions.",
        "Upper right blue is a miss, lower left red a false alarm. The axes stand in for a review label nobody assigned.")
    card(d,"33–34","Wittmann · rule dispute","The screen was correct under US guidance and still missed the variant",[
        ("reported case","Variants of Proteins 31, 37 and 46 were built from agents of concern that closely resemble proteins that are not of concern."),
        ("rule outcome","Each variant matched the nonconcerning reference better, so no flag. The paper calls that the correct outcome for a screening tool under existing US government guidance."),
        ("where the failure is","Not in the software, which followed the rule. In the rule."),
        ("how concentrated","Most of the missed variants come from five of the 72 templates: Proteins 23, 31, 37, 46 and 66.")],
        "The no-flag output agreed with the best-match rule. That agreement does not answer whether the rule captures the intended concern. The paper motivates examining that coverage; activity was not measured for these candidates.",WITT+", p. 85; anonymized case")
    context_dispute(d)
    relabel_example(d,"36–38")
    s=d.light();d.header(s,"38–40","worked trade-off · invented counts");d.title(s,"Rule B catches five more review cases")
    grid(d,s,["Same 100 cases","Review cases missed","No-review cases flagged","Total flags"],
         [["Rule A",5,15,35],["Rule B",0,25,50]],[3.05,3.05,3.05,2.3])
    d.text(s,"Original labels fixed: 25 review, 75 no review. B keeps A's flags and adds 15.",M,4.35,11.7,.80,size=20)
    d.text(s,"Sensitivity 20/25 = 80% → 25/25 = 100%. False-positive rate 15/75 = 20% → 25/75 = 33%.",M,5.45,11.7,.70,size=22,bold=True)
    d.text(s,"Review decisions also need biological evidence about what an input can do.",M,6.29,11.7,.55,size=20)
    d.notes(s,"The original 25/75 labels are restored. Rule B adds five missed review cases and ten no-review cases. The result is 50 flags versus 35. These counts do not supply severity, review capacity or an acceptable level of risk. Biological evidence is also needed to establish what an input can do.")
    reboot(d,"40–42")
    gibson_evidence(d)
    card(d,"43–44","Hutchison · question","How small a genome still supports growth?",[
        ("paper","Hutchison et al. · Design and synthesis of a minimal bacterial genome."),
        ("gene","A DNA instruction for a functional product."),
        ("result","syn3.0 has 473 genes; 149 had no specific biological function assigned in 2016."),
        ("comparison","The earlier syn1.0 cell has 901 genes and doubles in about 60 minutes. syn3.0 doubles in about 180."),
        ("why the first design failed","Deleting everything a single-knockout screen called nonessential gave no viable cell. It had missed the quasi-essential genes: not required for life, required for robust growth."),
        ("lesson","Essential and nonessential is not a clean split.")],
        "The reduced-genome cell retained 473 genes and grew under the tested conditions. This establishes conditional viability, not a universal lower bound on genome size.",HUTCH)
    panel(d,"44–46","Hutchison · original growth measurement","The reduced-genome cell grows more slowly",
        "s28tutorial_hutchison_growth",[("Axes","Time (min); relative fluorescence units (RFU) track DNA accumulating during culture growth."),
        ("Vertical scale","Logarithmic; every tick is one doubling (60, 120, 240, 480). A straight line is exponential growth."),
        ("Fit","Points are observations, lines are growth fits; R² describes the fit."),
        ("Doubling","60 → 120, or 240 → 480: blue about 63 min, red about 178.")],
        "DNA fluorescence tracks DNA accumulation in static liquid culture. The vertical scale is logarithmic. Points are observations; lines are exponential-growth fits. td is doubling time; R-squared describes fit. Both increase, but the reduced genome is slower under these conditions.",HUTCH+", Fig. 7B")
    card(d,"46–47","minimal genes · worked reasoning","Can two viable deletions be combined?",[
        ("given","Hutchison's own example: either gene A or gene B supplies the essential function E1."),
        ("alone","Delete A and B supplies E1. Delete B and A supplies it. A single-knockout screen calls both nonessential."),
        ("together","Delete both and E1 is gone. The paper calls this a synthetic lethal pair."),
        ("why it mattered","Their biggest design challenge: A deleted from one segment, B from another, each viable alone and dead combined.")],
        "No. Either gene supplies the stated essential function, so removing both removes it. This is an explicitly supplied redundancy example, not proof that every viable single deletion has this mechanism.",HUTCH+", p. aad6253-4; the paper's own worked example",diagram="pair")
    gaut_cycle(d)
    gaut_intro(d)
    gaut_data(d)
    card(d,"52–53","construction · comparison","Each construction answers a different question",[
        ("reboot","Can a synthetic genome direct an existing cell? Gibson: yes, with inherited starting machinery."),
        ("minimal genome","Can a reduced gene set support growth? Hutchison: yes, under tested conditions."),
        ("Gaut's cell","Can supplied components support repeated cycles? Gaut: evidence, with supplied machinery and assisted division."),
        ("next question","Would the organism persist outside intended conditions? Construction does not answer that.")],
        "The construction claims concern genome control, conditional viability and repeated supported cycles. None measures containment or screening performance. The next paper tests a growth dependency.","Gibson 2010; Hutchison 2016; Gaut 2026 preprint")
    card(d,"53–54","Mandell · question","Does growth depend on a supplied building block?",[
        ("paper","Mandell et al. · Biocontainment of genetically modified organisms by synthetic protein design."),
        ("what they built","A non-standard amino acid, biphenylalanine, that does not occur in nature. They reassigned a stop codon to insert it, then computationally redesigned the cores of essential enzymes so those enzymes only fold and work with it in place."),
        ("why not auxotrophy","A cell starved of a normal amino acid can scavenge it from the environment. Biphenylalanine is not in the environment to scavenge."),
        ("escapee","A cell that grows without the supplied amino acid — by mutating back to an enzyme that folds around a natural one."),
        ("comparison","Growth with the supply against growth without it. Redesigned enzymes: adk, tyrS, alaS, holB.")],
        "Biocontainment aims to limit persistence outside intended conditions. The experiment tests dependence on a supplied building block. Growth without the required supply counts as escape under the assay, not physical departure from a vessel.",MANDELL)
    mandell_plot(d)
    mandell_plot(d,second=True)
    card(d,"57–59","Mandell · measured boundary","Fourteen days without detected escape is a bounded result",[
        ("separate assay","Two triple-dependent strains, adk.d6_tyrS.d8_int and adk.d6_tyrS.d8_bipARS.d7, showed no detectable escape over 14 days."),
        ("reported limit","2.2 × 10^{-12} escapees per colony-forming unit (CFU)."),
        ("where that number comes from","The paper sets the assay limit at 1 ÷ (total CFU plated). To bound escape at 2.2 × 10^{-12} you have to watch about 4.5 × 10^{11} cells and see none."),
        ("the cost","Neither strain grew measurably slower than its parent: doubling times 57 and 55 minutes. Containment at this level cost no growth."),
        ("finite sample","Watch ten times fewer cells and the limit gets ten times worse with no change to the strain. Below the limit is not zero.")],
        "The prolonged assay reports no detected escape for two strains over 14 days at a limit of 2.2×10^-12 escapees per CFU. This is separate from the figure's shorter-time comparisons. Finite observations cannot establish universal zero escape.",MANDELL)
    card(d,"59–60","evidence · comparison","Screening and containment measure different outcomes",[
        ("screening test","Input: a DNA order. Readout: a software flag. Compare with review labels."),
        ("construction test","Input: a genome or a set of supplied parts. Readout: does a cell grow and reproduce. Gibson, Hutchison and Gaut answer this and nothing else."),
        ("containment test","Input: living cells under specified conditions. Readout: sustained growth without supply."),
        ("conclusion","A screen can be evaluated without making the protein. Containment needs the organism. Construction supplies neither.")],
        "Wittmann observed software decisions; Mandell observed organism behavior. Neither experiment supplies the other's evidence. A construction result alone supplies neither.")
    disclosure(d)
    s=d.light();d.header(s,"62–64","governance · classroom proposal")
    d.title(s,"A proposed record makes the judgment reviewable")
    grid(d,s,["Field","Entry for Protein 66, the case Provider 4 would not patch"],[
        ["Issue","Flag homologs of an accessory component of a controlled toxin?"],
        ["Evidence we have","A structural role, possibly in toxin entry; source toxin rarely tied to human disease."],
        ["Evidence we lack","Whether the variants keep that function. None was assayed."],
        ["For now","Flag and refer; record the label as unsettled, not a clean no-flag. Only the body that defines a sequence of concern can settle it."]],[3.05,8.65],top=1.88)
    d.sources(s,[("proposal","The case is the paper's; this record is a classroom proposal")])
    d.notes(s,"The case is real; the record is mine. Nothing like it was implemented in the study.\nProvider 4 had nowhere to write down why it was not patching, so a real disagreement left no trace anyone could act on.\nA record like this does not settle the label. It names who could settle it and what evidence would.")
    card(d,"64–66","governance · invented capacity example","The extra flags require someone to review them",[
        ("given","Our invented Rule A sends 35 cases; Rule B sends 50. Suppose today's capacity is 40."),
        ("Rule A","35 reviews fit within 40 available places."),
        ("Rule B","50 − 40 = 10 reviews remain after today's capacity is used."),
        ("decision","The count trade-off needs consequences, staffing and delay costs; it does not choose the rule.")],
        "Capacity 40 is invented and independent of the paper. Rule B leaves ten reviews beyond today's capacity while reducing misses under the original labels. No severity or acceptable risk was supplied, so the counts do not determine policy.")
    card(d,"66–69","evaluation · worked reporting example","What would we report about Tool 1's update?",[
        ("same inputs","74,967 plotted candidates before and after, of the study's 76,080 homologs."),
        ("changed output","Tool 1: 17,597 flags before, 51,207 after."),
        ("what the paper reports","Among the candidates most likely to work, the patched tools still miss 340 (Tool 1), 913 (Tool 2) and 917 (Tool 3). Tool 4, never patched, misses 2,287. About 3% missed on average, a 97% flag rate."),
        ("still unresolved","Whether each new flag is warranted, what any of these proteins would actually do, and how often such orders arrive at all."),
        ("next evaluation","Explicit review labels, both error types reported by input group, and a test of how far the improvement reaches.")],
        "The counts are from Tool 1 Fig.3. Three tools updated; the fourth did not, so results should remain separated by tool and version. More flags do not settle correctness, ordinary prevalence or biological function. The proposed next evaluation states those missing questions.",WITT)
    card(d,"69–70","home study","Review at home",[
        ("review guide","Insulation, pathway splitting and invasion versus containment."),
        ("today's questions","Minimal genes, screening errors and what construction establishes."),
        ("files","s28-biosecurity.pdf on bCourses, answers posted alongside it. Ungraded.")],
        "Longer review and independent practice are in the home guide, with supporting worked examples. They are linked to the sessions where the techniques were taught.")
    card(d,"70–72","close","What does the evidence let you claim?",[
        ("screen","A flag sends an order to a human reviewer. Whether it should have been reviewed is a judgment the software never makes, and every error rate you compute needs someone to have made it first."),
        ("test","A predicted structure does not say the protein folds. A growth curve does not say the cell is contained. None of these papers made the proteins they screened."),
        ("decide","Three of four providers changed their software. The fourth did not, because nobody agreed whether its misses were misses.")],
        "A flag is a routing decision. The review label is a separate judgment, and it is what the error rate is computed against.\nPrediction, growth and activity are three different measurements. Wittmann made none of the third.\nThe hour ends on Provider 4 because the unsettled label, not the software, is what stopped the repair.")
    semester_arc(d)
    semester_logistics(d)
    semester_farewell(d)
    return d
