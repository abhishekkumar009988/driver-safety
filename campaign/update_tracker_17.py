import os
from openpyxl import load_workbook

BASE = os.path.dirname(os.path.abspath(__file__))
WB = os.path.abspath(os.path.join(BASE, "..", "Delhi_NCR_300_Job_Applications.xlsx"))
R = "Abhishek_Kumar_BTech_CSE_2027_Resume.pdf"

NEW = [
 [15,"Essence Software Solutions","", "PHP Developer","Gurugram","Full-time","0-6 months experience accepted","Not disclosed","HR Team","hr@essencesoftwares.com","","","https://www.shine.com/job-search/b-tech-fresher-jobs-in-noida","Employer JD on Shine.com: 'you can apply directly from the website or send your Resume/CV to hr@essencesoftwares.com'","2026-12-30","Not stated","",R,"Application for PHP Developer | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","09:44 -0500","1a2c72e81f416bbc","Sent - confirmed in Gmail Sent","None","","","Gurugram coverage; disclosed PHP is new, mapped Flask/FastAPI/MySQL experience to it"],
 [16,"ARCLOGIQ","", "Software Developer Intern (convertible to full-time)","Noida","Internship -> full-time","Fresher","Not stated in posting - stipend asked in the email","Rahul","rahul@arclogiq.com","","","https://www.shine.com/job-search/software-developer-intern-jobs-in-daman-4","Employer JD on Shine.com: 'send your resume + short intro to rahul@arclogiq.com' with the stated subject line","2026-12-30","Not stated","",R,"Software Developer Intern Application | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","09:44 -0500","1a2c72e8396a6304","Sent - confirmed in Gmail Sent","None","","","Noida Sector 16, MERN/Next.js/Node stack; asked explicitly whether it is paid"],
 [17,"Chetu Inc.","https://www.chetu.com/","Python / Django Developer","Noida","Full-time (onsite)","Not stated in posting - fresher/trainee intake asked in the email","Not disclosed","Anamika S","anamikas2@chetu.com","","","Indeed listing 'Python/Django Developer - Chetu Inc., Noida'","Employer JD text: 'Share your cv at anamikas2@chetu.com or WhatsApp 8700432673'","2026-12-30","Not stated","",R,"Application for Python / Django Developer | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","09:47 -0500","1a2c72ebe72b5b57","Sent - confirmed in Gmail Sent","None","","","Document-processing Python work matched to Chetu's client delivery; disclosed no professional Django yet"],
]

wb = load_workbook(WB)
sent = wb["Successfully Sent Applications"]
for r in NEW:
    sent.append(r)

pend = wb["Verified Pending Applications"]
pend.append(["Wattmonk Technologies","https://www.wattmonk.com/","Junior Full Stack Developer Intern","Gurugram","Internship","2025 / 2026 / 2027 graduates","Rs 30,000/month","","","","","https://www.shine.com/jobs/junior-full-stack-developer-intern/wattmonk-technologies/19276399","Junior Full Stack Developer Intern listing, 30k/month stipend, 2027 graduates eligible","2026-12-30","","","Email hidden on the job board; wattmonk.com/careers shows only customersupport@wattmonk.com plus a resume form","Pending - no verified recruitment email published"])
pend.append(["DataOrigin.ai","",  "AI Software Engineer","Gurugram","Full-time","2024-2027 batch","Rs 10-15 LPA (expected, per listing)","","","","","https://hiredoor.in/jobs/ai-software-engineer-8989a1","HireDoor verified listing, 0-2 years, requires active GitHub","2026-12-30","","","Google Form application only; also requires IIT/BITS/NIT/IIIT qualification","Pending - portal application only (and institution filter)"])
wb["Progress Dashboard"].cell(row=21, column=2, value=pend.max_row - 1)

dash = wb["Progress Dashboard"]
vals = {6: 17, 7: 283, 10: 7, 11: 6, 12: 2, 13: 1, 14: 1, 16: 52, 17: 30, 18: 17, 19: 8, 20: 28}
for k, v in vals.items():
    dash.cell(row=k, column=2, value=v)
wb.save(WB)
print("sent rows:", sent.max_row - 1, "| pending rows:", pend.max_row - 1)
