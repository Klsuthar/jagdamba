"""Generate photo-wise Half-Yearly PDFs (Classes 1, 3, 4, 5) and simple list PDF (UKG)."""

from __future__ import annotations

import io
import json
from pathlib import Path

from PIL import Image, ImageOps
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate

from generate_half_yearly_pdf import (
    CLASSES_SPEC as LIST_CLASSES_SPEC,
    NumberedCanvas,
    build_class_section,
    build_styles,
    load_class_results,
)

ROOT = Path(__file__).resolve().parent.parent
JSON_DIR = ROOT / "public" / "json"
STUDENTS_IMG_DIR = ROOT / "public" / "images" / "students"
LOGO_PATH = ROOT / "public" / "images" / "logo.png"
OUT_DIR = ROOT / "Result" / "half_yearly"
BASE_SITE_URL = "https://shree-jagdamba.web.app"

NAVY = colors.HexColor("#0f2854")
INDIGO = colors.HexColor("#1e3a8a")
GOLD = colors.HexColor("#f59e0b")
SLATE_900 = colors.HexColor("#0f172a")
SLATE_700 = colors.HexColor("#334155")
SLATE_500 = colors.HexColor("#64748b")
SLATE_300 = colors.HexColor("#cbd5e1")
SLATE_100 = colors.HexColor("#f1f5f9")
SLATE_50 = colors.HexColor("#f8fafc")
INDIGO_SOFT = colors.HexColor("#eef2ff")
BLUE_LINK_BG = colors.HexColor("#eff6ff")
BLUE_LINK_BORDER = colors.HexColor("#bfdbfe")
BLUE_LINK_TEXT = colors.HexColor("#1d4ed8")
GREEN_BG = colors.HexColor("#dcfce7")
GREEN_TEXT = colors.HexColor("#15803d")
AMBER_BG = colors.HexColor("#fef3c7")
AMBER_TEXT = colors.HexColor("#b45309")
RED_BG = colors.HexColor("#fee2e2")
RED_TEXT = colors.HexColor("#b91c1c")

PHOTO_CLASS_CONFIGS = [
    {
        "class_num": 1,
        "class_label": "Class 1st",
        "title_upper": "CLASS 1ST",
        "out_pdf": OUT_DIR / "Class_1st_Half_Yearly_Photo_Cards_2026-27.pdf",
        "subjects": [
            {"key": "hindi", "label": "Hindi", "w_max": 35, "o_max": 35},
            {"key": "english", "label": "English", "w_max": 35, "o_max": 35},
            {"key": "mathematics", "label": "Mathematics", "w_max": 35, "o_max": 35},
        ],
    },
    {
        "class_num": 2,
        "class_label": "Class 2nd",
        "title_upper": "CLASS 2ND",
        "out_pdf": OUT_DIR / "Class_2nd_Half_Yearly_Photo_Cards_2026-27.pdf",
        "subjects": [
            {"key": "hindi", "label": "Hindi", "w_max": 35, "o_max": 35},
            {"key": "english", "label": "English", "w_max": 35, "o_max": 35},
            {"key": "mathematics", "label": "Mathematics", "w_max": 35, "o_max": 35},
            {"key": "evs", "label": "EVS", "w_max": 35, "o_max": 35},
        ],
    },
    {
        "class_num": 3,
        "class_label": "Class 3rd",
        "title_upper": "CLASS 3RD",
        "out_pdf": OUT_DIR / "Class_3rd_Half_Yearly_Photo_Cards_2026-27.pdf",
        "subjects": [
            {"key": "hindi", "label": "Hindi", "w_max": 50, "o_max": 20},
            {"key": "english", "label": "English", "w_max": 50, "o_max": 20},
            {"key": "mathematics", "label": "Mathematics", "w_max": 50, "o_max": 20},
            {"key": "evs", "label": "EVS", "w_max": 50, "o_max": 20},
        ],
    },
    {
        "class_num": 4,
        "class_label": "Class 4th",
        "title_upper": "CLASS 4TH",
        "out_pdf": OUT_DIR / "Class_4th_Half_Yearly_Photo_Cards_2026-27.pdf",
        "subjects": [
            {"key": "hindi", "label": "Hindi", "w_max": 50, "o_max": 20},
            {"key": "english", "label": "English", "w_max": 50, "o_max": 20},
            {"key": "mathematics", "label": "Mathematics", "w_max": 50, "o_max": 20},
            {"key": "evs", "label": "EVS", "w_max": 50, "o_max": 20},
        ],
    },
    {
        "class_num": 5,
        "class_label": "Class 5th",
        "title_upper": "CLASS 5TH",
        "out_pdf": OUT_DIR / "Class_5th_Half_Yearly_Photo_Cards_2026-27.pdf",
        "subjects": [
            {"key": "hindi", "label": "Hindi", "w_max": 50, "o_max": 20},
            {"key": "english", "label": "English", "w_max": 50, "o_max": 20},
            {"key": "mathematics", "label": "Mathematics", "w_max": 50, "o_max": 20},
            {"key": "evs", "label": "EVS", "w_max": 50, "o_max": 20},
        ],
    },
]


