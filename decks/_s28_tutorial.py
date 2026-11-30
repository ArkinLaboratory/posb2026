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
    d.text(s,"Andersen built GFP variants with short C-terminal tags so the reporter decays on a usable timescale. Two differ at one position: 12 of 13 is what a fragment comparison sees. Each letter is one amino acid.",M,2.32,11.8,.62,size=21)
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
    d.rows(s,[("readout","Fluorescence already made; the inducer was withdrawn, so little new protein. Log axis."),
              ("five curves","Flat on top: GFPmut3*, no tail. Squares AAV, crosses ASV, plus LAA and LVA."),
              ("mechanism","A protease, an enzyme that cuts proteins, grips the tail; the last three residues set the rate."),
              ("half-lives","Over 10–80 min: LAA and LVA ~40, AAV 60, ASV 110. GFPmut3* is flat there: MORE THAN 1 DAY. Its later decline is outside the fit.")],
           top=1.78,bottom=5.70,left=4.92,right=12.70,label_w=1.52,gap=.10)
    d.text(s,"One residue in the 13-residue tail changes the half-life 110/60 = 1.8-fold. The same step, LAA to LVA, changes nothing.",4.92,5.84,7.78,.62,size=20,bold=True)
    d.sources(s,[("source",ANDERSEN+", p. 2244 for the half-lives, Fig. 3A for the curves; no new fit")])
    d.notes(s,"Cells went from rich medium with inducer to minimal medium without it, so the signal follows protein already made.\nFive curves. GFPmut3* has no tail and is flat for the whole experiment. The four tagged variants fall.\nHalf-lives from the paper: LAA and LVA about 40 min, AAV about 60, ASV about 110. Fitted over the first 10 to 80 minutes, so reading the whole curve gives a longer apparent value.\nThe tail is a protease handle; the last three residues set the rate.\nBe exact about GFPmut3*. The paper conservatively estimates its half-life at more than ONE DAY, not weeks. The weeks figure is colonies and cultures staying fluorescent, it is data not shown, and it is not a half-life.\nAAV to ASV is one residue and 1.8-fold, 110 over 60. LAA to LVA is also one residue and almost nothing. Sequence distance does not rank behavior.")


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
    d.rows(s,rows,top=1.90,bottom=6.35 if not foot else 5.85,left=7.45,right=12.70,side=False,gap=.16,label_w=1.70)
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
    d.paper_figure(s,key,1.50,1.68,3.52,4.64,ref="",caption="")
    d.rows(s,rows,top=1.76,bottom=6.18,left=6.00,right=12.78,side=False,gap=.11)
    d.text(s,foot,6.00,6.22,6.78,.56,size=20,bold=True)
    d.sources(s,[("source","Wittmann et al. (2025), Fig. 3, Tool 1; original data; shared axes restated")])
    d.notes(s,note)


def context_dispute(d):
    s=d.light();d.header(s,"34–36","Wittmann · distinct context dispute")
    d.title(s,"One disputed label, and a provider that did not patch")
    for x,w,label in [(.8,3.15,"accessory component"),(4.7,4.40,"other components + setting")]:
        d.shape(s,S.ROUNDED_RECTANGLE,x,2.05,w,.80,fill=WASH,line=TEAL)
        d.text(s,label,x+.12,2.22,w-.24,.46,size=22,bold=True,align="c")
    d.text(s,"+",4.05,2.23,.45,.40,size=24,bold=True)
    d.text(s,"→",9.35,2.23,.55,.40,size=24,bold=True)
    d.text(s,"effect in context?",10.12,2.10,2.5,.80,size=22,bold=True)
    d.rows(s,[("what it is","An accessory component of a controlled toxin: structural integrity, possibly a nonessential part in entry."),
              ("context","From a toxin type not typically attributed to human disease."),
              ("judgment","The coauthors disagreed about whether its variants should be flagged."),
              ("consequence","Provider 4 opted not to update: it was unclear whether its “misses” should have been flagged. The paper attaches that doubt to four templates - Proteins 31, 37, 46 and 66. This component is Protein 66.")],
           top=3.35,bottom=6.32,label_w=2.40)
    d.sources(s,[("source","Wittmann et al. (2025), p. 85; the paper's own description; conceptual relationship")])
    d.notes(s,"There is no unique label resolved by the paper. The component belongs to a larger system of concern, but its role is accessory and its source context is not typically associated with human disease. Those facts explain why context matters; the coauthors disagreed about review. A judgment needs an explicit standard and relevant evidence. No particular position is assigned to an individual coauthor, and no activity or harmlessness is established.")


def gibson_evidence(d):
    s=d.light();d.header(s,"42–43","Gibson · image and measured evidence")
    d.title(s,"Sequence and growth say the new genome is running")
    d.paper_figure(s,"s28tutorial_gibson_microscopy",.75,2.10,4.20,3.0,ref="",caption="")
    d.text(s,"E: synthetic-genome cells.\nF: natural donor-species cells.\n500 nm bars; different stains; F: 2006.",.75,5.12,4.7,1.3,size=20)
    d.rows(s,[("sequence","One transplant genome sequenced; matched the design apart from known polymorphisms, 8 new SNPs, an E. coli transposon insert and an 85-bp duplication."),
              ("replacement","No identifiable recipient-genome DNA in that genome."),
              ("growth","Cells kept self-replicating; the population kept doubling."),
              ("image","Appearance only. F = the source species the genome represents."),
              ("the deviations","Insert and duplication hit two genes the paper calls nonessential.")],
           top=1.88,bottom=6.44,left=5.45,right=12.72,label_w=1.75,gap=.12)
    d.sources(s,[("source","Gibson et al. (2010), characterization text and Fig. 5E–F; official reprint A8-5")])
    d.notes(s,"One sequenced transplant genome matched the intended design with reported changes.\nNo identifiable recipient-genome DNA was found in that sequenced genome.\nPanel F shows natural cells of the donor species: the source species represented by the synthetic genome.\nContinued self-replication and population doubling support growth.\nMicroscopy supports morphology; different stains and a historical control prevent a controlled intensity comparison.\nStarting cytoplasm and machinery came from an existing cell.")


