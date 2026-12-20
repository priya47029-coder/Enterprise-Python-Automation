
import os
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)


class PDFReportGenerator:
    """Generate professional weather PDF reports."""

    def __init__(self, output_dir="reports"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def generate_report(self, weather_data):
        """Create and save a weather PDF report."""

        city = weather_data.get("city", "Unknown")
        safe_city = "".join(
            char if char.isalnum() or char in "-_" else "_"
            for char in city
        )

        filename = (
            f"{safe_city}_weather_report_"
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        )

        filepath = os.path.join(self.output_dir, filename)

        document = SimpleDocTemplate(
            filepath,
            pagesize=A4,
            rightMargin=20 * mm,
            leftMargin=20 * mm,
            topMargin=20 * mm,
            bottomMargin=20 * mm
        )

        styles = getSampleStyleSheet()

        title_style = ParagraphStyle(
            "CustomTitle",
            parent=styles["Title"],
            fontSize=22,
            textColor=colors.HexColor("#174A7E"),
            alignment=TA_CENTER,
            spaceAfter=15
        )

        heading_style = ParagraphStyle(
            "CustomHeading",
            parent=styles["Heading2"],
            textColor=colors.HexColor("#174A7E"),
            spaceBefore=12,
            spaceAfter=8
        )

        story = []

        # Report title
        story.append(
            Paragraph("WEATHER AUTOMATION REPORT", title_style)
        )

        story.append(
            Paragraph(
                f"<b>Location:</b> {city}, "
                f"{weather_data.get('country', 'Unknown')}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Generated on:</b> "
                f"{weather_data.get('report_date', 'Unknown')} "
                f"at {weather_data.get('report_time', 'Unknown')}",
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 15))

        # Current weather section
        story.append(
            Paragraph("1. Current Weather Information", heading_style)
        )

        current_data = [
            ["Weather Parameter", "Value"],
            ["Temperature", f"{weather_data.get('temperature')} °C"],
            ["Feels Like", f"{weather_data.get('feels_like')} °C"],
            ["Humidity", f"{weather_data.get('humidity')} %"],
            ["Wind Speed", f"{weather_data.get('wind_speed')} km/h"],
            ["Precipitation", f"{weather_data.get('precipitation')} mm"],
            ["Weather Condition", weather_data.get("condition", "Unknown")]
        ]

        current_table = Table(
            current_data,
            colWidths=[75 * mm, 85 * mm]
        )

        current_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#174A7E")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8),
            ("BACKGROUND", (0, 1), (-1, -1),
             colors.HexColor("#EAF2F8"))
        ]))

        story.append(current_table)
        story.append(Spacer(1, 20))

        # Forecast section
        story.append(
            Paragraph("2. Seven-Day Weather Forecast", heading_style)
        )

        forecast_data = [
            ["Date", "Min °C", "Max °C", "Condition", "Rain %"]
        ]

        for day in weather_data.get("forecast", []):
            forecast_data.append([
                str(day.get("date", "N/A")),
                str(day.get("min_temperature", "N/A")),
                str(day.get("max_temperature", "N/A")),
                str(day.get("condition", "Unknown")),
                str(day.get("rain_probability", "N/A"))
            ])

        forecast_table = Table(
            forecast_data,
            colWidths=[30 * mm, 22 * mm, 22 * mm, 48 * mm, 25 * mm],
            repeatRows=1
        )

        forecast_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#174A7E")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 6),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("BACKGROUND", (0, 1), (-1, -1),
             colors.HexColor("#EAF2F8"))
        ]))

        story.append(forecast_table)
        story.append(Spacer(1, 20))

        # Footer
        story.append(
            Paragraph(
                "Generated automatically using Enterprise Python "
                "Automation. Weather data provided by Open-Meteo.",
                styles["Italic"]
            )
        )

        document.build(story)

        return filepath