def norm_name(s: str | None) -> str:
    """Normalize student name for exact matching."""
    if not s:
        return ""
    return "".join(ch for ch in s.lower() if ch.isalnum())


def find_hy_record(student: dict, hy_rows: list[dict]) -> dict:
    """Match student in half_yearly.json using exact name+roll first."""
    s_norm = norm_name(student.get("student_name"))
    s_roll = str(student.get("roll_no", "")).strip()
    for row in hy_rows:
        if norm_name(row.get("student_name")) == s_norm and str(row.get("roll_no", "")).strip() == s_roll:
            return row
    for row in hy_rows:
        if norm_name(row.get("student_name")) == s_norm:
            return row
    for row in hy_rows:
        if str(row.get("roll_no", "")).strip() == s_roll:
            return row
    return {}


def load_image_reader(img_path: Path, max_px: tuple[int, int] = (320, 426)) -> ImageReader | None:
    """Load, EXIF-orient, and resize photo into compact crisp JPEG ImageReader."""
    if not img_path.is_file():
        return None
    with Image.open(img_path) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        im.thumbnail(max_px, Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, format="JPEG", quality=88, optimize=True)
        buf.seek(0)
        return ImageReader(buf)


def load_class_cards(cfg: dict) -> list[dict]:
    """Load students, photos, marks, and live portal URLs for a class."""
    class_num = cfg["class_num"]
    c_key = f"class{class_num}"
    subjects = cfg["subjects"]
    students = json.loads((JSON_DIR / c_key / f"{c_key}_students.json").read_text(encoding="utf-8"))
    hy_rows = json.loads((JSON_DIR / c_key / "half_yearly.json").read_text(encoding="utf-8"))
    students_sorted = sorted(students, key=lambda x: int(x.get("roll_no", 0)))

    cards = []
    for stu in students_sorted:
        roll_no = int(stu["roll_no"])
        hy = find_hy_record(stu, hy_rows)
        sub_rows = []
        w_sum = 0
        o_sum = 0
        w_max_sum = 0
        o_max_sum = 0
        any_mark = False

        for sub in subjects:
            k = sub["key"]
            alt = "maths" if k == "mathematics" else k
            w = hy.get(f"{k}_written")
            if w is None and alt != k:
                w = hy.get(f"{alt}_written")
            o = hy.get(f"{k}_oral")
            if o is None and alt != k:
                o = hy.get(f"{alt}_oral")

            t = (w or 0) + (o or 0) if (w is not None or o is not None) else None
            if w is not None:
                w_sum += w
                any_mark = True
            if o is not None:
                o_sum += o
                any_mark = True

            w_max_sum += sub["w_max"]
            o_max_sum += sub["o_max"]
            sub_rows.append({"label": sub["label"], "w": w, "o": o, "t": t})

        max_total = w_max_sum + o_max_sum
        grand_total = (w_sum + o_sum) if any_mark else None
        pct = (grand_total / max_total * 100.0) if (grand_total is not None and max_total > 0) else None
        student_id = f"STU{class_num}_{roll_no:02d}"
        url = f"{BASE_SITE_URL}/progress?class={c_key}&student={student_id}"

        img_rel = (stu.get("image") or "").strip()
        img_path = STUDENTS_IMG_DIR / img_rel if img_rel else Path("__missing__")

        cards.append(
            {
                "roll_no": roll_no,
                "name": (stu.get("student_name") or "").strip(),
                "father_name": (stu.get("father_name") or "").strip(),
                "class_label": cfg["class_label"],
                "photo": load_image_reader(img_path),
                "sub_rows": sub_rows,
                "w_max": subjects[0]["w_max"],
                "o_max": subjects[0]["o_max"],
                "sub_max": subjects[0]["w_max"] + subjects[0]["o_max"],
                "w_sum": w_sum if any_mark else None,
                "o_sum": o_sum if any_mark else None,
                "w_max_sum": w_max_sum,
                "o_max_sum": o_max_sum,
                "grand_total": grand_total,
                "max_total": max_total,
                "pct": pct,
                "url": url,
            }
        )
    return cards


