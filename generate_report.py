from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfbase.pdfmetrics import stringWidth

OUT = "report.pdf"
ASSETS = "report-assets"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleCustom", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=24, leading=28, alignment=TA_CENTER, textColor=colors.HexColor("#183153")))
styles.add(ParagraphStyle(name="Subtitle", parent=styles["Normal"], fontSize=11, leading=15, alignment=TA_CENTER, textColor=colors.HexColor("#516778")))
styles.add(ParagraphStyle(name="H1Custom", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=colors.HexColor("#183153"), spaceBefore=4, spaceAfter=8))
styles.add(ParagraphStyle(name="H2Custom", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=12, leading=15, textColor=colors.HexColor("#315d7c"), spaceBefore=7, spaceAfter=5))
styles.add(ParagraphStyle(name="BodyCustom", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.3, leading=13, textColor=colors.HexColor("#263238")))
styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontSize=8, leading=11, textColor=colors.HexColor("#516778")))


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#eef3f6"))
    canvas.rect(0, 0, A4[0], 0.75*cm, fill=1, stroke=0)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#516778"))
    canvas.drawString(1.5*cm, 0.27*cm, "Rwanda and the EAC in World News — Group 2")
    canvas.drawRightString(A4[0]-1.5*cm, 0.27*cm, str(doc.page))
    canvas.restoreState()


doc = SimpleDocTemplate(OUT, pagesize=A4, rightMargin=1.5*cm, leftMargin=1.5*cm, topMargin=1.5*cm, bottomMargin=1.25*cm)
story=[]

# Page 1
story += [Spacer(1, 2.2*cm), Paragraph("Rwanda and the EAC<br/>in World News", styles["TitleCustom"]), Spacer(1, 0.45*cm),
          Paragraph("Big Data Project · Group 2", styles["Subtitle"]), Spacer(1, 0.8*cm),
          Image(f"{ASSETS}/pipeline.png", width=17.2*cm, height=7.2*cm), Spacer(1, 0.35*cm),
          Paragraph("A weekly news-monitor pipeline using GDELT 2.0 event files, Apache Spark, Wikipedia, and reusable Python modules.", styles["Subtitle"]),
          PageBreak()]

# Page 2
story += [Paragraph("1. Data and collection", styles["H1Custom"]),
          Paragraph("The project uses GDELT 2.0 Events, the master file list, codebook, CAMEO event code list, and Wikipedia pages. A one-day test sample contains 96 fifteen-minute export files. The Stage 1 download preserved each original ZIP, verified the expected size and MD5 checksum, checked ZIP integrity, retried failed downloads, and wrote a download log.", styles["BodyCustom"]),
          Spacer(1, 0.25*cm), Image(f"{ASSETS}/storage.png", width=16.5*cm, height=8.5*cm),
          Paragraph("Evidence: the 96 ZIP files occupy 7.4 MB compressed and 46.6 MB after extraction. The resulting Parquet sample is 8.4 MB.", styles["Small"]),
          PageBreak()]

# Page 3
story += [Paragraph("2. Spark processing at scale", styles["H1Custom"]),
          Paragraph("The Spark stage reads the files with an explicit 61-column schema, types the fields used in analysis, and adds a UTC date. Parquet is partitioned by <b>date_added</b> and cached or repartitioned only where reuse benefits the pipeline.", styles["BodyCustom"]),
          Image(f"{ASSETS}/query_timing.png", width=13.5*cm, height=7.2*cm),
          Paragraph("Correctness was checked on the test run: 122,137 source rows, 2,360 EAC-related rows, and 2,565 event-country pairs after deduplication and country expansion. The test repeated no event twice for the same country.", styles["BodyCustom"]),
          Spacer(1, 0.15*cm),
          Image(f"{ASSETS}/eac_counts.png", width=16.5*cm, height=8.2*cm),
          PageBreak()]

