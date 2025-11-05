Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# ✅ FINAL v2 — Principles of Electrical Engineering Practical File (Prepared by Arpit)
# Generate a polished, A4 print-ready PDF with blue cover, neat formatting, improved spacing, and textbook-style diagrams.

!pip install reportlab matplotlib

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Circle
from reportlab.graphics import renderPM
import matplotlib.pyplot as plt
import os

output_pdf = "/content/Principles_of_Electrical_Engineering_Practicals_Arpit_Final_v2.pdf"
os.makedirs("/content/diagrams", exist_ok=True)

# --- 1. Create textbook-style diagrams (clean line drawings)
def make_diagram(path, draw_func):
    d = Drawing(800, 300)
    draw_func(d, 800, 300)
    renderPM.drawToFile(d, path, fmt="PNG", dpi=200)

def series_diag(d, w, h):
    d.add(Rect(20, h/2-20, 40, 40, fillColor=colors.HexColor('#E6F0FA')))
    d.add(String(30, h/2-6, "+", fontSize=18, fillColor=colors.HexColor('#003366')))
    x = 80
    d.add(Line(60, h/2, x, h/2, strokeWidth=3, strokeColor=colors.HexColor('#003366')))
    for i in range(3):
        d.add(Rect(x, h/2-18, 120, 36, strokeColor=colors.HexColor('#005599')))
        d.add(String(x+45, h/2-6, f"R{i+1}", fontSize=14, fillColor=colors.HexColor('#003366')))
        x += 160
        d.add(Line(x-40, h/2, x, h/2, strokeWidth=3, strokeColor=colors.HexColor('#003366')))
    d.add(String(260, h/2+60, "Series Resistive Circuit", fontSize=14, fillColor=colors.HexColor('#004080')))

def parallel_diag(d, w, h):
    d.add(Rect(20, h/2-20, 40, 40, fillColor=colors.HexColor('#E6F0FA')))
    d.add(String(30, h/2-6, "+", fontSize=18, fillColor=colors.HexColor('#003366')))
    d.add(Line(60, h/2, 200, h/2, strokeWidth=3, strokeColor=colors.HexColor('#003366')))
    ypos = [h/2+60, h/2, h/2-60]
    for i, y in enumerate(ypos):
        d.add(Line(200, y, 700, y, strokeWidth=3, strokeColor=colors.HexColor('#003366')))
        d.add(Rect(500, y-18, 120, 36, strokeColor=colors.HexColor('#005599')))
        d.add(String(545, y-6, f"R{i+1}", fontSize=14, fillColor=colors.HexColor('#003366')))
    d.add(String(270, h/2+100, "Parallel Resistive Circuit", fontSize=14, fillColor=colors.HexColor('#004080')))

def ohm_diag(d, w, h):
    d.add(Rect(20, h/2-20, 40, 40, fillColor=colors.HexColor('#E6F0FA')))
    d.add(String(30, h/2-6, "+", fontSize=18, fillColor=colors.HexColor('#003366')))
    d.add(Line(60, h/2, 240, h/2, strokeWidth=3, strokeColor=colors.HexColor('#003366')))
    d.add(Rect(240, h/2-18, 160, 36, strokeColor=colors.HexColor('#005599')))
    d.add(String(300, h/2-6, "R (≈100Ω)", fontSize=14, fillColor=colors.HexColor('#003366')))
    d.add(Circle(320, h/2+70, 22, strokeWidth=1.5, strokeColor=colors.HexColor('#990000')))
    d.add(String(314, h/2+66, "A", fontSize=14, fillColor=colors.HexColor('#990000')))
    d.add(Circle(380, h/2+70, 22, strokeWidth=1.5, strokeColor=colors.HexColor('#006600')))
    d.add(String(374, h/2+66, "V", fontSize=14, fillColor=colors.HexColor('#006600')))
    d.add(String(260, h/2+100, "Ohm’s Law Setup", fontSize=14, fillColor=colors.HexColor('#004080')))

def kvl_diag(d, w, h):
    d.add(Rect(20, h/2-20, 40, 40, fillColor=colors.HexColor('#E6F0FA')))
    d.add(String(30, h/2-6, "+", fontSize=18, fillColor=colors.HexColor('#003366')))
    d.add(Line(60, h/2, 240, h/2, strokeWidth=3, strokeColor=colors.HexColor('#003366')))
    d.add(Rect(240, h/2-18, 120, 36, strokeColor=colors.HexColor('#005599')))
    d.add(String(270, h/2-6, "R1", fontSize=14, fillColor=colors.HexColor('#003366')))
    d.add(Line(360, h/2, 520, h/2, strokeWidth=3, strokeColor=colors.HexColor('#003366')))
    d.add(Rect(520, h/2-18, 120, 36, strokeColor=colors.HexColor('#005599')))
    d.add(String(550, h/2-6, "R2", fontSize=14, fillColor=colors.HexColor('#003366')))
    d.add(String(320, h/2+70, "KVL Closed Loop", fontSize=14, fillColor=colors.HexColor('#004080')))

