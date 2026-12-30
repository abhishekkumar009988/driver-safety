import os
from openpyxl import load_workbook

BASE = os.path.dirname(os.path.abspath(__file__))
WB = os.path.abspath(os.path.join(BASE, "..", "Delhi_NCR_300_Job_Applications.xlsx"))
R = "Abhishek_Kumar_BTech_CSE_2027_Resume.pdf"

NEW = [
 [13,"VAAU Technosoft Pvt. Ltd.","https://vaautech.com/","Full-Stack Developer Intern / Fresher","Greater Noida","Internship / Fresher (in person)","Fresher","Up to Rs 2,00,000/year (per listing)","HR Team","hr@vaautech.com","","","","Email published in the employer's own job ad: 'Apply Now: Send your resume to hr@vaautech.com'","","Not stated","",R,"Application for Full-Stack Developer Intern | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","09:12 -0500","1a2c724b1cba0d9d","Sent - confirmed in Gmail Sent","None","","","ITMS / ANPR / video analytics products; matched to Tesseract+ONNX OCR pipeline and vehicle-number extraction work"],
]

wb = load_workbook(WB)
sent = wb["Successfully Sent Applications"]
for r in NEW:
    sent.append(r)

dash = wb["Progress Dashboard"]
rows = {
 5: ("TARGET", 300),
 6: ("Applications sent (confirmed in Gmail Sent, PDF attached)", 13),
 7: ("Remaining to target", 287),
 9: ("Location coverage (cumulative: sent applications)", "Count"),
 10: ("  Gurugram / Gurgaon", 6),
 11: ("  Noida", 4),
 12: ("  Faridabad", 1),
 13: ("  Delhi / New Delhi", 1),
 14: ("  Greater Noida", 1),
 15: ("Pipeline", "Count"),
 16: ("Companies researched (cumulative)", 37),
 17: ("Verified recruitment emails discovered (cumulative)", 21),
 18: ("Emails used for a confirmed send", 13),
 19: ("Duplicate contacts skipped", 5),
 20: ("Roles excluded as ineligible (unpaid / below floor / experienced-only / academics filter not met)", 18),
 21: ("Verified pending applications (no email channel - portal/form only)", 9),
 22: ("Public recruitment WhatsApp numbers collected", 0),
 23: ("Walk-in interviews found", 0),
 24: ("Send failures / bounces", 0),
 25: ("Recruiter responses received (live threads)", 7),
}
for r, (label, val) in rows.items():
    dash.cell(row=r, column=1, value=label)
    dash.cell(row=r, column=2, value=val)

dash.cell(row=27, column=1, value="Dedup method")
dash.cell(row=27, column=2, value="Gmail in:sent to:<address> AND grep campaign/data/sent_emails_p*.txt before every draft")
dash.cell(row=28, column=1, value="Resume used for every send")
dash.cell(row=28, column=2, value=R)
dash.cell(row=29, column=1, value="Live recruiter threads needing candidate action")
dash.cell(row=29, column=2, value="Zaystack (coding test imminent); Even Cargo (assignment PDF sent 23 Dec, pending completion)")
dash.cell(row=30, column=1, value="Last updated (UTC)")
dash.cell(row=30, column=2, value="2026-12-30")

wb.save(WB)
print("sent rows:", sent.max_row - 1)
