import json
from datetime import datetime
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.graphics.shapes import Drawing, Line, Rect, String


PROJECT_ROOT = Path(__file__).resolve().parent
METRICS_PATH = PROJECT_ROOT / "output" / "metrics" / "latest.json"
PYTEST_PATH = (
    PROJECT_ROOT / "output" / "execution_evidence" / "pytest_results.json"
)
FAILURE_PATH = (
    PROJECT_ROOT
    / "output"
    / "execution_evidence"
    / "failure_scenario_results.json"
)
REPORT_PATH = (
    PROJECT_ROOT
    / "output"
    / "reports"
    / "MetroMart_ETL_Data_Quality_Report.pdf"
)


class MetroMartDocTemplate(BaseDocTemplate):
    def __init__(self, filename: str, **kwargs):
        super().__init__(filename, **kwargs)
        frame = Frame(
            self.leftMargin,
            self.bottomMargin,
            self.width,
            self.height,
            id="normal",
        )
        self.addPageTemplates(
            PageTemplate(id="main", frames=frame, onPage=self._on_page)
        )

    def _on_page(self, canvas, doc) -> None:
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#334155"))
        canvas.drawString(
            doc.leftMargin,
            A4[1] - 28,
            "MetroMart – ETL & Data Quality Engineering Pipeline",
        )
        canvas.drawRightString(
            A4[0] - doc.rightMargin,
            24,
            f"Page {doc.page}",
        )
        canvas.restoreState()

    def afterFlowable(self, flowable) -> None:
        if isinstance(flowable, Paragraph) and flowable.style.name == "Heading1":
            text = flowable.getPlainText()
            key = f"h1-{self.seq.nextf('heading1')}"
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(text, key, level=0)
            self.notify("TOCEntry", (0, text, self.page, key))


def _heading(text: str, style) -> Paragraph:
    return Paragraph(text, style)


def _architecture_drawing() -> Drawing:
    drawing = Drawing(500, 150)
    labels = [
        "Raw files",
        "Schema validation",
        "Clean & quarantine",
        "Dedup & referential",
        "Transform",
        "Curated Parquet",
    ]
    x_positions = [10, 88, 166, 244, 322, 400]
    for index, (x, label) in enumerate(zip(x_positions, labels)):
        drawing.add(Rect(x, 60, 72, 42, fillColor=colors.HexColor("#E0F2FE")))
        drawing.add(
            String(
                x + 36,
                78,
                label,
                textAnchor="middle",
                fontName="Helvetica",
                fontSize=7,
            )
        )
        if index < len(labels) - 1:
            drawing.add(Line(x + 72, 81, x_positions[index + 1], 81))
    drawing.add(
        String(
            250,
            25,
            "Local simulation of a S3/Kinesis/Spark data lake",
            textAnchor="middle",
            fontName="Helvetica-Bold",
            fontSize=9,
        )
    )
    return drawing


def _flow_drawing() -> Drawing:
    drawing = Drawing(500, 170)
    nodes = [
        (10, 110, "Raw"),
        (120, 110, "Validate"),
        (230, 110, "Clean"),
        (340, 110, "Deduplicate"),
        (120, 30, "Quarantine"),
        (230, 30, "Transform"),
        (340, 30, "Curated"),
    ]
    for x, y, label in nodes:
        drawing.add(Rect(x, y, 90, 34, fillColor=colors.HexColor("#DCFCE7")))
        drawing.add(
            String(
                x + 45,
                y + 14,
                label,
                textAnchor="middle",
                fontName="Helvetica",
                fontSize=8,
            )
        )
    for start, end in [
        ((100, 127), (120, 127)),
        ((210, 127), (230, 127)),
        ((320, 127), (340, 127)),
        ((275, 110), (165, 64)),
        ((275, 110), (275, 64)),
        ((385, 110), (385, 64)),
    ]:
        drawing.add(Line(start[0], start[1], end[0], end[1]))
    return drawing


