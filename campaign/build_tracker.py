import json, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

BASE = os.path.dirname(os.path.abspath(__file__))
COLS = ["Serial Number","Company Name","Company Website","Job Role","Location","Employment Type",
"Experience Required","Salary/Stipend","HR Name","HR Email","Public Recruitment WhatsApp",
"Recruitment Phone","Job Posting URL","Contact Verification Source","Job Posted Date",
"Application Deadline","Interview Date","Resume Used","Email Subject","Email Sent Date",
"Email Sent Time","Gmail Message ID","Application Status","Delivery Failure Status",
"Recruiter Response","Interview Status","Remarks"]

RESUME = "Abhishek_Kumar_BTech_CSE_2027_Resume.pdf"
SENT = [
 [1,"ZeroForg","https://zeroforg.com/","Forward Deployed Intern","Gurugram","Internship (hybrid, 3 days/week onsite)","Fresher / Student (2026-2028)","Rs 30,000/month (expected, per listing)","Hiring Team","hello@zeroforg.com","","","https://hiredoor.in/jobs/forward-deployed-intern-5804b8","Email published in the job posting's 'How to apply' field (verified on listing page)","2026-12-29","Not stated","",RESUME,"Application for Forward Deployed Intern | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","08:24 -0500","1a2c71f7ea11a5f5","Sent - confirmed in Gmail Sent","None","","","Applies Python/FastAPI/React/SQL/CV stack; PDF attachment verified in sent message (134 KB)"],
 [2,"Alcovia","https://alcovia.life/","SDE Intern (+PPO)","Gurugram","Internship with PPO","Final-year student / Fresher (2025-2027)","Rs 35,000/month (expected, per listing)","Sahil","sahil@alcovia.life","","","https://hiredoor.in/jobs/sde-intern-ppo--7f93be","Email published in the job posting's 'How to apply' field (verified on listing page)","2026-12-16","Not stated","",RESUME,"Application for SDE Intern (+PPO) | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","08:26 -0500","1a2c71f968f535b3","Sent - confirmed in Gmail Sent","None","","","LLM/API/automation role; matched to OCR+ONNX and FastAPI projects. PDF attached"],
 [3,"ixigo (Travenues Technology)","https://www.ixigo.com/","AI Intern","Gurugram","Internship (2 months, onsite)","Fresher / Student (2026-2028)","Rs 35,000/month (expected, per listing)","Asmita Pant","Asmita.pant@travenues.com","","","https://hiredoor.in/jobs/ai-intern-7a6f90","Email published in the job posting's 'How to apply' field (verified on listing page)","2026-12-09","Not stated","",RESUME,"Application for AI Intern | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","08:26 -0500","1a2c71f988958645","Sent - confirmed in Gmail Sent","None","","","AI/ML + LLM/GenAI intern role; matched to OCR/ONNX, BlazeFace and OpenAI API project work"],
 [4,"Mango Analytics","https://www.mangoanalytics.ai/","AI Engineer - Backend","Sector 62, Noida","Full-time (onsite)","Fresher / 2-3 months experience; 2025-2027 batch","Rs 40,000-60,000/month (per listing)","Garima Jha","Garima.Jha@mangoanalytics.ai","","","https://hiredoor.in/jobs/ai-engineer-backend-e05e58","Email published in the job posting's 'How to apply' field (verified on listing page)","2026-12-07","Not stated","",RESUME,"Application for AI Engineer - Backend | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","08:26 -0500","1a2c71fe3280a10e","Sent - confirmed in Gmail Sent","None","","","Posting states a certified AI course is mandatory; email states honestly that my AI work is project-based and offers to complete a recommended certification"],
 [5,"AppCode Technologies","https://appcodeindia.com/","Python Developer (Django)","Faridabad, Haryana","Full-time (on-site)","Not specified in posting (fresher application sent)","Not disclosed","HR Team","hr@appcodeindia.com","","","https://in.indeed.com/q-programmer-l-faridabad,-haryana-jobs.html","Employer email printed in the Indeed job posting ('Mail Your CV to: hr@appcodeindia.com')","Active at time of research (2026-12-30)","Not stated","",RESUME,"Application for Python Developer | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","08:28 -0500","1a2c7203af98f505","Sent - confirmed in Gmail Sent","None","","","Faridabad coverage; posting does not state experience level, fresher application sent honestly"],
 [6,"Mobilotte Technologies","https://mobilotte.com/","Software Engineer Intern","New Delhi","Internship (on-site)","0-1 years (2026-2027 batch)","Not disclosed by employer","Amisha","amisha@mobilotte.com","","","https://hiredoor.in/jobs/software-engineer-intern-af4e1a","Email published in the job posting's 'How to apply' field (verified on listing page)","2026-12-03","Not stated","",RESUME,"Application for Software Engineer Intern | Abhishek Kumar | B.Tech CSE 2027","2026-12-30","08:28 -0500","1a2c72052d1f3f0d","Sent - confirmed in Gmail Sent","None","","","Delhi coverage; stipend undisclosed - compensation details requested in a later follow-up only"],
]

