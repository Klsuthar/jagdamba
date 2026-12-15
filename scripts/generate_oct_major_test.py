"""
October Major Test Report Card Generator
Generates 8-per-page A4 PDF report cards for all classes
Output: Result/Oct/ folder
"""

import os
import json
import re
import math
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas
import pymupdf

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OCT_JSON_DIR = r'C:\Users\klsut\Downloads\oct-Majortest'
OUT_DIR = os.path.join(BASE_DIR, 'Result', 'Oct')
LOGO_PATH = os.path.join(BASE_DIR, 'public', 'images', 'logo.png')
SIGN_PATH = os.path.join(BASE_DIR, 'public', 'images', 'sign', 'principal.png')

EXAM_BANNER_TEXT = "OCTOBER MAJOR TEST REPORT - 2026"


def format_rank(rank):
    if 11 <= (rank % 100) <= 13:
        return f"{rank}th"
    mod10 = rank % 10
    if mod10 == 1:
        return f"{rank}st"
    elif mod10 == 2:
        return f"{rank}nd"
    elif mod10 == 3:
        return f"{rank}rd"
    return f"{rank}th"


def resolve_photo(class_key, student_name):
    """Match student photo from public/images/students/"""
    clean_name = student_name.lower().strip()
    clean_name = clean_name.replace('sarsvati', 'sarswati').replace('bharti', 'bharati')

    ck = str(class_key)

    if '4' in ck or '5' in ck:
        explicit_map = {
            'dindyal': 'class-5-dindayal.jpg',
            'dindayal': 'class-5-dindayal.jpg',
            'dinesh simar': 'class-5-dinesh-simar.jpg',
            'kaushalya': 'class-5-kaushalya.jpg',
            'manisha': 'class-5-manisha.jpg',
            'naveen simar': 'class-5-naveen-simar.jpg',
            'laxmi': 'class-5-laxmi.jpg',
            'sonakshi': 'class-5-sonakshi-kanwar.jpg',
            'sonakshi kanwar': 'class-5-sonakshi-kanwar.jpg',
            'durlabh': 'class-5-durlabh.jpg',
            'ankit': 'class-4-ankit-jangir.jpg',
            'ankit jangir': 'class-4-ankit-jangir.jpg',
            'anuradha': 'class-4-anuradha.jpg',
            'arav': 'class-4-arav-sinwal.jpg',
            'arav sinwal': 'class-4-arav-sinwal.jpg',
            'dhiraj': 'class-4-dhiraj.jpg',
            'dinesh kheriya': 'class-4-dinesh.jpg',
            'dinesh': 'class-4-dinesh.jpg',
            'divya': 'class-4-divya.jpg',
            'gouri': 'class-4-gouri.jpg',
            'hejal': 'class-4-hejal-pal.jpg',
            'hejal pal': 'class-4-hejal-pal.jpg',
            'kanak': 'class-4-kanak.jpg',
            'mansi': 'class-4-mansi.jpg',
            'manvendra': 'class-4-manvendra-singh.jpg',
            'manvendra singh': 'class-4-manvendra-singh.jpg',
            'naveen jat': 'class-4-naveen.jpg',
            'naveen': 'class-4-naveen.jpg',
            'nishtha': 'class-4-nishtha.jpg',
            'nishtha suthar': 'class-4-nishtha.jpg',
            'ravi prakash': 'class-4-ravi-prakash.jpg',
            'sarshwati': 'class-4-sarswati-kanwar.jpg',
            'sarswati': 'class-4-sarswati-kanwar.jpg',
            'sarswati kanwar': 'class-4-sarswati-kanwar.jpg',
            'sarsvati kanwar': 'class-4-sarswati-kanwar.jpg',
            'shivraj': 'class-4-shivraj.jpg',
            'naresh': 'class-4-naresh-suthar.jpg',
            'naresh suthar': 'class-4-naresh-suthar.jpg',
            'praveena': 'class-4-praveena.jpg',
            # NEW: Dharmendra added to class 4
            'dharmendra': 'class-5-dharmendra.jpg',
        }
        folder = os.path.join(BASE_DIR, 'public', 'images', 'students', 'class_4_5')
        if clean_name in explicit_map:
            p = os.path.join(folder, explicit_map[clean_name])
            if os.path.exists(p):
                return p
        for fn in os.listdir(folder):
            if clean_name.split()[0] in fn.lower():
                return os.path.join(folder, fn)
        return None

    if '1' in ck:
        explicit_map_1 = {
            'hema': 'class-1-hema.jpg',
            'hema ratawa': 'class-1-hema.jpg',
            'karmveer singh': 'class-1-karmveer-singh.jpg',
            'karmveer singh rajvi': 'class-1-karmveer-singh.jpg',
            'magharam bhadu': 'class-1-magharam-bhadu.jpg',
            'magharam bhamu': 'class-1-magharam-bhadu.jpg',
            'rajyavardhan singh': 'class-1-rajyavardhan-singh.jpg',
            'rajayverdhan singh rathore': 'class-1-rajyavardhan-singh.jpg',
            'gunjan': 'class-1-gunjan.jpg',
            'gunjan choudhary': 'class-1-gunjan.jpg',
            'santosh khairiya': 'class-1-santosh-khairiya.jpg',
            'santosh': 'class-1-santosh-khairiya.jpg',
            'minaxi sharma': 'class-1-minaxi-sharma.jpg',
            'miakshi': 'class-1-minaxi-sharma.jpg',
            'pankaj khairiya': 'class-1-pankaj-khairiya.jpg',
            'pankaj kheria': 'class-1-pankaj-khairiya.jpg',
            'parveen': 'class-1-parveen-kumar.jpg',
            'praveen kumar': 'class-1-parveen-kumar.jpg',
            'ramdev': 'class-1-ramdev-suthar.jpg',
            'ramdev suthar': 'class-1-ramdev-suthar.jpg',
            'dharmendra': 'class-1-dharmendra.jpg',
            'dharmendra simar': 'class-1-dharmendra.jpg',
            'yogendra': 'class-1-yogendra.jpg',
            'yogendra singh': 'class-1-yogendra.jpg',
            'mahak sinwal': 'class-1-mahak-sinwal.jpg',
            'mahak': 'class-1-mahak-sinwal.jpg',
            'naresh': 'class-1-naresh.jpg',
            'naresh suthar': 'class-1-naresh.jpg',
            'vinod kheriya': 'class-1-vinod-kheriya.jpg',
        }
        folder = os.path.join(BASE_DIR, 'public', 'images', 'students', 'class_1')
        if clean_name in explicit_map_1:
            p = os.path.join(folder, explicit_map_1[clean_name])
            if os.path.exists(p):
                return p
        folders = ['class_1']
        prefix = 'class-1'
    elif '2' in ck:
        explicit_map_2 = {
            'anushka kanwar': 'class-2-anushka-kanwar.jpg',
            'deepika': 'class-2-deepika.jpg',
            'dharna': 'class-2-dharna.jpg',
            'dharmendr prajapat': 'class-2-dharmendr-prajapat.jpg',
            'dharmendra prajapat': 'class-2-dharmendr-prajapat.jpg',
            'divya': 'class-2-divya-suthar.jpg',
            'divya suthar': 'class-2-divya-suthar.jpg',
            'gajendra': 'class-2-gajendra.jpg',
            'gajendra singh': 'class-2-gajendra.jpg',
            'narendra sharma': 'class-2-narendra-sharma.jpg',
            'palvit': 'class-2-palvit.jpg',
            'punam': 'class-2-punam.jpg',
            'radhika': 'class-2-radhika.jpg',
            'raksha nehara': 'class-2-raksha-nehara.jpg',
            'raksha nehra': 'class-2-raksha-nehara.jpg',
            'rohit nyol': 'class-2-rohit-nyol.jpg',
            'shiv kumar': 'class-2-shiv-kumar.jpg',
            'teena swami': 'class-2-teena-swami.jpg',
            'vishakha nehara': 'class-2-vishakha-nehara.jpg',
            'vishakha nehra': 'class-2-vishakha-nehara.jpg',
            'yogendra': 'class-2-yogendra-singh.jpg',
            'yogendra singh': 'class-2-yogendra-singh.jpg',
        }
        folder = os.path.join(BASE_DIR, 'public', 'images', 'students', 'class_2')
        if clean_name in explicit_map_2:
            p = os.path.join(folder, explicit_map_2[clean_name])
            if os.path.exists(p):
                return p
        folders = ['class_2']
        prefix = 'class-2'
    elif '3' in ck:
        explicit_map_3 = {
            'neha': 'class-3-neha-bhamu.jpg',
            'neha bhambhu': 'class-3-neha-bhamu.jpg',
            'neha bhamu': 'class-3-neha-bhamu.jpg',
            'kartik dan': 'class-3-kartik-dan-charan.jpg',
            'kartik dan charan': 'class-3-kartik-dan-charan.jpg',
            'mukesh': 'class-3-mukesh-nehara.jpg',
            'mukesh nehara': 'class-3-mukesh-nehara.jpg',
            'riyanspal': 'class-3-riyans-pal.jpg',
            'riyans pal': 'class-3-riyans-pal.jpg',
            'vijay': 'class-3-vijay-kheriya.jpg',
            'vijay kheria': 'class-3-vijay-kheriya.jpg',
            'vijay kheriya': 'class-3-vijay-kheriya.jpg',
            'pankaj': 'class-3-pankaj-nehara.jpg',
            'pankaj nehra': 'class-3-pankaj-nehara.jpg',
            'pankaj nehara': 'class-3-pankaj-nehara.jpg',
            'babulal': 'class-3-babulal.jpg',
            'babu lal': 'class-3-babulal.jpg',
            'dikshit': 'class-3-dikshit-charan.jpg',
            'diksheet charan': 'class-3-dikshit-charan.jpg',
            'dikshit charan': 'class-3-dikshit-charan.jpg',
            'aasish': 'class-3-aasish.jpg',
            'aashish nehara': 'class-3-aasish.jpg',
        }
        folder = os.path.join(BASE_DIR, 'public', 'images', 'students', 'class_3')
        if clean_name in explicit_map_3:
            p = os.path.join(folder, explicit_map_3[clean_name])
            if os.path.exists(p):
                return p
        folders = ['class_3']
        prefix = 'class-3'
    else:
        return None

    norm_target = re.sub(r'[^a-z0-9]', '', clean_name)
    name_parts = re.split(r'[\s\-]+', clean_name)
    first_part = name_parts[0]

    for fold in folders:
        dir_path = os.path.join(BASE_DIR, 'public', 'images', 'students', fold)
        if not os.path.exists(dir_path):
            continue
        all_files = os.listdir(dir_path)
        for fn in all_files:
            fn_lower = fn.lower()
            if prefix and not fn_lower.startswith(prefix):
                continue
            norm_fn = re.sub(r'[^a-z0-9]', '', fn_lower)
            if norm_target in norm_fn or norm_fn.replace(prefix.replace('-', ''), '') in norm_target:
                return os.path.join(dir_path, fn)
        for fn in all_files:
            fn_lower = fn.lower()
            if prefix and not fn_lower.startswith(prefix):
                continue
            if all(part in fn_lower for part in name_parts):
                return os.path.join(dir_path, fn)
        if len(name_parts) > 1:
            for fn in all_files:
                fn_lower = fn.lower()
                if prefix and not fn_lower.startswith(prefix):
                    continue
                if name_parts[0] in fn_lower and name_parts[-1] in fn_lower:
                    return os.path.join(dir_path, fn)
        for fn in all_files:
            fn_lower = fn.lower()
            if prefix and not fn_lower.startswith(prefix):
                continue
            if first_part in fn_lower:
                return os.path.join(dir_path, fn)
    return None