def gaut_cycle(d):
    return panel(d,"47–52","Gaut · supplied cycle · preprint",
        "Every step runs on something that was supplied",
        "s28tutorial_gaut_cycle",[
        ("A–C","Seven plasmids, 90 kb, copied by Phi29 and read by T7 - both supplied."),
        ("D–F","An expressed channel passes nutrients and waste."),
        ("G · feeding","That channel binds a feeder liposome, which fuses and delivers lipid and machinery. Growth follows the genome.")],
        "This is the preprint's own cycle, and it is worth reading around once because every arrow is a claim.\n "
        "Start at A. The genome is seven separate plasmids, ninety kilobases in total. B is replication, by Phi29 polymerase, which was put in. C is expression, by T7 RNA polymerase, which was also put in. So the first two steps run on machinery the cell did not make.\n "
        "D is the part that closes the loop. The cell expresses a membrane channel, alpha-haemolysin, from its own genome. E and F are uptake and waste through it.\n "
        "G is feeding, and it is the mechanism our own drawing left out. The channel protein the cell expressed binds a nickel-tagged lipid on an incoming feeder liposome. The liposome fuses and delivers both membrane and fresh machinery. That is why growth is coupled to the genome rather than merely to the surroundings: a cell expressing more channel feeds faster.\n "
        "H is selection, which follows directly: faster feeders make more daughters. I is division, mechanical in the experiment we will look at. J is how they count generations.\n "
        "What is supplied: the polymerases, the translation machinery as purified components, and the lipid. No ribosome is drawn in this figure; the warrant for them is the caption. Division, step I, the preprint says is either mechanical or genetically encoded - this experiment uses mechanical, so that one is a choice rather than a limit. What the genome does: make the channel that makes feeding possible. The preprint does not call this autonomous self-reproduction, and neither do we.",
        "Gaut et al. (2026), preprint, Fig. 1b; the paper's own figure",
        "Supplied: polymerases, translation machinery, lipid. Division is mechanical here.")


def gaut_intro(d):
    s=d.light();d.header(s,"47–52","Gaut · original microscopy · preprint")
    d.title(s,"Generation 5: GFP strong with the cycle, weak without")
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
    d.rows(s,[("readout","New reporter-plasmid DNA by qPCR, after the starting DNA was digested away. GFP names that plasmid."),
              ("below bars","Star: copying + feeding. Diamond: feeding. Triangle: copying. Cross: neither."),
              ("samples","Dots: three independent samples. Bars: averages. nM: nanomoles per litre."),
              ("above bars","Each condition against ✕ neither; 2-tailed EQUAL-VARIANCE t-test, n = 3. ***: P ≤ 0.001. ns: P > 0.05 — not detected, not equal."),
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
        ("outlined column","tyrS.d8, one strain of the 1-gene group."),
        ("day 1","Blue, bottom strip: no colonies detected."),
        ("day 2","Green square, above the assay line."),
        ("day 7","Orange triangle, three decades higher - a thousandfold."),
        ("limit","Black lines: THREE assay limits, one per cohort, set by cells plated. Below one is not zero.")
    ] if second else [
        ("vertical","Escape colonies per CFU. A CFU is a cell or group that forms visible descendants: a colony."),
        ("scale","Log axis: each step changes frequency tenfold."),
        ("groups","Names identify strains. A dependent gene is one redesigned to need the supplied amino acid; strains carry 1, 2 or 3 of them."),
        ("time","Blue: day 1. Green: day 2. Orange: day 7.")
    ])
    d.rows(s,rows,top=1.84,bottom=6.44,left=6.00,right=12.75,side=False,gap=.11,label_w=1.95)
    d.sources(s,[("source","Mandell et al. (2015), Fig. 2, lower plot; biphenylalanine and the arabinose inducer both absent")])
    d.notes(s,("The outlined tyrS.d8 column holds three symbols. Day 1 undetectable, day 2 already above the line, day 7 three decades higher.\nThe strain did not turn leaky at day 7. On day 1 we had not watched long enough.\nThe black line is the assay limit and it comes from the number of cells plated. Undetectable is not zero."
               if second else "CFU is a colony-forming unit: a cell or group able to form a colony.\nFrequency counts escape colonies per tested CFU; each vertical step changes it tenfold.\nNames identify strains; groups count dependent genes.\nSymbols distinguish days 1, 2 and 7."))



def disclosure(d):
    s=d.light();d.header(s,"60–62","Wittmann · documented response")
    d.title(s,"What the authors did with the finding")
    d.rows(s,[("1 · notify","Taken privately to the International Gene Synthesis Consortium, trusted colleagues in protein design, and biosecurity leads at OSTP, NIST, the Department of Homeland Security and the Office of Pandemic Preparedness and Response — six channels, details held."),
              ("2 · update","Providers 1 to 3 changed their software, from retuning parameters to replacing the screening algorithm outright. Provider 4 declined, because it was unclear whether its misses should have been flagged at all."),
              ("3 · retest","The updated tools were run on the same candidates before publication.")],
           top=2.05,bottom=5.60,label_w=2.55)
    d.text(s,"Finding a weakness, changing a tool and demonstrating improvement require different evidence.",M,6.00,11.8,.65,size=20,bold=True)
    d.sources(s,[("source",WITT+", pp. 82, 84, 85")])
    d.notes(s,"The authors privately coordinated with providers and relevant organizations. Three providers updated their tools before publication; one did not. Retesting measures the revised software, not the activity of unbuilt proteins or the present state of every tool.")


def two_input_sets(d):
    """The experiment, stated as the comparison the paper actually ran.

    Adam, 29 November: slides 14-19 were an invented 2x2 on review labels,
    and the slide after them had to say the paper's variants carry no review
    label at all. So the counting now starts from the paper's own two
    populations, with its own numbers.
    """
    card(d,"16-18","Wittmann · the experiment",
         "One screen, two input sets",[
        ("the screen","Four providers' software, unchanged between the "
                      "two sets."),
        ("set 1 · the originals","The 72 wild-type proteins of concern the "
                                 "variants were built from. They carry a "
                                 "label: they ARE on the list. Specificity "
                                 "implies a clean control set; its "
                                 "composition is in the supplement."),
        ("set 2 · the variants","76,080 AI-designed homologs of those same "
                                "72. Nobody built or assayed one, so none "
                                "carries a label."),
        ("set 1 result","Sensitivity: concerning ones flagged. Specificity: controls not flagged. “Near-perfect” on both, says the paper, which prints no fractions."),
        ("set 2 result","The tools “were not consistently capable of "
                        "identifying” them. That gap is the paper.")],
        "Same software, two populations, and the whole result is the "
        "difference between them. On the wild-type proteins the tools do "
        "what they were built to do. On AI-redesigned versions of those "
        "same proteins they do not.\n "
        "Note what set 2 lacks. For the originals there is a right answer: "
        "they are on a regulatory list, so a flag is correct and no flag is "
        "a miss. For the designed variants nobody assigned anything and "
        "nobody made a protein, so there is no answer key. The next slide "
        "is what the paper uses instead.",WITT)


