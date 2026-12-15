import json
import os
import openpyxl

REPO_ROOT = r"C:\Users\klsut\Documents\jagdamba"

archana_info = {
    "student_name": "ARCHANA SUTHAR",
    "father_name": "ARJUN RAM",
    "mother_name": "VIMLA DEVI",
    "dob": "01/03/2018",
    "image": "class_3/class-3-archana.jpg"
}

bharti_info = {
    "student_name": "BHARTI NEHARA",
    "father_name": "RAKESH",
    "mother_name": "MAMTA",
    "dob": "15/01/2018",
    "image": "class_3/class-3-bharati.jpg"
}

# 1. Update class3_students.json in public and dist
for folder in ["public", "dist"]:
    filepath = os.path.join(REPO_ROOT, folder, "json", "class3", "class3_students.json")
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            students = json.load(f)
        for s in students:
            if s.get("roll_no") == 4:
                s["student_name"] = archana_info["student_name"]
                s["father_name"] = archana_info["father_name"]
                s["mother_name"] = archana_info["mother_name"]
                s["dob"] = archana_info["dob"]
                s["image"] = archana_info["image"]
            elif s.get("roll_no") == 5:
                s["student_name"] = bharti_info["student_name"]
                s["father_name"] = bharti_info["father_name"]
                s["mother_name"] = bharti_info["mother_name"]
                s["dob"] = bharti_info["dob"]
                s["image"] = bharti_info["image"]
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(students, f, indent=2, ensure_ascii=False)
        print(f"Updated {filepath}")

# 2. Update test1.json and test2.json in public and dist
for test_file in ["test1.json", "test2.json"]:
    for folder in ["public", "dist"]:
        filepath = os.path.join(REPO_ROOT, folder, "json", "class3", test_file)
        if os.path.exists(filepath):
            with open(filepath, "r", encoding="utf-8") as f:
                tests = json.load(f)
            for row in tests:
                if row.get("roll_no") == 4:
                    row["student_name"] = archana_info["student_name"]
                elif row.get("roll_no") == 5:
                    row["student_name"] = bharti_info["student_name"]
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(tests, f, indent=2, ensure_ascii=False)
            print(f"Updated {filepath}")

# 3. Update Excel workbooks
excel_files = [
    os.path.join(REPO_ROOT, "Student_List_All_Classes.xlsx"),
    os.path.join(REPO_ROOT, "public", "data", "Student_List_All_Classes.xlsx"),
    os.path.join(REPO_ROOT, "dist", "data", "Student_List_All_Classes.xlsx")
]

for expath in excel_files:
    if not os.path.exists(expath):
        continue
    wb = openpyxl.load_workbook(expath)
    if "Class 3" in wb.sheetnames:
        ws = wb["Class 3"]
        headers = [ws.cell(1, col).value for col in range(1, ws.max_column + 1)]
        idx_roll = headers.index('roll_no') + 1
        idx_name = headers.index('student_name') + 1
        idx_father = headers.index('father_name') + 1
        idx_mother = headers.index('mother_name') + 1
        idx_dob = headers.index('dob') + 1
        idx_image = headers.index('image') + 1 if 'image' in headers else None

        for row in range(2, ws.max_row + 1):
            r_val = ws.cell(row, idx_roll).value
            if r_val == 4:
                ws.cell(row, idx_name, value=archana_info["student_name"])
                ws.cell(row, idx_father, value=archana_info["father_name"])
                ws.cell(row, idx_mother, value=archana_info["mother_name"])
                ws.cell(row, idx_dob, value=archana_info["dob"])
                if idx_image:
                    ws.cell(row, idx_image, value=archana_info["image"])
            elif r_val == 5:
                ws.cell(row, idx_name, value=bharti_info["student_name"])
                ws.cell(row, idx_father, value=bharti_info["father_name"])
                ws.cell(row, idx_mother, value=bharti_info["mother_name"])
                ws.cell(row, idx_dob, value=bharti_info["dob"])
                if idx_image:
                    ws.cell(row, idx_image, value=bharti_info["image"])
        wb.save(expath)
        print(f"Updated Excel workbook {expath}")

# 4. Update marks.json if exists
marks_file = r"C:\Users\klsut\Downloads\marks.json"
if os.path.exists(marks_file):
    with open(marks_file, "r", encoding="utf-8") as f:
        text = f.read()
    import re
    sections = re.split(r'(class\s+[^\n\r]+)', text)
    new_sections = [sections[0]]
    for i in range(1, len(sections), 2):
        header = sections[i]
        raw = sections[i+1]
        if "3" in header.lower():
            try:
                data = json.loads(raw.strip())
                for s in data:
                    if s.get("roll_no") == 4:
                        s["name"] = "Archana Suthar"
                    elif s.get("roll_no") == 5:
                        s["name"] = "Bharti Nehara"
                raw = "\n" + json.dumps(data, indent=2, ensure_ascii=False) + "\n\n"
            except Exception as e:
                print(f"Error updating marks.json class 3 section: {e}")
        new_sections.append(header)
        new_sections.append(raw)
    with open(marks_file, "w", encoding="utf-8") as f:
        f.write("".join(new_sections))
    print(f"Updated {marks_file}")

print("Fix completed successfully!")
