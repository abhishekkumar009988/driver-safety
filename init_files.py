import json, csv, datetime, os
now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
ckpt = {
 "session_started": now,
 "last_updated": now,
 "current_stage": "company discovery & verification",
 "last_processed_company": None,
 "last_completed_sector": None,
 "last_search_query": "initial web discovery batch (Dec 2026/Jan 2027 pages)",
 "completed_research_sources": ["web search (jobleadfreshers portals)", "internshala listings", "clutch profiles (sampled)"],
 "remaining_research_sources": ["MCA/ZaubaCorp/Tofler company master data", "Justdial", "GoodFirms/DesignRush/TechBehemoths", "Naukri/Indeed/Glassdoor/LinkedIn Jobs", "company careers pages", "STPI/NSEZ directories", "Data.gov.in datasets", "college placement notices", "social media job posts"],
 "verified_contacts": [],
 "sent_message_ids": [],
 "unsent_applications": [],
 "failed_applications": [],
 "followups": [],
 "pending_verification": [],
 "gmail_account": "abhishekkumar0052001@gmail.com",
 "prior_sent_estimate_from_api": 201,
 "resume_files": sorted(os.listdir('resumes')) if os.path.isdir('resumes') else [],
 "notes": "Prior applications exist in Sent (est. 201 messages in:sent query earlier). Duplicate checks mandatory before each send."
}
open('Noida_Research_Checkpoint.json','w').write(json.dumps(ckpt, indent=2))

master_cols = ["Serial Number","Unique Company ID","Legal Company Name","Brand Name","CIN","LLPIN","Registration Number","Incorporation Date","Company Type","Registration Status","Operational Status","Industry","NIC Code","Business Description","Products and Services","Technology Stack","Employee Count","Funding Status","Startup Stage","Registered Address","Operational Address","Sector","City","PIN Code","Google Maps Link","Website","LinkedIn","Instagram","Careers Page","Founder Name","Founder Business Email","HR Name","HR Designation","HR Email","Recruitment Email","Public Recruitment Phone","Public Business WhatsApp","Email Verification Status","Hiring Status","Vacancy Title","Job Description","Required Skills","Experience","Eligible Batch","Salary","Stipend","Work Mode","Interview Date","Interview Time","Interview Venue","Application Deadline","Application Link","Source URL","Source Publication Date","Last Verified Date","Candidate Match Score","Resume Selected","Application Status","Email Sent Date","Gmail Message ID","Gmail Thread ID","Follow-up Date","Response Status","Notes"]
with open('Noida_Companies_Master.csv','w',newline='') as f:
    csv.writer(f).writerow(master_cols)
with open('Noida_Application_Queue.csv','w',newline='') as f:
    csv.writer(f).writerow(["Queue ID","Company ID","Company Name","Vacancy","Contact Email","Resume","Status","Added Date","Source URL","Notes"])
with open('Noida_Sent_Email_Log.csv','w',newline='') as f:
    csv.writer(f).writerow(["Date","Company","Recipient","Subject","Resume","Gmail Message ID","Gmail Thread ID","Status","Source"])
with open('Noida_Research_Log.txt','w') as f:
    f.write(f"[{now}] Session started. Workspace initialized. Resumes generated from provided profile (truthful, single-page PDFs).\n")
    f.write(f"[{now}] Gmail: account abhishekkumar0052001@gmail.com; prior sent history exists; API quota rate-limited, paced usage.\n")
print("init done", now)