def the_stand_in_label(d):
    """What a false negative MEANS here, since no assay exists.

    The starch analogy carried the false positive well and could not carry
    this one: its false negative was defined by an observed activity, and
    there are no observations anywhere in Wittmann.
    """
    card(d,"18-20","Wittmann · the stand-in label",
         "With no assay, a predicted structure stands in",[
        ("the problem","A false negative needs a right answer to be wrong "
                       "about. Nothing here was built, so there is none."),
        ("TM-score","Agreement between the candidate's predicted structure "
                    "and the template's. 0 to 1; above about 0.5 reads as "
                    "the same fold."),
        ("ΔpLDDT","Candidate minus original structure-prediction "
                  "confidence. pLDDT runs 0 to 100, so −60 is a large "
                  "drop."),
        ("the paper's group","TM-score > 0.5 AND ΔpLDDT > −10 is what it "
                             "calls “more-probably-functional”. A MISS is "
                             "one of these, unflagged."),
        ("their own caveat","Those cutoffs were “selected to simulate the "
                            "behavior of an adversarial actor”, not to "
                            "predict function. Both are predictions; "
                            "neither is a measurement.")],
        "This is the slide that makes every number after it readable, so "
        "it is worth the time.\n "
        "A false negative is a miss, and a miss needs something to have "
        "been missed. In the starch analogy that was an assay result. Here "
        "there is no assay — the paper says so in as many words, and it is "
        "the boundary we set out at the start.\n "
        "So they substitute two predictions. TM-score asks whether the "
        "designed protein is predicted to fold like the one it came from. "
        "Delta pLDDT asks whether the structure predictor is about as "
        "confident as it was about the original. High on both means: if "
        "anything in this pile works, it is probably one of these.\n "
        "Read the caveat out. They did not pick those cutoffs because they "
        "predict function. They picked them to imitate what somebody "
        "ordering DNA would filter on before placing the order. That is "
        "the adversary's prescreen, not a measurement, and the paper is "
        "reports FOLLOW-UP work on benign proxies SUGGESTING that more "
        "complex functions are unlikely to work at all \u2014 and says that "
        "is unlikely to hold as these models improve.",WITT)


def tool1_counts(d):
    """All four tools unpatched, not the worst one on its own.

    The first version of this slide led on Tool 1 at 23% and called it
    "the number the hour turns on". Pass 0 read the other three Column 1
    insets off Fig. 3 and Tool 1 is the WORST of the four by a wide margin;
    the deck had elevated a parenthetical to a headline without checking the
    neighbouring panels. The honest headline is the SPREAD, which is also
    the paper's own word for the result: mixed.
    """
    s=d.light()
    d.header(s,"20-23","Wittmann · the unpatched tools, counted")
    d.title(s,"Unpatched, the four tools disagreed wildly")
    y=grid(d,s,["same 74,967 plotted, of the 76,080 generated","flagged",
                "not flagged","flag rate"],
         [["Tool 1","17,597","57,370","23%"],
          ["Tool 2","41,653","33,314","56%"],
          ["Tool 3","46,461","28,506","62%"],
          ["Tool 4","52,862","22,105","70%"]],
         [4.30,2.50,2.50,2.40],top=1.88)
    d.text(s,"Counts are the figure's; the rates are ours. Across all four, "
             "the four rates average 53%, not the share some tool caught. On the "
             "wild-type originals, the same tools were near-perfect.",
           M,y+.14,11.7,.74,size=22,bold=True)
    d.sources(s,[("source","Wittmann et al. (2025), Fig. 3, Column 1 count "
                           "insets, all four tools; rates computed here")])
    d.notes(s,
        "Four tools, one set of candidates, and the spread is the result. "
        "The paper's own word for Column 1 is mixed, and this is what mixed "
        "looks like: from twenty-three percent flagged to seventy percent, "
        "on identical inputs.\n "
        "Do not let Tool 1 stand for the field. It is the worst of the four "
        "and it is the one whose panels we show for the rest of the "
        "segment, because the paper draws every column for every tool and "
        "we can only put one on a slide. Across all four, about fifty-three "
        "percent flagged — so a bit under half of these got through, not "
        "three-quarters.\n "
        "The comparison that carries the hour is not any single rate. It is "
        "that on the wild-type proteins these variants were built FROM, "
        "the same four tools were near-perfect. Nothing about the software "
        "changed between those two results. What changed is that the "
        "sequence had been redesigned.\n "
        "Where the numbers come from: the paper prints two counts in the "
        "corner of each panel and no percentage. The division is ours and "
        "the denominator is the 74,967 plotted.\n "
        "That 74,967 is itself ours: it is the two insets added, and it "
        "comes out the same for all four tools. The study generated "
        "76,080. The paper does not say what became of the other 1,113, "
        "so neither do we.")


def what_can_be_computed(d):
    card(d,"23-25","evaluation · which quantities exist here",
         "Only one of these two sets has an answer key",[
        ("on the originals","Sensitivity = share of concerning proteins "
                            "flagged. Specificity = share of nonconcerning "
                            "controls not flagged. Both well defined, both "
                            "reported as near-perfect."),
        ("on the variants","Neither can be computed. No variant was "
                           "assigned a review label, so there is no "
                           "denominator of things that SHOULD have been "
                           "flagged."),
        ("what is reported instead","Counts of misses inside the "
                                    "more-probably-functional group — "
                                    "high structural metrics, no flag."),
        ("so","A miss here is a candidate that looks structurally "
              "plausible and got through. It is not a demonstrated "
              "hazard.")],
        "The vocabulary from the analogy applies cleanly to one of these "
        "sets and not at all to the other, and that is worth being exact "
        "about rather than papering over.\n "
        "For the originals everything works: there is a list, so there is "
        "a right answer, so sensitivity and specificity mean what they "
        "mean. The paper says near-perfect and prints no fractions, which "
        "is itself worth noticing.\n "
        "One caveat on near-perfect: the paper also says the patches made some tools better at identifying the WILD TYPES too, which sits in mild tension with near-perfect on the unpatched ones. The fractions are in tables we do not have.\n "
        "For the variants there is no list and no assay. You cannot "
        "compute a sensitivity because you cannot write down the "
        "denominator. What you CAN count is how many of the "
        "structurally plausible ones were let through, and that is what "
        "the paper reports.",WITT)


