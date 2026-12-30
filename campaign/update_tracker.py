import os
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

BASE = os.path.dirname(os.path.abspath(__file__))
WB = os.path.abspath(os.path.join(BASE, "..", "Delhi_NCR_300_Job_Applications.xlsx"))
R = "Abhishek_Kumar_BTech_CSE_2027_Resume.pdf"
NEW = [
 [7,"Lights Out","https://lightsout.global/","Junior Software Development Engineer","Gurugram","Full-time (onsite)","Fresher / Student (2025-2027)","Rs 40,000/month (expected, per listing)","Hiring Team","sm@lightsout.global","","","https://hiredoor.in/jobs/junior-software-development-engineer-a9f4bf","Email published in the job posting's 'How to apply' field (verified on listing page)","2026-12-12","Not stated","",R,"Application for Junior Software Development Engineer | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","08:37 -0500","1a2c722297afbefd","Sent - confirmed in Gmail Sent","None","","","Python/TS + HTTP/JSON/SQL/Django stack; matched to NexaHR transactional API and Dxora"],
 [8,"Drivn","https://drivn.co.in/","Data Science Intern (+PPO)","Gurugram","Internship (onsite, 6 months)","2025-2027 batch","Rs 30,000-35,000/month (expected, per listing)","Hiring Team","Careers@drivn.co.in","","","https://hiredoor.in/jobs/data-science-intern-ppo--2360f2","Email published in the job posting's 'How to apply' field (verified on listing page)","2026-12-09","Not stated","",R,"Application for Data Science Intern (+PPO) | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","08:37 -0500","1a2c7222b300ac0f","Sent - confirmed in Gmail Sent","None","","","Telematics data pipelines; matched to vehicle-record OCR pipeline and record-merge work"],
 [9,"eBasics Services","https://ebasicsglobal.com/","Software Intern","Noida","Internship","Fresher / Student (2025-2027)","Rs 25,000/month (expected, per listing)","HR Team","hr@ebasicsglobal.com","","","https://hiredoor.in/jobs/software-intern-f49d0a","Email published in the job posting's 'How to apply' field (verified on listing page)","2026-12-20","Not stated","",R,"Application for Software Intern | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","08:39 -0500","1a2c72262cdfac8c","Sent - confirmed in Gmail Sent","None","","","Noida coverage; general software internship, three real projects cited"],
 [10,"Medifyles","https://medifyles.com/","Software Development Intern","Noida","Internship","Fresher / Student (2025-2027)","Rs 20,000-25,000/month (expected, per listing)","Pallavi","pallavi@medifyles.com","","","https://hiredoor.in/jobs/software-development-intern-3aecee","Email published in the job posting's 'How to apply' field (verified on listing page)","2026-12-15","Not stated","",R,"Application for Software Development Intern | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","08:39 -0500","1a2c722642ee3362","Sent - confirmed in Gmail Sent","None","","","Healthcare software domain; honest that it is new to me"],
 [11,"Cloudstok Technologies","https://cloudstok.com/","AWS Cloud Intern (PPO)","Noida","Internship with PPO","2025-2027 batch","Rs 20,000-25,000/month (per listing)","HR Team","hr@cloudstok.com","","","https://hiredoor.in/jobs/aws-cloud-intern-ppo--3ec57a","Email published in the job posting's 'How to apply' field (verified on listing page)","2026-12-04","Not stated","",R,"Application for AWS Cloud Intern (PPO) | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","08:42 -0500","1a2c722ad3f6dfe8","Sent - confirmed in Gmail Sent","None","","","DevOps/cloud pathway; Linux, Redis, deployment and MQTT training cited; no false AWS claims"],
 [12,"GradRight Inc.","https://gradright.com/","Data Analyst Intern","Gurugram","Internship (onsite)","Fresher / Student (2025-2027)","Rs 25,000/month (per listing)","People Team","people@gradright.com","","","https://hiredoor.in/jobs/data-analyst-intern-a9c5bb","Email published in the job posting's 'How to apply' field (verified on listing page)","2026-12-10","Not stated","",R,"Application for Data Analyst Intern | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","08:42 -0500","1a2c722afeecc966","Sent - confirmed in Gmail Sent","None","","","Data research + dashboards; matched to record merge, measurement reporting and SQL aggregations"],
]
NEW_PENDING = [
 ["Vegavid Technology","https://vegavid.com/","B.Tech CSE / IT Intern","Noida","Internship","Fresher / Student (2026-2028)","Rs 25,000-30,000/month (expected)","","","","","https://hiredoor.in/jobs/b-tech-cse-it-intern-dd4149","Official careers portal listed","2026-12-30","","","No public email - applications via employer careers portal","Pending - portal application required (no email channel)"],
 ["OneShopAI","https://oneshopai.com/","SDE Intern + PPO","Noida","Internship with PPO","2026-2028 batch","Rs 20,000-25,000/month","","","","","https://hiredoor.in/jobs/software-development-engineer-intern-sde-intern-ppo--a91998","Listing verified open","2026-12-04","","","No public email - Apply button only","Pending - portal application required (no email channel)"],
 ["The Economic Times","https://economictimes.indiatimes.com/","Tech / AI Intern","Noida","Internship (onsite)","2025-2027 batch","Rs 25,000-30,000/month (expected)","","","","","https://hiredoor.in/jobs/tech-ai-intern-447b54","Listing verified open","2026-12-12","","","No public email - official application form","Pending - form application required (no email channel)"],
 ["Sowaka","","Software Tech Intern","Gurugram","Internship","2026-2028 batch","Rs 25,000/month (expected)","","","","","https://hiredoor.in/jobs/software-tech-intern-823e50","Listing verified open","2026-12-30","","","Email address hidden behind the listing platform's paid tier - not guessed","Pending - contact unverifiable from public source"],
]
NEW_DUPES = [
 ["ROVA AI","careers@getrova.ai","AI Engineering Intern (+PPO)","Gurugram","2026-12-30","Already emailed earlier (Gmail message 1a26378261350c95 in Sent) - not resent"],
 ["Onified.ai","info@onified.ai","Software Developer Intern (Backend)","Gurugram","2026-12-30","Already emailed earlier (Gmail message 1a2c030ace30bcfa in Sent) - not resent"],
]

wb = load_workbook(WB)
sent = wb["Successfully Sent Applications"]
for r in NEW: sent.append(r)
pend = wb["Verified Pending Applications"]
for r in NEW_PENDING: pend.append(r)
dup = wb["Duplicate Applications"]
for r in NEW_DUPES: dup.append(r)

dash = wb["Progress Dashboard"]
vals = {
 6: "12", 7: "288",
 9: "Location coverage (cumulative this campaign)",
 10: "6", 11: "3", 12: "1", 13: "1",
 15: "Companies researched (cumulative)", 16: "31",
 17: "Recruitment emails discovered and verified", 18: "18",
 19: "Emails used for a confirmed send", 20: "12",
 21: "Duplicate contacts skipped", 22: "5",
 23: "Roles excluded as ineligible", 24: "16",
 25: "Verified pending applications (no email channel)", 26: "9",
 27: "Public recruitment WhatsApp numbers collected", 28: "0",
 29: "Walk-in interviews found", 30: "0",
 31: "Send failures / bounces", 32: "0",
}
for k, v in vals.items():
    dash.cell(row=k, column=2, value=v)
dash.cell(row=9, column=2, value="Location coverage (cumulative: sent applications)")
wb.save(WB)
print("updated", WB, "sent rows:", sent.max_row-1, "pending rows:", pend.max_row-1)