PENDING = [
 ["Basepair","https://www.basepairtech.com/","Full Stack Developer","Noida","Full-time","Fresher","Not disclosed","","","","","https://hiredoor.in/jobs/full-stack-developer-73c839","Official listing verified open","2026-12-11","","","No public email - applications only via employer ATS/Apply button","Pending - portal application required (no email channel)"],
 ["Onelogica","https://www.onelogica.com/","Data Engineering Intern","Noida","Internship","Not specified (BCA/BTech/BSc/MCA)","Not disclosed","","","","","https://hiredoor.in/jobs/data-engineering-intern-6e181b","Official careers page verified open on 2026-12-30","2026-11-18","","","No public email - ATS only","Pending - portal application required (no email channel)"],
 ["Avalon Information Systems","https://avaloninfosys.com/","Software Engineer Intern","Delhi","Internship (3-6 months)","Fresher / Student (2026-2028)","Rs 15,000/month (expected)","","","","","https://hiredoor.in/jobs/software-engineer-intern-35ca6d","Listing verified open","2026-12-30","","","No public email - official internship application page","Pending - portal application required (no email channel)"],
 ["Vutto","https://www.vutto.in/","Software Engineering Intern","Gurugram","Internship","Fresher / Student (2026-2028)","Rs 30,000/month (expected)","","","","","https://hiredoor.in/jobs/software-engineering-intern-0647ff","Listing verified open","2026-12-29","","","Applications through a Google Form only","Pending - form application required (no email channel)"],
 ["Pulse360 Viacirrus Media","","Junior Software Developer","Greater Noida","Full-time","No experience required","Rs 2.0-2.3 LPA","","","","","https://internshala.com/fresher-jobs/software-development-jobs/","Internshala listing, Greater Noida","2026-12-09","","","No public email - Internshala apply only","Pending - Greater Noida coverage via portal (no email channel)"],
]

DUPES = [
 ["Interstell AI","sajjad@interstell.ai","AI Engineer Intern (AI R&D Intern) (+PPO)","Gurugram / remote","2026-12-30","Already emailed earlier (Gmail message 1a2088a15fec8ff9 in Sent) - not resent"],
 ["DivyaNetra AI","careers@divyanetraai.com","Full Stack Development Intern","Noida","2026-12-30","Already emailed earlier (Gmail message 1a1fc92341d63b8c in Sent) - not resent"],
 ["Kailasa Capital","careers@kailasacapital.in","Python Developer Intern (+PPO)","Delhi NCR","2026-12-30","Already emailed earlier (Gmail message 1a1ef4b1e92bc5c0 in Sent); queued draft deleted"],
]

REJECTED = [
 ["DIVINE LAB, IIT Delhi","SDE Intern","IIT Delhi","Explicitly unpaid (may be paid based on experience) - rejected per unpaid-internship rule"],
 ["Akshora AI Labs","Python / FastAPI Backend Intern (PPO)","Remote / Noida","Stipend Rs 8,000-15,000/month - below the Rs 15,000/month floor unless upper band confirmed"],
 ["ThekeYaar","Web Development Intern","Delhi","Rs 10,000/month - below minimum stipend"],
 ["Toadster Technologies","AI/ML Intern","Noida","Rs 8,000-10,000/month - below minimum stipend"],
 ["WebCoir IT Solutions","AI/ML Developer Intern","Noida","Rs 8,000-12,000/month - below minimum stipend"],
 ["Litost India","Python Developer","Greater Noida","Posting requires 1-5 years PHP experience - not a fresher role"],
 ["Atomise","Junior Full Stack Developer","Gurugram","2-4 years experience required"],
 ["GeeksforGeeks","Python Programming Trainer","Noida / Pan India","Training/delivery role, not a software development role"],
 ["TGH","Associate Software Developer","Noida","Batch window 2023-2026 stated; 2027 batch not covered"],
]

wb = Workbook()
hdr_fill = PatternFill("solid", fgColor="1F3864")
hdr_font = Font(bold=True, color="FFFFFF")

def sheet(title, headers, rows, widths=None):
    ws = wb.create_sheet(title)
    ws.append(headers)
    for c in range(1, len(headers)+1):
        cell = ws.cell(row=1, column=c)
        cell.fill = hdr_fill; cell.font = hdr_font
        cell.alignment = Alignment(vertical="center", wrap_text=True)
    for r in rows:
        ws.append(r)
    ws.freeze_panes = "A2"
    ws.row_dimensions[1].height = 30
    for i, h in enumerate(headers, start=1):
        ws.column_dimensions[get_column_letter(i)].width = (widths or {}).get(i, max(12, min(38, len(h)+6)))
    return ws

# 1
sheet("Successfully Sent Applications", COLS, SENT,
      {1:8,2:26,3:26,4:30,5:20,6:26,7:26,8:26,9:16,10:32,11:22,12:18,13:44,14:44,15:14,16:14,17:14,18:40,19:56,20:13,21:14,22:22,23:26,24:16,25:26,26:16,27:60})
# 2
sheet("Verified Pending Applications",
      ["Company Name","Company Website","Job Role","Location","Employment Type","Experience Required","Salary/Stipend","HR Name","HR Email","Public Recruitment WhatsApp","Recruitment Phone","Job Posting URL","Verification Source","Job Posted Date","Application Deadline","Status","Remarks"],
      PENDING)