def draw_page_header(c: canvas.Canvas, cfg: dict, page_num: int, total_pages: int, total_students: int) -> None:
    """Draw school title bar at top of each A4 Portrait page."""
    page_w, page_h = A4
    mx = 18.0
    bar_w = page_w - 2 * mx
    bar_h = 40.0
    bar_y = page_h - 14.0 - bar_h
    w_max = cfg["subjects"][0]["w_max"]
    o_max = cfg["subjects"][0]["o_max"]

    c.saveState()
    c.setFillColor(NAVY)
    c.roundRect(mx, bar_y, bar_w, bar_h, 6, stroke=0, fill=1)

    c.setFillColor(GOLD)
    c.rect(mx, bar_y, 4.5, bar_h, stroke=0, fill=1)

    if LOGO_PATH.exists():
        c.drawImage(
            str(LOGO_PATH),
            mx + 10,
            bar_y + 5,
            width=30,
            height=30,
            preserveAspectRatio=True,
            mask="auto",
        )

    tx = mx + 46
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 11.2)
    c.drawString(tx, bar_y + 23.5, "SHREE JAGDAMBA CONVENT SCHOOL, DHADHERU (CHURU)")

    c.setFillColor(colors.HexColor("#dbeafe"))
    c.setFont("Helvetica", 7.6)
    c.drawString(
        tx,
        bar_y + 9.5,
        f"HALF-YEARLY EXAMINATION (2026-27)  •  {cfg['title_upper']} PHOTO-WISE MARKS CARDS ({total_students} STUDENTS)",
    )

    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 8.0)
    c.drawRightString(page_w - mx - 10, bar_y + 23.5, f"Page {page_num} of {total_pages}")

    c.setFillColor(colors.HexColor("#fde68a"))
    c.setFont("Helvetica-Bold", 6.8)
    c.drawRightString(page_w - mx - 10, bar_y + 9.5, "Tap any card to open online")

    c.setFillColor(SLATE_500)
    c.setFont("Helvetica", 6.8)
    c.drawString(
        mx,
        10.5,
        f"Shree Jagdamba Convent School  •  {cfg['class_label']} Half-Yearly Progress Cards (Max: Written {w_max} + Oral {o_max} = {w_max + o_max} per subject)",
    )
    c.drawRightString(page_w - mx, 10.5, "shree-jagdamba.web.app")
    c.restoreState()


