"""Generate Tableau Workbook Spec PDF for hospital staffing case study."""
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable,
    KeepTogether, ListFlowable, ListItem
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER

NAVY = HexColor("#111827")
BLUE = HexColor("#2563eb")
LIGHT = HexColor("#f8fafc")
BORDER = HexColor("#d1d5db")
MUTED = HexColor("#6b7280")
INK = HexColor("#374151")

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "title", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=20,
    textColor=NAVY, spaceAfter=4, alignment=TA_LEFT)
subtitle_style = ParagraphStyle(
    "subtitle", parent=styles["Normal"], fontName="Helvetica", fontSize=11,
    textColor=MUTED, spaceAfter=16)
h2 = ParagraphStyle(
    "h2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=13,
    textColor=BLUE, spaceBefore=16, spaceAfter=6)
body = ParagraphStyle(
    "body", parent=styles["Normal"], fontName="Helvetica", fontSize=9.5,
    textColor=INK, leading=13, spaceAfter=6)
code_style = ParagraphStyle(
    "code", parent=styles["Normal"], fontName="Courier", fontSize=8.5,
    textColor=NAVY, leading=11, leftIndent=10, rightIndent=10,
    backColor=LIGHT, borderColor=BORDER, borderWidth=0.5, borderPadding=6,
    spaceBefore=2, spaceAfter=6)
small = ParagraphStyle(
    "small", parent=styles["Normal"], fontName="Helvetica", fontSize=8,
    textColor=MUTED, leading=10, spaceAfter=4)

doc = SimpleDocTemplate(
    "Tableau_Workbook_Spec_Hospital_Staffing.pdf",
    pagesize=letter, leftMargin=0.75*inch, rightMargin=0.75*inch,
    topMargin=0.7*inch, bottomMargin=0.7*inch,
    title="Tableau Workbook Spec — Hospital Staffing Dashboard",
    author="Michael Bimira")

story = []

# Header
story.append(Paragraph("Tableau Workbook Spec", title_style))
story.append(Paragraph(
    "Hospital Staffing Operations Dashboard · Synthetic dataset · Not real hospital data", subtitle_style))
story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=10))

# 1. Overview
story.append(Paragraph("1. Overview", h2))
story.append(Paragraph(
    "A Tableau-ready dashboard for hospital operations leaders to monitor staffing health across "
    "five units. Replaces manual multi-system reporting with a single view of staffing gaps, overtime, "
    "agency spend, and patient-to-staff ratios.", body))
story.append(Paragraph(
    "<b>Dataset:</b> staffing_shifts.csv — 1,890 shifts across 5 units (ICU, Med-Surg, ER, Stepdown, Oncology), "
    "Jan–Jun 2025 (synthetic).", body))
story.append(Paragraph(
    "<b>Columns:</b> shift_id, date, unit, shift_type, staff_scheduled, staff_actual, patients, overtime_hours, "
    "agency_staff, labor_cost_usd", body))

# 2. Data source
story.append(Paragraph("2. Data Source", h2))
story.append(Paragraph(
    "Connection type: Text file (CSV) / published data source<br/>"
    "File: staffing_shifts.csv<br/>"
    "Refresh: Manual or scheduled extract refresh", body))

# 3. Calculated fields
story.append(Paragraph("3. Calculated Fields", h2))

calc_rows = [
    ["Field", "Formula", "Purpose"],
    ["Staffing Status",
     'IF [Staff Actual] &lt; [Staff Scheduled] THEN "Understaffed"<br/>ELSEIF [Staff Actual] = [Staff Scheduled] THEN "Covered"<br/>ELSE "Overstaffed" END',
     "Categorizes each shift; drives understaffed share KPI and color-coding"],
    ["Patient-to-Staff Ratio",
     "[Patients] / [Staff Actual]",
     "Patients per actual staff member; aggregated by unit for severity bar chart"],
    ["Staffing Gap",
     "[Staff Scheduled] - [Staff Actual]",
     "Scheduled minus actual staff; negative = understaffed"],
    ["Overtime Threshold Flag",
     'IF [Overtime Hours] &gt; [OT Threshold Parameter] THEN "Above Threshold"<br/>ELSE "Within Threshold" END',
     "Flags shifts exceeding user-set OT parameter (default 8 hrs)"],
]

calc_data = [[Paragraph(f"<b>{c}</b>", body) if i == 0 else Paragraph(c, body) for c in row] for i, row in enumerate(calc_rows)]
calc_table = Table(calc_data, colWidths=[1.35*inch, 3.3*inch, 2.0*inch])
calc_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), BLUE),
    ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
    ("BACKGROUND", (0, 1), (-1, -1), LIGHT),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
]))
story.append(calc_table)