# 3
sheet("Public WhatsApp Contacts",
      ["Company Name","Job Role","Location","Public WhatsApp Number","Source URL / Evidence","Collected On","Message Sent?","Remarks"],
      [["(none collected yet)","","","","","2026-12-30","No","No public recruitment WhatsApp number was published on any verified posting reviewed this session. No WhatsApp messages have been sent."]])
# 4
sheet("Walk-in Interviews",
      ["Company Name","Role","Location","Walk-in Date","Walk-in Time","Venue","Source URL","Verified?","Remarks"],
      [["(none verified yet)","","","","","","","","No verified walk-in announcement in the five target cities was confirmed this session."]])
# 5
sheet("Upcoming Interview Drives",
      ["Company Name","Role","Location","Drive Date","Eligibility / Batch","Registration Link or Email","Source URL","Remarks"],
      [["(none scheduled yet)","","","","","","","No interview scheduled within the next 48 hours as of 2026-12-30."]])
# 6
sheet("Failed and Bounced Emails",
      ["Company Name","HR Email","Subject","Attempted On","Failure Type","Error / Bounce Text","Gmail Message ID","Action Taken"],
      [["(none this session)","","","","","No send failures or bounces in the six applications sent on 2026-12-30.","",""]])
# 7
sheet("Duplicate Applications",
      ["Company Name","HR Email","Role","Location","Checked On","Dedup Evidence","Action"],
      DUPES)
# 8
sheet("Recruiter Responses",
      ["Company Name","Recruiter","Email","Role","Response Date","Response Type","Summary","Next Action"],
      [["baapcompany.com","HR","hr@baapcompany.com","Python Intern","(pre-existing, before this session)","Offer letter received","'Internship Offer Letter - Python Intern' was already in the inbox before this session","User to review the offer terms directly"],
       ["Wizcart Technologies","People Experience","people.experience@wizcart.com","Software Developer / Full Stack Internship","2026-12-14","Acknowledgement","Application received confirmation (pre-existing)","Await shortlist"],
       ["Robobionics","HR","hr@robobionics.in","Embedded / R&D","(pre-existing)","Screening passed","'Congratulations on Passing Initial Screening' thread exists","Prepare for interview"],
       ["Bariflo Labs","HR","human@bariflolabs.com","Embedded Systems R&D","(pre-existing)","Technical interview scheduled 24-Nov-2026","Interview thread exists","Confirm outcome with recruiter"]])
# 9
dash = wb.create_sheet("Progress Dashboard")
rows = [
 ["Delhi NCR Job Application Campaign - Progress Dashboard",""],
 ["Candidate","Abhishek Kumar - B.Tech CSE, I.K. Gujral Punjab Technical University, Amritsar Campus, 2027 batch"],
 ["Last updated (UTC)","2026-12-30"],
 ["",""],
 ["TARGET","300 successful unique applications"],
 ["Applications sent this session (confirmed in Gmail Sent, PDF attached)","6"],
 ["Remaining to target","294"],
 ["",""],
 ["Location coverage this session",""],
 ["  Gurugram / Gurgaon","3"],
 ["  Noida","1"],
 ["  Faridabad","1"],
 ["  Delhi / New Delhi","1"],
 ["  Greater Noida","0 (no email-channel vacancy found yet; portal-only roles pending)"],
 ["",""],
 ["Companies researched this session","18"],
 ["Verified recruitment emails discovered this session","11"],
 ["Emails verified and used for a send","6"],
 ["Duplicate contacts skipped","3"],
 ["Roles excluded as ineligible (unpaid / below stipend floor / experienced-only / non-technical)","9"],
 ["Verified pending applications (no email channel - portal/form only)","5"],
 ["Public recruitment WhatsApp numbers collected","0"],
 ["Walk-in interviews found","0"],
 ["Send failures / bounces","0"],
 ["Recruiter responses received this session","0"],
 ["",""],
 ["Dedup method","Per-address Gmail Sent search before every send (in:sent to:<address>), plus a partial crawl of Sent-with-attachment history"],
 ["Resume used for every send","Abhishek_Kumar_BTech_CSE_2027_Resume.pdf (1 page, 134,115 bytes) - attachment verified on sent message"],
 ["Email standard","100-150 words, role-specific subject, one or two real projects, no placeholders, no CC/BCC, no salary demand"],
]
for r in rows: dash.append(r)
dash.column_dimensions["A"].width = 64
dash.column_dimensions["B"].width = 96
dash["A1"].font = Font(bold=True, size=14, color="1F3864")
dash["A5"].font = Font(bold=True)
for i in range(1, len(rows)+1):
    dash.cell(row=i, column=2).alignment = Alignment(wrap_text=True, vertical="top")

del wb["Sheet"]
out = os.path.join(BASE, "..", "Delhi_NCR_300_Job_Applications.xlsx")
wb.save(os.path.abspath(out))
print("saved", os.path.abspath(out), [ws.title for ws in wb.worksheets])
