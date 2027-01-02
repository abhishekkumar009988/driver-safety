#!/usr/bin/env python3
import csv, json, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import *
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.worksheet.properties import PageSetupProperties
import pandas as pd

NAVY = '0F2A43'; STEEL = '2E5A87'; GOLD = 'C9A227'; LIGHT = 'E8EEF5'; GREY='F5F5F5'
thin = Side(style='thin', color='D0D8E0')
BORDER = Border(left=thin,right=thin,top=thin,bottom=thin)

wb = Workbook()
wb.remove(wb['Sheet'])

MASTER_CSV = 'Noida_Companies_Master.csv'
df = pd.read_csv(MASTER_CSV, dtype=str, keep_default_na=False)

def style_header_row(ws, row, ncols):
    for c in range(1, ncols+1):
        cell = ws.cell(row=row, column=c)
        cell.font = Font(bold=True, color='FFFFFF', size=9, name='Calibri')
        cell.fill = PatternFill('solid', fgColor=NAVY)
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        cell.border = BORDER
    ws.row_dimensions[row].height = 30

def add_table_sheet(name, dataframe, widths=None, freeze='A2', autofilter=True):
    ws = wb.create_sheet(name)
    cols = list(dataframe.columns)
    for i, col in enumerate(cols, start=1):
        ws.cell(row=1, column=i, value=col)
    style_header_row(ws, 1, len(cols))
    for r, (_, rec) in enumerate(dataframe.iterrows(), start=2):
        for i, col in enumerate(cols, start=1):
            v = rec[col]
            cell = ws.cell(row=r, column=i, value=v if v != '' else None)
            cell.border = BORDER
            cell.font = Font(size=8, name='Calibri')
            cell.alignment = Alignment(vertical='center', wrap_text=True)
            if isinstance(v, str) and v.startswith(('http://','https://','mailto:')):
                cell.hyperlink = v
                cell.font = Font(size=8, color='1F6FB2', underline='single')
            elif col in ('Email Sent Date','Last Verified Date','Source Publication Date') and v:
                cell.alignment = Alignment(horizontal='center', vertical='center')
        if r % 2 == 0:
            for i in range(1, len(cols)+1):
                if ws.cell(row=r, column=i).fill.fgColor.rgb != 'FF' + GOLD:
                    ws.cell(row=r, column=i).fill = PatternFill('solid', fgColor=GREY)
    ws.freeze_panes = freeze
    if autofilter:
        ws.auto_filter.ref = f'A1:{get_column_letter(len(cols))}{len(dataframe)+1}'
    if widths:
        for i, w in enumerate(widths, start=1):
            ws.column_dimensions[get_column_letter(i)].column_dimensions if False else None
            ws.column_dimensions[get_column_letter(i)].width = w
    else:
        for i, col in enumerate(cols, start=1):
            ws.column_dimensions[get_column_letter(i)].width = 22
    ws.sheet_properties.tabColor = STEEL
    return ws

# ---------- 01_Dashboard ----------
dash = wb.create_sheet('01_Dashboard')
dash.sheet_properties.tabColor = GOLD
dash.sheet_view.showGridLines = False
dash['A1'] = 'NOIDA IT COMPANIES — MASTER APPLICATION TRACKER'
dash['A1'].font = Font(size=20, bold=True, color=NAVY, name='Calibri')
dash['A2'] = 'Abhishek Kumar (B.Tech CSE, IKGPTU Amritsar Campus, 2027) — Autonomous Job Search Dashboard'
dash['A2'].font = Font(size=10, italic=True, color=STEEL)
dash['A3'] = 'Last updated: 2027-01-02  |  Account: abhishekkumar0052001@gmail.com  |  Source of truth: Noida_Companies_Master.csv / Gmail Sent'
dash['A3'].font = Font(size=8, color='666666')

kpis = [
 ('Total company records (Noida)', "=COUNTA('02_All_Companies'!B2:B10000)"),
 ('Applications sent (this tracker)', "=COUNTA('13_Applications_Sent'!A2:A10000)"),
 ('Companies actively hiring', "=COUNTIF('02_All_Companies'!AM2:AM10000,\"Active hiring\")"),
 ('Verified recruitment emails (published)', "=COUNTIF('02_All_Companies'!AM2:AM10000,\"Officially published\")+COUNTIF('02_All_Companies'!AM2:AM10000,\"Published by recruiter\")+COUNTIF('02_All_Companies'!AM2:AM10000,\"Published in recruitment notice\")"),
 ('Confirmed operational companies', "=COUNTIF('02_All_Companies'!K2:K10000,\"Confirmed operational\")"),
 ('Applications pending (portal/no email)', "=COUNTIF('02_All_Companies'!BF2:BF10000,\"Pending\")"),
 ('Follow-up replies received (recruiters)', "=COUNTA('16_Recruiter_Replies'!A2:A10000)"),
 ('Rejections received', "=COUNTA('18_Rejections'!A2:A10000)"),
 ('Duplicate applications prevented', "=COUNTA('20_Duplicates'!A2:A10000)"),
 ('Bounced / failed emails logged', "=COUNTA('19_Bounced_Emails'!A2:A10000)"),
]
r0 = 5
dash.cell(row=r0, column=1, value='LIVE METRICS').font = Font(bold=True, size=12, color='FFFFFF')
dash.cell(row=r0, column=1).fill = PatternFill('solid', fgColor=STEEL)
dash.merge_cells(start_row=r0, start_column=1, end_row=r0, end_column=4)
for i, (label, formula) in enumerate(kpis):
    rr = r0 + 1 + i
    dash.cell(row=rr, column=1, value=label).font = Font(size=10, bold=True, color=NAVY)
    dash.cell(row=rr, column=1).border = BORDER
    dash.merge_cells(start_row=rr, start_column=1, end_row=rr, end_column=3)
    c = dash.cell(row=rr, column=4, value=formula)
    c.font = Font(size=12, bold=True, color=NAVY); c.border = BORDER
    c.alignment = Alignment(horizontal='center')
    c.fill = PatternFill('solid', fgColor=LIGHT)