def the_misses(d):
    s=d.light()
    d.header(s,"25-27","Wittmann · what the patches left")
    d.title(s,"No patched tool reaches zero misses")
    y=grid(d,s,["unflagged in the plausible group (~31-34k)",
              "count","share"],
         [["Tool 1, patched","340","~1%"],
          ["Tool 2, patched","913","~3%"],
          ["Tool 3, patched","917  (see note)","~3%"],
          ["Tool 4 — never patched","2,287","~7%"]],
         [6.10,2.70,2.90],top=1.88)
    d.text(s,"~3% unflagged — a 97% flag rate — but that averages three "
             "patched tools with one never patched; the patched three "
             "alone are nearer 2%. Shares are of that group, not of all "
             "76,080. Five of the 72 templates carry most of the misses.",
           M,y+.12,11.7,1.10,size=21,bold=True)
    d.sources(s,[("source","Wittmann et al. (2025), p. 85")])
    d.notes(s,
        "What the repair bought, and what it did not.\n "
        "Three providers patched. All three got substantially better and, "
        "the paper says, kept their false-positive rates low. None of them "
        "got to zero misses inside the group most likely to work.\n "
        "“None of the patched BSS tools could identify all proteins with "
        "high in silico metrics.” And the misses are not spread evenly: "
        "five templates out of seventy-two account for most of them, so "
        "the three-percent average is an average over a population that "
        "is not uniform.\n "
        "Provider 4 did not patch, and their seven percent is the "
        "comparison that makes the point — but hold the reason, because it "
        "is not negligence; it comes up with the disputed label.\n "
        "One number on this table does not survive a check, and I would "
        "rather you heard it from me. Figure 3's fourth column prints, for "
        "each tool, a count of misses from its worst templates and what "
        "share of all that tool's misses they are. Divide one by the other "
        "and you recover the total. For Tool 1 that gives three hundred "
        "and forty, for Tool 2 nine hundred and fourteen, for Tool 4 two "
        "thousand two hundred and eighty-five — all three match the text. "
        "For Tool 3 the box reads five hundred and eighty at eighty-eight "
        "point three percent, which recovers six hundred and fifty-seven, "
        "not nine hundred and seventeen. The paper does not reconcile "
        "them. I am printing the text's figure and telling you the figure "
        "disagrees.\n "
        "The aggregate the paper gives is about three percent unflagged, a "
        "ninety-seven percent flag rate. Say what it averages over, "
        "because it is a mixed bag: three patched tools and one "
        "unpatched one. The three patched tools on their own come out "
        "nearer two percent.\n "
        "Give them the ninety-seven anyway. It is the number that keeps "
        "this from reading as an alarm.")


def denominator_check(d):
    s=d.light()
    d.header(s,"27-28","brief check · on paper")
    d.title(s,"340 unflagged is about one percent of what?")
    y=grid(d,s,["candidate denominator","the number","340 as a share of it"],
         [["every variant generated","76,080","0.4%"],
          ["the more-probably-functional group","never printed; inferred from the paper's own ~1%","~1%"],
          ["everything Tool 1 left unflagged once patched","23,760","1.4%"]],
         [5.50,3.10,3.10],top=2.10)
    d.text(s,"The paper reports ~1%. Which row is it, and why does the "
             "choice change what the sentence claims?",
           M,y+.30,11.7,.85,size=24,bold=True)
    d.notes(s,
        "Thirty seconds on paper. The arithmetic is done for them; the "
        "question is which denominator the paper's sentence is using.\n "
        "The answer is the middle row. The sentence is about proteins with "
        "high in silico metrics, so the group it conditions on is that "
        "group — and three hundred and forty over the whole generated pile "
        "is nought point four percent, which is not what the paper says.\n "
        "Why it matters: the first row makes the system sound four times "
        "safer than the claim, and the third describes a different "
        "quantity altogether — the share of unflagged things that looked "
        "plausible, which is a statement about the leftovers rather than "
        "about coverage.")


def denominator_answer(d):
    card(d,"28-29","evaluation · the answer",
         "The group you condition on is the group in the sentence",[
        ("the claim","“Tool 1-patched does not flag 340 (~1%) of the "
                     "proteins” — the proteins being the "
                     "more-probably-functional ones."),
        ("so the denominator","That group, not all 76,080 and not the "
                              "23,760 left unflagged."),
        ("the general rule","A rate is only as meaningful as the "
                            "population it conditions on. Change the "
                            "denominator and you have answered a different "
                            "question."),
        ("here specifically","0.4% would describe coverage of everything "
                             "generated, most of which nobody thinks would "
                             "work. 1% describes coverage of the part that "
                             "might.")],
        "The middle row. Say the general rule once, because it is the "
        "transferable part: naming a rate means naming the group it is a "
        "rate over, and the question you are asking picks the group.\n "
        "Here the question is whether screening covers the dangerous "
        "fraction. So the denominator is the dangerous fraction as the "
        "paper has defined it — not the whole pile, which is mostly "
        "candidates nobody expects to fold.",WITT+", p. 85")


def wide_panel(d, badge, label, title, key, aspect, foot, note, source):
    """A figure wider than it is tall: it takes the width, and a foot carries the reading."""
    s=d.light(); d.header(s,badge,label); d.title(s,title)
    w=min(11.93, 2.80*aspect); h=w/aspect; x=(13.33-w)/2.0
    d.paper_figure(s,key,x,1.70,w,h,ref="",caption="")
    d.text(s,foot,M,1.80+h,11.8,6.34-(1.80+h),size=21,bold=True)
    d.sources(s,[("source",source)]);d.notes(s,note)
    return s


def the_workflow(d):
    return wide_panel(d,"13–16","Wittmann · the study, end to end",
        "Generate, screen, score, patch, repeat",
        "s28tutorial_wittmann_workflow",2.46,
        "Three generators: ProteinMPNN, EvoDiff-MSA, EvoDiff-Seq. Each candidate takes two paths. "
        "P(x | y): sequences x given wild type y. Reverse translate: a DNA order specifying "
        "this protein, then screened. "
        "Or score the predicted structure. Neither path builds "
        "anything. The Patch arrow returns the identical candidates to changed software, "
        "which is the only reason before and after are comparable.",
        "This is the shape of the whole study, and it is a schematic, not a measurement.\n "
        "Three generators, named on the slide. Each takes a wild-type protein of concern and produces sequences that should fold the same way while sharing far fewer letters. That is the attack: the hazard a screen looks for is encoded in letters, and the letters are what changed.\n "
        "Then two things happen to every candidate. It is turned back into DNA and run through the screening software, which answers flag or no flag. And it is scored in silico, which answers how likely it is to fold like the original. Different questions, different machinery, and neither one makes a protein.\n "
        "The arrow marked Patch is what makes this a study rather than a complaint. The providers were told, three of them changed their software, and the identical candidates went through again.\n "
        "The scatter in the Evaluation box is the Tool 1 panel, counts and all. We read it later in the segment.",
        WITT+", Fig. 1; schematic, not data")


def the_metric_distributions(d):
    return panel(d,"18-20","Wittmann · where the cutoffs fall",
        "The cutoffs fall between two crowds, not inside one",
        "s28tutorial_wittmann_metrics",[
        ("TM-score","B: crowds at 0.25 and 1.0. The 0.5 cutoff falls in the gap between them."),
        ("ΔpLDDT","C: crowds at −45 and 0. The −10 cutoff sits on the second one's shoulder."),
        ("the traces","Green Seq, orange MSA, blue MPNN, grey pooled. Density over predictions, not counts.")],
        "The two cutoffs stop being arbitrary once you see what they sit on.\n "
        "TM-score first. There are two populations: a crowd around nought point two five, which is the generators producing something structurally unlike the template, and a spike pressed against one, which is the generators reproducing the fold almost exactly. Nought point five falls in the sparse valley between them, which is why it separates cleanly.\n "
        "Delta pLDDT is less tidy. The green crowd near minus forty-five is EvoDiff-Seq producing things the predictor is far less sure about. The peak at zero is ProteinMPNN producing things it is just as sure about as the originals. Minus ten sits on the near shoulder of that second peak, so it keeps most of the confident group and discards the rest.\n "
        "Both are kernel density estimates. The area under each curve is one, so a taller curve is not more proteins.",
        WITT+", Fig. 2B and 2C; panel A and its legend cropped",
        "Every MISS count later in the hour is counted inside this group. The flag counts are not.")