def load_json_class(filename):
    """Load a class JSON file from oct-Majortest folder"""
    path = os.path.join(OCT_JSON_DIR, filename)
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data


def process_class(class_config):
    """Process students from a loaded JSON into a standardized format"""
    name = class_config['name']
    slug = class_config['slug']
    label = class_config['label']
    class_key = class_config['class_key']
    raw_students = class_config['students']
    subj_order = class_config['subjects']
    subj_map = class_config['subj_map']
    total_max = class_config['total_max']
    is_combined_4_5 = class_config.get('is_combined_4_5', False)

    c5_names = ['laxmi', 'sonakshi', 'durlabh', 'dindayal', 'dinesh simar', 'kaushalya', 'manisha', 'naveen simar']

    processed_students = []
    for orig_idx, s in enumerate(raw_students):
        roll = str(s.get('s_no', orig_idx + 1)).zfill(2)
        sname = str(s.get('student_name', '')).strip()
        marks_raw = s.get('marks', {})

        if is_combined_4_5:
            is_c5 = any(c in sname.lower() for c in c5_names)
            student_class = '5th' if is_c5 else '4th'
            student_class_full = f"Class {student_class}"
            ck = student_class
        else:
            student_class = label
            student_class_full = name
            ck = class_key

        total_obtained = 0
        absent_count = 0
        absent_subjs = []

        normalized_marks = {}
        for k, v in marks_raw.items():
            canon_k = subj_map.get(k.lower().strip(), k)
            normalized_marks[canon_k] = v

        subj_marks = {}
        for subj in subj_order:
            val = normalized_marks.get(subj, 'A')
            if val is None:
                absent_count += 1
                absent_subjs.append(subj)
                subj_marks[subj] = 'A'
            elif isinstance(val, (int, float)):
                rounded_val = int(math.ceil(val))
                total_obtained += rounded_val
                subj_marks[subj] = rounded_val
            elif str(val).strip().upper() in ('A', 'AB', 'ABSENT'):
                absent_count += 1
                absent_subjs.append(subj)
                subj_marks[subj] = 'A'
            elif 'incomp' in str(val).lower():
                absent_count += 1
                absent_subjs.append(subj)
                subj_marks[subj] = 'Inc.'
            else:
                try:
                    fval = float(val)
                    rounded_val = int(math.ceil(fval))
                    total_obtained += rounded_val
                    subj_marks[subj] = rounded_val
                except:
                    subj_marks[subj] = str(val)

        pct = (total_obtained / total_max) * 100.0 if total_max > 0 else 0

        if absent_count == 0:
            result = "PASSED" if pct >= 33 else "NEEDS IMPR."
        else:
            result = f"AB ({absent_subjs[0][:3]})" if len(absent_subjs) == 1 else "ABSENT"

        photo_path = resolve_photo(ck, sname)

        processed_students.append({
            '_orig_idx': orig_idx,
            'roll_no': roll,
            'name': sname,
            'class': student_class,
            'class_full': student_class_full,
            'subjects': subj_order,
            'marks': subj_marks,
            'total_obtained': total_obtained,
            'total_max': total_max,
            'percentage': pct,
            'result': result,
            'absent_count': absent_count,
            'photo_path': photo_path
        })

    # Calculate ranking
    sorted_students = sorted(processed_students, key=lambda x: x['total_obtained'], reverse=True)
    current_rank = 0
    prev_total = None
    for idx, st in enumerate(sorted_students):
        tot = st['total_obtained']
        if tot != prev_total:
            current_rank = idx + 1
            prev_total = tot
        if current_rank <= 5:
            st['position'] = format_rank(current_rank)
            st['rank_num'] = current_rank
        else:
            st['position'] = None
            st['rank_num'] = None

    # Sort back by original order (for combined) or roll no
    if is_combined_4_5:
        processed_students.sort(key=lambda x: x['_orig_idx'])
    else:
        processed_students.sort(key=lambda x: int(x['roll_no']) if x['roll_no'].isdigit() else 999)

    return {
        'name': name,
        'slug': slug,
        'label': label,
        'subjects': subj_order,
        'total_max': total_max,
        'students': processed_students
    }


