import pandas as pd
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet


def generate_excel_report(df: pd.DataFrame) -> BytesIO:
    """Generate Excel report from DataFrame."""
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name="Report")
    output.seek(0)
    return output


def generate_pdf_report(df: pd.DataFrame, title="Dashboard Report") -> BytesIO:
    """Generate a formatted PDF report using reportlab."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph(title, styles['Title']))
    elements.append(Spacer(1, 12))

    elements.append(Paragraph(f"Rows: {len(df)}", styles['Normal']))
    elements.append(Paragraph(f"Columns: {', '.join(df.columns)}", styles['Normal']))
    elements.append(Spacer(1, 12))

    preview = df.head(10).round(2)
    table_data = [preview.columns.tolist()] + preview.values.tolist()
    table = Table(table_data)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ]))
    elements.append(table)

    doc.build(elements)
    buffer.seek(0)
    return buffer
