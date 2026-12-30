import os
from openpyxl import load_workbook
BASE = os.path.dirname(os.path.abspath(__file__))
WB = os.path.abspath(os.path.join(BASE, "..", "Delhi_NCR_300_Job_Applications.xlsx"))
R = "Abhishek_Kumar_BTech_CSE_2027_Resume.pdf"
ROWS = [
 (37,"PwC India","https://www.pwc.in/","Python Developer (0-2 years)","Gurugram","Full-time / intern","0-2 years","Not stated","Latika Dhingra","latika.dhingra@pwc.com","Recruiter contact published with the opening in an AI/IT jobs channel","1a2c74c969a66ff4","Application for Python Developer (0-2 years) | Abhishek Kumar | B.Tech CSE 2027","No professional-services experience; Django basic - disclosed"),
 (38,"DataBluesLabs","https://datablueslabs.com/","Data Science / AI-ML Intern","Remote (India)","Internship (2 months)","Fresher","Performance-based stipend","DataBluesLabs team","info@datablueslabs.com","Employer address published with the internship posting","1a2c74c9ba4fbeee","Application for Data Science / AI-ML Intern | Abhishek Kumar | B.Tech CSE 2027","NLP/GenAI conceptual only - disclosed"),
 (39,"Ainventions Tech","https://ainventionstech.com/","AI Engineer (open to internship for a student)","Remote","Full-time / internship","0-1 years","USD 40,000-60,000/yr advertised","Ainventions hiring team","career@ainventionstech.com","Employer address published with the posting (subject: AI Engineer Application)","1a2c74ca2f873ee7","AI Engineer Application | Abhishek Kumar | B.Tech CSE 2027","No production agents/RAG/tool-calling - disclosed; asked to be considered for junior/intern seat"),
]
wb = load_workbook(WB)
s = wb["Successfully Sent Applications"]
for (n,co,web,role,loc,typ,batch,pay,contact,email,src,gid,subj,note) in ROWS:
    s.append([n,co,web,role,loc,typ,batch,pay,contact,email,"","",src,"Published with the posting: "+email,"2026-12-30","Not stated","",R,subj,"2026-12-30","",gid,"Sent - confirmed in Gmail Sent","None",note,"",""])
d = wb["Progress Dashboard"]
d.cell(row=6,column=2,value=39); d.cell(row=7,column=2,value=261)
wb.save(WB)
print("sent rows:", s.max_row-1)