dash.cell(row=r0+len(kpis)+2, column=1, value='HONEST STATUS (2027-01-02)').font = Font(bold=True, size=11, color=NAVY)
notes = [
 '• 500+ successful applications is the MINIMUM objective — NOT yet achieved. Do not read this workbook as claiming 500 sent.',
 '• This tracker currently logs verified Gmail submissions and known prior applications (201± total in Sent folder; pagination incomplete).',
 '• 2027-01-02: 30 applications sent (morning batch: Spirehub, Fusionpact, Appzlogic, Xpecto, Prismberry + 10 MCA/job-board contacts + Genicminds; evening PDF batch: Johnnette, Vecmocon, Champion Semiconductor, Aktoria Robotics, TestRight, PsiBorg, ioTech, Adequate Infosoft, Maxtra, Prayukti/Mellow Vault, Trakbond, Cogmac, Indowings, STEMROBO, Aerosys) + 1 IKGPTU inquiry + 2 recruiter-reply emails. 14 further PDF-list applications DRAFTED but NOT SENT — Gmail send rate limit reached 2027-01-02 (see 14_Applications_Pending). +2 recruiter replies logged (Aanyor, Nexvia).',
 '• Every application in this workbook is backed by a Gmail message ID or explicitly marked as pending portal/other action.',
 '• Gmail API quota is rate-limited; sends are paced. Discovery continues across MCA/Justdial/GoodFirms/portals — see 23_Source_Coverage.',
]
for i, n in enumerate(notes):
    dash.cell(row=r0+len(kpis)+3+i, column=1, value=n).font = Font(size=9, color='333333')
    dash.merge_cells(start_row=r0+len(kpis)+3+i, start_column=1, end_row=r0+len(kpis)+3+i, end_column=6)
dash.column_dimensions['A'].width = 46; dash.column_dimensions['B'].width = 30
dash.column_dimensions['C'].width = 30; dash.column_dimensions['D'].width = 18

# ---------- 02_All_Companies ----------
all_ws = add_table_sheet('02_All_Companies', df, widths=None, freeze='A2')
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule, FormulaRule
maxrow = len(df) + 1
all_ws.auto_filter.ref = f'A1:BJ{maxrow}'
all_ws.conditional_formatting.add(f'BD2:BD{maxrow}', ColorScaleRule(start_type='num', start_value=1, start_color='F8696B', mid_type='num', mid_value=6, mid_color='FFEB84', end_type='num', end_value=10, end_color='63BE7B'))
all_ws.conditional_formatting.add(f'BF2:BF{maxrow}', CellIsRule(operator='equal', formula=['"Applied"'], fill=PatternFill('solid', bgColor='C6EFCE')))
all_ws.conditional_formatting.add(f'BF2:BF{maxrow}', CellIsRule(operator='equal', formula=['"Pending"'], fill=PatternFill('solid', bgColor='FFEB9C')))
all_ws.freeze_panes = 'C2'

now = '2027-01-02'
match = lambda cond: df[cond]
# ---------- Sections helper ----------
def subset_sheet(name, cond, note=None):
    sub = df[cond].copy() if cond is not None else df.iloc[0:0].copy()
    ws = add_table_sheet(name, sub, freeze='A2')
    if note:
        ws.cell(row=len(sub)+2, column=1, value='NOTE: ' + note).font = Font(italic=True, size=8, color='884400')
    return ws

CONFIRMED = df['Operational Status'] == 'Confirmed operational'
ACTIVE = df['Hiring Status'] == 'Active hiring'
APPLIED = df['Application Status'] == 'Applied'
PENDING = df['Application Status'] == 'Pending'

subset_sheet('03_Registered_Companies', df['CIN'] != '', 'Only companies with MCA/CIN evidence recorded. Most Noida companies registered on MCA are yet to be enumerated — see 23_Source_Coverage gaps.')
subset_sheet('04_Hidden_Companies', df['Website'] == '', 'Companies/portals with no standalone website. "No public digital presence" requires wider MCA+Justdial sweep — in progress.')
subset_sheet('05_New_Startups', df['Legal Company Name'].str.contains('Fusionpact|Prismberry', na=False), 'Incorporated 2017–2023 cohort among researched records; full 30/90/180/365-day incorporation sweep from MCA is a pending research phase.')
subset_sheet('06_Active_Hiring', ACTIVE, 'Vacancies verified against live listings/careers pages as of 2027-01-02; check before relying.')
subset_sheet('07_Fresher_Jobs', APPLIED | ACTIVE, 'Roles open to freshers / 2027 batch / 0–2 yrs.')
subset_sheet('08_Paid_Internships', df['Vacancy Title'].str.contains('Intern', na=False), 'Fusionpact and others; stipend ₹<15,000 internships are flagged in Notes for professional enquiry, not auto-accepted.')
# Walk-ins (explicit non-fits logged for transparency)
walkin_rows = [
 ['Oil India Limited (walk-in 2027-01-19, Sector 16A)','Contractual Engineer AI/ML x2 + Contractual IT Engineer x1','₹85,000/mo contract','NOT ELIGIBLE — 5 yrs post-qualification experience required','https://www.freejobalert.com/articles/oil-recruitment-2026-contractual-engineer-ai-ml-3093311'],
 ['Toadster Technologies (JAV Tower, A-18, Sector-59)','GEN AI Developer walk-in 2026-12-19','n/d','EXPIRED — drive already held; 2023 batch only','https://t.me/s/Walk_in_Interview?before=19912'],
]
ws = wb.create_sheet('09_Walkin_Interviews')
for i, h in enumerate(['Company / Drive','Role(s)','Pay','Eligibility verdict','Source'], start=1):
    ws.cell(row=1, column=i, value=h)
style_header_row(ws, 1, 5)
for r, row in enumerate(walkin_rows, start=2):
    for i, v in enumerate(row, start=1):
        cell = ws.cell(row=r, column=i, value=v); cell.border = BORDER; cell.font = Font(size=8); cell.alignment = Alignment(wrap_text=True, vertical='center')
    ws.cell(row=r, column=5).hyperlink = row[4]; ws.cell(row=r, column=5).font = Font(size=8, color='1F6FB2', underline='single')
