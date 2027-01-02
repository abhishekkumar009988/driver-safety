from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
import textwrap

NAME = "ABHISHEK KUMAR"
EMAIL = "abhishekkumar0052001@gmail.com"
EDUCATION = ("B.Tech in Computer Science and Engineering (Batch 2027)\n"
             "I.K. Gujral Punjab Technical University, Amritsar Campus")
SUMMARY_BASE = ("Fresher B.Tech CSE (2027) with a six-month internship, industrial training and 11+ "
                "hands-on projects. Available for immediate interviews; full-time from January 2027. Preferred location: Noida.")

SKILLS = {
    "software": ["Python, JavaScript, SQL, MySQL, PostgreSQL, MongoDB",
                 "React.js, Next.js, Node.js, Flask, FastAPI, Redis, Elasticsearch",
                 "REST APIs, Git, GitHub, Database Management, Full Stack Development",
                 "Data Structures & Algorithms, Object-Oriented Programming"],
    "python": ["Python, Flask, FastAPI, Django fundamentals, REST APIs",
               "SQL, MySQL, PostgreSQL, MongoDB, Redis",
               "React.js, Node.js, Git, GitHub",
               "Python automation, data analysis, ML fundamentals, computer vision, OCR"],
    "fullstack": ["React.js, Next.js, Node.js, Express, REST APIs",
                  "Python, Flask, FastAPI, JavaScript",
                  "MySQL, PostgreSQL, MongoDB, Redis, Elasticsearch",
                  "Git, GitHub, Full Stack Development, OOP, DSA"],
    "ai": ["Python, Machine Learning fundamentals, Computer Vision, OCR",
           "Data analysis, Matplotlib, Python-based automation",
           "Document processing, Flask, FastAPI, REST APIs",
           "SQL, MySQL, MongoDB, Git, GitHub"],
    "data": ["Python, SQL, MySQL, PostgreSQL, MongoDB",
             "Data analysis, Matplotlib, Python automation",
             "Machine Learning fundamentals, OCR, computer vision",
             "Flask, FastAPI, REST APIs, Git, GitHub"],
    "embedded": ["Embedded C, ESP32, ESP8266, ESP32-CAM, Arduino, Raspberry Pi",
                 "IoT, sensors, robotics, UART, SPI, I2C, PWM, hardware integration",
                 "Python, C/C++ fundamentals, Git, GitHub",
                 "REST APIs, basic web dashboards (React.js, Flask)"],
    "qa": ["Software testing fundamentals, SDLC, STLC, manual testing",
           "Python, SQL, MySQL, JavaScript, REST APIs",
           "Git, GitHub, database management, automation basics (Python)",
           "Strong documentation and analytical skills"],
}

PROJECTS = {
    "software": [("Star Investigator", "Investigation case-management web app; backend APIs, database design and frontend workflows."),
                 ("SecureExam", "Secure online examination platform with authentication and exam-integrity controls."),
                 ("Survey Billing Software", "Billing and invoicing system with SQL-backed reporting."),
                 ("HRM Portal", "Human-resource management portal: employee records, attendance and workflow automation."),
                 ("Plantit Garden", "Plant/garden e-commerce style web application (frontend + APIs).")],
    "python": [("Star Investigator", "Python/FastAPI backend services, REST APIs and relational data modelling."),
               ("Survey Billing Software", "Automated billing workflows with Python and SQL."),
               ("SecureExam", "Backend APIs, authentication and exam management."),
               ("HRM Portal", "Workflow automation and employee data management.")],
    "fullstack": [("Plantit Garden", "Full-stack web app: React frontend, backend APIs and database integration."),
                  ("Star Investigator", "Full-stack investigation platform with REST APIs and frontend dashboards."),
                  ("SecureExam", "Full-stack exam platform with role-based access."),
                  ("HRM Portal", "Full-stack HR management portal."),
                  ("Survey Billing Software", "Full-stack billing and invoicing system.")],
    "ai": [("Star Investigator", "Document and evidence processing workflows with OCR-style automation."),
           ("SecureExam", "Secure exam platform; analytics on candidate activity."),
           ("Air Quality Monitoring System", "Sensor data collection and analysis dashboard."),
           ("Survey Billing Software", "Data processing and reporting automation.")],
    "data": [("Survey Billing Software", "Billing analytics and SQL reporting."),
             ("Star Investigator", "Structured data capture and report generation."),
             ("Air Quality Monitoring System", "Time-series sensor data analysis."),
             ("HRM Portal", "Employee data management and reporting.")],
    "embedded": [("Driver Safety System", "ESP32-based driver-drowsiness/safety monitoring with camera and sensors."),
                 ("Smart Traffic Light System", "Arduino/ESP-based adaptive traffic-light controller."),
                 ("Obstacle Avoiding Robot", "Ultrasonic-sensor robot with motor-driver control."),
                 ("Smart Home Automation", "ESP8266/ESP32 IoT home-automation node with relay control."),
                 ("Air Quality Monitoring System", "MQ-sensor based air-quality node with dashboard."),
                 ("QR-Based Smart Charging System", "QR-authenticated smart EV-charging control unit.")],
    "qa": [("SecureExam", "Tested authentication, access control and exam flows; defect tracking."),
           ("Survey Billing Software", "Regression testing of billing calculations and reports."),
           ("HRM Portal", "Module-level testing of HR workflows and role permissions."),
           ("Star Investigator", "Validation of APIs and data-integrity checks.")],
}