def draw_card_8(c, x, y, w, h, student, logo_path, sign_path):
    """Draw a single report card (8-per-page layout)"""
    corner_r = 5

    # Drop shadow
    c.saveState()
    c.setFillColor(colors.HexColor("#e2e8f0"))
    c.roundRect(x + 1.2, y - 1.2, w, h, corner_r, fill=1, stroke=0)
    c.restoreState()

    # Main Card with clipping
    c.saveState()
    clip_p = c.beginPath()
    clip_p.roundRect(x, y, w, h, corner_r)
    c.clipPath(clip_p, stroke=0)

    # Card background
    c.setFillColor(colors.white)
    c.rect(x, y, w, h, fill=1, stroke=0)

    # Top Header (Dark Navy)
    header_h = 33
    header_y = y + h - header_h
    c.setFillColor(colors.HexColor("#1e3a8a"))
    c.rect(x, header_y, w, header_h, fill=1, stroke=0)

    # Gold separator
    c.setFillColor(colors.HexColor("#ca8a04"))
    c.rect(x, header_y - 2, w, 2, fill=1, stroke=0)

    # School Logo
    if logo_path and os.path.exists(logo_path):
        c.drawImage(logo_path, x + 5, header_y + 4, width=25, height=25,
                    preserveAspectRatio=True, mask='auto')
        text_start_x = x + 34
    else:
        text_start_x = x + 10

    # School Name
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 8.4)
    c.drawString(text_start_x, header_y + 20, "SHREE JAGDAMBA CONVENT SCHOOL")
    c.setFillColor(colors.HexColor("#fef08a"))
    c.setFont("Helvetica-Bold", 6.2)
    c.drawString(text_start_x, header_y + 10, "DHADHERU (CHURU) RAJASTHAN")

    # Exam Banner Ribbon
    banner_h = 13
    banner_y = header_y - 2 - banner_h
    c.setFillColor(colors.HexColor("#f1f5f9"))
    c.rect(x, banner_y, w, banner_h, fill=1, stroke=0)
    c.setFillColor(colors.HexColor("#1e3a8a"))
    c.setFont("Helvetica-Bold", 7.0)
    c.drawCentredString(x + w / 2.0, banner_y + 3.8, EXAM_BANNER_TEXT)
    c.setStrokeColor(colors.HexColor("#cbd5e1"))
    c.setLineWidth(0.5)
    c.line(x, banner_y, x + w, banner_y)

    # Student Profile Section
    profile_top = banner_y - 3
    photo_w = 38
    photo_h = 47
    photo_x = x + 7
    photo_y = profile_top - photo_h - 1

    # Photo box
    c.setFillColor(colors.HexColor("#f8fafc"))
    c.setStrokeColor(colors.HexColor("#ca8a04"))
    c.setLineWidth(0.8)
    c.roundRect(photo_x, photo_y, photo_w, photo_h, 2, fill=1, stroke=1)

    photo_p = student.get('photo_path')
    if photo_p and os.path.exists(photo_p):
        try:
            c.drawImage(photo_p, photo_x + 1, photo_y + 1, width=photo_w - 2, height=photo_h - 2,
                        preserveAspectRatio=True, anchor='c', mask='auto')
        except:
            c.setFont("Helvetica", 6)
            c.setFillColor(colors.HexColor("#64748b"))
            c.drawCentredString(photo_x + photo_w / 2, photo_y + photo_h / 2 - 2, "PHOTO")
    else:
        c.setFont("Helvetica", 6)
        c.setFillColor(colors.HexColor("#64748b"))
        c.drawCentredString(photo_x + photo_w / 2, photo_y + photo_h / 2 - 2, "PHOTO")

    info_x = photo_x + photo_w + 7

    # Student Name
    c.setFillColor(colors.HexColor("#0f172a"))
    c.setFont("Helvetica-Bold", 9.2)
    s_name = student['name'].upper()
    if len(s_name) > 18:
        c.setFont("Helvetica-Bold", 8.2)
    if len(s_name) > 22:
        c.setFont("Helvetica-Bold", 7.2)
    c.drawString(info_x, profile_top - 10, s_name)

    # Roll No & Class
    c.setFont("Helvetica-Bold", 7.2)
    c.setFillColor(colors.HexColor("#475569"))
    c.drawString(info_x, profile_top - 21, "ROLL NO:")
    c.setFillColor(colors.HexColor("#1e3a8a"))
    c.drawString(info_x + 42, profile_top - 21, f"{student['roll_no']}")
    c.setFillColor(colors.HexColor("#475569"))
    c.drawString(info_x + 72, profile_top - 21, "CLASS:")
    c.setFillColor(colors.HexColor("#1e3a8a"))
    c.drawString(info_x + 104, profile_top - 21, f"{student['class']}")

    # Total & Percentage
    c.setFillColor(colors.HexColor("#475569"))
    c.drawString(info_x, profile_top - 32, "TOTAL:")
    c.setFillColor(colors.HexColor("#0f172a"))
    tot_val = student['total_obtained']
    tot_str = f"{int(tot_val)}" if isinstance(tot_val, (int, float)) and float(tot_val).is_integer() else f"{tot_val:.1f}"
    c.drawString(info_x + 42, profile_top - 32, f"{tot_str} / {student['total_max']}")
    c.setFillColor(colors.HexColor("#475569"))
    c.drawString(info_x + 90, profile_top - 32, "%:")
    pct_color = colors.HexColor("#059669") if student['percentage'] >= 60 else (
        colors.HexColor("#ca8a04") if student['percentage'] >= 33 else colors.HexColor("#dc2626"))
    c.setFillColor(pct_color)
    c.setFont("Helvetica-Bold", 7.8)
    c.drawString(info_x + 102, profile_top - 32, f"{student['percentage']:.1f}%")

    # Result Pill
    grade_x = info_x
    grade_y = profile_top - 46
    res_bg = colors.HexColor("#dcfce7") if "PASS" in student['result'] else colors.HexColor("#fee2e2")
    res_fg = colors.HexColor("#15803d") if "PASS" in student['result'] else colors.HexColor("#b91c1c")
    c.setFillColor(res_bg)
    c.setStrokeColor(res_fg)
    c.setLineWidth(0.5)
    c.roundRect(grade_x, grade_y, 52, 11, 2, fill=1, stroke=1)
    c.setFillColor(res_fg)
    c.setFont("Helvetica-Bold", 6.0)
    c.drawCentredString(grade_x + 26, grade_y + 3, student['result'])

    # Position Pill (top 5 only)
    pos = student.get('position')
    if pos:
        pos_x = grade_x + 58
        pos_w = 64
        pos_h = 11
        c.setFillColor(colors.HexColor("#fef3c7"))
        c.setStrokeColor(colors.HexColor("#d97706"))
        c.setLineWidth(0.6)
        c.roundRect(pos_x, grade_y, pos_w, pos_h, 2, fill=1, stroke=1)
        c.setFillColor(colors.HexColor("#92400e"))
        c.setFont("Helvetica-Bold", 6.2)
        c.drawCentredString(pos_x + pos_w / 2.0, grade_y + 3, f"POSITION: {pos}")

    # Marks Table
    subj_list = student['subjects']
    num_subj = len(subj_list)

    if num_subj == 3:
        col_w = [60, 48, 48, 48, 46]
        headers = ["SUBJECT"] + [s.upper() for s in subj_list] + ["TOTAL"]
        max_vals = ["Max Marks", "20", "20", "20", str(student['total_max'])]
    else:
        col_w = [48, 38, 38, 38, 38, 42]
        headers = ["SUBJECT"] + [s.upper() for s in subj_list] + ["TOTAL"]
        max_vals = ["Max Marks"] + ["20"] * num_subj + [str(student['total_max'])]

    tbl_w_actual = sum(col_w)
    tbl_x = x + (w - tbl_w_actual) / 2.0

    row_h_hdr = 11
    row_h_max = 10
    row_h_obt = 12
    tbl_h = row_h_hdr + row_h_max + row_h_obt
    tbl_bottom = photo_y - 4 - tbl_h

    # Table Header Row
    c.setFillColor(colors.HexColor("#1e3a8a"))
    c.rect(tbl_x, tbl_bottom + row_h_max + row_h_obt, tbl_w_actual, row_h_hdr, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 6.2)
    cur_x = tbl_x
    for i, h_text in enumerate(headers):
        if i == 0:
            c.drawString(cur_x + 4, tbl_bottom + row_h_max + row_h_obt + 3, h_text)
        else:
            c.drawCentredString(cur_x + col_w[i] / 2.0, tbl_bottom + row_h_max + row_h_obt + 3, h_text)
        cur_x += col_w[i]

    # Max Marks Row
    c.setFillColor(colors.HexColor("#f8fafc"))
    c.rect(tbl_x, tbl_bottom + row_h_obt, tbl_w_actual, row_h_max, fill=1, stroke=0)
    c.setFillColor(colors.HexColor("#64748b"))
    c.setFont("Helvetica", 5.8)
    cur_x = tbl_x
    for i, m_text in enumerate(max_vals):
        if i == 0:
            c.drawString(cur_x + 4, tbl_bottom + row_h_obt + 2.5, m_text)
        else:
            c.drawCentredString(cur_x + col_w[i] / 2.0, tbl_bottom + row_h_obt + 2.5, m_text)
        cur_x += col_w[i]

    # Obtained Marks Row
    c.setFillColor(colors.white)
    c.rect(tbl_x, tbl_bottom, tbl_w_actual, row_h_obt, fill=1, stroke=0)
    obt_vals = ["Marks Obt."]
    for s_name_col in subj_list:
        v = student['marks'].get(s_name_col, '-')
        obt_vals.append(v)
    obt_vals.append(tot_str)

    cur_x = tbl_x
    for i, o_val in enumerate(obt_vals):
        if isinstance(o_val, float):
            val_str = f"{int(o_val)}" if o_val.is_integer() else f"{o_val:.1f}"
        else:
            val_str = str(o_val)

        if i == 0:
            c.setFillColor(colors.HexColor("#334155"))
            c.setFont("Helvetica-Bold", 6.2)
            c.drawString(cur_x + 4, tbl_bottom + 3.5, val_str)
        else:
            if val_str in ['A', 'Inc.']:
                c.setFillColor(colors.HexColor("#dc2626"))
                c.setFont("Helvetica-Bold", 7.2)
            elif i == len(obt_vals) - 1:
                c.setFillColor(colors.HexColor("#1e3a8a"))
                c.setFont("Helvetica-Bold", 7.2)
            else:
                c.setFillColor(colors.HexColor("#0f172a"))
                c.setFont("Helvetica-Bold", 6.8)
            c.drawCentredString(cur_x + col_w[i] / 2.0, tbl_bottom + 3.5, val_str)
        cur_x += col_w[i]

    # Table Grid Borders
    c.setStrokeColor(colors.HexColor("#94a3b8"))
    c.setLineWidth(0.5)
    c.rect(tbl_x, tbl_bottom, tbl_w_actual, tbl_h, fill=0, stroke=1)
    c.line(tbl_x, tbl_bottom + row_h_obt, tbl_x + tbl_w_actual, tbl_bottom + row_h_obt)
    c.line(tbl_x, tbl_bottom + row_h_obt + row_h_max, tbl_x + tbl_w_actual, tbl_bottom + row_h_obt + row_h_max)
    cur_x = tbl_x
    for cw in col_w[:-1]:
        cur_x += cw
        c.line(cur_x, tbl_bottom, cur_x, tbl_bottom + tbl_h)

    # Footer Signatures
    foot_y = y + 5
    p_line_x = x + 10
    p_line_w = 68
    c.setStrokeColor(colors.HexColor("#94a3b8"))
    c.setLineWidth(0.5)
    c.setDash([1.5, 1.5], 0)
    c.line(p_line_x, foot_y + 13, p_line_x + p_line_w, foot_y + 13)
    c.setDash([], 0)
    c.setFillColor(colors.HexColor("#475569"))
    c.setFont("Helvetica-Bold", 5.8)
    c.drawCentredString(p_line_x + p_line_w / 2.0, foot_y + 4, "Parent's Signature")

    t_line_x = x + (w - 60) / 2.0
    t_line_w = 60
    c.setDash([1.5, 1.5], 0)
    c.line(t_line_x, foot_y + 13, t_line_x + t_line_w, foot_y + 13)
    c.setDash([], 0)
    c.drawCentredString(t_line_x + t_line_w / 2.0, foot_y + 4, "Class Teacher")

    pr_line_x = x + w - 75
    pr_line_w = 65
    if sign_path and os.path.exists(sign_path):
        try:
            c.drawImage(sign_path, pr_line_x + 12, foot_y + 11, width=42, height=18,
                        preserveAspectRatio=True, mask='auto')
        except:
            pass
    c.setDash([1.5, 1.5], 0)
    c.line(pr_line_x, foot_y + 13, pr_line_x + pr_line_w, foot_y + 13)
    c.setDash([], 0)
    c.setFillColor(colors.HexColor("#1e3a8a"))
    c.setFont("Helvetica-Bold", 6.0)
    c.drawCentredString(pr_line_x + pr_line_w / 2.0, foot_y + 4, "Principal")

    c.restoreState()

    # Outer border
    c.saveState()
    c.setStrokeColor(colors.HexColor("#1e3a8a"))
    c.setLineWidth(1.2)
    c.roundRect(x, y, w, h, corner_r, fill=0, stroke=1)
    c.restoreState()