ws.freeze_panes = 'A2'; ws.auto_filter.ref = 'A1:E3'
ws.column_dimensions['A'].width = 50; ws.column_dimensions['B'].width = 60; ws.column_dimensions['C'].width = 22; ws.column_dimensions['D'].width = 60; ws.column_dimensions['E'].width = 60

subset_sheet('10_Campus_Drives', None, 'IKGPTU Amritsar Campus (own university) T&P cell notices + Noida universities (Amity, JIIT, Galgotias, Sharda, NIET, GNIOT, Bennett, Chandigarh Univ, LPU) — research phase pending; see 23_Source_Coverage.')

hr_contacts = [
 ['Spirehub Softwares','hr@spirehubs.com','HR / careers (official careers page)','https://www.spirehubs.com/careers','Applied 2027-01-02'],
 ['Appzlogic Mobility Solutions','info@appzlogic.com','Company contact (official site)','https://www.appzlogic.com/contact-us','Applied 2027-01-02 (QA fresher)'],
 ['Xpecto IT Solutions','hre@xpectoitsolutions.com','Recruitment (ad-published)','https://hiringhello.com/job-detail/xpecto-it-hiring-full-stack-developer-mern-2-years','Applied 2027-01-02'],
 ['Marquis Technologies (Marquistech)','hr@marquistech.com','HR (opening page published)','https://www.marquistech.com/openings/device-test-engineer-marquistech-noida/','Applied 2026-11-08'],
 ['AppSquadz Software','hr@appsquadz.com','HR (official site)','https://www.appsquadz.com/contact','Applied 2026-10-29'],
 ['CodeStore Technologies','hr@codestoresolutions.com','HR (follow-ups 2026-12-24/30)','https://codestoresolutions.com/','Applied 2026-12-24'],
 ['Tele Mune','hr@telemune.com','HR (ad-published)','https://in.indeed.com/viewjob?jk=17290662625a4fda','Applied x3 (Nov/Dec 2026)'],
 ['Appinventiv','career@appinventiv.com','HR / hiring (official careers page)','https://appinventiv.com/career/','Applied 2026-06-12'],
 ['Prismberry Technologies','careers@prismberry.com','HR / careers (careers page published)','https://prismberry.com/career/','Applied 2027-01-02'],
 ['Fusionpact Technologies','Hello@fusionpact.com','MCA-published company email','https://www.zaubacorp.com/FUSIONPACT-TECHNOLOGIES-PRIVATE-LIMITED-U72200UP2022PTC167856','Applied 2027-01-02'],
 ['Suretek Infosoft','careers@suretekinfosoft.com','Careers (Indeed ad)','https://in.indeed.com/q-mern-stack,-developer-internship-l-noida,-uttar-pradesh-jobs.html','Applied x3 (Nov/Dec 2026)'],
 ['Impressico Business Solutions','hiring@impressico.com','Hiring (official X/Twitter @ImpressicoTweet)','https://x.com/ImpressicoTweet/status/2054204734744195322','Applied 2026-10-29'],
 ['Akshora AI Labs','info@akshoraailabs.com','Recruitment (careers page published)','https://akshoraailabs.com/careers','Applied x3 (Oct–Dec 2026)'],
]
ws = wb.create_sheet('11_HR_Contacts')
for i, h in enumerate(['Company','Email','Source / role','Source URL','Status'], start=1): ws.cell(row=1, column=i, value=h)
style_header_row(ws, 1, 5)
for r, row in enumerate(hr_contacts, start=2):
    for i, v in enumerate(row, start=1):
        cell = ws.cell(row=r, column=i, value=v); cell.border = BORDER; cell.font = Font(size=8); cell.alignment = Alignment(wrap_text=True, vertical='center')
    ws.cell(row=r, column=4).hyperlink = row[3]; ws.cell(row=r, column=4).font = Font(size=8, color='1F6FB2', underline='single')
ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:E{len(hr_contacts)+1}'
for col, wd in zip('ABCDE',[30,34,42,70,30]): ws.column_dimensions[col].width = wd

founder = [
 ['Fusionpact Technologies','Atul Rawat / Neelam Rawat (directors)','atul@fusionpact.com','Published on StartInUP (UP DPIIT startup portal) business profile','https://startinup.up.gov.in/demo/Welcome/startup_user_details/NDg1Mw==','Applied via Hello@fusionpact.com 2027-01-02; founder address NOT emailed (job-appropriate channel used)'],
 ['Prismberry Technologies','Abhishek Gupta (media contact, per openPR press release)','info@prismberry.com','openPR press release 2024-12-17','https://www.issuewire.com/prismberry-technologies-unveils-advanced-software-engineering-solutions-to-propel-businesses-into-the-future-1818668793856180','Applied via careers@prismberry.com 2027-01-02'],
 ['AppSquadz Software','Chandrakant Agrawal (Co-founder & CEO); Priyanka Agrawal (Co-founder & COO)','','Leadership listed on official site (no direct email published)','https://www.appsquadz.com/team','Not emailed — company channel used instead'],
]
ws = wb.create_sheet('12_Founder_Contacts')
for i, h in enumerate(['Company','Founder / Director','Business email (if published)','Source','Source URL','Status'], start=1): ws.cell(row=1, column=i, value=h)
style_header_row(ws, 1, 6)
for r, row in enumerate(founder, start=2):
    for i, v in enumerate(row, start=1):
        cell = ws.cell(row=r, column=i, value=v if v else None); cell.border = BORDER; cell.font = Font(size=8); cell.alignment = Alignment(wrap_text=True, vertical='center')
    ws.cell(row=r, column=5).hyperlink = row[4]; ws.cell(row=r, column=5).font = Font(size=8, color='1F6FB2', underline='single')
ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:F{len(founder)+1}'
for col, wd in zip('ABCDEF',[28,38,30,50,60,46]): ws.column_dimensions[col].width = wd

