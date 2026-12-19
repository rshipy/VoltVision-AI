
from io import BytesIO
from datetime import datetime

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_pdf_report(df, insights):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=1.5 * cm,
        leftMargin=1.5 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm
    )

    styles = getSampleStyleSheet()
    story = []

    # Title
    story.append(
        Paragraph("VoltVision AI", styles["Title"])
    )

    story.append(
        Paragraph(
            "Electricity Analytics & Business Intelligence Report",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            "Generated on: " + datetime.now().strftime(
                "%d-%m-%Y %H:%M"
            ),
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    # Key performance indicators
    story.append(
        Paragraph("1. Business Overview", styles["Heading2"])
    )

    total_consumption = df["units_kwh"].sum()
    total_revenue = df["bill_amount"].sum()
    total_customers = df["customer_id"].nunique()
    average_usage = df["units_kwh"].mean()

    kpi_data = [
        ["Metric", "Value"],
        ["Total Consumption", f"{total_consumption:,.2f} kWh"],
        ["Total Revenue", f"Rs. {total_revenue:,.2f}"],
        ["Total Customers", str(total_customers)],
        ["Average Usage", f"{average_usage:,.2f} kWh"]
    ]

    table = Table(kpi_data, colWidths=[8 * cm, 8 * cm])

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#172554")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
    ]))

    story.append(table)
    story.append(Spacer(1, 20))

    # Regional analysis
    story.append(
        Paragraph("2. Region-wise Consumption", styles["Heading2"])
    )

    region_data = [
        ["Region", "Consumption (kWh)"]
    ]

    region_usage = df.groupby("region")["units_kwh"].sum()

    for region, usage in region_usage.items():
        region_data.append([str(region), f"{usage:,.2f}"])

    region_table = Table(
        region_data,
        colWidths=[8 * cm, 8 * cm]
    )

    region_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#172554")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 7),
    ]))

    story.append(region_table)
    story.append(Spacer(1, 20))

    # Customer analysis
    story.append(
        Paragraph("3. Customer Type Analysis", styles["Heading2"])
    )

    category_data = [
        ["Customer Type", "Consumption (kWh)", "Revenue (Rs.)"]
    ]

    category_summary = df.groupby("customer_type").agg(
        consumption=("units_kwh", "sum"),
        revenue=("bill_amount", "sum")
    )

    for category, row in category_summary.iterrows():
        category_data.append([
            str(category),
            f"{row['consumption']:,.2f}",
            f"{row['revenue']:,.2f}"
        ])

    category_table = Table(
        category_data,
        colWidths=[5 * cm, 5.5 * cm, 5.5 * cm]
    )

    category_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#172554")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 7),
    ]))

    story.append(category_table)
    story.append(Spacer(1, 20))

    # Business insights
    story.append(
        Paragraph("4. AI Business Insights", styles["Heading2"])
    )

    for insight in insights:
        story.append(
            Paragraph(str(insight), styles["Normal"])
        )
        story.append(Spacer(1, 8))

    # Dataset information
    story.append(Spacer(1, 15))
    story.append(
        Paragraph("5. Dataset Information", styles["Heading2"])
    )

    story.append(
        Paragraph(
            f"Total records analyzed: {len(df)}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            "Note: This project uses simulated electricity data "
            "for academic and demonstration purposes. "
            "The automated insights are based on the supplied dataset.",
            styles["Normal"]
        )
    )

    document.build(story)

    pdf_data = buffer.getvalue()
    buffer.close()

    return pdf_data
