"""
YouTube Strategie Setup Guide — PDF Generator
Erstellt eine druckfertige PDF-Version des Setup Guides.

Installation: pip install reportlab
Ausführen:    python create_guide_pdf.py
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.enums import TA_LEFT, TA_CENTER
import os

OUTPUT = "YouTube-Strategie-Setup-Guide.pdf"

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    rightMargin=2*cm,
    leftMargin=2*cm,
    topMargin=2*cm,
    bottomMargin=2*cm
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle('CustomTitle', parent=styles['Title'],
    fontSize=22, textColor=colors.HexColor('#1a1a2e'),
    spaceAfter=6, fontName='Helvetica-Bold')

subtitle_style = ParagraphStyle('Subtitle', parent=styles['Normal'],
    fontSize=11, textColor=colors.HexColor('#555555'),
    spaceAfter=20, fontName='Helvetica')

h2_style = ParagraphStyle('H2', parent=styles['Heading2'],
    fontSize=13, textColor=colors.HexColor('#c0392b'),
    spaceBefore=16, spaceAfter=6, fontName='Helvetica-Bold')

h3_style = ParagraphStyle('H3', parent=styles['Heading3'],
    fontSize=11, textColor=colors.HexColor('#2c3e50'),
    spaceBefore=10, spaceAfter=4, fontName='Helvetica-Bold')

body_style = ParagraphStyle('Body', parent=styles['Normal'],
    fontSize=10, textColor=colors.HexColor('#2c2c2c'),
    spaceAfter=6, leading=15, fontName='Helvetica')

bullet_style = ParagraphStyle('Bullet', parent=styles['Normal'],
    fontSize=10, textColor=colors.HexColor('#2c2c2c'),
    spaceAfter=4, leading=14, leftIndent=16, fontName='Helvetica')

code_style = ParagraphStyle('Code', parent=styles['Normal'],
    fontSize=9, textColor=colors.HexColor('#1a1a2e'),
    backColor=colors.HexColor('#f4f4f4'), fontName='Courier',
    leading=14, spaceAfter=8, spaceBefore=4,
    leftIndent=12, rightIndent=12, borderPad=8)

tip_style = ParagraphStyle('Tip', parent=styles['Normal'],
    fontSize=10, textColor=colors.HexColor('#1a5276'),
    backColor=colors.HexColor('#eaf4fb'), fontName='Helvetica',
    leading=14, spaceAfter=4, leftIndent=12, borderPad=6)

footer_style = ParagraphStyle('Footer', parent=styles['Normal'],
    fontSize=8, textColor=colors.HexColor('#999999'),
    alignment=TA_CENTER, fontName='Helvetica')

story = []

# Header
story.append(Spacer(1, 0.3*cm))
story.append(Paragraph("YouTube Kanal-Strategie mit Claude", title_style))
story.append(Paragraph("Setup Guide — Schritt fuer Schritt", subtitle_style))
story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#c0392b'), spaceAfter=14))

# Was das ist
story.append(Paragraph("WAS DAS IST", h2_style))
story.append(Paragraph(
    "Du bekommst einen datengetriebenen YouTube-Strategen der deinen Kanal analysiert, "
    "einen konkreten Wachstumsplan erstellt und alles auf deine Nische zuschneidet.",
    body_style))
for f in [
    "Deinen Kanal analysiert und einen Wachstumsplan erstellt",
    "Skripte schreibt mit ElevenLabs Enhance-Anweisungen",
    "B-Roll Beschreibungen fuer KI-Video-Tools liefert",
    "Titel, Beschreibung und Hashtags automatisch mitliefert",
]:
    story.append(Paragraph(f"&#8226;  {f}", bullet_style))

story.append(Spacer(1, 0.3*cm))
story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#dddddd'), spaceAfter=8))

# Schritt 1
story.append(Paragraph("SCHRITT 1 — Statistik aus YouTube Studio holen", h2_style))
for i, s in enumerate([
    "Geh auf <b>studio.youtube.com</b>",
    'Klicke oben rechts auf das <b>Gemini-Symbol</b>',
    "Stelle die folgende Frage (Text unten kopieren):",
    "Kopiere die <b>komplette Antwort</b> von Gemini",
], 1):
    story.append(Paragraph(f"<b>{i}.</b>  {s}", bullet_style))

story.append(Spacer(1, 0.2*cm))
story.append(Paragraph("Gemini-Frage:", h3_style))
story.append(Paragraph(
    "Gib mir ein detailliertes Feedback zu meinem Kanal der letzten 90 Tage. "
    "Ich brauche: Gesamtaufrufe, Abonnentenwachstum, CTR pro Video, "
    "durchschnittliche Wiedergabedauer pro Video, wiederkehrende Zuschauer, "
    "und die Top 5 Videos mit je CTR und AVD. "
    "Ausserdem: Was kommentiert meine Community am haeufigsten?",
    code_style))

story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#dddddd'), spaceAfter=8))

# Schritt 2
story.append(Paragraph("SCHRITT 2 — Claude starten mit diesem Prompt", h2_style))
story.append(Paragraph("Kopiere als <b>erste Nachricht</b> an Claude:", body_style))
story.append(Paragraph(
    "Rolle & Persona: Du agierst als YouTube-Stratege fuer Kanal-Aufbau von Null. "
    "Keine Versprechen, nur echte Praxis.<br/><br/>"
    "Frage mich nach: 1. Nischen-Idee &nbsp; 2. Zielgruppe &nbsp; 3. Equipment &nbsp; 4. Wie ich auftreten will.<br/><br/>"
    "Dann erstelle einen wasserdiehten Launch-Plan mit 8-Wochen Upload-Kalender.",
    code_style))

story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#dddddd'), spaceAfter=8))

# Schritt 3
story.append(Paragraph("SCHRITT 3 — Kanal-Infos eingeben", h2_style))
data = [
    ['Info', 'Beispiel'],
    ['Nische', '"Fitness fuer Frauen ueber 40"'],
    ['Zielgruppe', '"Frauen 40-55, wenig Zeit, abnehmen ohne Gym"'],
    ['Equipment', 'Smartphone / Mikro / Vollsetup / 100% KI'],
    ['Presenter', 'Echtes Gesicht / Stimme only / Full AI / Faceless'],
]
t = Table(data, colWidths=[4.5*cm, 12*cm])
t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#c0392b')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
    ('FONTSIZE', (0,0), (-1,-1), 9),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#fafafa'), colors.HexColor('#f0f0f0')]),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cccccc')),
    ('PADDING', (0,0), (-1,-1), 7),
]))
story.append(t)

story.append(Spacer(1, 0.3*cm))
story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#dddddd'), spaceAfter=8))

# Schritt 4 + 5
story.append(Paragraph("SCHRITT 4 — Gemini-Statistik einfuegen", h2_style))
story.append(Paragraph(
    "Wenn Claude nach Kanal-Daten fragt — komplette Gemini-Antwort aus Schritt 1 einfuegen.",
    body_style))
story.append(Paragraph("Noch kein Kanal? Kein Problem — Claude startet auch von Null.", tip_style))

story.append(Spacer(1, 0.2*cm))
story.append(Paragraph("SCHRITT 5 — Skripte anfordern", h2_style))
story.append(Paragraph('Sag einfach: <b>"Schreib mir das Skript fuer Video 1."</b>', body_style))
for d in [
    "Vollstaendiges Skript mit Hook, Struktur und Outro",
    "ElevenLabs Enhance-Anweisungen (Pausen, Betonungen, Tempo)",
    "B-Roll Beschreibungen fuer KI-Video-Tools",
    "YouTube Titel, Beschreibung und Hashtags",
]:
    story.append(Paragraph(f"&#10003;  {d}", bullet_style))

story.append(Spacer(1, 0.3*cm))
story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#dddddd'), spaceAfter=8))

# Befehle
story.append(Paragraph("WICHTIGE BEFEHLE", h2_style))
cmd_data = [
    ['Was du sagst', 'Was passiert'],
    ['"Skript fuer [Thema]"', 'Vollstaendiges Video-Skript'],
    ['"Naechstes Thema"', 'Naechste Video-Idee aus dem Plan'],
    ['"YT Zeug dazu"', 'Titel, Beschreibung, Hashtags'],
    ['"Sprecher: Mann / Frau"', 'Stimme anpassen'],
]
ct = Table(cmd_data, colWidths=[7.5*cm, 9*cm])
ct.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1a1a2e')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTNAME', (0,1), (-1,-1), 'Courier'),
    ('FONTSIZE', (0,0), (-1,-1), 9),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#fafafa'), colors.HexColor('#f0f0f0')]),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cccccc')),
    ('PADDING', (0,0), (-1,-1), 7),
]))
story.append(ct)

story.append(Spacer(1, 0.5*cm))
story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#c0392b'), spaceAfter=10))
story.append(Paragraph("Erstellt von MediaAI-AT — github.com/MediaAI-AT/youtube-strategie-claude", footer_style))

doc.build(story)
print(f"PDF erstellt: {OUTPUT}")