# 4. Parameters
story.append(Paragraph("4. Parameters", h2))
param_rows = [
    ["Parameter", "Type", "Allowed Values", "Default", "Used In"],
    ["OT Threshold", "Float", "Any positive number", "8", "Overtime Threshold Flag"],
    ["Staffing Target", "Integer", "Any positive number", "100%", "Staffing gap KPI band"],
]
param_data = [[Paragraph(f"<b>{c}</b>", body) if i == 0 else Paragraph(c, body) for c in row] for i, row in enumerate(param_rows)]
param_table = Table(param_data, colWidths=[1.3*inch, 0.7*inch, 1.9*inch, 0.8*inch, 1.9*inch])
param_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), BLUE),
    ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
    ("BACKGROUND", (0, 1), (-1, -1), LIGHT),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(param_table)

# 5. Sheets
story.append(Paragraph("5. Worksheets", h2))
sheet_rows = [
    ["Sheet", "Type", "Description"],
    ["KPI Scorecard", "Text tables", "6 KPIs: shifts, understaffed %, OT hours, agency shifts, labor cost, avg patient:staff"],
    ["Staffing Gap by Unit", "Bar chart", "Avg staffing gap by unit, color-coded by severity"],
    ["Patient-to-Staff by Unit", "Bar chart", "Avg patient-to-staff ratio by unit, color-coded (red &gt; 2.5)"],
    ["Overtime by Month", "Line chart", "OT hours trend over 6 months with threshold reference line"],
    ["Labor Cost by Shift Type", "Bar chart", "Cost by Day / Evening / Night shifts"],
]
sheet_data = [[Paragraph(f"<b>{c}</b>", body) if i == 0 else Paragraph(c, body) for c in row] for i, row in enumerate(sheet_rows)]
sheet_table = Table(sheet_data, colWidths=[1.8*inch, 1.0*inch, 3.8*inch])
sheet_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), BLUE),
    ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
    ("BACKGROUND", (0, 1), (-1, -1), LIGHT),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(sheet_table)

# 6. Dashboard layout
story.append(Paragraph("6. Dashboard Layout", h2))
story.append(Paragraph(
    "Single dashboard, ~1000×700 px, tiled layout:", body))
layout_items = [
    "Top row: 6 KPI scorecards (2×3 grid)",
    "Middle-left: Staffing Gap by Unit bar chart",
    "Middle-right: Overtime by Month line chart",
    "Bottom-left: Patient-to-Staff by Unit bar chart",
    "Bottom-right: Labor Cost by Shift Type bar chart",
    "Right sidebar: Filters — Unit (multi-select), Shift Type (single-select), Month (range)",
    "Top-right: OT Threshold parameter control",
]
story.append(ListFlowable(
    [ListItem(Paragraph(i, body), leftIndent=10) for i in layout_items],
    bulletType="bullet", start="•", leftIndent=14, bulletFontSize=8))

# 7. Filters
story.append(Paragraph("7. Filters", h2))
filter_rows = [
    ["Filter", "Field", "Type", "Applies To"],
    ["Unit", "Unit", "Multi-select (dropdown)", "All sheets"],
    ["Shift Type", "Shift Type", "Single-select (dropdown)", "All sheets"],
    ["Month", "Date", "Range (slider)", "All sheets"],
]
filter_data = [[Paragraph(f"<b>{c}</b>", body) if i == 0 else Paragraph(c, body) for c in row] for i, row in enumerate(filter_rows)]
filter_table = Table(filter_data, colWidths=[1.0*inch, 1.0*inch, 1.6*inch, 3.0*inch])
filter_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), BLUE),
    ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
    ("BACKGROUND", (0, 1), (-1, -1), LIGHT),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(filter_table)

# 8. Key insights
story.append(Paragraph("8. Expected Insights", h2))
insight_items = [
    "ER is the staffing pressure point — highest patient-to-staff ratio (2.94) and most agency shifts (78)",
    "ICU drives overtime — highest OT hours (979) across all units",
    "Evening shifts cost the most — $609,946 labor cost, highest of Day / Evening / Night",
    "Understaffed share of all shifts quantified at a glance via KPI card",
]
story.append(ListFlowable(
    [ListItem(Paragraph(i, body), leftIndent=10) for i in insight_items],
    bulletType="bullet", start="•", leftIndent=14, bulletFontSize=8))

# Footer
story.append(Spacer(1, 14))
story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER, spaceAfter=6))
story.append(Paragraph(
    "Prepared by Michael Bimira — Data Analyst &amp; Applied AI Generalist · Phoenix, AZ<br/>"
    "mikebimira@gmail.com · linkedin.com/in/michael-bimira-77779a372 · github.com/mbimira", small))
story.append(Paragraph(
    "Synthetic data — not real hospital data. For portfolio demonstration purposes only.", small))

doc.build(story)
print("PDF built: Tableau_Workbook_Spec_Hospital_Staffing.pdf")
