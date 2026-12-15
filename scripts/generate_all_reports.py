import os
import json
import re
import math
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas
import pymupdf

def format_rank(rank):
    """Format numeric rank to 1st, 2nd, 3rd, 4th, 5th etc."""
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
    """Accurately match student photo from public/images/students/"""
    clean_name = student_name.lower().strip()
    clean_name = clean_name.replace('sarsvati', 'sarswati').replace('bharti', 'bharati')

    if '4' in str(class_key) or '5' in str(class_key):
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
            'praveena': 'class-4-praveena.jpg'
        }
        folder = os.path.join('public', 'images', 'students', 'class_4_5')
        if clean_name in explicit_map:
            p = os.path.join(folder, explicit_map[clean_name])
            if os.path.exists(p):
                return p
        for fn in os.listdir(folder):
            if clean_name.split()[0] in fn.lower():
                return os.path.join(folder, fn)
        return None

    if '1' in str(class_key):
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
        folder = os.path.join('public', 'images', 'students', 'class_1')
        if clean_name in explicit_map_1:
            p = os.path.join(folder, explicit_map_1[clean_name])
            if os.path.exists(p):
                return p
        folders = ['class_1']
        prefix = 'class-1'
    elif '2' in str(class_key):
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
        folder = os.path.join('public', 'images', 'students', 'class_2')
        if clean_name in explicit_map_2:
            p = os.path.join(folder, explicit_map_2[clean_name])
            if os.path.exists(p):
                return p
        folders = ['class_2']
        prefix = 'class-2'
    elif '3' in str(class_key):
        explicit_map_3 = {
            'neha': 'class-3-neha-bhamu.jpg',
            'neha bhambhu': 'class-3-neha-bhamu.jpg',
            'kartik dan': 'class-3-kartik-dan-charan.jpg',
            'kartik dan charan': 'class-3-kartik-dan-charan.jpg',
            'mukesh': 'class-3-mukesh-nehara.jpg',
            'mukesh nehara': 'class-3-mukesh-nehara.jpg',
            'riyanspal': 'class-3-riyans-pal.jpg',
            'riyans pal': 'class-3-riyans-pal.jpg',
            'vijay': 'class-3-vijay-kheriya.jpg',
            'vijay kheria': 'class-3-vijay-kheriya.jpg',
            'pankaj': 'class-3-pankaj-nehara.jpg',
            'pankaj nehra': 'class-3-pankaj-nehara.jpg',
            'babulal': 'class-3-babulal.jpg',
            'babu lal': 'class-3-babulal.jpg',
            'dikshit': 'class-3-dikshit-charan.jpg',
            'diksheet charan': 'class-3-dikshit-charan.jpg',
            'aasish': 'class-3-aasish.jpg',
            'aashish nehara': 'class-3-aasish.jpg',
        }
        folder = os.path.join('public', 'images', 'students', 'class_3')
        if clean_name in explicit_map_3:
            p = os.path.join(folder, explicit_map_3[clean_name])
            if os.path.exists(p):
                return p
        folders = ['class_3']
        prefix = 'class-3'
    else:
        folders = ['class_1', 'class_2', 'class_3', 'class_4_5']
        prefix = ''

    # normalized version without hyphens/spaces
    norm_target = re.sub(r'[^a-z0-9]', '', clean_name)
    name_parts = re.split(r'[\s\-]+', clean_name)
    first_part = name_parts[0]
    
    for folder in folders:
        dir_path = os.path.join('public', 'images', 'students', folder)
        if not os.path.exists(dir_path):
            continue
            
        all_files = os.listdir(dir_path)
        # 1. Exact match with normalized string
        for fn in all_files:
            fn_lower = fn.lower()
            if prefix and not fn_lower.startswith(prefix):
                continue
            norm_fn = re.sub(r'[^a-z0-9]', '', fn_lower)
            if norm_target in norm_fn or norm_fn.replace(prefix.replace('-', ''), '') in norm_target:
                return os.path.join(dir_path, fn)

        # 2. Check if all name parts match
        for fn in all_files:
            fn_lower = fn.lower()
            if prefix and not fn_lower.startswith(prefix):
                continue
            if all(part in fn_lower for part in name_parts):
                return os.path.join(dir_path, fn)
                
        # 3. First and last name match
        if len(name_parts) > 1:
            for fn in all_files:
                fn_lower = fn.lower()
                if prefix and not fn_lower.startswith(prefix):
                    continue
                if name_parts[0] in fn_lower and name_parts[-1] in fn_lower:
                    return os.path.join(dir_path, fn)
                    
        # 4. First name match
        for fn in all_files:
            fn_lower = fn.lower()
            if prefix and not fn_lower.startswith(prefix):
                continue
            if first_part in fn_lower:
                return os.path.join(dir_path, fn)
                
    return None


