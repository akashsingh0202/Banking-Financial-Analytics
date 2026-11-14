
from pathlib import Path
import re

from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Table,
    TableStyle,
    HRFlowable,
    KeepTogether
)


# ==========================================
# 1. PROJECT DIRECTORY SETUP
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

DOCS_DIR = PROJECT_DIR / "docs"

OUTPUT_FILE = (
    PROJECT_DIR
    / "reports"
    / "figures"
    / "Banking_Financial_Analytics_Report.pdf"
)


# ==========================================
# 2. DOCUMENTATION FILES
# ==========================================

DOCUMENT_FILES = [
    "01_project_overview.md",
    "02_dataset_documentation.md",
    "03_project_methodology.md",
    "04_business_insights.md",
    "05_business_recommendations.md",
    "06_sql_analysis_documentation.md",
    "07_python_analysis_documentation.md",
    "08_project_conclusion.md"
]


# ==========================================
# 3. CHECK REQUIRED FILES
# ==========================================

missing_files = []

for file_name in DOCUMENT_FILES:

    file_path = DOCS_DIR / file_name

    if not file_path.exists():
        missing_files.append(file_name)

if missing_files:

    print("\nERROR: Documentation files missing!")

    for file_name in missing_files:
        print("-", file_name)

    raise FileNotFoundError(
        "Please verify documentation filenames."
    )


# ==========================================
# 4. CREATE OUTPUT DIRECTORY
# ==========================================

OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)


# ==========================================
# 5. PDF DOCUMENT CONFIGURATION
# ==========================================

pdf = SimpleDocTemplate(
    str(OUTPUT_FILE),
    pagesize=A4,
    rightMargin=0.65 * inch,
    leftMargin=0.65 * inch,
    topMargin=0.70 * inch,
    bottomMargin=0.65 * inch,
    title="Banking & Financial Analytics",
    author="Banking & Financial Analytics Project",
    subject="Final Data Analytics Project Report"
)


# ==========================================
# 6. PDF STYLES
# ==========================================

styles = getSampleStyleSheet()


styles.add(
    ParagraphStyle(
        name="CoverTitleCustom",
        parent=styles["Title"],
        fontSize=25,
        leading=34,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#17365D"),
        spaceAfter=20
    )
)


styles.add(
    ParagraphStyle(
        name="CoverSubtitleCustom",
        parent=styles["Normal"],
        fontSize=13,
        leading=20,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#555555")
    )
)


styles.add(
    ParagraphStyle(
        name="SectionHeadingCustom",
        parent=styles["Heading1"],
        fontSize=17,
        leading=23,
        textColor=colors.HexColor("#17365D"),
        spaceBefore=14,
        spaceAfter=10,
        keepWithNext=True
    )
)


styles.add(
    ParagraphStyle(
        name="SubHeadingCustom",
        parent=styles["Heading2"],
        fontSize=13,
        leading=18,
        textColor=colors.HexColor("#2874A6"),
        spaceBefore=10,
        spaceAfter=6,
        keepWithNext=True
    )
)


styles.add(
    ParagraphStyle(
        name="SmallHeadingCustom",
        parent=styles["Heading3"],
        fontSize=11,
        leading=15,
        textColor=colors.HexColor("#34495E"),
        spaceBefore=8,
        spaceAfter=5,
        keepWithNext=True
    )
)


styles.add(
    ParagraphStyle(
        name="BodyCustom",
        parent=styles["BodyText"],
        fontSize=9.5,
        leading=14,
        alignment=0,
        spaceAfter=7
    )
)


styles.add(
    ParagraphStyle(
        name="BulletCustom",
        parent=styles["BodyText"],
        fontSize=9.5,
        leading=14,
        leftIndent=14,
        firstLineIndent=-9,
        spaceAfter=5
    )
)


styles.add(
    ParagraphStyle(
        name="TableCellCustom",
        parent=styles["BodyText"],
        fontSize=8,
        leading=11
    )
)


# ==========================================
# 7. STORY CONTAINER
# ==========================================

story = []


# ==========================================
# 8. MARKDOWN TEXT FORMATTING
# ==========================================

def format_text(text):

    text = escape(text.strip())

    text = re.sub(
        r"\*\*(.*?)\*\*",
        r"<b>\1</b>",
        text
    )

    text = re.sub(
        r"\*(.*?)\*",
        r"<i>\1</i>",
        text
    )

    text = re.sub(
        r"`(.*?)`",
        r'<font name="Courier">\1</font>',
        text
    )

    return text


# ==========================================
# 9. TABLE CREATION
# ==========================================

def create_table(rows):

    data = []

    for row in rows:

        formatted_row = []

        for cell in row:

            formatted_row.append(
                Paragraph(
                    format_text(cell),
                    styles["TableCellCustom"]
                )
            )

        data.append(formatted_row)

    column_count = max(len(row) for row in data)

    for row in data:

        while len(row) < column_count:
            row.append("")

    table = Table(
        data,
        repeatRows=1,
        hAlign="LEFT"
    )

    table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.HexColor("#17365D")
            ),

            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),

            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.HexColor("#BFC9D2")
            ),

            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "TOP"
            ),

            (
                "LEFTPADDING",
                (0, 0),
                (-1, -1),
                6
            ),

            (
                "RIGHTPADDING",
                (0, 0),
                (-1, -1),
                6
            ),

            (
                "TOPPADDING",
                (0, 0),
                (-1, -1),
                6
            ),

            (
                "BOTTOMPADDING",
                (0, 0),
                (-1, -1),
                6
            )
        ])
    )

    return table