# 13_Applications_Sent — combine log + known prior sends
sent_log_rows = list(csv.DictReader(open('Noida_Sent_Email_Log.csv')))
# full history now lives in Noida_Sent_Email_Log.csv
sent_rows = [[r['Date'].split('T')[0], r['Company'], r['Recipient'], r['Subject'], r['Resume'], r['Gmail Message ID'], r['Gmail Thread ID'], r['Status'], r['Source']] for r in sent_log_rows]
ws = wb.create_sheet('13_Applications_Sent')
headers = ['Date','Company','Recipient','Subject','Resume','Gmail Message ID','Gmail Thread ID','Status','Source']
for i, h in enumerate(headers, start=1): ws.cell(row=1, column=i, value=h)
style_header_row(ws, 1, len(headers))
for r, row in enumerate(sent_rows, start=2):
    for i, v in enumerate(row, start=1):
        cell = ws.cell(row=r, column=i, value=v); cell.border = BORDER; cell.font = Font(size=8); cell.alignment = Alignment(wrap_text=True, vertical='center')
    ws.cell(row=r, column=2).alignment = Alignment(wrap_text=True, vertical='center')
ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:I{len(sent_rows)+1}'
for col, wd in zip('ABCDEFGHI',[12,28,30,52,36,26,26,10,50]): ws.column_dimensions[col].width = wd

pending = [
 ['NEC Corporation','Apprentice – Software Engineer (Noida); batches 2026/2027/2028; online assessment','Official NEC careers portal (apply link on company site)','https://studentscircles.com/nec-corporation-jobs-for-freshers-software-engineer-noida-4-6-lpa-salary-apply-online/','Portal application — not yet submitted'],
 ['Capgemini','Associate Software Engineer 2026, Ref 536338, Noida (posted 2026-12-01)','Official Capgemini careers portal','https://freshershunt.in/capgemini-associate-software-engineer-2026/','Portal application — not yet submitted'],
 ['KiwiTech India','Software Trainee – Full Stack Developer, ₹2.4–2.8 LPA','candidhr.ai application link (form/login)','https://jayant.candidhr.ai/apply/3JRZYyovupimPnoaLEcy78qBkF1','Portal application — not yet submitted'],
 ['HestaBit Technologies','Trainee Software Engineer (Internshala pattern ₹3–5 LPA)','hestabit.com careers form','https://www.hestabit.com','No email published; portal/form pending'],
 ['Genpact','Genpact India Stellar/Unitech towers, Noida — entry-level App Support & Frontend Engineer','Genpact careers portal','https://in.indeed.com/q-software-engineer-fresher-l-noida,-uttar-pradesh-jobs.html','Portal application — not yet submitted'],
 ['HCLTech','RPA Engineer / SysAdmin (AWS IAC) Noida, 0–2 yrs','HCLTech careers portal','https://www.joblaggayi.in/locations/noida','Portal application — not yet submitted'],
 ['EXL','QA Test Engineer (B1) Noida, 0–2 yrs (~₹3 LPA)','EXL careers portal','https://www.joblaggayi.in/locations/noida','Portal application — not yet submitted'],
 ['EY','Oracle Cloud Infrastructure Admin – Database, Noida, 0–2 yrs','EY careers portal','https://freshershunt.in/capgemini-associate-software-engineer-2026/','Portal application — not yet submitted'],
 ['Mellow Vault','Software Developer (Fresher), remote, ₹3–4 LPA, apply by 2027-06-05','Internshala application','https://internshala.com/job/detail/fresher-remote-software-developer-fresher-job-at-mellow-vault1796754665','Portal application — not yet submitted'],
 ['Genpact (Tech Associate, Application Development 5A)','Noida · 2026–27 batch · 0–1 yr · internship track, posted 2026-12-22','careersat.tech employer-linked application page (Genpact careers portal)','https://careersat.tech/jobs/genpact-tech-associate-application-development-5a-2026-12-22','Portal application — not yet submitted'],
 ['Genpact (Technical Associate, Cloud & Platform 5A)','Noida · posted 2026-12-16 · Application Support Level 5','Genpact careers portal','https://careersat.tech/jobs/batch/2027/delhi-ncr','Portal application — not yet submitted'],
 ['HCLTech (SME-Support & Ops ServiceNow)','Noida · batch 2025–27 · posted 2026-12-31','HCLTech careers portal','https://careersat.tech/jobs/hcltech-sme-support-and-ops-servicenow','Portal application — not yet submitted'],
 ['Infosys Systems Engineer (2027 batch)','2027 batch only; ~₹3.6 LPA; 60% CGPA all levels; surveys.infosysapps.com form; TPO co-registration advised','Official Infosys SE 2027 registration form','https://freshershunt.in/infosys-off-campus-drive-2027/','Form — not submitted by assistant (needs candidate to register + TPO nomination)'],
 ['HCLTech Off-Campus Drive (Graduate Trainee, Global Service Desk)','Pan India incl. Noida · 2024–26 grads · 60% in 10th/12th/UG · 12-mo service agreement, ₹50,000 bond','HCLTech Microsoft Form','https://freshershunt.in/hcltech-off-campus-drive-2027/','NOT APPLIED — 2027 batch likely ineligible (form lists 2024–26); also ₹50k bond — candidate decision'],
 ['DTown Robotics','Robotics / Embedded Intern or Engineer; G-294 Sector 63 Noida; proactive (not advertised)','Gmail draft r-3464515531396456720 — created 2027-01-02, NOT SENT (Gmail send rate limit)','https://dtownrobotics.com/careers/','Send next session (draft ready; resume: Embedded_IoT)'],
 ['WAM Electronics','Embedded / Electronics Engineer; B-32 Sector 63 Noida','Gmail draft r383514295649919646 — created 2027-01-02, NOT SENT (rate limit); official support@wamelectronics.com used (hr@ third-party — avoided)','https://wamelectronics.com/','Send next session (draft ready; resume: Embedded_IoT)'],
 ['GeoSys (Geotech Systems and Solutions)','Embedded / IoT / SCADA Software Engineer; Noida','Gmail draft r3422436438626608665 — created 2027-01-02, NOT SENT (rate limit)','https://geosys.in/','Send next session (draft ready; resume: Embedded_IoT)'],
 ['Neometrix Defence','Electronics / Automation Engineer — walk-in Sundays 11:00–16:00 (til 2027-02-28); ₹4–6 LPA; 3-YEAR BOND','Gmail draft r-4384580696576078723 — created 2027-01-02, NOT SENT (rate limit); body asks for bond terms FIRST','https://neometrixgroup.com/careers','Send only after candidate confirms comfort with 3-yr bond; do NOT attend walk-in without approval'],
 ['Demand AI (India)','AI / Python / Backend Intern or Junior Dev; Workshala D-9, Sector 3 Noida; inc Feb 2024 (U62099UP2024FTC197816)','Gmail draft r-323216771021064447 — created 2027-01-02, NOT SENT (rate limit)','https://demandai.net/contact-us/','Send next session (draft ready; resume: AI_ML)'],
 ['Eurys Infosystems','Trainee – Mobile/AI Apps (0–2 yrs); A-31 Sector 4 Noida','Gmail draft r5027673812144198127 — created 2027-01-02, NOT SENT (rate limit)','https://eurysglobal.com/career-2/','Send next session (draft ready; resume: Full_Stack_Developer)'],
 ['Wildnet Technologies','Software / Web Engineering roles; A-30 Sector 63 Noida; 201–500 employees','Gmail draft r-3771342531893893904 — created 2027-01-02, NOT SENT (rate limit)','https://wildnettechnologies.com/careers','Send next session (draft ready; resume: Full_Stack_Developer)'],
 ['Manupatra Information Solutions','Python / Search / Elasticsearch Developer; B-37 Sector 1 Noida (U74899DL2000FTC106392)','Gmail draft r2818018507360346676 — created 2027-01-02, NOT SENT (rate limit)','https://manupatra.com/','Send next session (draft ready; resume: AI_ML)'],
 ['All e Technologies','Junior Software / Cloud Developer; Sector 58 Noida; Microsoft partner (201–500)','Gmail draft r-5977836857340426231 — created 2027-01-02, NOT SENT (rate limit)','https://alletec.com/','Send next session (draft ready; resume: Software_Engineer)'],
 ['Interra Information Technologies','Software Engineer / QA Trainee; SDF E-13-15, NSEZ Noida (U72200DL1996PTC081915)','Gmail draft r3211053601921836390 — created 2027-01-02, NOT SENT (rate limit)','https://interrait.com/lets-connect/','Send next session (draft ready; resume: Software_Engineer)'],
 ['Nucleus Software Exports','Graduate / Junior Software Engineer; A-39 Sector 62 Noida (L74899DL1989PLC034594); proactive','Gmail draft r-5117637928000718083 — created 2027-01-02, NOT SENT (rate limit)','https://nucleussoftware.com/contact-us/','Send next session (draft ready; resume: Software_Engineer)'],
 ['GlobalLogic','Associate Software Engineer / Fresher; Oxygen Business Park SEZ, Sector 144 (Hitachi group); proactive','Gmail draft r-1926173677000269876 — created 2027-01-02, NOT SENT (rate limit)','https://www.globallogic.com/','Send next session (draft ready; resume: Software_Engineer)'],
 ['Birlasoft','Graduate Engineer Trainee / Fresher; Assotech Business Cresterra Tower 3, Sector 135; proactive','Gmail draft r5047407019160811722 — created 2027-01-02, NOT SENT (rate limit)','https://birlasoft.com/contact-us','Send next session (draft ready; resume: Software_Engineer)'],
 ['Wish Geeks Techserve','Full Stack Intern (6 mo); Iconic Corenthum, Sector 62 — listed UNPAID','Gmail draft r-6788436152054695699 — created 2027-01-02, NOT SENT (rate limit); body asks for PAID terms/PPO first','https://wishgeekstechserve.com/contact-us','Send next session; do NOT accept unpaid internship'],
]
ws = wb.create_sheet('14_Applications_Pending')
for i, h in enumerate(['Company','Role / Details','Channel','Source URL','Status'], start=1): ws.cell(row=1, column=i, value=h)
style_header_row(ws, 1, 5)
for r, row in enumerate(pending, start=2):
    for i, v in enumerate(row, start=1):
        cell = ws.cell(row=r, column=i, value=v); cell.border = BORDER; cell.font = Font(size=8); cell.alignment = Alignment(wrap_text=True, vertical='center')
    ws.cell(row=r, column=4).hyperlink = row[3]; ws.cell(row=r, column=4).font = Font(size=8, color='1F6FB2', underline='single')
ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:E{len(pending)+1}'
for col, wd in zip('ABCDE',[28,58,44,66,44]): ws.column_dimensions[col].width = wd