# Page 4
story += [Paragraph("3. Method for scraping and analysis", styles["H1Custom"]),
          Paragraph("<b>Stage 3:</b> Spark identifies the 50 actor names appearing most often with Rwanda. A polite Wikipedia fetcher uses a descriptive User-Agent, checks robots.txt, fetches one request at a time, and pauses between requests. Raw HTML or JSON responses are retained; manual overrides and unresolved or ambiguous names are recorded.", styles["BodyCustom"]),
          Spacer(1, 0.15*cm),
          Paragraph("<b>Actor classification:</b> the lead paragraph and categories support one of five labels: person, government body, organisation, country, or other. This is a transparent rule-based label, not a guarantee of correctness.", styles["BodyCustom"]),
          Spacer(1, 0.15*cm),
          Paragraph("<b>Stage 4:</b> percentages compare Rwanda with EAC neighbours; weekly mean tone is plotted over time; extreme tone weeks are linked to source URLs; and co-actors are grouped by entity type.", styles["BodyCustom"]),
          Spacer(1, 0.4*cm),
          Paragraph("Three-question evidence plan", styles["H2Custom"]),
          Table([
              ["Question", "Result evidence", "Confidence"],
              ["Event types", "QuadClass/table shares; CAMEO names", "Medium; machine-coded"],
              ["Weekly tone", "Weekly line chart; two extreme weeks; URLs", "Medium; short sample"],
              ["Actors", "Top 50 actors; Wikipedia labels", "Medium; heuristic classification"]
          ], colWidths=[3.2*cm,8.3*cm,4.7*cm], style=TableStyle([
              ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#315d7c')),('TEXTCOLOR',(0,0),(-1,0),colors.white),
              ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('FONTNAME',(0,1),(-1,-1),'Helvetica'),
              ('FONTSIZE',(0,0),(-1,-1),8.5),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#bcc8d0')),('VALIGN',(0,0),(-1,-1),'TOP'),
              ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f3f6f8')])
          ])) ,
          PageBreak()]

# Page 5
story += [Paragraph("4. Answers from the recorded sample", styles["H1Custom"]),
          Paragraph("<b>What kinds of events put Rwanda in the news?</b> The 15 January 2024 sample week is the only table with visible output in the current run. Consultation is the largest event type, followed by public statements and diplomatic cooperation. Rwanda is also present in disagreement and fighting categories.", styles["BodyCustom"]),
          Spacer(1, 0.25*cm), Image(f"{ASSETS}/rwanda_event_types.png", width=16.5*cm, height=9.2*cm),
          Paragraph("<b>How does tone change week by week?</b> The analysis notebook identifies the lowest and highest mean-tone weeks and links source URLs for manual inspection. Those two-week findings should only be reported after the final three-month rerun.", styles["BodyCustom"]),
          Spacer(1, 0.12*cm),
          Paragraph("<b>Which actors appear most often with Rwanda?</b> Stage 3 produces a count of Actor 1 and Actor 2 names, excludes Rwanda itself, joins actor labels, and aggregates by entity type. The final table depends on completed scraping output.", styles["BodyCustom"]),
          PageBreak()]

# Page 6
story += [Paragraph("5. Weekly news monitor and limits", styles["H1Custom"]),
          Paragraph("The product interface is <b>week_report(country, week)</b>. It returns the top event types, average tone, main actors, and three source links. It also describes the week as a vector of CAMEO event-type shares and finds the five closest past weeks using cosine similarity.", styles["BodyCustom"]),
          Spacer(1, 0.25*cm),
          Table([
              ["Step", "Output"],
              ["Select week", "Top event types, tone, actors, three links"],
              ["Build vector", "Share of each event root in the selected week"],
              ["Compare", "Cosine similarity against all earlier country-weeks"],
              ["Present", "Five most similar weeks plus commentary"]
          ], colWidths=[4.3*cm,12.3*cm], style=TableStyle([
              ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#315d7c')),('TEXTCOLOR',(0,0),(-1,0),colors.white),
              ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('FONTNAME',(0,1),(-1,-1),'Helvetica'),
              ('FONTSIZE',(0,0),(-1,-1),9),('GRID',(0,0),(-1,-1),0.5,colors.HexColor('#bcc8d0')),('VALIGN',(0,0),(-1,-1),'TOP'),
              ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f3f6f8')])
          ])),
          Spacer(1, 0.35*cm),
          Paragraph("Limits", styles["H2Custom"]),
          Paragraph("GDELT is machine-coded and may contain incorrect actors or place links. Counts measure media attention, not what happened. A one-day or one-week sample has limited certainty and should not be generalized to the full period. Wikipedia classification is rule-based and may miss acronyms or ambiguous actors. Source links are used only for hand-checking; the project does not scrape linked news articles.", styles["BodyCustom"]),
          Spacer(1, 0.35*cm),
          Paragraph("Repository", styles["H2Custom"]),
          Paragraph("https://github.com/Monchel-Emmy/Rwanda_and_the_EAC_in_world_news", styles["BodyCustom"]),
          Spacer(1, 0.15*cm),
          Paragraph("All notebooks, reusable modules, data instructions, contributions, and this report are organized for rerunning and review.", styles["Small"]),
          Paragraph("The Stage 5 monitor is implemented in <b>src/product/weekly_monitor.py</b> and <b>notebooks/05_weekly_monitor.ipynb</b>. It defines <b>week_report(country, week)</b>, builds CAMEO event-type share vectors, and ranks earlier country-weeks by cosine similarity.", styles["BodyCustom"]),
          Paragraph("The current test dataset contains only 2026-12-07 for Rwanda, so three real example weeks are not yet available. The complete three-month dataset is required before this assignment requirement can be demonstrated.", styles["BodyCustom"]),
          Spacer(1, 0.25*cm),
          ]


doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUT)