def draw_student_card(c: canvas.Canvas, card: dict, x: float, y_bot: float, w: float, h: float) -> None:
    """Draw a single photo-wise student marks card and embed whole-card clickable link."""
    y_top = y_bot + h
    c.saveState()

    c.setFillColor(colors.HexColor("#e2e8f0"))
    c.roundRect(x + 1.5, y_bot - 1.5, w, h, 8, stroke=0, fill=1)

    c.setFillColor(colors.white)
    c.setStrokeColor(SLATE_300)
    c.setLineWidth(0.8)
    c.roundRect(x, y_bot, w, h, 8, stroke=1, fill=1)

    hdr_h = 22.0
    p = c.beginPath()
    p.roundRect(x, y_bot, w, h, 8)
    c.clipPath(p, stroke=0, fill=0)

    c.setFillColor(NAVY)
    c.rect(x, y_top - hdr_h, w, hdr_h, stroke=0, fill=1)
    c.setFillColor(GOLD)
    c.rect(x, y_top - hdr_h, w, 1.5, stroke=0, fill=1)

    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 7.3)
    c.drawString(x + 9, y_top - 14.5, "SHREE JAGDAMBA CONVENT SCHOOL")

    c.setFillColor(colors.HexColor("#fde68a"))
    c.setFont("Helvetica-Bold", 6.5)
    c.drawRightString(x + w - 9, y_top - 14.2, "HALF-YEARLY 2026-27")

    pad_x = 9.0
    photo_w = 48.0
    photo_h = 64.0
    photo_x = x + pad_x
    photo_y = y_top - hdr_h - 6.0 - photo_h

    c.setFillColor(SLATE_100)
    c.setStrokeColor(SLATE_300)
    c.setLineWidth(0.7)
    c.roundRect(photo_x - 1, photo_y - 1, photo_w + 2, photo_h + 2, 4, stroke=1, fill=1)
    if card["photo"] is not None:
        c.drawImage(
            card["photo"],
            photo_x,
            photo_y,
            width=photo_w,
            height=photo_h,
            preserveAspectRatio=True,
            anchor="c",
        )

    info_x = photo_x + photo_w + 9.0
    info_w = (x + w - pad_x) - info_x

    name = card["name"]
    if len(name) <= 18:
        name_size = 9.8
    elif len(name) <= 23:
        name_size = 8.4
    else:
        name_size = 7.5
    c.setFillColor(SLATE_900)
    c.setFont("Helvetica-Bold", name_size)
    c.drawString(info_x, y_top - hdr_h - 21.0, name)

    c.setFillColor(SLATE_700)
    c.setFont("Helvetica-Bold", 7.6)
    c.drawString(info_x, y_top - hdr_h - 34.5, f"Roll No: {card['roll_no']:02d}   |   {card['class_label']}")

    pill_y = photo_y + 3.5
    pill_h = 19.0
    pill1_w = (info_w - 6.0) * 0.50
    pill2_w = (info_w - 6.0) * 0.50

    c.setFillColor(INDIGO_SOFT)
    c.setStrokeColor(colors.HexColor("#c7d2fe"))
    c.setLineWidth(0.6)
    c.roundRect(info_x, pill_y, pill1_w, pill_h, 4, stroke=1, fill=1)
    c.setFillColor(INDIGO)
    c.setFont("Helvetica-Bold", 7.6)
    tot_str = f"Total: {card['grand_total']}/{card['max_total']}" if card["grand_total"] is not None else "Total: Absent"
    c.drawCentredString(info_x + pill1_w / 2.0, pill_y + 6.3, tot_str)

    pct = card["pct"]
    if pct is None:
        pill2_bg, pill2_fg, pill2_border = RED_BG, RED_TEXT, colors.HexColor("#fecaca")
        pct_str = "Result: Absent"
    elif pct >= 60.0:
        pill2_bg, pill2_fg, pill2_border = GREEN_BG, GREEN_TEXT, colors.HexColor("#bbf7d0")
        pct_str = f"Result: {pct:.2f}%"
    else:
        pill2_bg, pill2_fg, pill2_border = AMBER_BG, AMBER_TEXT, colors.HexColor("#fde68a")
        pct_str = f"Result: {pct:.2f}%"

    c.setFillColor(pill2_bg)
    c.setStrokeColor(pill2_border)
    c.roundRect(info_x + pill1_w + 6.0, pill_y, pill2_w, pill_h, 4, stroke=1, fill=1)
    c.setFillColor(pill2_fg)
    c.setFont("Helvetica-Bold", 7.6)
    c.drawCentredString(info_x + pill1_w + 6.0 + pill2_w / 2.0, pill_y + 6.3, pct_str)

    # Subject-wise Marks Table
    tbl_x = x + pad_x
    tbl_w = w - 2 * pad_x
    tbl_top = photo_y - 9.0
    col_ws = [tbl_w * 0.36, tbl_w * 0.21, tbl_w * 0.21, tbl_w * 0.22]
    n_subs = len(card["sub_rows"])
    if n_subs == 3:
        hdr_row_h, sub_row_h, tot_row_h = 19.0, 21.5, 20.5
    else:
        hdr_row_h, sub_row_h, tot_row_h = 17.0, 17.5, 18.5

    c.setFillColor(INDIGO)
    c.rect(tbl_x, tbl_top - hdr_row_h, tbl_w, hdr_row_h, stroke=0, fill=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 7.1)
    headers = [
        "Subject",
        f"Written ({card['w_max']})",
        f"Oral ({card['o_max']})",
        f"Total ({card['sub_max']})",
    ]
    cx = tbl_x
    for i, htxt in enumerate(headers):
        if i == 0:
            c.drawString(cx + 5, tbl_top - hdr_row_h * 0.68, htxt)
        else:
            c.drawCentredString(cx + col_ws[i] / 2.0, tbl_top - hdr_row_h * 0.68, htxt)
        cx += col_ws[i]

    cur_y = tbl_top - hdr_row_h
    for idx, sr in enumerate(card["sub_rows"]):
        row_y = cur_y - sub_row_h
        c.setFillColor(colors.white if idx % 2 == 0 else SLATE_50)
        c.rect(tbl_x, row_y, tbl_w, sub_row_h, stroke=0, fill=1)

        text_y = row_y + (sub_row_h - 7.0) / 2.0 + 0.8
        cx = tbl_x
        c.setFillColor(SLATE_900)
        c.setFont("Helvetica-Bold", 7.3)
        c.drawString(cx + 5, text_y, sr["label"])
        cx += col_ws[0]

        for val, is_tot, cw in [(sr["w"], False, col_ws[1]), (sr["o"], False, col_ws[2]), (sr["t"], True, col_ws[3])]:
            if val is None:
                c.setFillColor(RED_TEXT)
                c.setFont("Helvetica-Oblique", 7.2)
                c.drawCentredString(cx + cw / 2.0, text_y, "—")
            else:
                c.setFillColor(NAVY if is_tot else SLATE_700)
                c.setFont("Helvetica-Bold" if is_tot else "Helvetica", 7.5)
                c.drawCentredString(cx + cw / 2.0, text_y, str(val))
            cx += cw

        cur_y = row_y

    gt_y = cur_y - tot_row_h
    c.setFillColor(INDIGO_SOFT)
    c.rect(tbl_x, gt_y, tbl_w, tot_row_h, stroke=0, fill=1)
    gt_text_y = gt_y + (tot_row_h - 7.0) / 2.0 + 0.8
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 7.3)
    c.drawString(tbl_x + 5, gt_text_y, "GRAND TOTAL")

    w_txt = f"{card['w_sum']}/{card['w_max_sum']}" if card["w_sum"] is not None else "—"
    o_txt = f"{card['o_sum']}/{card['o_max_sum']}" if card["o_sum"] is not None else "—"
    g_txt = f"{card['grand_total']}/{card['max_total']}" if card["grand_total"] is not None else "Absent"

    c.drawCentredString(tbl_x + col_ws[0] + col_ws[1] / 2.0, gt_text_y, w_txt)
    c.drawCentredString(tbl_x + col_ws[0] + col_ws[1] + col_ws[2] / 2.0, gt_text_y, o_txt)
    c.drawCentredString(tbl_x + col_ws[0] + col_ws[1] + col_ws[2] + col_ws[3] / 2.0, gt_text_y, g_txt)

    tbl_bot = gt_y
    tbl_h_total = tbl_top - tbl_bot
    c.setStrokeColor(SLATE_300)
    c.setLineWidth(0.55)
    c.rect(tbl_x, tbl_bot, tbl_w, tbl_h_total, stroke=1, fill=0)

    cx = tbl_x
    for cw in col_ws[:-1]:
        cx += cw
        c.line(cx, tbl_bot, cx, tbl_top)

    ry = tbl_top - hdr_row_h
    c.line(tbl_x, ry, tbl_x + tbl_w, ry)
    for _ in card["sub_rows"]:
        ry -= sub_row_h
        c.line(tbl_x, ry, tbl_x + tbl_w, ry)

    cta_h = 16.5
    cta_y = y_bot + 6.0
    c.setFillColor(BLUE_LINK_BG)
    c.setStrokeColor(BLUE_LINK_BORDER)
    c.setLineWidth(0.6)
    c.roundRect(tbl_x, cta_y, tbl_w, cta_h, 4, stroke=1, fill=1)
    c.setFillColor(BLUE_LINK_TEXT)
    c.setFont("Helvetica-Bold", 6.9)
    c.drawCentredString(tbl_x + tbl_w / 2.0, cta_y + 5.2, "Tap card to view full online marksheet  ->")

    c.restoreState()
    c.linkURL(card["url"], (x, y_bot, x + w, y_top), relative=0, thickness=0)


