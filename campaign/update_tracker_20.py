import os
from openpyxl import load_workbook
BASE = os.path.dirname(os.path.abspath(__file__))
WB = os.path.abspath(os.path.join(BASE, "..", "Delhi_NCR_300_Job_Applications.xlsx"))
R = "Abhishek_Kumar_BTech_CSE_2027_Resume.pdf"
NEW = [
 [21,"CreditNirvana","https://creditnirvana.ai/","Prompt Engineer Intern (AI/ML)","Delhi NCR","Internship (on-site)","Fresher","Rs 30,000/month","Ambuj Jain","ambuj.j@creditnirvana.ai","","","https://hiredoor.in/jobs/prompt-engineer-intern-ai-ml--5b2712","HireDoor 'How to apply': Mail to ambuj.j@creditnirvana.ai; listing asks for AI project/bot script details","2026-12-30","Not stated","",R,"Application for Prompt Engineer Intern (AI/ML) | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","11:45 -0500","1a2c73fcc5c3f69b","Sent - confirmed in Gmail Sent","None","No production LLM/voice-agent or LLM API work yet - disclosed; offered a prompt-design exercise","","Delhi NCR; described OCR/validation pipeline as the closest relevant build"],
]
wb = load_workbook(WB)
s = wb["Successfully Sent Applications"]
for r in NEW: s.append(r)
d = wb["Progress Dashboard"]
for k,v in {6:21,7:279}.items():
    d.cell(row=k,column=2,value=v)
wb.save(WB)
print("sent rows:", s.max_row-1)