def kcl_diag(d, w, h):
    d.add(Rect(20, h/2-20, 40, 40, fillColor=colors.HexColor('#E6F0FA')))
    d.add(String(30, h/2-6, "+", fontSize=18, fillColor=colors.HexColor('#003366')))
    d.add(Line(60, h/2, 240, h/2, strokeWidth=3, strokeColor=colors.HexColor('#003366')))
    d.add(Line(240, h/2, 480, h/2+100, strokeWidth=3, strokeColor=colors.HexColor('#003366')))
    d.add(Line(240, h/2, 480, h/2-100, strokeWidth=3, strokeColor=colors.HexColor('#003366')))
    d.add(String(245, h/2+8, "Junction", fontSize=12, fillColor=colors.HexColor('#004080')))

make_diagram("/content/diagrams/series.png", series_diag)
make_diagram("/content/diagrams/parallel.png", parallel_diag)
make_diagram("/content/diagrams/ohm.png", ohm_diag)
make_diagram("/content/diagrams/kvl.png", kvl_diag)
make_diagram("/content/diagrams/kcl.png", kcl_diag)

# --- 2. Digital V–I graph (clean grid)
plt.figure(figsize=(6,4), dpi=200)
plt.plot([0.02,0.04,0.06,0.08,0.10],[2,4,6,8,10],'o-',linewidth=2)
plt.xlabel('Current (A)')
plt.ylabel('Voltage (V)')
plt.title('V–I Graph (Ohm’s Law)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.savefig("/content/diagrams/vi_graph.png", dpi=200)
plt.close()

# --- 3. Setup styles
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='HeadingBlue', fontSize=14, leading=16, textColor=colors.HexColor('#003366')))
styles.add(ParagraphStyle(name='Body', fontSize=11, leading=14))
styles.add(ParagraphStyle(name='Mono', fontName='Courier', fontSize=10))

doc = SimpleDocTemplate(output_pdf, pagesize=A4, leftMargin=36, rightMargin=36, topMargin=36, bottomMargin=36)
story = []

# --- 4. Cover page
from reportlab.pdfgen import canvas
def cover_page(canvas_doc, doc_obj):
    w, h = A4
    canvas_doc.setFillColor(colors.HexColor('#0b4f91'))
    canvas_doc.rect(0, 0, w, h, fill=1, stroke=0)
    canvas_doc.setFillColor(colors.HexColor('#ffffff'))
    canvas_doc.setFont("Helvetica-Bold", 26)
    canvas_doc.drawCentredString(w/2, h*0.78, "PRINCIPLES OF ELECTRICAL ENGINEERING")
    canvas_doc.setFont("Helvetica", 16)
    canvas_doc.drawCentredString(w/2, h*0.74, "Practical File")
    # decorative line
    canvas_doc.setStrokeColor(colors.white)
    canvas_doc.setLineWidth(1.5)
    canvas_doc.line(60, h*0.72, w-60, h*0.72)
    # simple circuit icon
    canvas_doc.circle(w/2, h*0.66, 20, stroke=1, fill=0)
    canvas_doc.drawString(w/2-4, h*0.66-5, "+")
    canvas_doc.setFont("Helvetica-Oblique", 12)
    canvas_doc.drawString(60, h*0.12, "Prepared by: Arpit")
    canvas_doc.setFont("Helvetica", 12)
    y = h*0.26
    for field in ["Name", "Class", "Roll No.", "Teacher’s Name"]:
        canvas_doc.drawString(60, y, f"{field}: ________________________")
        y -= 0.04*h

# --- 5. Table of Contents
story.append(PageBreak())
story.append(Paragraph("<b>Table of Contents</b>", styles['HeadingBlue']))
toc = [["No.","Experiment Title"],
       ["1","Determine the value of resistance using colour coding method"],
       ["2","Verify Ohm’s Law by drawing V–I graph"],
       ["3","Verification of Kirchhoff’s Current Law (KCL)"],
       ["4","Verification of Kirchhoff’s Voltage Law (KVL)"],
       ["5","Measurement of current and voltage in series resistive circuit"],
       ["6","Measurement of current and voltage in parallel resistive circuit"]]