followups = [
 ['Tele Mune','2026-12-30','2027-01-07..09','Application x3; first/second follow-ups already effectively sent; STOP after two follow-ups'],
 ['CodeStore Technologies','2026-12-30','2027-01-08..13','Only ONE follow-up sent (2026-12-30); max 2 follow-ups — one further allowed only if no rejection/bounce'],
 ['Suretek Infosoft','2026-12-30','STOP','Two follow-ups already sent; maximum reached — do not follow up again'],
 ['Akshora AI Labs','2026-12-30','STOP','Two follow-ups already sent; maximum reached — do not follow up again'],
 ['Appzlogic','2027-01-02','2027-01-09..13','Application sent 2027-01-02; first follow-up due ~5–7 business days if no reply'],
 ['Xpecto IT Solutions','2027-01-02','2027-01-09..13','Application sent 2027-01-02; first follow-up due if no reply'],
 ['Prismberry','2027-01-02','2027-01-09..13','Application sent 2027-01-02; first follow-up due if no reply'],
 ['Spirehub','2027-01-02','2027-01-09..13','Application sent 2027-01-02'],
 ['Fusionpact','2027-01-02','2027-01-09..13','Application sent 2027-01-02'],
]
ws = wb.create_sheet('15_Followups')
for i, h in enumerate(['Company','Last contact','Next follow-up due (max 2 total)','Notes'], start=1): ws.cell(row=1, column=i, value=h)
style_header_row(ws, 1, 4)
for r, row in enumerate(followups, start=2):
    for i, v in enumerate(row, start=1):
        cell = ws.cell(row=r, column=i, value=v); cell.border = BORDER; cell.font = Font(size=8); cell.alignment = Alignment(wrap_text=True, vertical='center')
ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:D{len(followups)+1}'
for col, wd in zip('ABCD',[26,16,26,80]): ws.column_dimensions[col].width = wd