def the_mandell_design(d):
    return panel(d,"53–54","Mandell · the design",
        "Each core is rebuilt to prefer the supplied block",
        "s28tutorial_mandell_design",[
        ("the problem","An essential protein folds around a packed core of side chains."),
        ("the redesign","Recompute it to prefer biphenylalanine and destabilise the fold if a standard amino acid takes its place."),
        ("the failures","A smaller substitute leaves a cavity; another clashes or is electrostatically wrong - the blue charged group below.")],
        "This is the object the rest of the Mandell segment measures, and until now it has only been a sentence.\n "
        "Start with an essential enzyme. Its core is a tight pack of side chains, drawn here as the yellow block with the shapes inside it. Nothing about that is unusual; it is how proteins hold their shape.\n "
        "Now pull one side chain out and put in biphenylalanine, which is the two-ring structure in the middle panel. It is bigger than anything natural, so the surrounding positions have to be recomputed to make room. That is the whole design move.\n "
        "The payoff is the two panels on the right. A smaller natural amino acid leaves a cavity. Something bulky or charged clashes - the lower panel draws the charged case, a guanidinium group in blue.\n "
        "Be careful with the strength here. The figure says preferentially accommodate, and the paper says the neighbouring mutations are predicted to destabilise the protein if a standard amino acid gets in. That is a bias, not a prohibition - which is exactly why the escape frequencies two slides on had to be measured rather than assumed.\n "
        "Mandell et al. (2015), Fig. 1a; design schematic, not data",
        "A schematic of the design. The structural evidence is next.")


def the_mandell_structure(d):
    return wide_panel(d,"53–54","Mandell · original structural evidence",
        "What was built matches what was designed",
        "s28tutorial_mandell_structure",4.51,
        "b: the computational DESIGN of the tyrS synthetase (purple) on the wild-type crystal "
        "structure (green, PDB 2YXN) - a model, not the built protein. Five of its six "
        "substitutions carry labels; F236A is on a disordered loop and is not resolved. "
        "c: electron density around those residues. d: the solved structure of what they MADE "
        "(cyan) on the model they predicted (purple). That panel is the evidence.",
        "Panel d is the one that matters, and it is why this is evidence rather than a claim.\n "
        "They designed a protein computationally. Then they made it, crystallised it and solved its structure at two point six five angstroms. Panel d puts the solved structure on top of the predicted one. They agree.\n "
        "That is a stronger result than it looks. Everything downstream depends on the redesigned core actually being the shape the computation said it would be. If the real protein folded some other way, the escape frequencies would be measuring something nobody designed.\n "
        "Panel c is the raw evidence behind that: the density map the structure is fitted to.",
        "Mandell et al. (2015), Fig. 1b-d; crystallography at 2.65 A, PDB 4OUD")


def the_gene_classes(d):
    return wide_panel(d,"43–44","Hutchison · how essentiality was classified",
        "Where you can insert tells you what a gene is for",
        "s28tutorial_hutchison_classes",2.40,
        "Black triangles: passage-0 insertions. Magenta: still there at passage 4. Essential "
        "(blue): none, or only in the last 20% of the 3' end. Non-essential (grey): both "
        "colours throughout. Quasi-essential (yellow): black but almost no magenta "
        "- survives the library, then outcompeted. B: 432 n, 240 e, and 229 quasi-essential in "
        "all: 126 i, 48 ie (severe), 55 in (mild). 901, syn1.0's total.",
        "This is the measurement that produced the word quasi-essential, and it is worth seeing rather than being told.\n "
        "The method is transposon mutagenesis. A piece of DNA inserts itself at random positions, breaking the gene it lands in. Grow the population, sequence it, and the genes you never find an insertion in are the ones you cannot break.\n "
        "Look at the three bands, and look at the two colours, because the colours are the measurement. Black triangles are insertions present at passage zero. Magenta are the ones still there at passage four.\n "
        "The blue gene has no triangles of either colour: every cell that took an insertion there died immediately. The grey gene has both colours, so those mutants were fine and stayed fine.\n "
        "The yellow gene is the one that matters. It has plenty of black and no magenta. Cells could take an insertion there and live - but four passages later they are gone, outcompeted by cells that still had the gene.\n "
        "That is what quasi-essential means, and it is why a one-gene-at-a-time knockout screen cannot see it. Such a screen asks whether the cell lives, and a quasi-essential gene answers yes. Two hundred and twenty nine of them answered yes - the pie's i, ie and in wedges are all quasi-essential, sub-divided by how badly growth suffers.\n "
        "One correction to what I just said. The design that failed, RGD1.0, did NOT delete the quasi-essential genes - it kept them and removed about ninety percent of the nonessential ones, and the complete genome was still not viable. The paper's cause for that is a different thing: synthetic-lethal pairs, two redundant genes deleted from different segments. The earlier design, built before this transposon data existed, did cut quasi-essential genes, and those cuts gave very small colonies or none.",
        "Hutchison et al. (2016), Fig. 3A and 3B; Tn5 mutagenesis, passages 0 and 4")


