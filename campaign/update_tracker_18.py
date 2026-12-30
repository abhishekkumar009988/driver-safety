import os
from openpyxl import load_workbook
BASE = os.path.dirname(os.path.abspath(__file__))
WB = os.path.abspath(os.path.join(BASE, "..", "Delhi_NCR_300_Job_Applications.xlsx"))
R = "Abhishek_Kumar_BTech_CSE_2027_Resume.pdf"
NEW = [
 [18,"ENCO","",  "Software Developer Intern (+ 8 LPA PPO)","Gurugram","Internship (on-site)","0-1 years (listing says B.Tech CS graduates; 2025-26 batch)","Rs 25,000/month","Talent Team","Talent@enco.in","","","https://hiredoor.in/jobs/software-developer-intern-790e14","Listing 'How to apply' field: 'Mail to Talent@enco.in' with subject 'Application: Software Developer Intern at ENCO'","2026-12-30","Not stated","",R,"Application: Software Developer Intern at ENCO | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","10:05 -0500","1a2c7367b09dc498","Sent - confirmed in Gmail Sent","None","","","Gurugram; disclosed final-year 2027 status against a 'graduates only' line and offered to be disregarded"],
]
wb = load_workbook(WB)
s = wb["Successfully Sent Applications"]
for r in NEW: s.append(r)
p = wb["Verified Pending Applications"]
p.append(["RoadVision AI","https://www.roadvision.ai/","AI/ML Intern (computer vision, LiDAR, YOLO)","Delhi NCR / Remote","Internship","2026-2028 batch","Rs 25,000/month (expected)","","","","","https://hiredoor.in/jobs/ai-ml-intern-d3446d","HireDoor verified listing; Google Form application","2026-12-30","","","No public email - Google Form only","Pending - portal application required"])
p.append(["Square Yards","",  "QA Engineer Intern","Gurugram","Internship","2025-2027 batch","Rs 20,000-25,000/month (expected)","","","","","https://hiredoor.in/jobs/qa-engineer-intern-40b420","HireDoor verified listing; Apply button","2026-12-30","","","No public email - apply button only","Pending - portal application required"])
d = wb["Progress Dashboard"]
for k,v in {6:18,7:282,10:8,11:6,12:2,13:1,14:1,16:58,17:32,18:18,19:9,20:30,21:p.max_row-1}.items():
    d.cell(row=k,column=2,value=v)
wb.save(WB)
print("sent:", s.max_row-1, "pending:", p.max_row-1)