ws = wb.create_sheet('16_Recruiter_Replies')
ws.append(['Company','Date','From','Subject','Summary','Action required'])
style_header_row(ws, 1, 6)
ws.freeze_panes='A2'
for col, wd in zip('ABCDEF',[26,14,34,44,60,44]): ws.column_dimensions[col].width = wd
replies = [
 ['Aanyor Technology (SocioLedger), Surat','2027-01-02','Dinesh Rabara <hello@aanyor.com> (cc hr@aanyor.com)','Re: Software Developer Intern / Fresher – Abhishek Kumar','Openings: React + Laravel developers, Manual QA, Client Support. Process: apply on socioledger.com, sign up, identify 2 platform bugs before interview; details required (CTC/notice/on-site).','Reply SENT 2027-01-02 (msg 1a2d671110ee70f5): fresher CTC negotiable, immediate notice, Surat on-site OK. Candidate must complete socioledger.com signup + bug hunt; then in-person interview (Surat). OUTSIDE NOIDA'],
 ['Nexvia Technologies, Hyderabad','2027-01-02','info@nexviatechnologies.in','Re: Follow-up | Python Programming Internship','Client-based project opportunities vs standard internship; selection on skills/consistency/project quality; laptop provided if selected; possible PPO for strong performers.','Acknowledgment SENT 2027-01-02 (msg 1a2d6712027bf42d) asking for next steps/timeline. HYDERABAD — outside Noida scope'],
 ['ElyteSpark Innovations ("IBM partner")','2027-01-02','sandhya@elytespark.com','Re: Internship Program – Application Details','FEE-BASED: ₹4,000–₹7,000 program fee; performance stipend up to ₹15,000 only after completion; NO job/placement guarantee.','DO NOT PAY. Not employment. No further engagement. Closed by candidate preference'],
 ['CaratLane Trading (Freshdesk)','2027-01-02','contactus@caratlane.com','Ticket Resolved – Application for Software Engineer','Automated freshdesk ticket-resolved satisfaction survey. Not a decision.','No action required (optional: fill the survey)'],
]
for r in replies:
    for i, v in enumerate(r, start=1):
        cell = ws.cell(row=replies.index(r)+2, column=i, value=v); cell.border = BORDER; cell.font = Font(size=8); cell.alignment = Alignment(wrap_text=True, vertical='center')
ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:F{len(replies)+1}'

ws = wb.create_sheet('17_Interviews')
ws.append(['Company','Role','Date','Mode','Interviewer','Status','Notes'])
style_header_row(ws, 1, 7); ws.freeze_panes='A2'
for col, wd in zip('ABCDEFG',[26,30,14,18,26,18,60]): ws.column_dimensions[col].width = wd
ws.cell(row=2, column=1, value='No interviews scheduled yet (as of 2027-01-02). Candidate applied to SocioLedger bug-challenge (potential in-person, Surat) and awaits Aanyor/Nexvia shortlist decisions.').font = Font(italic=True, size=9, color='666666')

ws = wb.create_sheet('18_Rejections')
ws.append(['Company','Date','From','Subject','Notes'])
style_header_row(ws, 1, 5); ws.freeze_panes='A2'
for col, wd in zip('ABCDE',[26,14,34,44,60]): ws.column_dimensions[col].width = wd
rej = [
 ['MachineAstro','2027-01-02','Keval Jani <reception@machineastro.com>','Re: Technical Test Paper Embedded Firmware Intern','Not selected for the Firmware Internship (msg 1a2d594be681d65f). Do not reapply this cycle'],
 ['MECHINT','2027-01-02','Inquiry MI <inquiry@mechint.in>','Re: Follow-up on Junior Technical Engineer application','Junior Technical Engineer role is not open to 2027 CSE graduates (msg 1a2d54f562b8d445). Do not reapply this cycle'],
 ['Janyu Technology (JanyuTech)','2027-01-02','Human Capital <hr@janyutech.com>','Re: TECHNICAL INTERVIEW FOR INTERNSHIP','Opportunity given to "needy one" after candidate indicated a joined elsewhere (msg 1a2d55875079af48). Do not reapply this cycle'],
]
for r in rej:
    for i, v in enumerate(r, start=1):
        cell = ws.cell(row=rej.index(r)+2, column=i, value=v); cell.border = BORDER; cell.font = Font(size=8); cell.alignment = Alignment(wrap_text=True, vertical='center')
ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:E{len(rej)+1}'

bounced = [
 ['recruiter@multipliersolutions.com','Failure notice 1a2d52917adf0acc','Address not found','Do not send; mark Invalid'],
 ['enquery.sq@siddas.in','Failure notice 1a2d52899239a671','Message blocked','Do not send; mark Invalid'],
 ['jobs@whaleaerospace.com','Failure notice 1a2d5271a4ebe149','Address not found','Do not send; mark Invalid'],
 ['got2b@talisma.com','Failure notice 1a2d09ca9c894be0','Message blocked','Do not send; mark Invalid'],
 ['careers@ltts.com','Delay notice 1a2d5178094f938b','Temporary delivery problem (LTTS)','Monitor; may clear'],
 ['engineeringhr@infy.com','Delay notice 1a2d0eb91077b68b','Temporary delivery problem (Infosys)','Monitor'],
 ['jobs@aztecsoft.com','Delay notice 1a2d0e6c0bf7e372','Temporary delivery problem (Aztec)','Monitor'],
 ['opportunities@hpsblr.soft.net','Delay notice 1a2d0e013fa5e5f5','Temporary delivery problem (HPS India)','Monitor'],
 ['jobs@webxi.com','Delay notice 1a2d0de3aa635a37','Temporary delivery problem (WebX)','Monitor'],
 ['careers@velsof.com','see 2026-10-31 send','Delivered (no notice)','OK'],
 ['kiran@bharatisoft.in','Delay notice 1a2d616445273e59','Temporary delivery problem (Bharati Soft; thread 1a2260ba54300949)','Monitor — do NOT resend; if permanent failure, mark Invalid'],
]
ws = wb.create_sheet('19_Bounced_Emails')
for i, h in enumerate(['Address','Evidence (Gmail ID)','Reason','Action'], start=1): ws.cell(row=1, column=i, value=h)
style_header_row(ws, 1, 4)
for r, row in enumerate(bounced, start=2):
    for i, v in enumerate(row, start=1):
        cell = ws.cell(row=r, column=i, value=v); cell.border = BORDER; cell.font = Font(size=8)
ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:D{len(bounced)+1}'
for col, wd in zip('ABCD',[36,34,50,30]): ws.column_dimensions[col].width = wd