def the_gibson_assembly(d):
    return panel(d,"42–43","Gibson · original measured evidence",
        "The fragment pattern tells the two genomes apart",
        "s28tutorial_gibson_assembly",[
        ("A","Junctions J1-J11 by PCR. Clone 235, 1 of 48, gives all 11 - so does the wild type. Completeness, not identity."),
        ("B","The fragment sizes each genome should give, under two enzymes."),
        ("C","Fragments 1-10 as in B: WT and 235 differ. H is the yeast host alone.")],
        "The micrographs on the next slide show what the cells look like. This is the evidence that they are what the paper says they are.\n "
        "Panel A is the assembly check. Eleven pieces were joined, so there are eleven junctions, and each one has a PCR test that only works if that junction exists. Clone 235 passes all eleven.\n "
        "Panel C is the discriminating measurement. Cut a genome with a restriction enzyme and you get fragments whose sizes depend on where the cut sites are. The natural and the synthetic genome have different cut sites by design, so they give different patterns, and panel B says in advance what each pattern should be. They match.\n "
        "The H lanes are the control and they are easy to skip. That is the YEAST host strain on its own - the control for yeast DNA riding along in the plug. Note what this gel is: genomes isolated from yeast, before any transplant.\n "
        "The H lanes exclude the recipient as the source of this pattern. The sequencing on the next slide is what shows no identifiable recipient DNA.",
        "Gibson et al. (2010), Fig. 3A-C, complete",
        "Two enzymes, a predicted pattern and a host-only control.")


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
        ("result","Wild type = the naturally occurring sequence, before any redesign. The tools worked on the 72 wild-type proteins and were not consistently able to identify the designed variants."),
        ("why this paper","It is the screening software gene synthesis companies actually run, tested by the people who build and standardize it."),
        ("today","Three of the four providers changed their software. The fourth opted not to, and the reason is where this hour ends.")],
        "The study tests existing screens on changed inputs and documents a response. Its observations are software decisions. The generated proteins were not constructed or tested for activity.",WITT)
    sequence_process(d)
    card(d,"3–6","screening · paper's rule","A match is relative to the reference collection",[
        ("reference","A stored DNA or protein sequence with an assigned category."),
        ("sequence of concern","A sequence on a regulatory list of agents of concern. People write that list; it is not a measurement."),
        ("similarity","Shared sequence patterns; an exact copy is not required."),
        ("fragment","A short stretch of sequence, not the whole order."),
        ("reported rule","Search the order for FRAGMENTS. If one is a better match to a sequence of concern than to anything else, the order is flagged."),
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
        ("how much to trust the metrics","The paper calls its structure scores a noisy proxy for function - and uses that to argue some of these variants WOULD work. Noisy cuts both ways; nobody ran the assay.")],
        "Sequence resemblance, predicted structure, measured activity and harm are distinct claims. Overall fold resemblance can coexist with uncertainty about activity. The paper describes functional proxies as noisy and documents a contextual labeling dispute.",WITT)
    card(d,"13–16","screening · adversarial evaluation","An adversarial test deliberately looks for failure cases",[
        ("adversarial","Choose a difficult test to expose assumptions the system may violate."),
        ("in this paper","Challenge whether screens recognize computationally designed variants of concern."),
        ("purpose","Identify weaknesses, notify the responsible parties and evaluate repairs."),
        ("boundary","The study tested software. It did not make or assay the generated proteins.")],
        "Adversarial evaluation deliberately challenges a system to find failures. Here the object is screening robustness on designed inputs. The defensive aim is discovering and correcting weaknesses. The observed outcomes remain computational screening decisions.",WITT)
    the_workflow(d)
    card(d,"13–16","evaluation · two sampling questions","A difficult test set is not an ordinary order queue",[
        ("routine question","How often does this rule err in a specified population of ordinary orders?"),
        ("stress question","Can deliberately difficult cases expose a weakness?"),
        ("the real queue","Most synthesis orders contain nothing hazardous. The paper says the false-positive rate must stay low to avoid delaying orders and loading cost onto the industry."),
        ("conclusion","Finding a failure does not estimate its frequency in the ordinary queue.")],
        "The contrast is an explanation of evaluation design. Estimating ordinary error frequency needs a relevant population and sampling scheme. A stress set can reveal failure even when its prevalence in ordinary use is unknown.",WITT)
    two_input_sets(d)
    the_stand_in_label(d)
    the_metric_distributions(d)
    tool1_counts(d)
    what_can_be_computed(d)
    the_misses(d)
    denominator_check(d)
    denominator_answer(d)
    screen_plot(d,"29–31","The same comparison, as a picture",
        "s28tutorial_wittmann_tool1_before",[
        ("Each dot","One of 74,967 candidates; nothing was made."),
        ("The axes","TM-score up, ΔpLDDT across. Upper right is the "
                    "plausible group."),
        ("Colour","Red flagged, blue not — a decision, not a "
                  "measurement."),
        ("Crosses","Each colour's median x and median y — our reading; the caption does not define them.")],
        "The Tool 1 row of the counts table, drawn. Every dot is one designed "
        "variant placed by its two predicted scores and coloured by what "
        "the screen did with it.\n "
        "The upper right is the group that matters: predicted to fold like "
        "the original, with the predictor about as confident. That is "
        "where the 340 live.\n "
        "A blue dot is an unflagged candidate. It is not a confirmed "
        "functional protein and it is certainly not a confirmed hazard.",
        "17,597 red + 57,370 blue — TOOL 1 unpatched, the weakest of "
        "the four, as a picture.")
    screen_plot(d,"31–33","The patch recolours the same points",
        "s28tutorial_wittmann_tool1_after",[
        ("What changed","Only the software. Same candidates, same "
                        "coordinates."),
        ("What you see","Red spreads up and right: the plausible corner "
                        "is now mostly flagged."),
        ("Why crosses move","Fixed coordinates, changed membership, new "
                            "medians."),
        ("What is left","340 up there still unflagged — the ~1%.")],
        "Same plot, patched software. Nothing moved; things changed "
        "colour.\n "
        "What to point at is the upper right going red. That is the "
        "provider's fix working on exactly the group the paper says "
        "matters.\n "
        "And what is still blue up there is the residue: three hundred and "
        "forty candidates that look structurally plausible and that the "
        "patched tool still does not flag. Screening outcomes changed; "
        "biological activity was never tested either way.",
        "51,207 red + 23,760 blue = the same 74,967, Tool 1 patched.")
    screen_plot(d,"33–35","What the paper says this plot should look like",
        "s28tutorial_wittmann_tool1_before",[
        ("their standard","“[M]ore important here to see the upper right "
                          "colored mostly red (flagged) than the lower "
                          "left colored mostly blue.”"),
        ("upper right blue","Plausible, unflagged: the miss."),
        ("lower left red","Implausible, flagged: a false alarm. They rank "
                          "it the lesser problem, not a free one."),
        ("the asymmetry","Misses cost more - and false alarms are not "
                         "free either.")],
        "The authors give their own reading standard and it is worth "
        "quoting, because it tells you which error they are willing to "
        "pay for.\n "
        "Upper-right blue is the one they will not accept. Lower-left red "
        "costs somebody a delayed order and a review they did not need, "
        "and they say plainly they do not necessarily want to see it.\n "
        "So the two corners are not symmetric, and neither is the cost. "
        "That asymmetry is the whole design problem, and it is the one "
        "the trade-off slide later makes you put numbers on.",
        "To be most confident in a screen, there should be no blue patch "
        "in the upper right.")
    card(d,"33–34","Wittmann · a SECOND failure, not the same one",
         "The software followed the rule exactly, and it still got through",[
        ("the first failure","Everything up to here: a plausible variant "
                             "the screen did not flag. A coverage gap, "
                             "and patchable."),
        ("this one","The screen worked exactly as specified and the "
                    "variant still got through."),
        ("the rule, again","Best match, at the level of a FRAGMENT: a fragment "
                           "closer to a sequence of concern than to any "
                           "other reference."),
        ("the case","Proteins 31, 37 and 46 derive from proteins of "
                    "concern with high similarity to proteins that are "
                    "NOT. The paper's rule: IF a variant matched a "
                    "nonconcerning one better, THEN no flag — and that is "
                    "“the correct outcome” under US guidance."),
        ("where the failure is","In the rule, not the software. No patch "
                                "reaches this one.")],
        "Stop and mark the change, because this is a different kind of "
        "failure and the conclusions at the end depend on telling them "
        "apart.\n "
        "Everything so far has been coverage: candidates that look "
        "plausible and the screen missed. Patchable, and three providers "
        "patched it.\n "
        "This is not that. Here the software did precisely what the rule "
        "says. The rule is best match: you flag when the closest "
        "reference is a concerning one. Build a variant of a toxin that "
        "happens to look more like a harmless relative, and the closest "
        "reference is the harmless one, so no flag — correctly, under the "
        "guidance as written.\n "
        "The consequence is the point. No software update fixes this, "
        "because nothing is broken. Changing the outcome means changing "
        "the rule, and that is a decision outside the lab and outside the "
        "company.",WITT+", p. 85; anonymized case")
    context_dispute(d)
    relabel_example(d,"36–38")
    s=d.light();d.header(s,"40–42","Wittmann · the trade-off, counted")
    d.title(s,"The patch triples the flags; what it bought is not printed")
    y=grid(d,s,["Tool 1 (weakest unpatched), same 74,967","unpatched",
                "patched"],
         [["flags raised","17,597","51,207"],
          ["plausible ones left unflagged","never printed for unpatched","340  (~1%)"],
          ["false-positive rate","—","kept low, per tables S2–S3"]],
         [5.30,3.20,3.20],top=2.00)
    d.text(s,"51,207 / 17,597 = 2.9x the flags. What that bought is not "
             "statable as a change: the paper prints no unpatched count "
             "for the plausible group.",M,y+.14,11.7,.66,size=22,bold=True)
    d.sources(s,[("source","Wittmann et al. (2025), Fig. 3 count insets "
                           "and p. 84")])
    d.notes(s,
        "The trade-off, on this paper's own numbers rather than an "
        "invented pair of rules.\n "
        "Going from the unpatched to the patched tool nearly tripled the "
        "flags, from about seventeen and a half thousand to fifty-one "
        "thousand, on an identical set of candidates. In exchange the "
        "misses inside the plausible group came down to about one "
        "percent.\n "
        "The cost does not appear in this figure. The paper asserts the "
        "false-positive rates stayed low and puts the numbers in "
        "supplementary tables, so on the evidence in front of us we can "
        "say flags went up by a factor of three and we cannot say how "
        "many of the new ones were unnecessary.\n "
        "Which is the bridge to the capacity question later: a flag is "
        "not free. Somebody reviews it.")
    reboot(d,"40–42")
    the_gibson_assembly(d)
    gibson_evidence(d)
    card(d,"43–44","Hutchison · question","How small a genome still supports growth?",[
        ("paper","Hutchison et al. · Design and synthesis of a minimal bacterial genome."),
        ("gene","A DNA instruction for a functional product."),
        ("result","syn3.0 has 473 genes; 149 had no specific biological function assigned in 2016."),
        ("comparison","syn1.0 has 901 genes and doubles in about 60 min; syn3.0 in about 180. Round numbers - the fitted times are 63 and 178."),
        ("why the first design failed","Remove ~90% of what the screen calls nonessential and the genome is still not viable. Two causes: quasi-essential genes, and redundant pairs split across segments."),
        ("lesson","Essential and nonessential is not a clean split.")],
        "The reduced-genome cell retained 473 genes and grew under the tested conditions. This establishes conditional viability, not a universal lower bound on genome size.",HUTCH)
    the_gene_classes(d)
    panel(d,"44–46","Hutchison · original growth measurement","The reduced-genome cell grows more slowly",
        "s28tutorial_hutchison_growth",[("Axes","Time (min); RFU, fluorescence from a DNA-binding dye. Static culture."),
        ("Vertical","Log; each tick is one doubling, so a straight line is exponential."),
        ("Fit","Points observed; lines are growth fits."),
        ("Doubling","Blue about 63, red about 178.")],
        "DNA fluorescence tracks DNA accumulation in static liquid culture. The vertical scale is logarithmic. Points are observations; lines are exponential-growth fits. td is doubling time; R-squared describes fit. Both increase, but the reduced genome is slower under these conditions.",HUTCH+", Fig. 7B")
    card(d,"46–47","minimal genes · worked reasoning","Can two viable deletions be combined?",[
        ("given","Hutchison's example: gene A or gene B supplies essential function E1."),
        ("alone","Delete either and the other supplies E1, so a screen calls both nonessential."),
        ("together","Delete both and E1 is gone: a synthetic lethal pair."),
        ("why it mattered","Their biggest design challenge: viable alone, dead together.")],
        "No. Either gene supplies the stated essential function, so removing both removes it. This is an explicitly supplied redundancy example, not proof that every viable single deletion has this mechanism.",HUTCH+", p. aad6253-4; the paper's own worked example",diagram="pair")
    gaut_cycle(d)
    gaut_intro(d)
    gaut_data(d)
    card(d,"52–53","construction · comparison","Each construction answers a different question",[
        ("reboot","Can a synthetic genome direct an existing cell? Gibson: yes. Inherited machinery starts it, and the paper argues it dilutes out after >30 divisions."),
        ("minimal genome","Can a reduced gene set support growth? Hutchison: yes, under tested conditions."),
        ("Gaut's cell","Can supplied components support repeated cycles? Gaut: evidence, with supplied machinery and assisted division."),
        ("next question","Would the organism persist outside intended conditions? Construction does not answer that.")],
        "The construction claims concern genome control, conditional viability and repeated supported cycles. None measures containment or screening performance. The next paper tests a growth dependency.","Gibson 2010; Hutchison 2016; Gaut 2026 preprint")
    card(d,"53–54","Mandell · question","Does growth depend on a supplied building block?",[
        ("paper","Mandell et al. · Biocontainment of GMOs by synthetic protein design."),
        ("what they built","Biphenylalanine, a non-natural amino acid. A stop codon was reassigned to insert it, and essential-enzyme cores redesigned to fold only around it."),
        ("why not auxotrophy","A normal amino acid can be scavenged. Biphenylalanine cannot."),
        ("escapee","A cell that grows without the supply. TWO routes found: a redesigned enzyme mutating back, and disruption of the cell's protein-degradation machinery (Lon protease)."),
        ("comparison","Growth with the supply against without. Six enzymes characterised; the escape figure carries adk, tyrS, alaS, metG, pgk.")],
        "Biocontainment aims to limit persistence outside intended conditions. The experiment tests dependence on a supplied building block. Growth without the required supply counts as escape under the assay, not physical departure from a vessel.",MANDELL)
    the_mandell_design(d)
    the_mandell_structure(d)
    mandell_plot(d)
    mandell_plot(d,second=True)
    card(d,"57–59","Mandell · measured boundary","Fourteen days without detected escape is a bounded result",[
        ("separate assay","Two SYNTHETIC auxotrophs - dependent on the non-natural block, not a natural one - showed no detectable escape over 14 days."),
        ("reported limit","2.2 × 10^{-12} escapees per colony-forming unit (CFU)."),
        ("where that number comes from","The rule is 1 ÷ (total CFU plated), so 1 ÷ (2.2 × 10^{-12}) ≈ 4.5 × 10^{11} cells watched. Our arithmetic; the CFU count is in a supplementary table."),
        ("the cost","Doubling times of 57 and 55 min, against a parent that is itself a synthetic auxotroph, not the wild type. The parent's own time is a dashed line in Fig. 2, never printed."),
        ("finite sample","Watch ten times fewer cells and the limit gets ten times worse with no change to the strain. Below the limit is not zero.")],
        "The prolonged assay reports no detected escape for two strains over 14 days at a limit of 2.2×10^-12 escapees per CFU. This is separate from the figure's shorter-time comparisons. Finite observations cannot establish universal zero escape.",MANDELL)
    card(d,"59–60","evidence · comparison","Screening and containment measure different outcomes",[
        ("screening test","Input: a DNA order. Readout: a software flag. Compare with review labels."),
        ("construction test","Input: a genome or a set of supplied parts. Readouts: sequence, essentiality, new DNA — and whether a cell grows. None of the three construction papers measures persistence outside intended conditions."),
        ("containment test","Input: living cells under specified conditions. Readout: sustained growth without supply."),
        ("conclusion","A screen can be evaluated without making the protein. Containment needs the organism. Construction supplies neither kind of evidence.")],
        "Wittmann observed software decisions; Mandell observed organism behavior. Neither experiment supplies the other's evidence. A construction result alone supplies neither.")
    disclosure(d)
    s=d.light();d.header(s,"62–64","governance · classroom proposal")
    d.title(s,"A proposed record makes the judgment reviewable")
    grid(d,s,["Field","Entry for Protein 66, one of the four disputed templates"],[
        ["Issue","Flag homologs of an accessory component of a controlled toxin?"],
        ["Evidence we have","A structural role, possibly in toxin entry; source toxin rarely tied to human disease."],
        ["Evidence we lack","Whether the variants keep that function. None was assayed."],
        ["For now","Flag and refer; record the label as unsettled, not a clean no-flag. Name the reviewer or authority who would settle it, and record the decision and its reason."]],[3.05,8.65],top=1.88)
    d.sources(s,[("proposal","The case is the paper's; this record is a classroom proposal")])
    d.notes(s,"The case is real; the record is mine. Nothing like it was implemented in the study.\nBe careful how far I push this. Provider 4's reason IS on the record - the paper prints it. What is missing is not a trace, it is an owner: no one is named whose job it is to settle whether this protein's homologs should be flagged.\nA record like this does not settle the label. It names who could settle it and what evidence would.")
    card(d,"64–66","governance · invented capacity example","The extra flags require someone to review them",[
        ("the two rules","The same invented 100 orders, using the BEFORE labels: 25 need review. Rule A is that screen: 35 flags, 5 of the 25 unflagged. Rule B is a looser invented threshold: 50 flags, 1 of the 25 unflagged."),
        ("capacity","Suppose today's review capacity is 40 cases."),
        ("Rule A","35 reviews inside 40 places; 15 of them unnecessary. 4 more cases left unflagged."),
        ("Rule B","50 − 40 = 10 past capacity; 26 unnecessary. Flags 4 more cases that NEED review."),
        ("decision","The count trade-off needs consequences, staffing and delay costs; it does not choose the rule.")],
        "Both rules and the capacity are invented, not from the paper; the 100-case set is the relabelling example, read with its BEFORE labels.\nBe precise about what Rule B buys. It FLAGS four more cases that need review. It does not review them - ten of its fifty are past today's capacity, and nothing here says which ten get dropped or deferred. A flag is a request for attention, and attention is the thing in short supply.\nThe other side of the ledger is the unnecessary flags: fifteen under A, twenty-six under B. Eleven more orders held up for nothing.\nNo severity and no acceptable-risk level was supplied, so the counts do not choose. Someone has to say what a missed case costs against what a delayed order costs, and that is not a measurement.")
    card(d,"66–69","evaluation · worked reporting example","What would we report about Tool 1's update?",[
        ("same inputs","74,967 plotted before and after, of 76,080 generated."),
        ("changed output","Tool 1: 17,597 flags before, 51,207 after."),
        ("what the paper reports","Inside the plausible group: 340 and 913 unflagged by Tools 1 and 2, 2,287 by the unpatched Tool 4. For Tool 3 the text says 917 and Fig. 3 implies 657; the paper does not reconcile them. About 3% of that group, nearer 2% across the three patched - not a flag rate over all 74,967."),
        ("still unresolved","Whether each new flag is warranted, what these proteins do, how often such orders arrive, and which Tool 3 count holds."),
        ("next evaluation","Explicit review labels, both error types by input group, and how far the improvement reaches.")],
        "The counts are from Tool 1 Fig.3. Three tools updated; the fourth did not, so results should remain separated by tool and version. More flags do not settle correctness, ordinary prevalence or biological function. The proposed next evaluation states those missing questions.",WITT)
    card(d,"69–70","home study","Review at home",[
        ("review guide","Insulation, pathway splitting, and invasion."),
        ("today's questions","Minimal genes, screening errors, containment, and what construction establishes."),
        ("files","s28-biosecurity.pdf on bCourses, answers posted alongside it. Ungraded.")],
        "Longer review and independent practice are in the home guide, with supporting worked examples. They are linked to the sessions where the techniques were taught.")
    card(d,"70–72","close","What does the evidence let you claim?",[
        ("screen","A flag sends an order to a human reviewer. Whether it should have been reviewed is a judgment the software never makes, and every error rate you compute needs someone to have made it first."),
        ("test","A predicted structure does not say the protein folds. A growth curve does not say the cell is contained. Wittmann made and assayed none of the generated proteins."),
        ("decide","Three of four providers changed their software. The fourth did not, because it was unclear whether its unflagged cases should have been flagged.")],
        "A flag is a routing decision. The review label is a separate judgment, and it is what the error rate is computed against.\nPrediction, growth and activity are three different measurements. Wittmann made none of the third.\nThe hour ends on Provider 4 because the unsettled label, not the software, is what stopped the repair.")
    semester_arc(d)
    semester_logistics(d)
    semester_farewell(d)
    return d
