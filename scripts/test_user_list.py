import sys
import os
import json

sys.path.append('scripts')
import generate_all_reports

raw_user_list = [
  {"roll_no": "01", "name": "Dindyal", "marks": {"Hindi": 15, "English": 12, "EVS": 15, "Math": 16}},
  {"roll_no": "02", "name": "Dinesh Simar", "marks": {"Hindi": 9, "English": 14, "EVS": 15, "Math": 16}},
  {"roll_no": "03", "name": "Kaushalya", "marks": {"Hindi": 19, "English": 17, "EVS": 16.5, "Math": 19}},
  {"roll_no": "04", "name": "Manisha", "marks": {"Hindi": 5, "English": 5, "EVS": 4, "Math": 14}},
  {"roll_no": "05", "name": "Naveen Simar", "marks": {"Hindi": 17, "English": 11, "EVS": 11, "Math": 12}},
  {"roll_no": "06", "name": "Laxmi", "marks": {"Hindi": 12, "English": 8, "EVS": 16, "Math": 11}},
  {"roll_no": "07", "name": "Sonakshi", "marks": {"Hindi": 9, "English": 7, "EVS": 8, "Math": "A"}},
  {"roll_no": "08", "name": "Durlabh", "marks": {"Hindi": 17, "English": 15, "EVS": 15.5, "Math": 19}},
  {"roll_no": "07", "name": "Ankit", "marks": {"Hindi": "A", "English": 0, "EVS": 0, "Math": 5}},
  {"roll_no": "08", "name": "Anuradha", "marks": {"Hindi": 14, "English": 14, "EVS": 13, "Math": 14}},
  {"roll_no": "09", "name": "Arav", "marks": {"Hindi": 8, "English": 13, "EVS": 13, "Math": 19}},
  {"roll_no": "10", "name": "Dhiraj", "marks": {"Hindi": 15, "English": 10, "EVS": 16, "Math": 17}},
  {"roll_no": "11", "name": "Dinesh Kheriya", "marks": {"Hindi": 7, "English": 9, "EVS": 14, "Math": "A"}},
  {"roll_no": "12", "name": "Divya", "marks": {"Hindi": 9, "English": 12, "EVS": 15, "Math": 18}},
  {"roll_no": "13", "name": "Gouri", "marks": {"Hindi": 9, "English": 8, "EVS": 12, "Math": 12}},
  {"roll_no": "14", "name": "Hejal", "marks": {"Hindi": 15, "English": 7, "EVS": 9, "Math": 8}},
  {"roll_no": "15", "name": "Kanak", "marks": {"Hindi": 14, "English": 5, "EVS": 12, "Math": 14}},
  {"roll_no": "16", "name": "Mansi", "marks": {"Hindi": 15, "English": 17, "EVS": 18, "Math": 14}},
  {"roll_no": "17", "name": "Manvendra", "marks": {"Hindi": 10, "English": 6, "EVS": 10, "Math": "A"}},
  {"roll_no": "18", "name": "Naveen Jat", "marks": {"Hindi": 6, "English": 6, "EVS": 12, "Math": 12}},
  {"roll_no": "19", "name": "Nishtha", "marks": {"Hindi": 7, "English": 9, "EVS": 13, "Math": 17}},
  {"roll_no": "20", "name": "Ravi Prakash", "marks": {"Hindi": 15, "English": 14, "EVS": 17, "Math": 15}},
  {"roll_no": "21", "name": "Sarshwati", "marks": {"Hindi": 14, "English": 11, "EVS": 14, "Math": 16}},
  {"roll_no": "22", "name": "Shivraj", "marks": {"Hindi": 8, "English": 8, "EVS": 10, "Math": 16}},
  {"roll_no": "23", "name": "Naresh", "marks": {"Hindi": 15, "English": 14, "EVS": 19.5, "Math": 19}},
  {"roll_no": "24", "name": "Praveena", "marks": {"Hindi": 13, "English": 9, "EVS": 14.5, "Math": 15}}
]

print(f"Total students in user list: {len(raw_user_list)}")
for s in raw_user_list:
    photo = generate_all_reports.resolve_photo('4th/5th', s['name'])
    print(f"Roll {s['roll_no']}: {s['name']:15s} -> Photo: {photo}")
