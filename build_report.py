from pathlib import Path
import csv
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak

ROOT = Path(__file__).resolve().parent
FIG = ROOT / "figures"
OUT = ROOT / "REPORT.pdf"

def load_results():
    with (ROOT / "results.csv").open(newline="", encoding="utf-8") as f:
        return [(row[0], float(row[1])) for row in csv.reader(f) if row and row[0] != "quantity"]

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(2*cm, 1.2*cm, "Viscous Flow — Assignment 01")
    canvas.drawRightString(A4[0]-2*cm, 1.2*cm, f"Page {doc.page}")
    canvas.restoreState()

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Cover", parent=styles["Title"], alignment=TA_CENTER,
                          fontSize=20, leading=26, spaceAfter=18))
styles.add(ParagraphStyle(name="BodySmall", parent=styles["BodyText"], fontSize=9.5, leading=14))
styles.add(ParagraphStyle(name="Caption", parent=styles["BodyText"], fontSize=8, leading=10, alignment=TA_CENTER, textColor=colors.grey))
styles.add(ParagraphStyle(name="SectionBlue", parent=styles["Heading1"],
                          textColor=colors.HexColor("#17365D"), spaceBefore=8))

story = [Spacer(1, 2*cm),
    Paragraph("NUMERICAL INVESTIGATION OF<br/>STAGNATION-POINT BOUNDARY-LAYER FLOW", styles["Cover"]),
    Paragraph("Viscous Flow — Assignment 01", styles["Heading2"]),
    Spacer(1, .8*cm),
    Paragraph("<b>Student:</b> Sarthak Yardi", styles["BodyText"]),
    Paragraph("<b>Admission No.:</b> 24JE0335", styles["BodyText"]),
    Paragraph("IIT (ISM) Dhanbad", styles["BodyText"]), Spacer(1, .8*cm)]
if (FIG/"stagnation_flow_schematic.png").exists():
    story.append(Image(str(FIG/"stagnation_flow_schematic.png"), width=15*cm, height=8*cm))
story += [PageBreak(),
    Paragraph("1. Objective and governing equation", styles["SectionBlue"]),
    Paragraph("The objective is to calculate the similarity solution of the two-dimensional Hiemenz stagnation-point boundary layer and compare numerical approaches.", styles["BodySmall"]),
    Paragraph("f''' + f f'' - (f')^2 + 1 = 0", styles["BodyText"]),
    Paragraph("Boundary conditions: f(0)=0, f'(0)=0 and f'(eta infinity)=1.", styles["BodySmall"]),
    Paragraph("2. Numerical methodology", styles["SectionBlue"]),
    Paragraph("The primary MATLAB procedure uses bisection shooting to determine the unknown wall-shear value f''(0). Each trial is integrated using classical fourth-order Runge–Kutta. Python verification is performed using direct BVP collocation, Newton shooting, and fixed-step RK4 with sensitivity equations.", styles["BodySmall"]),
    Paragraph("3. Numerical results", styles["SectionBlue"])]
rows = [["Quantity", "Calculated value"]] + [[name, f"{value:.10f}"] for name,value in load_results()]
table = Table(rows, colWidths=[9*cm, 6*cm], repeatRows=1)
table.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17365D")),
    ("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
    ("GRID",(0,0),(-1,-1),.4,colors.HexColor("#AAB7C4")),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#F2F5F8")]),
    ("FONTSIZE",(0,0),(-1,-1),8),("TOPPADDING",(0,0),(-1,-1),6),
    ("BOTTOMPADDING",(0,0),(-1,-1),6)]))
story += [table, PageBreak(), Paragraph("4. Graphical results", styles["SectionBlue"])]
captions = [("solution_profiles.png","Similarity profiles from the numerical methods."),
("newton_convergence.png","Residual convergence during shooting."),
("domain_truncation.png","Sensitivity to the finite computational endpoint."),
("rk4_refinement.png","Change in the RK4 wall-shear estimate with step size."),
("boundary_layer_measures.png","Dimensionless boundary-layer integral measures.")]
for filename, caption in captions:
    path = FIG/filename
    if path.exists():
        story.extend([Image(str(path), width=15*cm, height=8.2*cm),
                      Paragraph(caption, styles["Caption"]), Spacer(1,.2*cm)])
story += [Paragraph("5. Conclusion", styles["SectionBlue"]),
    Paragraph("The stagnation-point similarity problem has been solved with a bisection–RK4 shooting method and checked using independent Python formulations. The comparison plots and derived quantities provide numerical consistency checks for the solution.", styles["BodySmall"]),
    Paragraph("References", styles["SectionBlue"]),
    Paragraph("1. H. Schlichting and K. Gersten, Boundary-Layer Theory, Springer.<br/>2. F. M. White, Viscous Fluid Flow, McGraw-Hill.<br/>3. V. M. Falkner and S. W. Skan, Philosophical Magazine.", styles["BodySmall"])]
SimpleDocTemplate(str(OUT), pagesize=A4, rightMargin=1.8*cm, leftMargin=1.8*cm,
                  topMargin=1.7*cm, bottomMargin=1.8*cm).build(story, onFirstPage=footer, onLaterPages=footer)
print(f"Created {OUT}")