def draw_cutting_lines(c, page_w, page_h, margin_x, margin_y, cols, rows, card_w, card_h, gap_x, gap_y, cards_on_page):
    c.saveState()
    c.setStrokeColor(colors.HexColor("#cbd5e1"))
    c.setLineWidth(0.5)
    c.setDash([3, 3], 0)

    actual_rows = (cards_on_page + cols - 1) // cols
    max_y = page_h - margin_y
    min_y = page_h - margin_y - actual_rows * card_h - (actual_rows - 1) * gap_y

    if cols > 1:
        mid_x = margin_x + card_w + gap_x / 2.0
        c.line(mid_x, min_y, mid_x, max_y)
        c.setFont("Helvetica", 6)
        c.setFillColor(colors.HexColor("#94a3b8"))
        c.drawCentredString(mid_x, max_y + 3, "✂ CUT HERE ✂")
        c.drawCentredString(mid_x, min_y - 8, "✂ CUT HERE ✂")

    for r in range(1, actual_rows):
        row_gap_y = page_h - margin_y - (r * card_h + (r - 0.5) * gap_y)
        c.line(margin_x, row_gap_y, page_w - margin_x, row_gap_y)
        c.setFont("Helvetica", 6)
        c.setFillColor(colors.HexColor("#94a3b8"))
        c.drawString(margin_x - 12, row_gap_y - 2, "✂")
        c.drawString(page_w - margin_x + 2, row_gap_y - 2, "✂")

    c.restoreState()