def parse_all_classes(marks_file=r'C:\Users\klsut\Downloads\marks.json'):
    with open(marks_file, 'r', encoding='utf-8') as f:
        text = f.read()

    sections = re.split(r'(class\s+[^\n\r]+)', text)
    classes_raw = {}
    for i in range(1, len(sections), 2):
        h = sections[i].strip()
        raw = sections[i+1].strip()
        data = json.loads(raw)
        if isinstance(data, dict):
            classes_raw[h] = data.get('students', [])
        else:
            classes_raw[h] = data

    class_configs = [
        {
            'name': 'Class 1st',
            'slug': 'Class_1st',
            'label': '1st',
            'raw_students': classes_raw.get('class 1st', []),
            'subjects': ['English', 'Maths', 'Hindi'],
            'subj_map': {'math': 'Maths', 'maths': 'Maths', 'english': 'English', 'hindi': 'Hindi'},
            'max_per_subj': 20,
            'total_max': 60
        },
        {
            'name': 'Class 2nd',
            'slug': 'Class_2nd',
            'label': '2nd',
            'raw_students': classes_raw.get('class 2nd', []),
            'subjects': ['English', 'EVS', 'Maths', 'Hindi'],
            'subj_map': {'english': 'English', 'evs': 'EVS', 'maths': 'Maths', 'math': 'Maths', 'hindi': 'Hindi'},
            'max_per_subj': 20,
            'total_max': 80
        },
        {
            'name': 'Class 3rd',
            'slug': 'Class_3rd',
            'label': '3rd',
            'raw_students': classes_raw.get('class 3rd', []),
            'subjects': ['English', 'EVS', 'Maths', 'Hindi'],
            'subj_map': {'english': 'English', 'evs': 'EVS', 'math': 'Maths', 'maths': 'Maths', 'hindi': 'Hindi'},
            'max_per_subj': 20,
            'total_max': 80
        },
        {
            'name': 'Class 4th/5th',
            'slug': 'Class_4th_5th',
            'label': '4th/5th',
            'is_combined_4_5': True,
            'raw_students': classes_raw.get('class 5/4th', []),
            'subjects': ['English', 'EVS', 'Maths', 'Hindi'],
            'subj_map': {'english': 'English', 'evs': 'EVS', 'math': 'Maths', 'maths': 'Maths', 'hindi': 'Hindi'},
            'max_per_subj': 20,
            'total_max': 80
        }
    ]

    all_parsed_classes = []

    for cfg in class_configs:
        cname = cfg['name']
        clabel = cfg['label']
        raw_list = cfg['raw_students']
        subj_order = cfg['subjects']
        subj_map = cfg['subj_map']
        total_max = cfg['total_max']

        processed_students = []
        for orig_idx, s in enumerate(raw_list):
            roll = str(s['roll_no']).zfill(2) if str(s['roll_no']).isdigit() else str(s['roll_no'])
            name = str(s['name']).strip()
            marks = s.get('marks', {})

            if cfg.get('is_combined_4_5'):
                c5_names = ['laxmi', 'sonakshi', 'durlabh']
                is_c5 = any(c in name.lower() for c in c5_names)
                student_class = '5th' if is_c5 else '4th'
                student_class_full = f"Class {student_class}"
            else:
                student_class = clabel
                student_class_full = cname

            total_obtained = 0
            absent_count = 0
            absent_subjs = []

            normalized_marks = {}
            for k, v in marks.items():
                canon_k = subj_map.get(k.lower(), k)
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
                elif str(val).strip().upper() == 'A':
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

            pct = (total_obtained / total_max) * 100.0

            if absent_count == 0:
                result = "PASSED" if pct >= 33 else "NEEDS IMPR."
            else:
                result = f"AB ({absent_subjs[0]})" if len(absent_subjs) == 1 else "ABSENT"

            photo_path = resolve_photo(student_class, name)

            processed_students.append({
                '_orig_idx': orig_idx,
                'roll_no': roll,
                'name': name,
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

        # Calculate Ranking across students in this class
        sorted_students = sorted(processed_students, key=lambda x: (x['total_obtained'], -int(x['roll_no']) if str(x['roll_no']).isdigit() else 0), reverse=True)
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

        # Sort back by roll number (or preserve original sequence for combined 4/5)
        if cfg.get('is_combined_4_5'):
            processed_students.sort(key=lambda x: x['_orig_idx'])
        else:
            processed_students.sort(key=lambda x: int(x['roll_no']) if str(x['roll_no']).isdigit() else 999)
        all_parsed_classes.append({
            'name': cname,
            'slug': cfg.get('slug', cname.lower().replace(' ', '_')),
            'label': clabel,
            'subjects': subj_order,
            'total_max': total_max,
            'students': processed_students
        })

    return all_parsed_classes


def draw_card_8(c, x, y, w, h, student, logo_path, sign_path):
    """Draw a single report card for 8-per-page layout (w~275, h~195)"""
    corner_r = 5
    
    # 1. Drop shadow
    c.saveState()
    c.setFillColor(colors.HexColor("#e2e8f0"))
    c.roundRect(x + 1.2, y - 1.2, w, h, corner_r, fill=1, stroke=0)
    c.restoreState()
    
    # 2. Main Card Body with clipping
    c.saveState()
    clip_p = c.beginPath()
    clip_p.roundRect(x, y, w, h, corner_r)
    c.clipPath(clip_p, stroke=0)
    
    # Card background
    c.setFillColor(colors.white)
    c.rect(x, y, w, h, fill=1, stroke=0)
    
    # Top Header Background (Dark Navy)
    header_h = 33
    header_y = y + h - header_h
    c.setFillColor(colors.HexColor("#1e3a8a"))
    c.rect(x, header_y, w, header_h, fill=1, stroke=0)
    
    # Gold separator line
    c.setFillColor(colors.HexColor("#ca8a04"))
    c.rect(x, header_y - 2, w, 2, fill=1, stroke=0)
    
    # School Logo
    if logo_path and os.path.exists(logo_path):
        c.drawImage(logo_path, x + 5, header_y + 4, width=25, height=25, preserveAspectRatio=True, mask='auto')
        text_start_x = x + 34
    else:
        text_start_x = x + 10
        
    # School Name & Subtitle (CBSE removed completely as requested)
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
    c.drawCentredString(x + w/2.0, banner_y + 3.8, "SEPTEMBER MAJOR TEST REPORT - 2026")
    
    # Divider under banner
    c.setStrokeColor(colors.HexColor("#cbd5e1"))
    c.setLineWidth(0.5)
    c.line(x, banner_y, x + w, banner_y)
    
    # Student Profile Section
    profile_top = banner_y - 3
    photo_w = 38
    photo_h = 47
    photo_x = x + 7
    photo_y = profile_top - photo_h - 1
    
    # Photo box border & background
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
            c.drawCentredString(photo_x + photo_w/2, photo_y + photo_h/2 - 2, "PHOTO")
    else:
        c.setFont("Helvetica", 6)
        c.setFillColor(colors.HexColor("#64748b"))
        c.drawCentredString(photo_x + photo_w/2, photo_y + photo_h/2 - 2, "PHOTO")

    info_x = photo_x + photo_w + 7
    
    # Student Name
    c.setFillColor(colors.HexColor("#0f172a"))
    c.setFont("Helvetica-Bold", 9.2)
    s_name = student['name'].upper()
    if len(s_name) > 18:
        c.setFont("Helvetica-Bold", 8.2)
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
    tot_str = f"{int(tot_val)}" if isinstance(tot_val, (int, float)) and tot_val.is_integer() else f"{tot_val:.1f}"
    c.drawString(info_x + 42, profile_top - 32, f"{tot_str} / {student['total_max']}")
    
    c.setFillColor(colors.HexColor("#475569"))
    c.drawString(info_x + 90, profile_top - 32, "%:")
    pct_color = colors.HexColor("#059669") if student['percentage'] >= 60 else (colors.HexColor("#ca8a04") if student['percentage'] >= 33 else colors.HexColor("#dc2626"))
    c.setFillColor(pct_color)
    c.setFont("Helvetica-Bold", 7.8)
    c.drawString(info_x + 102, profile_top - 32, f"{student['percentage']:.1f}%")
    
    # Result Pill & Position Pill (Grade removed!)
    grade_x = info_x
    grade_y = profile_top - 46
    
    # 1. Result Pill
    res_bg = colors.HexColor("#dcfce7") if "PASS" in student['result'] else colors.HexColor("#fee2e2")
    res_fg = colors.HexColor("#15803d") if "PASS" in student['result'] else colors.HexColor("#b91c1c")
    c.setFillColor(res_bg)
    c.setStrokeColor(res_fg)
    c.setLineWidth(0.5)
    c.roundRect(grade_x, grade_y, 52, 11, 2, fill=1, stroke=1)
    c.setFillColor(res_fg)
    c.setFont("Helvetica-Bold", 6.0)
    c.drawCentredString(grade_x + 26, grade_y + 3, student['result'])
    
    # 2. Position in Class Pill (ONLY FOR TOP 5 STUDENTS)
    pos = student.get('position')
    if pos:
        pos_x = grade_x + 58
        pos_w = 64
        pos_h = 11
        c.setFillColor(colors.HexColor("#fef3c7"))  # Soft Gold bg
        c.setStrokeColor(colors.HexColor("#d97706")) # Amber border
        c.setLineWidth(0.6)
        c.roundRect(pos_x, grade_y, pos_w, pos_h, 2, fill=1, stroke=1)
        
        c.setFillColor(colors.HexColor("#92400e"))  # Deep Amber text
        c.setFont("Helvetica-Bold", 6.2)
        c.drawCentredString(pos_x + pos_w/2.0, grade_y + 3, f"POSITION: {pos}")

    # Marks Table (Dynamic: 3 subjects for Class 1, 4 subjects for Class 2, 3, 4, 5)
    subj_list = student['subjects']
    num_subj = len(subj_list)
    
    if num_subj == 3:
        # 5 columns: Subject (60), Subj1 (48), Subj2 (48), Subj3 (48), Total (46) -> sum=250
        col_w = [60, 48, 48, 48, 46]
        headers = ["SUBJECT"] + [s.upper() for s in subj_list] + ["TOTAL"]
        max_vals = ["Max Marks", "20", "20", "20", str(student['total_max'])]
    else:
        # 6 columns: Subject (48), Subj1 (38), Subj2 (38), Subj3 (38), Subj4 (38), Total (42) -> sum=242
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
            c.drawCentredString(cur_x + col_w[i]/2.0, tbl_bottom + row_h_max + row_h_obt + 3, h_text)
        cur_x += col_w[i]
        
    # Table Max Marks Row
    c.setFillColor(colors.HexColor("#f8fafc"))
    c.rect(tbl_x, tbl_bottom + row_h_obt, tbl_w_actual, row_h_max, fill=1, stroke=0)
    c.setFillColor(colors.HexColor("#64748b"))
    c.setFont("Helvetica", 5.8)
    
    cur_x = tbl_x
    for i, m_text in enumerate(max_vals):
        if i == 0:
            c.drawString(cur_x + 4, tbl_bottom + row_h_obt + 2.5, m_text)
        else:
            c.drawCentredString(cur_x + col_w[i]/2.0, tbl_bottom + row_h_obt + 2.5, m_text)
        cur_x += col_w[i]
        
    # Table Obtained Marks Row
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
            c.drawCentredString(cur_x + col_w[i]/2.0, tbl_bottom + 3.5, val_str)
        cur_x += col_w[i]
        
    # Table grid borders
    c.setStrokeColor(colors.HexColor("#94a3b8"))
    c.setLineWidth(0.5)
    c.rect(tbl_x, tbl_bottom, tbl_w_actual, tbl_h, fill=0, stroke=1)
    c.line(tbl_x, tbl_bottom + row_h_obt, tbl_x + tbl_w_actual, tbl_bottom + row_h_obt)
    c.line(tbl_x, tbl_bottom + row_h_obt + row_h_max, tbl_x + tbl_w_actual, tbl_bottom + row_h_obt + row_h_max)
    cur_x = tbl_x
    for cw in col_w[:-1]:
        cur_x += cw
        c.line(cur_x, tbl_bottom, cur_x, tbl_bottom + tbl_h)

    # Footer Section (Signatures)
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
    c.drawCentredString(p_line_x + p_line_w/2.0, foot_y + 4, "Parent's Signature")
    
    t_line_x = x + (w - 60)/2.0
    t_line_w = 60
    c.setStrokeColor(colors.HexColor("#94a3b8"))
    c.setLineWidth(0.5)
    c.setDash([1.5, 1.5], 0)
    c.line(t_line_x, foot_y + 13, t_line_x + t_line_w, foot_y + 13)
    c.setDash([], 0)
    c.setFillColor(colors.HexColor("#475569"))
    c.setFont("Helvetica-Bold", 5.8)
    c.drawCentredString(t_line_x + t_line_w/2.0, foot_y + 4, "Class Teacher")
    
    pr_line_x = x + w - 75
    pr_line_w = 65
    if sign_path and os.path.exists(sign_path):
        try:
            c.drawImage(sign_path, pr_line_x + 12, foot_y + 11, width=42, height=18,
                        preserveAspectRatio=True, mask='auto')
        except:
            pass
            
    c.setStrokeColor(colors.HexColor("#94a3b8"))
    c.setLineWidth(0.5)
    c.line(pr_line_x, foot_y + 13, pr_line_x + pr_line_w, foot_y + 13)
    c.setFillColor(colors.HexColor("#1e3a8a"))
    c.setFont("Helvetica-Bold", 6.0)
    c.drawCentredString(pr_line_x + pr_line_w/2.0, foot_y + 4, "Principal")

    c.restoreState()

    # Stroke the outer border crisp & clean
    c.saveState()
    c.setStrokeColor(colors.HexColor("#1e3a8a"))
    c.setLineWidth(1.2)
    c.roundRect(x, y, w, h, corner_r, fill=0, stroke=1)
    c.restoreState()


def draw_cutting_lines(c, page_w, page_h, margin_x, margin_y, cols, rows, card_w, card_h, gap_x, gap_y, cards_on_page):
    """Draw light scissor/cutting guidelines between cards for easy paper trimming"""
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
    """Render a list of students into an 8-per-page A4 PDF"""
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
    
    c = canvas.Canvas(output_pdf, pagesize=A4)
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
            draw_cutting_lines(c, page_w, page_h, margin_x, margin_y, cols, rows, card_w, card_h, gap_x, gap_y, cards_on_page)
            
        draw_card_8(c, card_x, card_y, card_w, card_h, student, logo_path, sign_path)
        
        if card_idx == cards_per_page - 1 or i == total_students - 1:
            c.showPage()
            
    c.save()
    print(f"Generated PDF ({total_students} students): {output_pdf}")


if __name__ == '__main__':
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    logo = os.path.join(base_dir, 'public', 'images', 'logo.png')
    sign = os.path.join(base_dir, 'public', 'images', 'sign', 'principal.png')
    out_dir = os.path.join(base_dir, 'Result')
    os.makedirs(out_dir, exist_ok=True)
    
    all_classes = parse_all_classes()
    
    all_students_combined = []
    
    for c_info in all_classes:
        slug = c_info.get('slug', c_info['name'].lower().replace(' ', '_').replace('/', '_'))
        pdf_path = os.path.join(out_dir, f"{slug}_Report_Cards_8perPage.pdf")
        
        try:
            render_pdf_8_per_page(c_info['students'], pdf_path, logo, sign)
        except (PermissionError, OSError) as e:
            print(f"Warning: {pdf_path} is locked ({e}). Saving to updated path...")
            alt_path = pdf_path.replace('.pdf', '_Updated.pdf')
            render_pdf_8_per_page(c_info['students'], alt_path, logo, sign)
            pdf_path = alt_path

        all_students_combined.extend(c_info['students'])
        
        # Render Page 1 PNG preview
        doc = pymupdf.open(pdf_path)
        pix = doc[0].get_pixmap(dpi=150)
        preview_img = os.path.join(out_dir, f"{slug}_Report_8perPage_Page_1.png")
        pix.save(preview_img)
        doc.close()
        print(f"Saved preview: {preview_img}")
        
    # Generate Combined All Classes Master PDF
    master_pdf = os.path.join(out_dir, "All_Classes_Report_Cards_8perPage.pdf")
    try:
        render_pdf_8_per_page(all_students_combined, master_pdf, logo, sign)
    except (PermissionError, OSError):
        print(f"Notice: {master_pdf} is currently open in a PDF viewer. Waiting 1 second and retrying...")
        import time
        time.sleep(1)
        try:
            render_pdf_8_per_page(all_students_combined, master_pdf, logo, sign)
        except (PermissionError, OSError):
            alt_master_pdf = os.path.join(out_dir, "All_Classes_Report_Cards_8perPage_Updated.pdf")
            render_pdf_8_per_page(all_students_combined, alt_master_pdf, logo, sign)
            print(f"Saved master PDF as {alt_master_pdf} because the original file was locked by an active viewer.")
    
    print("\nAll classes PDF generation completed successfully!")