def _metric_table(metrics: dict) -> Table:
    data = [
        ["Dataset", "Input", "Accepted", "Rejected", "Duplicates", "DQ %"]
    ]
    for name, values in metrics["datasets"].items():
        data.append(
            [
                name,
                values["total_input_records"],
                values["accepted_records"],
                values["rejected_records"],
                values["duplicate_records"],
                values["data_quality_percentage"],
            ]
        )
    table = Table(data, repeatRows=1)
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 8),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ]
        )
    )
    return table


def generate_report() -> Path:
    if not METRICS_PATH.exists():
        raise RuntimeError("Pipeline metrics are required before PDF generation.")
    if not PYTEST_PATH.exists():
        raise RuntimeError("Pytest evidence is required before PDF generation.")
    metrics = json.loads(METRICS_PATH.read_text(encoding="utf-8"))
    pytest_evidence = json.loads(PYTEST_PATH.read_text(encoding="utf-8"))
    failure_evidence = (
        json.loads(FAILURE_PATH.read_text(encoding="utf-8"))
        if FAILURE_PATH.exists()
        else {"tests": []}
    )

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc = MetroMartDocTemplate(
        str(REPORT_PATH),
        pagesize=A4,
        rightMargin=54,
        leftMargin=54,
        topMargin=54,
        bottomMargin=54,
        title="MetroMart – ETL & Data Quality Engineering Pipeline",
    )
    styles = getSampleSampleStyles()
    story = []

    story.append(Spacer(1, 1.2 * inch))
    story.append(
        Paragraph(
            "MetroMart – ETL & Data Quality Engineering Pipeline",
            styles["Title"],
        )
    )
    story.append(Paragraph("Role: ETL & Data Quality Engineer", styles["Subtitle"]))
    story.append(Spacer(1, 0.5 * inch))
    story.append(
        Paragraph(
            f"Actual run ID: {metrics['run_id']}",
            styles["Normal"],
        )
    )
    story.append(
        Paragraph(
            f"Execution status: {metrics['execution_status']}",
            styles["Normal"],
        )
    )
    story.append(
        Paragraph(
            f"Execution end: {metrics['end_time']}",
            styles["Normal"],
        )
    )
    story.append(PageBreak())

    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle(
            name="TOCLevel1",
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            leftIndent=10,
        )
    ]
    story.append(Paragraph("Table of Contents", styles["Heading1"]))
    story.append(toc)
    story.append(PageBreak())

    chapters = [
        ("Abstract", "This report documents an actual local PySpark execution of the MetroMart ETL and data-quality pipeline."),
        ("Introduction", "MetroMart is a synthetic multi-city retail dataset used to demonstrate local ETL, quality controls, quarantine, and analytics-ready storage."),
        ("Business Problem", "Retail records arrive in multiple formats and contain duplicates, invalid values, and reference errors. The pipeline turns those records into trusted analytics datasets."),
        ("Project Objectives", "Validate schemas, clean and standardize records, quarantine rejected records, deduplicate business keys, calculate analytics fields, and produce reproducible metrics."),
        ("Scope of Implementation", "The implementation processes orders, payments, inventory events, delivery events, customer master, and stream events in local Spark mode."),
        ("Technology Stack", "Python 3.11, PySpark 3.5.1, Apache Spark, PyArrow, Pandas, Pytest, ReportLab, and Java 8 or Java 17."),
        ("System Architecture", "The pipeline follows a raw -> validation -> cleaning -> quarantine/deduplication -> referential checks -> transformation -> curated Parquet flow."),
        ("Dataset Description", "The source pack contains approximately 67,853 synthetic records, including deliberate duplicates and invalid cases."),
        ("Data Ingestion", "CSV files use explicit schemas. JSON Lines uses an explicit stream schema. Source filename, size, checksum, and run ID are recorded."),
        ("Schema Validation", "Required columns and unexpected columns are detected. Missing required columns are preserved as null and rejected by cleaning."),
        ("Data Cleaning", "Dataset-specific cleaners validate IDs, timestamps, monetary values, quantities, statuses, event types, and payload structure."),
        ("Data Standardisation", "Column names, channel values, statuses, methods, city names, and customer segments are normalized."),
        ("Deduplication", "The latest valid timestamp wins. JSON content provides a stable tie-breaker."),
        ("Data Transformation", "Gross and net amounts are calculated. Orders join customer attributes and aggregate payment information."),
        ("Data Quality Rules", "Completeness, uniqueness, validity, consistency, accuracy, and referential integrity are measured."),
        ("Quarantine Management", "Rejected records retain original fields, rejection reasons, processing timestamp, source dataset, and run ID."),
        ("Incremental Processing", "The ingestion ledger uses SHA-256 checksums and processing statuses. Completed files are skipped on later runs."),
        ("Streaming Simulation", "JSON Lines stream events are replay-safe by event ID. A checkpoint records latest event time and offset."),
        ("Curated Parquet Storage", "Curated outputs use Snappy compression and are read back after writing."),
        ("Failure-Injection Testing", "Duplicate delivery, late event, schema drift, partial failure, bad records, and permission policy scenarios are tested."),
        ("Performance and Operational Metrics", "The report uses actual execution duration, input/accepted/rejected counts, duplicate counts, quality percentage, and source freshness."),
        ("Testing Results", "The test evidence below is actual pytest output recorded by run_tests_and_report.py."),
        ("AWS Architecture Mapping", "The local folders map to S3 zones, the stream file maps to Kinesis, and local Spark maps to EMR or Glue."),
        ("Limitations", "The project runs in local mode and uses a local CSV ledger. It does not deploy AWS resources."),
        ("Future Enhancements", "Future work may add concurrent ledger locking, full IAM policy deployment, Kinesis integration, and a managed Spark runtime."),
        ("Conclusion", "The pipeline provides a reproducible local demonstration with actual quality metrics and test evidence."),
    ]

    for title, text in chapters:
        story.append(Paragraph(title, styles["Heading1"]))
        story.append(Paragraph(text, styles["Normal"]))
        if title == "System Architecture":
            story.append(_architecture_drawing())
        if title == "Data Ingestion":
            story.append(_flow_drawing())
        if title == "Performance and Operational Metrics":
            story.append(_metric_table(metrics))
            story.append(Spacer(1, 10))
            summary = [
                ["Metric", "Actual value"],
                ["Run ID", metrics["run_id"]],
                ["Status", metrics["execution_status"]],
                ["Input", metrics["total_input_records"]],
                ["Accepted", metrics["accepted_records"]],
                ["Rejected", metrics["rejected_records"]],
                ["Duplicates", metrics["duplicate_records"]],
                ["DQ percentage", metrics["data_quality_percentage"]],
                ["Duration seconds", metrics["execution_duration_seconds"]],
                ["Curated datasets", metrics["curated_datasets_generated"]],
                ["Quarantine datasets", metrics["quarantine_datasets_generated"]],
            ]
            table = Table(summary)
            table.setStyle(
                TableStyle(
                    [
                        ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
                        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
                        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ]
                )
            )
            story.append(table)
        if title == "Testing Results":
            story.append(
                Paragraph(
                    f"pytest status: {pytest_evidence['status']} "
                    f"(return code {pytest_evidence['return_code']})",
                    styles["Normal"],
                )
            )
            story.append(
                Paragraph(
                    pytest_evidence["stdout"][-3000:].replace("\n", "<br/>"),
                    styles["Code"],
                )
            )
        if title == "Failure-Injection Testing" and failure_evidence["tests"]:
            failure_rows = [["Test", "Expected", "Actual", "Status"]]
            for item in failure_evidence["tests"]:
                failure_rows.append(
                    [
                        item["test_name"],
                        item["expected_result"],
                        item["actual_result"],
                        item["status"],
                    ]
                )
            story.append(Table(failure_rows, repeatRows=1))
        story.append(PageBreak())

    doc.multiBuild(story)
    return REPORT_PATH


def getSampleSampleStyles():
    styles = getSampleStyleSheet()
    styles["Title"].alignment = TA_CENTER
    styles["Title"].fontSize = 24
    styles.add(
        ParagraphStyle(
            name="Subtitle",
            parent=styles["Normal"],
            fontSize=14,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#475569"),
        )
    )
    styles["Code"].fontName = "Courier"
    styles["Code"].fontSize = 7
    styles["Code"].leading = 9
    styles["Heading1"].textColor = colors.HexColor("#0F172A")
    return styles


if __name__ == "__main__":
    print(generate_report())