dups = [
 ['Tele Mune','hr@telemune.com','3 identical applications (2026-11-20/12-23/12-30)','Blocked further sends'],
 ['CodeStore Technologies','hr@codestoresolutions.com','Application + 1 follow-up (2026-12-24/30); LinkedIn recruiter post found (sonali.k@codestoresolutions.com) — same QA fresher opening','Did not contact second person for same opening'],
 ['Suretek Infosoft','careers@suretekinfosoft.com','3 identical applications (2026-11-20/23/12-30)','Blocked in this session 2027-01-02'],
 ['Akshora AI Labs','info@akshoraailabs.com','3 applications (2026-10-23/11-27/12-30); full-stack intern re-listed','Blocked in this session 2027-01-02'],
 ['Impressico Business Solutions','hiring@impressico.com','Apply already sent 2026-10-29 (Software & QA Trainee)','Blocked in this session 2027-01-02'],
 ['Appinventiv','career@appinventiv.com','Applied 2026-06-12; fresher-window re-apply not due (<6 months)','Blocked in this session 2027-01-02'],
 ['Marquis Technologies','hr@marquistech.com','Applied 2026-11-08 (entry-level enquiry)','Blocked in this session 2027-01-02'],
 ['AppSquadz Software','hr@appsquadz.com','Applied 2026-10-29 (IoT/QA trainee)','Blocked in this session 2027-01-02'],
 ['Moglix','n/a','Java fresher restricted to 2025/2026 batches','Ineligible — skipped'],
 ['QSS Technosoft','n/a','Trainee SWE restricted to 2021/2022 batches','Ineligible — skipped'],
 ['MAQ Software','parveenk@maqsoftware.com','Fresher drive restricted to Tier-1 colleges','Candidate not Tier-1 — skipped'],
 ['Hexaview Technologies','ghulam.kashif@hexaviewtech.com','QA fresher restricted to 2020/2021/2022 batches','Ineligible — skipped'],
 ['Triple One Group','n/a','No-pay 3-month training period','Excluded per eligibility rules'],
 ['PerfectKode Software Technologies','n/a','₹12–16K/month (below ₹15K priority threshold)','Deprioritised'],
 ['Oil India Limited (walk-in)','n/a','Requires 5 yrs post-qualification experience','Ineligible'],
]
ws = wb.create_sheet('20_Duplicates')
for i, h in enumerate(['Company','Contact / Reference','Issue','Action taken'], start=1): ws.cell(row=1, column=i, value=h)
style_header_row(ws, 1, 4)
for r, row in enumerate(dups, start=2):
    for i, v in enumerate(row, start=1):
        cell = ws.cell(row=r, column=i, value=v); cell.border = BORDER; cell.font = Font(size=8); cell.alignment = Alignment(wrap_text=True, vertical='center')
ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:D{len(dups)+1}'
for col, wd in zip('ABCD',[30,32,66,44]): ws.column_dimensions[col].width = wd

subset_sheet('21_Unverified_Companies', df['Email Verification Status'].str.contains('Unverified', na=False), 'Portal-only or no-published-email companies (KiwiTech, HestaBit, PerfectKode, etc.). Require verification before first send.')

# 22_Sector_Wise_Analysis
ws = wb.create_sheet('22_Sector_Wise_Analysis')
sec_counts = df['Sector'].replace('', '(unspecified)').value_counts().reset_index()
sec_counts.columns = ['Sector','Companies']
sec_counts['Share %'] = (sec_counts['Companies']/sec_counts['Companies'].sum()*100).round(1)
for i, h in enumerate(sec_counts.columns, start=1): ws.cell(row=1, column=i, value=h)
style_header_row(ws, 1, 3)
for r, (_, row) in enumerate(sec_counts.iterrows(), start=2):
    for i, v in enumerate(row, start=1):
        cell = ws.cell(row=r, column=i, value=v); cell.border = BORDER
ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:C{len(sec_counts)+1}'
for col, wd in zip('ABC',[28,16,16]): ws.column_dimensions[col].width = wd
ch = BarChart(); ch.type='col'; ch.style=10; ch.title='Companies by Sector (discovered so far)'
data = Reference(ws, min_col=2, min_row=1, max_row=len(sec_counts)+1)
cats = Reference(ws, min_col=1, min_row=2, max_row=len(sec_counts)+1)
ch.add_data(data, titles_from_data=True); ch.set_categories(cats); ch.legend = None
ws.add_chart(ch, 'E2')

