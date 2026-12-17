"""Generate an A4 Portrait class-wise Half-Yearly Exam subject-wise PDF (UKG to Class 5)."""

from __future__ import annotations

import json
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

pt = 1.0

ROOT = Path(__file__).resolve().parent.parent
JSON_DIR = ROOT / "public" / "json"
LOGO_PATH = ROOT / "public" / "images" / "logo.png"
OUT_PDF = ROOT / "Result" / "Half_Yearly_Exam_2026-27_Complete_List.pdf"

CLASSES_SPEC = [
    {
        "key": "ukg",
        "label": "UKG",
        "students_file": JSON_DIR / "ukg" / "ukg_students.json",
        "hy_file": JSON_DIR / "ukg" / "half_yearly.json",
        "subjects": [
            {"key": "hindi", "title": "HINDI", "written_max": 35, "oral_max": 35, "total_max": 70},
            {"key": "english", "title": "ENGLISH", "written_max": 35, "oral_max": 35, "total_max": 70},
            {"key": "mathematics", "title": "MATHS", "written_max": 35, "oral_max": 35, "total_max": 70},
        ],
    },
    {
        "key": "class1",
        "label": "Class 1",
        "students_file": JSON_DIR / "class1" / "class1_students.json",
        "hy_file": JSON_DIR / "class1" / "half_yearly.json",
        "subjects": [
            {"key": "hindi", "title": "HINDI", "written_max": 35, "oral_max": 35, "total_max": 70},
            {"key": "english", "title": "ENGLISH", "written_max": 35, "oral_max": 35, "total_max": 70},
            {"key": "mathematics", "title": "MATHS", "written_max": 35, "oral_max": 35, "total_max": 70},
        ],
    },
    {
        "key": "class2",
        "label": "Class 2",
        "students_file": JSON_DIR / "class2" / "class2_students.json",
        "hy_file": JSON_DIR / "class2" / "half_yearly.json",
        "subjects": [
            {"key": "hindi", "title": "HINDI", "written_max": 35, "oral_max": 35, "total_max": 70},
            {"key": "english", "title": "ENGLISH", "written_max": 35, "oral_max": 35, "total_max": 70},
            {"key": "mathematics", "title": "MATHS", "written_max": 35, "oral_max": 35, "total_max": 70},
            {"key": "evs", "title": "EVS", "written_max": 35, "oral_max": 35, "total_max": 70},
        ],
    },
    {
        "key": "class3",
        "label": "Class 3",
        "students_file": JSON_DIR / "class3" / "class3_students.json",
        "hy_file": JSON_DIR / "class3" / "half_yearly.json",
        "subjects": [
            {"key": "hindi", "title": "HINDI", "written_max": 50, "oral_max": 20, "total_max": 70},
            {"key": "english", "title": "ENGLISH", "written_max": 50, "oral_max": 20, "total_max": 70},
            {"key": "mathematics", "title": "MATHS", "written_max": 50, "oral_max": 20, "total_max": 70},
            {"key": "evs", "title": "EVS", "written_max": 50, "oral_max": 20, "total_max": 70},
        ],
    },
    {
        "key": "class4",
        "label": "Class 4",
        "students_file": JSON_DIR / "class4" / "class4_students.json",
        "hy_file": JSON_DIR / "class4" / "half_yearly.json",
        "subjects": [
            {"key": "hindi", "title": "HINDI", "written_max": 50, "oral_max": 20, "total_max": 70},
            {"key": "english", "title": "ENGLISH", "written_max": 50, "oral_max": 20, "total_max": 70},
            {"key": "mathematics", "title": "MATHS", "written_max": 50, "oral_max": 20, "total_max": 70},
            {"key": "evs", "title": "EVS", "written_max": 50, "oral_max": 20, "total_max": 70},
        ],
    },
    {
        "key": "class5",
        "label": "Class 5",
        "students_file": JSON_DIR / "class5" / "class5_students.json",
        "hy_file": JSON_DIR / "class5" / "half_yearly.json",
        "subjects": [
            {"key": "hindi", "title": "HINDI", "written_max": 50, "oral_max": 20, "total_max": 70},
            {"key": "english", "title": "ENGLISH", "written_max": 50, "oral_max": 20, "total_max": 70},
            {"key": "mathematics", "title": "MATHS", "written_max": 50, "oral_max": 20, "total_max": 70},
            {"key": "evs", "title": "EVS", "written_max": 50, "oral_max": 20, "total_max": 70},
        ],
    },
]