def generate_photo_cards_pdf(cfg: dict) -> tuple[Path, int, int]:
    """Build photo-wise 6-per-page PDF for one class."""
    cards = load_class_cards(cfg)
    out_pdf: Path = cfg["out_pdf"]
    out_pdf.parent.mkdir(parents=True, exist_ok=True)

    c = canvas.Canvas(str(out_pdf), pagesize=A4)
    c.setTitle(f"{cfg['class_label']} Half-Yearly Photo-Wise Marks Cards (2026-27)")
    c.setAuthor("Shree Jagdamba Convent School")

    page_w, page_h = A4
    mx = 18.0
    col_gap = 12.0
    row_gap = 11.0
    grid_top = page_h - 62.0
    grid_bot = 22.0
    card_w = (page_w - 2 * mx - col_gap) / 2.0
    card_h = (grid_top - grid_bot - 2 * row_gap) / 3.0

    per_page = 6
    total_pages = (len(cards) + per_page - 1) // per_page

    for page_idx in range(total_pages):
        chunk = cards[page_idx * per_page : (page_idx + 1) * per_page]
        draw_page_header(c, cfg, page_idx + 1, total_pages, len(cards))
        for slot_idx, card in enumerate(chunk):
            col = slot_idx % 2
            row = slot_idx // 2
            x = mx + col * (card_w + col_gap)
            y_bot = grid_top - (row + 1) * card_h - row * row_gap
            draw_student_card(c, card, x, y_bot, card_w, card_h)
        c.showPage()

    c.save()
    return out_pdf, total_pages, len(cards)


