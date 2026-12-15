import os
import sys
import pymupdf

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from generate_all_reports import parse_all_classes, render_pdf_8_per_page

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    logo = os.path.join(base_dir, 'public', 'images', 'logo.png')
    sign = os.path.join(base_dir, 'public', 'images', 'sign', 'principal.png')
    out_dir = os.path.join(base_dir, 'Result')
    os.makedirs(out_dir, exist_ok=True)

    all_classes = parse_all_classes()
    c45 = [c for c in all_classes if '4th' in c['name']][0]

    # Target students requested by user:
    # Ankit, Arav, Anuradha, Dhiraj, Nishtha, Ravi Prakash
    target_names = ['ankit', 'anuradha', 'arav', 'dhiraj', 'nishtha', 'ravi prakash']
    
    selected_students = []
    for s in c45['students']:
        s_name_lower = s['name'].lower()
        if any(t in s_name_lower for t in target_names):
            selected_students.append(s)

    # Sort in roll number order
    selected_students.sort(key=lambda x: int(x['roll_no']) if str(x['roll_no']).isdigit() else 999)

    print(f"Found {len(selected_students)} selected students:")
    for s in selected_students:
        print(f"  Roll {s['roll_no']}: {s['name']} | Class {s['class']} | Total {s['total_obtained']} | Pos {s.get('position')} | Photo {s.get('photo_path')}")

    out_pdf = os.path.join(out_dir, 'Class_4th_Selected_Students_Report_Cards.pdf')
    render_pdf_8_per_page(selected_students, out_pdf, logo, sign)
    print(f"Generated PDF: {out_pdf}")

    # Generate PNG preview
    doc = pymupdf.open(out_pdf)
    print(f"Total pages in PDF: {len(doc)}")
    pix = doc[0].get_pixmap(dpi=150)
    preview_img = os.path.join(out_dir, 'Class_4th_Selected_Students_Report_Cards_Page_1.png')
    pix.save(preview_img)
    doc.close()
    print(f"Saved preview image: {preview_img}")

    # Copy to web and download destinations
    destinations = [
        os.path.join(base_dir, 'public', 'pdf', 'major_test', 'Class_4th_Selected_Students_Report_Cards.pdf'),
        os.path.join(base_dir, 'dist', 'pdf', 'major_test', 'Class_4th_Selected_Students_Report_Cards.pdf'),
        r'C:\Users\klsut\Downloads\major test\Class_4th_Selected_Students_Report_Cards.pdf',
        r'C:\Users\klsut\Downloads\Selected_Students_Report_Cards.pdf',
        r'C:\Users\klsut\Downloads\Ankit_Arav_Anuradha_Dhiraj_Nishtha_Ravi_Report_Cards.pdf'
    ]

    import shutil
    for dest in destinations:
        try:
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copyfile(out_pdf, dest)
            print(f"Copied to: {dest}")
        except Exception as e:
            print(f"Could not copy to {dest}: {e}")

if __name__ == '__main__':
    main()