def render_pdf_8_per_page(students, output_pdf, logo_path, sign_path):
    page_w, page_h = A4
    margin_x = 16
    margin_y = 16
    cols = 2
    rows = 4
    cards_per_page = cols * rows
    gap_x = 12
    gap_y = 10
    card_w = (page_w - 2 * margin_x - (cols - 1) * gap_x) / cols
    card_h = (page_h - 2 * margin_y - (rows - 1) * gap_y) / rows

    cv = canvas.Canvas(output_pdf, pagesize=A4)
    total_students = len(students)

    for i, student in enumerate(students):
        card_idx = i % cards_per_page
        remaining = total_students - (i - card_idx)
        cards_on_page = min(cards_per_page, remaining)

        col = card_idx % cols
        row = card_idx // cols
        card_x = margin_x + col * (card_w + gap_x)
        card_y = page_h - margin_y - (row + 1) * card_h - row * gap_y

        if card_idx == 0:
            draw_cutting_lines(cv, page_w, page_h, margin_x, margin_y, cols, rows, card_w, card_h, gap_x, gap_y, cards_on_page)

        draw_card_8(cv, card_x, card_y, card_w, card_h, student, logo_path, sign_path)

        if card_idx == cards_per_page - 1 or i == total_students - 1:
            cv.showPage()

    cv.save()
    print(f"[OK] PDF generated ({total_students} students): {output_pdf}")


