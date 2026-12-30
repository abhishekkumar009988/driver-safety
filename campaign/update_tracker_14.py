import os
from openpyxl import load_workbook

BASE = os.path.dirname(os.path.abspath(__file__))
WB = os.path.abspath(os.path.join(BASE, "..", "Delhi_NCR_300_Job_Applications.xlsx"))
R = "Abhishek_Kumar_BTech_CSE_2027_Resume.pdf"

NEW = [
 [14,"Softsynth Software Solutions Pvt. Ltd.","https://softsynthsoftware.com/","Python Full Stack Developer (Fresher / Trainee)","Faridabad","Full-time (onsite, Sector 9)","Fresher","Not disclosed for fresher intake (listed roles quote market packages)","Hiring Team","info@softsynth.in","","","https://internship.softsynthsoftware.com/career","Careers page 'Send Your Resume' mailto address - the only channel the page offers; page states freshers welcome and offers training with placement","2026-12-30","Not stated","",R,"Application for Python Full Stack Developer (Fresher) | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","09:31 -0500","1a2c726d05df91e8","Sent - confirmed in Gmail Sent","None","","","Faridabad coverage; honest that listed Python role asks 2+ yrs; cited Flask/FastAPI/MySQL/React project work"],
 [15,"Zaystack","https://zaystack.com/","Robotics & Physical AI Intern - coding-test acknowledgement (existing thread, not a new application)","Gurugram","Internship","Fresher","-","Tarun Malik","tarunmalik@zaystack.com","","","existing Gmail thread 1a1fd7a9d67b2eb0","Recruiter reply 29 Dec 2026: coding test to follow","2026-12-17","-","",R,"Re: Robotics & Physical AI Intern – Gurugram | Abhishek Kumar, B.Tech CSE 2027","2026-12-30","09:07 -0500","1a2c72520facf665","Sent - confirmation of readiness for coding test","None","","","Not counted toward the 300 - reply inside an existing application thread"],
]

wb = load_workbook(WB)
sent = wb["Successfully Sent Applications"]
for r in NEW:
    sent.append(r)

dash = wb["Progress Dashboard"]
vals = {
 6: 14, 7: 286,
 10: 6, 11: 4, 12: 2, 13: 1, 14: 1,
 16: 45, 17: 24, 18: 14,
 19: 7, 20: 24, 21: 12,
}
for k, v in vals.items():
    dash.cell(row=k, column=2, value=v)
dash.cell(row=25, column=2, value=7)
dash.cell(row=30, column=2, value="2026-12-30")
wb.save(WB)
print("sent rows:", sent.max_row - 1)