TRAINING = "Six-month internship and industrial training in software development (web/backend, database and testing workflows)."
LINK = "GitHub: github.com/abhishekkumar0052001 (available on request)"

def build(kind, title, summary_extra, fname):
    c = canvas.Canvas(fname, pagesize=A4)
    w, h = A4
    y = h - 18*mm
    c.setFillColor(HexColor('#0F2A43'))
    c.setFont('Helvetica-Bold', 20)
    c.drawString(18*mm, y, NAME)
    y -= 6*mm
    c.setFillColor(HexColor('#333333'))
    c.setFont('Helvetica', 8.5)
    c.drawString(18*mm, y, f"{title}  |  {EMAIL}  |  Noida, India")
    y -= 4*mm
    c.setStrokeColor(HexColor('#0F2A43')); c.setLineWidth(1.4)
    c.line(18*mm, y, w-18*mm, y)
    y -= 6*mm

    def section(t):
        nonlocal y
        c.setFillColor(HexColor('#0F2A43')); c.setFont('Helvetica-Bold', 10.5)
        c.drawString(18*mm, y, t.upper()); y -= 4.6*mm
        c.setFillColor(HexColor('#333333')); c.setFont('Helvetica', 8.5)

    def wrapped(text, indent=0, size=8.5):
        nonlocal y
        c.setFont('Helvetica', size)
        for line in textwrap.wrap(text, width=int((w-36*mm-indent)/ (size*0.52*mm) * 1.05)):
            c.drawString(18*mm+indent, y, line); y -= 4.2*mm

    section('Professional Summary')
    wrapped(SUMMARY_BASE + ' ' + summary_extra); y -= 2*mm

    section('Technical Skills')
    for s in SKILLS[kind]:
        c.drawString(20*mm, y, '•  ' + s); y -= 4.4*mm
    y -= 2*mm

    section('Education')
    for line in EDUCATION.split('\n'):
        c.drawString(20*mm, y, line); y -= 4.4*mm
    y -= 2*mm

    section('Internship & Training')
    wrapped(TRAINING); y -= 2*mm

    section('Key Projects')
    for name, desc in PROJECTS[kind]:
        c.setFont('Helvetica-Bold', 8.5); c.drawString(20*mm, y, name); y -= 4.2*mm
        c.setFont('Helvetica', 8.5)
        for line in textwrap.wrap(desc, width=95):
            c.drawString(23*mm, y, line); y -= 4.0*mm
        y -= 0.6*mm

    section('Availability')
    wrapped("Available for immediate interviews. Full-time from January 2027 (subject to eligibility). "
            "Open to on-site, hybrid and remote; full-time, paid internships, PPO-track internships and graduate trainee roles.")
    c.showPage(); c.save()

build('software', 'Software Engineer', 'Strong foundation in Python, JavaScript and full-stack development.', 'resumes/Abhishek_Kumar_Software_Engineer.pdf')
build('python', 'Python / Backend Developer', 'Focus on Python backends, APIs and automation.', 'resumes/Abhishek_Kumar_Python_Developer.pdf')
build('fullstack', 'Full Stack Developer', 'React/Next.js frontends with Node.js and Python backends.', 'resumes/Abhishek_Kumar_Full_Stack_Developer.pdf')
build('ai', 'AI / ML & Computer Vision', 'ML fundamentals, computer vision, OCR and document automation.', 'resumes/Abhishek_Kumar_AI_ML.pdf')
build('data', 'Data Analyst / Data Applications', 'Python, SQL and data-driven reporting.', 'resumes/Abhishek_Kumar_Data_Analyst.pdf')
build('embedded', 'Embedded Systems / IoT Engineer', 'ESP32/ESP8266/Arduino, sensors, RTOS basics and IoT dashboards.', 'resumes/Abhishek_Kumar_Embedded_IoT.pdf')
build('qa', 'QA / Test Engineer', 'Manual testing, defect tracking and automation basics.', 'resumes/Abhishek_Kumar_QA_Automation.pdf')
print("resumes done")