def generate_ukg_list_pdf(students, output_pdf):
    """Generate a simple UKG student list PDF (no photos, plain list)"""
    from reportlab.lib.pagesizes import A4
    from reportlab.lib import colors
    from reportlab.pdfgen import canvas as pdf_canvas

    page_w, page_h = A4
    cv = pdf_canvas.Canvas(output_pdf, pagesize=A4)

    margin_x = 50
    margin_y = 50
    y = page_h - margin_y

    # --- Header ---
    # School name
    cv.setFillColor(colors.HexColor("#1e3a8a"))
    cv.setFont("Helvetica-Bold", 14)
    cv.drawCentredString(page_w / 2, y, "SHREE JAGDAMBA CONVENT SCHOOL")
    y -= 18
    cv.setFont("Helvetica-Bold", 10)
    cv.setFillColor(colors.HexColor("#92400e"))
    cv.drawCentredString(page_w / 2, y, "DHADHERU (CHURU) RAJASTHAN")
    y -= 14

    # Gold divider
    cv.setStrokeColor(colors.HexColor("#ca8a04"))
    cv.setLineWidth(1.5)
    cv.line(margin_x, y, page_w - margin_x, y)
    y -= 14

    cv.setFillColor(colors.HexColor("#1e3a8a"))
    cv.setFont("Helvetica-Bold", 11)
    cv.drawCentredString(page_w / 2, y, "UKG CLASS — OCTOBER MAJOR TEST MARKS LIST — 2026")
    y -= 20

    # Table header
    col_x = [margin_x, margin_x + 40, margin_x + 220, margin_x + 310, margin_x + 360, margin_x + 410, margin_x + 460]
    col_labels = ["S.No", "Name", "Math", "Eng", "Hindi", "Total", "Result"]
    col_widths = [40, 175, 50, 50, 50, 50, 55]

    # Header row background
    cv.setFillColor(colors.HexColor("#1e3a8a"))
    cv.rect(margin_x, y - 4, sum(col_widths), 18, fill=1, stroke=0)
    cv.setFillColor(colors.white)
    cv.setFont("Helvetica-Bold", 8.5)
    cx = margin_x
    for i, lbl in enumerate(col_labels):
        if i == 0 or i == 1:
            cv.drawString(cx + 4, y + 1, lbl)
        else:
            cv.drawCentredString(cx + col_widths[i] / 2, y + 1, lbl)
        cx += col_widths[i]

    # Max marks row
    y -= 4 + 18
    cv.setFillColor(colors.HexColor("#f1f5f9"))
    cv.rect(margin_x, y - 4, sum(col_widths), 14, fill=1, stroke=0)
    cv.setFillColor(colors.HexColor("#64748b"))
    cv.setFont("Helvetica", 7.5)
    cx = margin_x
    max_row = ["", "Max Marks →", "20", "20", "20", "60", ""]
    for i, v in enumerate(max_row):
        if i == 0 or i == 1:
            cv.drawString(cx + 4, y - 1, v)
        else:
            cv.drawCentredString(cx + col_widths[i] / 2, y - 1, v)
        cx += col_widths[i]

    y -= 14

    # Rows
    total_max = 60
    for idx, st in enumerate(students):
        name = st['name']
        marks = st['marks']
        math_m = marks.get('Math', 'A')
        eng_m = marks.get('Eng', 'A')
        hindi_m = marks.get('Hindi', 'A')

        total_obt = 0
        for v in [math_m, eng_m, hindi_m]:
            if isinstance(v, int):
                total_obt += v

        row_vals = [
            str(idx + 1),
            name,
            str(math_m),
            str(eng_m),
            str(hindi_m) if hindi_m is not None else 'A',
            str(total_obt),
            st.get('result', '')
        ]

        bg = colors.HexColor("#f8fafc") if idx % 2 == 0 else colors.white
        cv.setFillColor(bg)
        cv.rect(margin_x, y - 4, sum(col_widths), 14, fill=1, stroke=0)

        cv.setFont("Helvetica", 8)
        cx = margin_x
        for i, v in enumerate(row_vals):
            if v in ('A', 'AB') and i not in (0, 1):
                cv.setFillColor(colors.HexColor("#dc2626"))
                cv.setFont("Helvetica-Bold", 8)
            elif i == len(row_vals) - 1:
                cv.setFillColor(colors.HexColor("#059669") if "PASS" in v else colors.HexColor("#b91c1c"))
                cv.setFont("Helvetica-Bold", 7.5)
            elif i == 5:
                cv.setFillColor(colors.HexColor("#1e3a8a"))
                cv.setFont("Helvetica-Bold", 8)
            else:
                cv.setFillColor(colors.HexColor("#0f172a"))
                cv.setFont("Helvetica", 8)

            if i == 0 or i == 1:
                cv.drawString(cx + 4, y - 1, str(v))
            else:
                cv.drawCentredString(cx + col_widths[i] / 2, y - 1, str(v))
            cx += col_widths[i]

        # Row border
        cv.setStrokeColor(colors.HexColor("#e2e8f0"))
        cv.setLineWidth(0.3)
        cv.line(margin_x, y - 4, margin_x + sum(col_widths), y - 4)

        y -= 14
        if y < margin_y + 60:
            cv.showPage()
            y = page_h - margin_y - 40

    # Outer table border
    # Signature section
    y -= 20
    cv.setStrokeColor(colors.HexColor("#1e3a8a"))
    cv.setLineWidth(0.5)
    cv.setFont("Helvetica-Bold", 9)
    cv.setFillColor(colors.HexColor("#475569"))
    cv.drawString(margin_x, y, "Class Teacher: ____________________")
    cv.drawString(page_w - 250, y, "Principal: ____________________")

    cv.save()
    print(f"[OK] UKG List PDF generated: {output_pdf}")