def generate_ukg_simple_list_pdf() -> tuple[Path, int]:
    """Generate standalone simple list-wise A4 Portrait PDF for UKG."""
    ukg_spec = LIST_CLASSES_SPEC[0]
    ukg_data = load_class_results(ukg_spec)
    styles = build_styles()
    out_pdf = OUT_DIR / "UKG_Half_Yearly_Simple_List_2026-27.pdf"
    out_pdf.parent.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(out_pdf),
        pagesize=A4,
        leftMargin=20.0,
        rightMargin=20.0,
        topMargin=54.0,
        bottomMargin=28.0,
        title="UKG Half-Yearly Subject-Wise Marks List (2026-27)",
        author="Shree Jagdamba Convent School",
    )
    story = build_class_section(ukg_data, styles)
    doc.build(story, canvasmaker=NumberedCanvas)
    return out_pdf, ukg_data["total_students"]


def main() -> None:
    for cfg in PHOTO_CLASS_CONFIGS:
        pdf_path, pages, count = generate_photo_cards_pdf(cfg)
        print(f"Photo Cards PDF: {pdf_path.name} | Pages: {pages} | Students: {count}")

    ukg_pdf, ukg_count = generate_ukg_simple_list_pdf()
    print(f"Simple List PDF: {ukg_pdf.name} | Students: {ukg_count}")


if __name__ == "__main__":
    main()