NAVY = colors.HexColor("#0f2854")
INDIGO = colors.HexColor("#1e3a8a")
SLATE_900 = colors.HexColor("#0f172a")
SLATE_700 = colors.HexColor("#334155")
SLATE_500 = colors.HexColor("#64748b")
SLATE_200 = colors.HexColor("#cbd5e1")
SLATE_100 = colors.HexColor("#f1f5f9")
SLATE_50 = colors.HexColor("#f8fafc")
TOT_BG = colors.HexColor("#eef2ff")
RED_ABSENT = colors.HexColor("#b91c1c")


def norm_name(s: str | None) -> str:
    """Normalize student name for matching across JSON files."""
    if not s:
        return ""
    return "".join(ch for ch in s.lower() if ch.isalnum())


def fmt_num(val: int | float | None) -> str:
    """Format mark integer/float cleanly or dash for null."""
    if val is None:
        return "—"
    if isinstance(val, float) and val.is_integer():
        return str(int(val))
    return str(val)


def find_hy_record(student: dict, hy_rows: list[dict]) -> dict | None:
    """Match student in half_yearly.json with exact match before any fallback."""
    s_norm = norm_name(student.get("student_name"))
    s_roll = str(student.get("roll_no", "")).strip()

    for row in hy_rows:
        r_norm = norm_name(row.get("student_name") or row.get("name"))
        r_roll = str(row.get("roll_no", "")).strip()
        if s_norm and r_norm == s_norm and s_roll and r_roll == s_roll:
            return row

    if s_norm:
        for row in hy_rows:
            r_norm = norm_name(row.get("student_name") or row.get("name"))
            if r_norm == s_norm:
                return row

    if s_roll:
        for row in hy_rows:
            if str(row.get("roll_no", "")).strip() == s_roll:
                return row

    if s_norm:
        for row in hy_rows:
            r_norm = norm_name(row.get("student_name") or row.get("name"))
            if r_norm and (r_norm in s_norm or s_norm in r_norm):
                return row
    return None


def load_class_results(spec: dict) -> dict:
    """Load students and compute subject-wise written/oral/total marks and percentages."""
    students = json.loads(spec["students_file"].read_text(encoding="utf-8"))
    hy_rows = json.loads(spec["hy_file"].read_text(encoding="utf-8"))
    students_sorted = sorted(students, key=lambda x: int(x.get("roll_no", 0)))

    max_total = sum(sub["total_max"] for sub in spec["subjects"])
    rows_out = []

    for stu in students_sorted:
        hy = find_hy_record(stu, hy_rows) or {}
        roll_no = int(stu.get("roll_no", 0))
        name = (stu.get("student_name") or "").strip()
        sub_results = []
        grand_total = 0
        any_present = False

        for sub in spec["subjects"]:
            key = sub["key"]
            alt = "maths" if key == "mathematics" else key
            w = hy.get(f"{key}_written")
            if w is None and alt != key:
                w = hy.get(f"{alt}_written")
            o = hy.get(f"{key}_oral")
            if o is None and alt != key:
                o = hy.get(f"{alt}_oral")

            if w is not None or o is not None:
                tot = (w or 0) + (o or 0)
                grand_total += tot
                any_present = True
            else:
                tot = None

            sub_results.append({"w": w, "o": o, "t": tot})

        pct = (grand_total / max_total * 100.0) if any_present and max_total > 0 else None
        rows_out.append(
            {
                "roll_no": roll_no,
                "name": name,
                "subjects": sub_results,
                "grand_total": grand_total if any_present else None,
                "max_total": max_total,
                "pct": pct,
            }
        )

    return {
        "spec": spec,
        "rows": rows_out,
        "total_students": len(rows_out),
        "max_total": max_total,
    }