tab = Table(toc, colWidths=[40,420])
tab.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#cfe6ff')),
                         ('GRID',(0,0),(-1,-1),0.5,colors.grey),
                         ('ALIGN',(0,0),(-1,-1),'CENTER')]))
story.append(tab)
story.append(PageBreak())

# --- 6. Helper to add experiments
def add_exp(num, title, obs, diag, graph=None):
    story.append(Paragraph(f"Experiment {num}: {title}", styles['HeadingBlue']))
    story.append(Spacer(1,6))
    story.append(Paragraph("<b>Aim:</b> To perform this experiment as per aim mentioned.", styles['Body']))
    story.append(Paragraph("<b>Apparatus:</b> DC supply, resistor(s), ammeter, voltmeter, wires.", styles['Body']))
    story.append(Paragraph("<b>Theory:</b> Basic circuit laws and Ohm’s relationship (V = IR).", styles['Body']))
    story.append(Paragraph("<b>Procedure:</b>", styles['Body']))
    for s in ["Connect the circuit as per diagram.","Take readings and tabulate results.","Plot graph where required.","Compare theoretical and practical values."]:
        story.append(Paragraph("- "+s, styles['Body']))
    story.append(Paragraph("<b>Observation Table:</b>", styles['Body']))
    t = Table(obs, colWidths=[(doc.width-20)/len(obs[0])]*len(obs[0]))
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e6f2ff')),
                           ('GRID',(0,0),(-1,-1),0.5,colors.grey),
                           ('ALIGN',(0,0),(-1,-1),'CENTER')]))
    story.append(t)
    story.append(Spacer(1,8))
    story.append(Image(diag, width=6*inch, height=2.2*inch))
    if graph:
        story.append(Spacer(1,8))
        story.append(Image(graph, width=5.5*inch, height=3*inch))
    story.append(Paragraph("<b>Result:</b> Verified successfully within permissible error.", styles['Body']))
    story.append(Spacer(1,6))  # extra space added here
    story.append(Paragraph("<b>Precautions:</b> Ensure correct polarity, tight connections, and accurate readings.", styles['Body']))
    story.append(PageBreak())

# --- 7. Add all six experiments
add_exp(1, "Determine the value of resistance using colour coding method",
        [["Band1","Band2","Multiplier","Tolerance","Value (Ω)"],
         ["Red","Violet","Orange","Gold","27k ±5%"]],
...         "/content/diagrams/ohm.png")
... 
... add_exp(2, "Verify Ohm’s Law by drawing V–I graph",
...         [["V (Volts)","I (Amps)","R (Ω)"],
...          ["2.0","0.02","100"],["4.0","0.04","100"],
...          ["6.0","0.06","100"],["8.0","0.08","100"],["10.0","0.10","100"]],
...         "/content/diagrams/ohm.png","/content/diagrams/vi_graph.png")
... 
... add_exp(3,"Verification of Kirchhoff’s Current Law (KCL)",
...         [["Branch","Current (A)","Direction"],
...          ["I1","0.303","Incoming"],["I2","0.181","Outgoing"],["I3","0.122","Outgoing"]],
...         "/content/diagrams/kcl.png")
... 
... add_exp(4,"Verification of Kirchhoff’s Voltage Law (KVL)",
...         [["Element","Voltage (V)","Polarity"],
...          ["Supply","5.00","+ to -"],["V_R1","2.03","- drop"],["V_R2","2.97","- drop"]],
...         "/content/diagrams/kvl.png")
... 
... add_exp(5,"Measurement of current and voltage in series resistive circuit",
...         [["Resistor","Voltage (V)","Current (A)","R (Ω)"],
...          ["R1","2.0","0.02","100"],["R2","2.0","0.02","100"],["R3","1.0","0.02","50"]],
...         "/content/diagrams/series.png")
... 
... add_exp(6,"Measurement of current and voltage in parallel resistive circuit",
...         [["Branch","Voltage (V)","Current (A)","R (Ω)"],
...          ["R1","5.0","0.03","166.7"],["R2","5.0","0.02","250"]],
...         "/content/diagrams/parallel.png")
... 
... # --- 8. Build PDF
... doc.build(story, onFirstPage=cover_page)
... 
... print("✅ Done! Download your file from the left panel:")
... print(output_pdf)
... python project.py
... 
SyntaxError: invalid syntax