if __name__ == '__main__':
    os.makedirs(OUT_DIR, exist_ok=True)

    # ---- LOAD ALL CLASSES ----
    subj_map_3 = {'math': 'Math', 'maths': 'Math', 'eng': 'Eng', 'english': 'Eng', 'hindi': 'Hindi', 'evs': 'EVS'}
    subj_map_1 = {'math': 'Math', 'maths': 'Math', 'eng': 'Eng', 'english': 'Eng', 'hindi': 'Hindi'}

    all_class_configs = [
        {
            'json_file': 'ukg.json',
            'name': 'UKG',
            'slug': 'Oct_UKG',
            'label': 'UKG',
            'class_key': 'ukg',
            'subjects': ['Math', 'Eng', 'Hindi'],
            'subj_map': subj_map_1,
            'total_max': 60,
        },
        {
            'json_file': '1st class.json',
            'name': 'Class 1st',
            'slug': 'Oct_Class_1st',
            'label': '1st',
            'class_key': '1',
            'subjects': ['Math', 'Eng', 'Hindi'],
            'subj_map': subj_map_1,
            'total_max': 60,
        },
        {
            'json_file': '2nd class.json',
            'name': 'Class 2nd',
            'slug': 'Oct_Class_2nd',
            'label': '2nd',
            'class_key': '2',
            'subjects': ['Eng', 'Math', 'Hindi', 'EVS'],
            'subj_map': subj_map_3,
            'total_max': 80,
        },
        {
            'json_file': 'class 3rd.json',
            'name': 'Class 3rd',
            'slug': 'Oct_Class_3rd',
            'label': '3rd',
            'class_key': '3',
            'subjects': ['Math', 'Eng', 'Hindi', 'EVS'],
            'subj_map': subj_map_3,
            'total_max': 80,
        },
        {
            'json_file': '4_5th class.json',
            'name': 'Class 4th/5th',
            'slug': 'Oct_Class_4th_5th',
            'label': '4th/5th',
            'class_key': '4_5',
            'subjects': ['Math', 'Eng', 'Hindi', 'EVS'],
            'subj_map': subj_map_3,
            'total_max': 80,
            'is_combined_4_5': True,
        },
    ]

    for cfg in all_class_configs:
        json_file = cfg.pop('json_file')
        print(f"\nProcessing {cfg['name']}...")

        try:
            data = load_json_class(json_file)
        except Exception as e:
            print(f"  [WARN] Could not load {json_file}: {e}")
            continue

        cfg['students'] = data.get('students', [])
        class_info = process_class(cfg)

        pdf_path = os.path.join(OUT_DIR, f"{cfg['slug']}_Report_Cards_8perPage.pdf")
        try:
            render_pdf_8_per_page(class_info['students'], pdf_path, LOGO_PATH, SIGN_PATH)
        except (PermissionError, OSError) as e:
            alt = pdf_path.replace('.pdf', '_Updated.pdf')
            render_pdf_8_per_page(class_info['students'], alt, LOGO_PATH, SIGN_PATH)
            pdf_path = alt

        # Preview PNG
        try:
            doc = pymupdf.open(pdf_path)
            pix = doc[0].get_pixmap(dpi=150)
            preview_img = pdf_path.replace('.pdf', '_Page_1.png')
            pix.save(preview_img)
            doc.close()
            print(f"  [IMG]  Preview: {preview_img}")
        except Exception as e:
            print(f"  [WARN] Preview failed: {e}")

    # ---- UKG SIMPLE LIST ----
    print("\n[LIST] Generating UKG Simple List PDF...")
    try:
        ukg_data = load_json_class('ukg.json')
        ukg_students_raw = ukg_data.get('students', [])
        # Process UKG students for list
        ukg_processed = []
        for s in ukg_students_raw:
            marks = s.get('marks', {})
            math_m = marks.get('Math', marks.get('math', 'A'))
            eng_m = marks.get('Eng', marks.get('English', marks.get('english', 'A')))
            hindi_m = marks.get('Hindi', marks.get('hindi', 'A'))

            total = 0
            for v in [math_m, eng_m, hindi_m]:
                if isinstance(v, (int, float)):
                    total += int(math.ceil(v))

            pct = (total / 60) * 100
            result = "PASSED" if pct >= 33 else "NEEDS IMPR."
            absent_any = any(str(v).strip().upper() in ('A', 'AB', 'NONE', 'ABSENT')
                             or v is None for v in [math_m, eng_m, hindi_m])
            if absent_any:
                result = "ABSENT"

            ukg_processed.append({
                'name': s.get('student_name', ''),
                'roll_no': str(s.get('s_no', '')).zfill(2),
                'marks': {'Math': math_m, 'Eng': eng_m, 'Hindi': hindi_m if hindi_m is not None else 'A'},
                'total_obtained': total,
                'percentage': pct,
                'result': result,
                'subjects': ['Math', 'Eng', 'Hindi'],
                'class': 'UKG',
                'class_full': 'UKG',
                'total_max': 60,
                'absent_count': 0,
                'photo_path': None
            })

        ukg_list_pdf = os.path.join(OUT_DIR, 'Oct_UKG_Simple_List.pdf')
        generate_ukg_list_pdf(ukg_processed, ukg_list_pdf)
    except Exception as e:
        print(f"  [WARN] UKG List error: {e}")
        import traceback
        traceback.print_exc()

    print("\n[OK] ALL DONE! PDFs saved in:", OUT_DIR)
