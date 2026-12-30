import os
from openpyxl import load_workbook
BASE = os.path.dirname(os.path.abspath(__file__))
WB = os.path.abspath(os.path.join(BASE, "..", "Delhi_NCR_300_Job_Applications.xlsx"))
R = "Abhishek_Kumar_BTech_CSE_2027_Resume.pdf"
NEW = [
 [19,"Footprints Preschool and Daycare","","Software Engineer Trainee","Noida (remote)","Full-time trainee","Fresher / Trainee (2025-2027 batch)","Rs 25,000-40,000/month","Nidhi Garg","nidhi.garg@footprintseducation.in","","","https://hiredoor.in/jobs/software-engineer-trainee-57ee6d","HireDoor 'How to apply': Mail to nidhi.garg@footprintseducation.in","2026-12-30","Not stated","",R,"Application for Software Engineer Trainee | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","11:20 -0500","1a2c73d6e0a79f94","Sent - confirmed in Gmail Sent","None","Disclosed PHP not shipped; Node.js tooling only","","Noida; PHP/MySQL/React/Next.js trainee role"],
 [20,"Siemens Energy","https://www.siemens-energy.com/","Software Engineer Intern (ML on engineering data, digitisation)","Gurgaon / Vadodara","Internship","Student, 2027/2028 batch","Rs 40,000/month","Shayar Choksi","shayar.choksi.seil@siemens-energy.com","","","https://hiredoor.in/jobs/software-engineer-intern-d8b426","HireDoor 'How to apply': Mail to shayar.choksi.seil@siemens-energy.com","2026-12-30","Not stated","",R,"Application for Software Engineer Intern | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","11:20 -0500","1a2c73d71ed7b495","Sent - confirmed in Gmail Sent","None","C#/.NET exposure limited - disclosed","","2027 batch explicitly eligible; asked about Gurgaon base"],
]
wb = load_workbook(WB)
s = wb["Successfully Sent Applications"]
for r in NEW: s.append(r)
d = wb["Progress Dashboard"]
for k,v in {6:20,7:280,10:9,11:9-1,12:2,13:1,14:1}.items():
    d.cell(row=k,column=2,value=v)
d.cell(row=11,column=2,value=7)
wb.save(WB)
print("sent rows:", s.max_row-1)