# ==========================================
# 10. MARKDOWN TO PDF CONVERSION
# ==========================================

def add_markdown_content(content):

    lines = content.splitlines()

    paragraph_lines = []

    table_rows = []

    def flush_paragraph():

        if paragraph_lines:

            paragraph = " ".join(paragraph_lines)

            story.append(
                Paragraph(
                    format_text(paragraph),
                    styles["BodyCustom"]
                )
            )

            paragraph_lines.clear()


    def flush_table():

        if table_rows:

            story.append(
                create_table(table_rows)
            )

            story.append(
                Spacer(1, 10)
            )

            table_rows.clear()


    for line in lines:

        line = line.strip()

        if not line:

            flush_paragraph()
            flush_table()

            continue


        # Markdown table
        if line.startswith("|"):

            flush_paragraph()

            if re.match(
                r"^\|[\s\-:|]+\|$",
                line
            ):
                continue

            cells = [
                cell.strip()
                for cell in line.strip("|").split("|")
            ]

            table_rows.append(cells)

            continue


        flush_table()


        # Main heading
        if line.startswith("# "):

            flush_paragraph()

            story.append(
                Paragraph(
                    format_text(line[2:]),
                    styles["SectionHeadingCustom"]
                )
            )


        # Subheading
        elif line.startswith("## "):

            flush_paragraph()

            story.append(
                Paragraph(
                    format_text(line[3:]),
                    styles["SubHeadingCustom"]
                )
            )


        # Small heading
        elif line.startswith("### "):

            flush_paragraph()

            story.append(
                Paragraph(
                    format_text(line[4:]),
                    styles["SmallHeadingCustom"]
                )
            )


        # Bullet list
        elif line.startswith("- ") or line.startswith("* "):

            flush_paragraph()

            item = line[2:]

            story.append(
                Paragraph(
                    "&#8226; " + format_text(item),
                    styles["BulletCustom"]
                )
            )


        # Numbered list
        elif re.match(r"^\d+\.\s", line):

            flush_paragraph()

            item = re.sub(
                r"^\d+\.\s",
                "",
                line
            )

            story.append(
                Paragraph(
                    format_text(item),
                    styles["BulletCustom"]
                )
            )


        # Normal paragraph
        else:

            paragraph_lines.append(line)


    flush_paragraph()

    flush_table()


# ==========================================
# 11. PROFESSIONAL COVER PAGE
# ==========================================

story.append(
    Spacer(1, 1.8 * inch)
)


story.append(
    Paragraph(
        "BANKING & FINANCIAL ANALYTICS",
        styles["CoverTitleCustom"]
    )
)


story.append(
    HRFlowable(
        width="75%",
        thickness=2,
        color=colors.HexColor("#2874A6"),
        hAlign="CENTER"
    )
)


story.append(
    Spacer(1, 25)
)


story.append(
    Paragraph(
        "END-TO-END DATA ANALYTICS PROJECT",
        styles["CoverSubtitleCustom"]
    )
)


story.append(
    Spacer(1, 30)
)


story.append(
    Paragraph(
        "Python  |  MySQL  |  SQL  |  Power BI",
        styles["CoverSubtitleCustom"]
    )
)


story.append(
    Spacer(1, 1.5 * inch)
)


story.append(
    Paragraph(
        "FINAL PROJECT REPORT",
        ParagraphStyle(
            name="CoverFooterCustom",
            parent=styles["Normal"],
            alignment=TA_CENTER,
            fontSize=12,
            textColor=colors.HexColor("#17365D")
        )
    )
)


story.append(PageBreak())


# ==========================================
# 12. ADD DOCUMENTATION CONTENT
# ==========================================

for index, file_name in enumerate(DOCUMENT_FILES):

    file_path = DOCS_DIR / file_name

    print(f"Reading: {file_name}")

    content = file_path.read_text(
        encoding="utf-8"
    )

    if not content.strip():

        print(f"WARNING: Empty file - {file_name}")

        continue

    add_markdown_content(content)

    if index < len(DOCUMENT_FILES) - 1:

        story.append(PageBreak())


# ==========================================
# 13. PAGE NUMBER AND FOOTER
# ==========================================

def add_page_number(canvas, document):

    canvas.saveState()

    canvas.setFont(
        "Helvetica",
        8
    )

    canvas.setFillColor(
        colors.HexColor("#666666")
    )

    canvas.drawCentredString(
        A4[0] / 2,
        0.35 * inch,
        f"Banking & Financial Analytics | Page {document.page}"
    )

    canvas.restoreState()


# ==========================================
# 14. GENERATE FINAL PDF
# ==========================================

print("\nGenerating final project report...")

pdf.build(
    story,
    onFirstPage=add_page_number,
    onLaterPages=add_page_number
)


# ==========================================
# 15. FINAL VERIFICATION
# ==========================================

if OUTPUT_FILE.exists():

    file_size = OUTPUT_FILE.stat().st_size

    print("\n======================================")
    print("PDF GENERATED SUCCESSFULLY!")
    print("======================================")

    print(f"File Name: {OUTPUT_FILE.name}")

    print(f"File Size: {file_size / 1024:.2f} KB")

    print(f"Location: {OUTPUT_FILE}")

else:

    print("ERROR: PDF generation failed!")