class NumberedCanvas(canvas.Canvas):
    """Canvas that draws repeating A4 Portrait page header and footer."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_chrome(num_pages)
            super().showPage()
        super().save()

    def draw_chrome(self, total_pages: int):
        page_w, page_h = A4
        margin_x = 20 * pt

        # Top navy header bar
        bar_y = page_h - 46 * pt
        self.saveState()
        self.setFillColor(NAVY)
        self.rect(margin_x, bar_y, page_w - 2 * margin_x, 34 * pt, stroke=0, fill=1)

        if LOGO_PATH.exists():
            self.drawImage(
                str(LOGO_PATH),
                margin_x + 6 * pt,
                bar_y + 3 * pt,
                width=28 * pt,
                height=28 * pt,
                preserveAspectRatio=True,
                mask="auto",
            )

        text_x = margin_x + 40 * pt
        self.setFillColor(colors.white)
        self.setFont("Helvetica-Bold", 10.5)
        self.drawString(text_x, bar_y + 19 * pt, "SHREE JAGDAMBA CONVENT SCHOOL, DHADHERU (CHURU)")

        self.setFont("Helvetica", 7.3)
        self.setFillColor(colors.HexColor("#dbeafe"))
        self.drawString(
            text_x,
            bar_y + 7 * pt,
            "HALF-YEARLY EXAMINATION (2026-27)  |  SUBJECT-WISE MARKS (WRITTEN & ORAL)",
        )

        self.setFillColor(colors.white)
        self.setFont("Helvetica-Bold", 8)
        self.drawRightString(
            page_w - margin_x - 8 * pt,
            bar_y + 19 * pt,
            f"Page {self._pageNumber} of {total_pages}",
        )
        self.setFont("Helvetica", 7)
        self.setFillColor(colors.HexColor("#cbd5e1"))
        self.drawRightString(page_w - margin_x - 8 * pt, bar_y + 7 * pt, "Session 2026-27")

        # Bottom footer
        self.setStrokeColor(SLATE_200)
        self.setLineWidth(0.6)
        self.line(margin_x, 22 * pt, page_w - margin_x, 22 * pt)
        self.setFillColor(SLATE_500)
        self.setFont("Helvetica", 6.8)
        self.drawString(
            margin_x,
            12 * pt,
            "Legend: W = Written Marks, O = Oral Marks, Tot = Subject Total, — = Absent / Not Entered",
        )
        self.drawRightString(
            page_w - margin_x,
            12 * pt,
            "Shree Jagdamba Convent School  •  Class-Wise Half-Yearly Marks",
        )
        self.restoreState()


def build_class_section(item: dict, styles: dict) -> list:
    """Create class banner + subject-wise marks table (no Rank) for one class on A4 Portrait."""
    spec = item["spec"]
    subs = spec["subjects"]
    n_subs = len(subs)
    total_width = 555  # Portrait A4 (595.28) - 40 margin

    if n_subs == 3:
        # 28 + 175 + 3*(28+28+30) + 50 + 44 = 555
        roll_w, name_w, w_w, o_w, t_w, gt_w, pct_w = 28, 175, 28, 28, 30, 50, 44
    else:
        # 25 + 118 + 4*(26+26+29) + 46 + 42 = 555
        roll_w, name_w, w_w, o_w, t_w, gt_w, pct_w = 25, 118, 26, 26, 29, 46, 42

    col_widths = [roll_w, name_w]
    for _ in subs:
        col_widths.extend([w_w, o_w, t_w])
    col_widths.extend([gt_w, pct_w])
    assert sum(col_widths) == total_width

    sub_list_txt = ", ".join(s["title"].title() if s["title"] != "EVS" else "EVS" for s in subs)
    w_max = subs[0]["written_max"]
    o_max = subs[0]["oral_max"]
    banner = Table(
        [
            [
                Paragraph(
                    f"<b>{spec['label'].upper()}</b>  —  Half-Yearly Subject-Wise Marks",
                    styles["banner_left"],
                ),
                Paragraph(
                    f"Students: <b>{item['total_students']}</b>  |  W: <b>{w_max}</b>, O: <b>{o_max}</b>  |  "
                    f"Subjects: <b>{sub_list_txt}</b>  |  Max: <b>{item['max_total']}</b>",
                    styles["banner_right"],
                ),
            ]
        ],
        colWidths=[225, total_width - 225],
    )
    banner.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), SLATE_100),
                ("LINEBEFORE", (0, 0), (0, 0), 4, INDIGO),
                ("BOX", (0, 0), (-1, -1), 0.6, SLATE_200),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )

    row1 = [
        Paragraph("<b>Roll</b>", styles["th_center"]),
        Paragraph("<b>Student Name</b>", styles["th_left"]),
    ]
    row2 = ["", ""]
    for s in subs:
        row1.extend([Paragraph(f"<b>{s['title']} ({s['total_max']})</b>", styles["th_center"]), "", ""])
        row2.extend(
            [
                Paragraph(f"<b>W({s['written_max']})</b>", styles["th2_center"]),
                Paragraph(f"<b>O({s['oral_max']})</b>", styles["th2_center"]),
                Paragraph("<b>Tot</b>", styles["th2_center"]),
            ]
        )
    row1.extend(
        [
            Paragraph(f"<b>Total<br/>({item['max_total']})</b>", styles["th_center"]),
            Paragraph("<b>%</b>", styles["th_center"]),
        ]
    )
    row2.extend(["", ""])

    table_data = [row1, row2]

    for stu in item["rows"]:
        row_cells = [
            Paragraph(f"{stu['roll_no']:02d}", styles["td_center"]),
            Paragraph(f"<b>{stu['name']}</b>", styles["td_left"]),
        ]
        for sr in stu["subjects"]:
            w_str = fmt_num(sr["w"])
            o_str = fmt_num(sr["o"])
            t_str = fmt_num(sr["t"])
            row_cells.append(
                Paragraph(w_str, styles["td_absent"] if sr["w"] is None else styles["td_center"])
            )
            row_cells.append(
                Paragraph(o_str, styles["td_absent"] if sr["o"] is None else styles["td_center"])
            )
            row_cells.append(
                Paragraph(
                    f"<b>{t_str}</b>" if sr["t"] is not None else "—",
                    styles["td_absent"] if sr["t"] is None else styles["td_center_bold"],
                )
            )

        if stu["grand_total"] is not None:
            gt_p = Paragraph(f"<b>{stu['grand_total']}/{stu['max_total']}</b>", styles["td_center_bold"])
            pct_p = Paragraph(f"{stu['pct']:.2f}%", styles["td_center"])
        else:
            gt_p = Paragraph("Absent", styles["td_absent"])
            pct_p = Paragraph("—", styles["td_absent"])

        row_cells.extend([gt_p, pct_p])
        table_data.append(row_cells)

    gt_col = 2 + n_subs * 3
    pct_col = gt_col + 1

    style_cmds = [
        ("SPAN", (0, 0), (0, 1)),
        ("SPAN", (1, 0), (1, 1)),
        ("SPAN", (gt_col, 0), (gt_col, 1)),
        ("SPAN", (pct_col, 0), (pct_col, 1)),
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("BACKGROUND", (0, 1), (-1, 1), INDIGO),
        ("TEXTCOLOR", (0, 0), (-1, 1), colors.white),
        ("ROWBACKGROUNDS", (0, 2), (-1, -1), [colors.white, SLATE_50]),
        ("GRID", (0, 0), (-1, -1), 0.45, SLATE_200),
        ("LINEBELOW", (0, 1), (-1, 1), 1.0, NAVY),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, 1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, 1), 3.5),
        ("TOPPADDING", (0, 2), (-1, -1), 4.0),
        ("BOTTOMPADDING", (0, 2), (-1, -1), 4.0),
        ("LEFTPADDING", (0, 0), (-1, -1), 2.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2.5),
        ("BACKGROUND", (gt_col, 2), (gt_col, -1), TOT_BG),
    ]

    for s_idx in range(n_subs):
        c0 = 2 + s_idx * 3
        c2 = c0 + 2
        style_cmds.append(("SPAN", (c0, 0), (c2, 0)))
        style_cmds.append(("LINEBEFORE", (c0, 0), (c0, -1), 0.9, SLATE_700))
        style_cmds.append(("BACKGROUND", (c2, 2), (c2, -1), colors.HexColor("#f8fafc")))

    style_cmds.append(("LINEBEFORE", (gt_col, 0), (gt_col, -1), 0.9, SLATE_700))

    tbl = Table(table_data, colWidths=col_widths, repeatRows=2)
    tbl.setStyle(TableStyle(style_cmds))

    return [banner, Spacer(1, 5), tbl]


def build_styles() -> dict:
    """Create ParagraphStyles used across the Portrait PDF."""
    return {
        "th_center": ParagraphStyle(
            "th_center", fontName="Helvetica-Bold", fontSize=7.2, leading=9.0, alignment=TA_CENTER, textColor=colors.white
        ),
        "th_left": ParagraphStyle(
            "th_left", fontName="Helvetica-Bold", fontSize=7.2, leading=9.0, alignment=TA_LEFT, textColor=colors.white
        ),
        "th2_center": ParagraphStyle(
            "th2_center", fontName="Helvetica-Bold", fontSize=6.7, leading=8.2, alignment=TA_CENTER, textColor=colors.HexColor("#e2e8f0")
        ),
        "td_center": ParagraphStyle(
            "td_center", fontName="Helvetica", fontSize=7.4, leading=9.0, alignment=TA_CENTER, textColor=SLATE_900
        ),
        "td_center_bold": ParagraphStyle(
            "td_center_bold", fontName="Helvetica-Bold", fontSize=7.4, leading=9.0, alignment=TA_CENTER, textColor=SLATE_900
        ),
        "td_left": ParagraphStyle(
            "td_left", fontName="Helvetica", fontSize=7.2, leading=9.0, alignment=TA_LEFT, textColor=SLATE_900
        ),
        "td_absent": ParagraphStyle(
            "td_absent", fontName="Helvetica-Oblique", fontSize=7.1, leading=9.0, alignment=TA_CENTER, textColor=RED_ABSENT
        ),
        "banner_left": ParagraphStyle(
            "banner_left", fontName="Helvetica-Bold", fontSize=8.8, leading=11, alignment=TA_LEFT, textColor=NAVY
        ),
        "banner_right": ParagraphStyle(
            "banner_right", fontName="Helvetica", fontSize=7.2, leading=9.5, alignment=TA_RIGHT, textColor=SLATE_700
        ),
    }


def main() -> None:
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    all_classes = [load_class_results(spec) for spec in CLASSES_SPEC]
    styles = build_styles()

    doc = SimpleDocTemplate(
        str(OUT_PDF),
        pagesize=A4,
        leftMargin=20 * pt,
        rightMargin=20 * pt,
        topMargin=54 * pt,
        bottomMargin=28 * pt,
        title="Half-Yearly Examination Subject-Wise Marks (UKG to Class 5)",
        author="Shree Jagdamba Convent School",
    )

    story = []
    for idx, item in enumerate(all_classes):
        if idx > 0:
            story.append(PageBreak())
        story.extend(build_class_section(item, styles))

    doc.build(story, canvasmaker=NumberedCanvas)
    total_stu = sum(x["total_students"] for x in all_classes)
    print(f"Generated: {OUT_PDF} | Classes: {len(all_classes)} | Total Students: {total_stu}")


if __name__ == "__main__":
    main()