sources = [
 ['Web search (job boards: Indeed/Glassdoor/Placementindia/FreshersHub/ITProfiles/Clutch)','Used','Listings harvested; freshness varies; emails must be re-verified','2027-01-02'],
 ['Internshala listings','Used','MeeTri, Impressico, Mellow Vault, Intelacia, HestaBit — portal applications','2027-01-02'],
 ['Company careers pages (Spirehub, Prismberry, Appinventiv, Webkul, Net Solutions)','Used','Published hr/careers emails captured','2027-01-02'],
 ['MCA / ZaubaCorp / Falcon Ebiz / InstaFinancials (Fusionpact CIN U72200UP2022PTC167856)','Used','Registered status + MCA-published email Hello@fusionpact.com','2027-01-02'],
 ['StartInUP (UP DPIIT portal) — Fusionpact founder atul@fusionpact.com','Used','Government portal business profile','2027-01-02'],
 ['LinkedIn posts (CodeStore QA fresher; walk-in threads)','Used','Recruiter-published emails; freshness noted (~5 months)','2027-01-02'],
 ['X/Twitter @ImpressicoTweet (hiring@impressico.com)','Used','Company-published hiring email','2027-01-02'],
 ['openPR press release (Prismberry embedded expansion)','Used','Company-published media contact','2027-01-02'],
 ['Gmail Sent folder (duplicate sweep)','Used','Est. 201 messages; targeted domain queries used for dedup','2027-01-02'],
 ['MCA bulk datasets / ZaubaCorp full sweep (Gautam Buddha Nagar NIC 62/63/72/73/74)','PENDING','Full registered-universe census not yet executed','—'],
 ['Justdial / IndiaMART / Google Maps tenant directories (Sectors 1–168, NSEZ, Electronic City)','PENDING','Sector-by-sector sweep not yet executed','—'],
 ['STPI / NSEZ unit directories','PENDING','Not yet executed','—'],
 ['data.gov.in / GeM seller data','PENDING','Not yet executed','—'],
 ['GoodFirms / DesignRush / TechBehemoths / ITProfiles','PENDING','Partial (ITProfiles 18 listed Noida dev agencies)','2027-01-02'],
 ['Naukri / Shine / Foundit / Cutshort / Instahyre APIs','PENDING','Not yet executed','—'],
 ['IKGPTU + Noida university placement cells','PENDING','Own-university eligibility path not yet pursued','—'],
]
ws = wb.create_sheet('23_Source_Coverage')
for i, h in enumerate(['Source','Status','Findings / notes','Date'], start=1): ws.cell(row=1, column=i, value=h)
style_header_row(ws, 1, 4)
for r, row in enumerate(sources, start=2):
    for i, v in enumerate(row, start=1):
        cell = ws.cell(row=r, column=i, value=v); cell.border = BORDER; cell.font = Font(size=8); cell.alignment = Alignment(wrap_text=True, vertical='center')
    if row[1] == 'PENDING':
        for i in range(1,5): ws.cell(row=r, column=i).fill = PatternFill('solid', fgColor='FFF2CC')
    else:
        for i in range(1,5): ws.cell(row=r, column=i).fill = PatternFill('solid', fgColor='E2EFDA')
ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:D{len(sources)+1}'
for col, wd in zip('ABCD',[64,12,72,14]): ws.column_dimensions[col].width = wd

ncr = [
 ['Greater Noida','UNB Infotech — .NET Developer (Fresher), ₹8–12K/mo','Salary below priority threshold'],
 ['Greater Noida','Acmedian — QA Trainee ₹80K–1L/yr (3-mo training)','Very low entry pay; excluded'],
 ['Greater Noida','Global Savian Consulting — Software Engineer Trainee ₹1–3L/yr; Oracle Fusion','Low pay; training-heavy'],
 ['Greater Noida West','Not enumerated (separate sheet by design)','—'],
 ['Delhi','Not enumerated in this workbook (Greater NCR track)','—'],
 ['Ghaziabad','Not enumerated in this workbook (Greater NCR track)','—'],
 ['Gurugram','Not enumerated in this workbook (Greater NCR track)','—'],
]
ws = wb.create_sheet('24_NCR_Supplementary')
for i, h in enumerate(['Area','Company / Role','Note'], start=1): ws.cell(row=1, column=i, value=h)
style_header_row(ws, 1, 3)
for r, row in enumerate(ncr, start=2):
    for i, v in enumerate(row, start=1):
        cell = ws.cell(row=r, column=i, value=v); cell.border = BORDER; cell.font = Font(size=8)
ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:C{len(ncr)+1}'
for col, wd in zip('ABC',[18,70,44]): ws.column_dimensions[col].width = wd

ckpt = json.load(open('Noida_Research_Checkpoint.json'))
ws = wb.create_sheet('25_Research_Checkpoints')
ws.append(['Checkpoint key','Value'])
style_header_row(ws, 1, 2)
r = 2
for k, v in ckpt.items():
    ws.cell(row=r, column=1, value=k).font = Font(bold=True, size=9, color=NAVY)
    cell = ws.cell(row=r, column=2, value=json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v)
    cell.font = Font(size=8); cell.alignment = Alignment(wrap_text=True, vertical='top')
    for c in (1,2): ws.cell(row=r, column=c).border = BORDER
    r += 1
ws.freeze_panes='A2'
ws.column_dimensions['A'].width = 34; ws.column_dimensions['B'].width = 120

# Dashboard charts (after data exists)
pie = PieChart(); pie.title = 'Operational status (researched records)'; pie.height = 8; pie.width = 12
labels = Reference(all_ws, min_col=11, min_row=2, max_row=maxrow)
data = Reference(all_ws, min_col=11, min_row=1, max_row=maxrow)
pie.add_data(data, titles_from_data=True); pie.set_categories(labels)
dash.add_chart(pie, 'A' + str(r0+len(kpis)+len(notes)+5))

bar = BarChart(); bar.type='col'; bar.title='Applications by status'; bar.height = 8; bar.width = 12
s13 = wb['13_Applications_Sent']
bar.add_data(Reference(s13, min_col=1, min_row=1, max_row=s13.max_row), titles_from_data=True)
bar.set_categories(Reference(s13, min_col=2, min_row=2, max_row=s13.max_row)); bar.legend=None
dash.add_chart(bar, 'E' + str(r0))

# Page setup for all sheets
for ws in wb.worksheets:
    ws.page_setup.orientation = 'landscape'
    ws.page_setup.paperSize = 5  # Legal
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)

out = 'Noida_IT_Companies_Master_Application_Tracker.xlsx'
wb.save(out)
print('saved', out)
