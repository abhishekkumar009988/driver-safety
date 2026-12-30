import os
from openpyxl import load_workbook
BASE = os.path.dirname(os.path.abspath(__file__))
WB = os.path.abspath(os.path.join(BASE, "..", "Delhi_NCR_300_Job_Applications.xlsx"))
R = "Abhishek_Kumar_BTech_CSE_2027_Resume.pdf"
ROWS = [
 (35,"Contrails AI","https://contrails.ai/","Software Development Engineer Intern (PPO)","Remote (India)","Internship (2 months)","2026-2028 batch","Rs 20,000-25,000/month","Kalpit","kalpit@contrails.ai","https://hiredoor.in/jobs/software-development-engineer-intern-sde-intern-ppo-99adc3","1a2c74ae43dafbe1","Application for Software Development Engineer Intern | Abhishek Kumar | B.Tech CSE 2027","Project-only production experience - disclosed"),
 (36,"Turning Cloud","","Python & AI/ML Developer (Fresher)","Gurugram","Full-time (0-1 yr)","Fresher","Not stated","Turning Cloud team","hr@turningcloud.com","Telegram AI jobs channel post quoting the employer's application address","1a2c74b5149582cc","Application - Python & AI/ML Developer (Fresher)","Applied ML is inference/preprocessing not research - disclosed; used requested subject line"),
]
wb = load_workbook(WB)
s = wb["Successfully Sent Applications"]
for (n,co,web,role,loc,typ,batch,pay,contact,email,src,gid,subj,note) in ROWS:
    s.append([n,co,web,role,loc,typ,batch,pay,contact,email,"","",src,"Employer application address published with the posting: "+email,"2026-12-30","Not stated","",R,subj,"2026-12-30","",gid,"Sent - confirmed in Gmail Sent","None",note,"",""])
d = wb["Progress Dashboard"]
d.cell(row=6,column=2,value=36); d.cell(row=7,column=2,value=264)
wb.save(WB)
print("sent rows:", s.max_row-1)
