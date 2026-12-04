"""Second half of the Aurora Dynamics document generator + runner.

Run from the project root:  python scripts/build_docs2.py
Imports shared helpers and the first four builders from build_docs.py.
"""

from __future__ import annotations

from pathlib import Path

import company_data as D
from build_docs import (BANNER, bullets, doc_directory, doc_hr, doc_leave,
                        doc_payroll, faq_block, money, numbered, policy, table)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "company_docs"
CURRENT_YEAR = 2026


# --------------------------------------------------------------- doc 00
def doc_overview() -> str:
    s = ["# Aurora Dynamics Pvt. Ltd. \u2014 Company Overview and Internal Handbook\n", BANNER + "\n"]
    s.append("## 1. About Aurora Dynamics\n")
    s.append(
        "Aurora Dynamics Pvt. Ltd. is a private industrial-technology company that\n"
        "builds the AuroraSense platform, an Industrial IoT and analytics product suite\n"
        "used by manufacturing plants to monitor machine health, quality and throughput\n"
        "in real time. The company is incorporated in India, is unlisted, and is owned by\n"
        "its founders and employees.\n"
    )
    s.append(table(["Attribute", "Value"], [
        ("Legal name", "Aurora Dynamics Pvt. Ltd."),
        ("Founded", "2016"),
        ("Company type", "Private Limited (unlisted)"),
        ("Registered office", "Level 7, Sunrise Business Park, Baner, Pune 411045"),
        ("Headcount", f"{len(D.EMPLOYEES)} in this document set"),
        ("Fiscal year", "1 April to 31 March"),
        ("Currency", "Indian Rupee (INR)"),
    ]) + "\n")
    s.append("## 2. Mission, Vision and Values\n")
    s.append("**Mission.** To make every factory floor observable, predictable and safe.\n\n"
             "**Vision.** A world where unplanned downtime is solved for mid-market manufacturers.\n")
    s.append(bullets(["Customer obsession", "Integrity", "Craft", "Ownership",
                      "Inclusion", "Sustainability"]) + "\n")
    s.append("## 3. Leadership Team\n")
    for e in D.EMPLOYEES[:11]:
        s.append(f"### {e.name} \u2014 {e.designation}\n")
        s.append(f"{e.name} leads the {e.dept} function and reports to {e.manager}. "
                 f"Based in {e.location}, joined on {e.doj}, at level {e.level}.\n")
        s.append(bullets([
            f"Function: {e.dept}",
            f"Team size: {len([x for x in D.EMPLOYEES if x.dept == e.dept])}",
            f"Work email: {e.email}",
            "Focus: strategy, delivery oversight and people development.",
        ]) + "\n")
    s.append("## 4. Organisation Structure\n")
    s.append("### 4.1 Headcount by Department\n")
    s.append(table(["Department", "Headcount"], D.dept_headcount().items()) + "\n")
    s.append("### 4.2 Headcount by Level\n")
    lvl: dict[str, int] = {}
    for e in D.EMPLOYEES:
        lvl[e.level] = lvl.get(e.level, 0) + 1
    s.append(table(["Level", "Meaning", "Headcount"],
                   [(k, D.ROLE_BY_LEVEL[k], lvl.get(k, 0))
                    for k in ["L1", "L2", "L3", "L4", "L5", "L6", "L7"]]) + "\n")
    s.append("### 4.3 Department Rosters\n")
    for dept in D.dept_headcount():
        members = [e for e in D.EMPLOYEES if e.dept == dept]
        s.append(f"#### {dept} ({len(members)} members)\n")
        s.append(table(["Emp ID", "Name", "Designation", "Level", "Location", "Manager"],
                       [(m.emp_id, m.name, m.designation, m.level, m.location, m.manager)
                        for m in members]) + "\n")
    s.append("## 5. Complete Employee Roster\n")
    for start in range(0, len(D.EMPLOYEES), 40):
        chunk = D.EMPLOYEES[start:start + 40]
        s.append(f"### 5.{start // 40 + 1} Employees {chunk[0].emp_id} to {chunk[-1].emp_id}\n")
        s.append(table(["Emp ID", "Name", "Department", "Level", "Location", "Date of Joining"],
                       [(e.emp_id, e.name, e.dept, e.level, e.location, e.doj) for e in chunk]) + "\n")
    s.append("## 6. Office Directory\n")
    for name, addr, head in D.OFFICES:
        s.append(f"### {name}\n")
        s.append(bullets([f"Address: {addr}", f"Headcount: {head}",
                          "Reception hours: 09:00 to 18:30, Monday to Friday",
                          "Access: badge-controlled; visitors sign in at reception",
                          "Emergency assembly point: main parking forecourt"]) + "\n")
    s.append("## 7. Product Catalogue\n")
    for name, desc in D.PRODUCTS:
        s.append(f"### {name}\n{desc}\n")
        s.append(bullets(["Primary users: plant managers and maintenance engineers",
                          "Deployment: cloud or on-premise edge gateway",
                          "Support tier: Business or Enterprise",
                          "Release cadence: monthly minor, quarterly major"]) + "\n")
    s.append("## 8. Company Timeline\n")
    s.append(table(["Year", "Milestone"], [
        ("2016", "Aurora Dynamics incorporated in Pune with 4 founders."),
        ("2017", "First AuroraSense Core pilot at a textile plant in Coimbatore."),
        ("2018", "Series A funding; Bengaluru office opened."),
        ("2019", "AuroraSense Predict launched; 10th enterprise customer."),
        ("2020", "Remote-first transition; ISO 27001 readiness programme."),
        ("2021", "AuroraSense Vision launched."),
        ("2022", "SOC 2 Type I achieved; first international customer."),
        ("2023", "Headcount crosses 100; AuroraSense Edge released."),
        ("2024", "SOC 2 Type II achieved; 50th enterprise customer."),
        ("2025", "AuroraSense Cloud multi-tenant control plane launched."),
        ("2026", "Handbook revamped; DPDP compliance programme."),
    ]) + "\n")
    s.append("## 9. Company KPIs\n")
    s.append(table(["Year", "Customers", "Revenue", "Gross retention", "Attrition"],
                   [(y, f"{40 + (y - 2022) * 18}", money((12 + (y - 2022) * 9) * 10000000),
                     f"{88 + (y - 2022)}%", f"{3.2 - (y - 2022) * 0.25:.1f}%")
                    for y in (2022, 2023, 2024, 2025, 2026)]) + "\n")
    s.append("## 10. Internal Policy Index\n")
    s.append(table(["Ref", "Document", "Owner"], [
        ("CORP-01", "Company Overview (this document)", "CEO"),
        ("HR-01", "Employee Handbook and HR Policy", "Head of People"),
        ("HR-02", "Leave and Attendance Policy", "Head of People"),
        ("HR-03", "Employee Directory", "Head of People"),
        ("FIN-01", "Payroll and Salary Structure", "CFO"),
        ("FIN-02", "Payments and Expense Reimbursement", "CFO"),
        ("SEC-01", "IT and Information Security Policy", "Head of Information Security"),
        ("HR-04", "Benefits, Insurance and Gratuity", "Head of People"),
        ("LEG-01", "Code of Conduct", "CEO"),
    ]) + "\n")
    s.append("## 11. Glossary of Terms\n")
    s.append(table(["Term", "Definition"], D.GLOSSARY) + "\n")
    s.append("## 12. Frequently Asked Questions\n")
    s.append(faq_block([
        ("Where is the head office?", "Level 7, Sunrise Business Park, Baner, Pune 411045."),
        ("Who is the CEO?", "Meera Raghavan is the Chief Executive Officer and co-founder."),
        ("Which department is largest?", "Engineering is the largest department by headcount."),
        ("What does the company sell?", "The AuroraSense platform: Core, Vision, Predict, Flow, Edge and Cloud."),
        ("Is Aurora Dynamics listed?", "No. It is a private, unlisted company."),
        ("How do I find a colleague's email?", "Use the employee directory."),
        ("Who owns security policy?", "The Head of Information Security."),
        ("What is the fiscal year?", "1 April to 31 March."),
    ], repeat=5))
    s.append("## 13. Document Control\n")
    s.append(table(["Version", "Date", "Author", "Change"], [
        ("1.0", "2024-04-01", "Head of People", "Initial issue"),
        ("2.0", "2025-04-01", "Head of People", "Annual review"),
        ("3.0", "2026-04-01", "Head of People", "DPDP alignment"),
    ]) + "\n")
    s.append(f"*{D.FICTION}*\n")
    return "\n".join(s)


# --------------------------------------------------------------- doc 05
def doc_payments() -> str:
    s = ["# Aurora Dynamics \u2014 Payments and Expense Reimbursement Policy\n", BANNER + "\n"]
    s.append("## 1. Vendor Payments\n")
    s.append(bullets([
        "Standard vendor terms are Net 30 from invoice date.",
        "Critical vendors may be paid on Net 15 with CFO approval.",
        "All invoices must reference a valid Purchase Order.",
        "Payment runs happen twice a month, on the 10th and 25th.",
        "Foreign payments are made in USD by wire transfer.",
    ]) + "\n")
    s.append("## 2. Invoice Approval Limits\n")
    s.append(table(["Amount", "Approver"], [
        ("Up to 25,000", "Reporting manager"),
        ("25,001 to 2,00,000", "Department head"),
        ("2,00,001 to 10,00,000", "Chief Financial Officer"),
        ("Above 10,00,000", "CEO and CFO (dual approval)"),
    ]) + "\n")
    s.append("## 3. Reimbursement Limits\n")
    s.append(table(["Category", "Limit"], [
        ("Local travel (cab/auto)", "1,500 per day"),
        ("Inter-city travel", "Actuals, economy class"),
        ("Hotel (Tier-1)", "4,000 per night"),
        ("Hotel (other)", "2,500 per night"),
        ("Client meals", "1,000 per person"),
        ("Mobile and internet", "1,500 per month"),
        ("Home-office setup", "20,000 one-time"),
    ]) + "\n")
    s.append("## 4. Travel Advance and Corporate Cards\n")
    s.append(bullets([
        "Travel advances of up to 25,000 may be requested.",
        "Advances must be settled within 15 days of return.",
        "Corporate cards are issued to L4 and above with a 1,50,000 monthly limit.",
        "Personal use of a corporate card is prohibited.",
    ]) + "\n")
    s.append("## 5. Vendor Master Register\n")
    s.append(table(["Vendor ID", "Vendor", "Category", "Terms", "GSTIN", "Owner", "Annual spend"],
                   [(v["vendor_id"], v["name"], v["category"], v["terms"], v["gst"], v["owner"],
                     money(v["annual_spend"])) for v in D.VENDORS]) + "\n")
    s.append("## 6. Vendor Payment Schedule\n")
    sched = []
    for i, v in enumerate(D.VENDORS):
        sched.append((v["vendor_id"], v["name"], f"2026-{1 + i % 12:02d}-{10 if i % 2 else 25:02d}",
                      money(v["annual_spend"] / 24), "Scheduled" if i % 3 else "Awaiting PO"))
    s.append(table(["Vendor ID", "Vendor", "Payment date", "Amount", "Status"], sched) + "\n")
    s.append("## 7. Expense Claim Register\n")
    cats = ["Local travel", "Hotel", "Client meals", "Mobile", "Home-office", "Training"]
    claims = []
    for i, e in enumerate(D.EMPLOYEES):
        claims.append((f"EXP-{9000 + i}", e.emp_id, e.name, cats[i % len(cats)],
                       money(500 + (i * 137) % 18000), "Approved" if i % 4 else "Pending"))
    s.append(table(["Claim ID", "Emp ID", "Name", "Category", "Amount", "Status"], claims) + "\n")
    s.append("## 8. Invoice Processing Register\n")
    inv = []
    for i, v in enumerate(D.VENDORS):
        inv.append((f"INV-{7000 + i}", v["vendor_id"], v["name"],
                    f"PO-{5000 + i}", money((v["annual_spend"] / 24)),
                    "Matched" if i % 5 else "Exception"))
    s.append(table(["Invoice", "Vendor ID", "Vendor", "PO", "Amount", "Three-way match"], inv) + "\n")
    s.append("## 9. Controls Over Payments\n")
    s.append(numbered([
        "Verify the PO and goods-receipt before payment.",
        "Match the invoice to the PO and receipt (three-way match).",
        "Confirm the vendor bank details against the master record.",
        "Route for approval per the limits table.",
        "Execute payment in the twice-monthly run.",
        "Retain records for eight years.",
    ]) + "\n")
    s.append("## 10. Forms\n")
    for name, fields in [
        ("Expense Claim", ["Employee ID", "Category", "Amount", "Receipt attached", "Manager approval"]),
        ("Vendor Onboarding", ["Vendor name", "GSTIN", "Bank details", "Category", "Owner"]),
        ("Travel Advance", ["Employee ID", "Trip purpose", "Advance amount", "Return date", "Approval"]),
        ("Corporate Card Request", ["Employee ID", "Level", "Limit requested", "Approver"]),
    ]:
        s.append(f"### {name}\n")
        s.append(table(["Field", "Entry"], [(f, "________________") for f in fields]) + "\n")
    s.append("## 11. Frequently Asked Questions\n")
    s.append(faq_block([
        ("What are standard payment terms?", "Net 30 from invoice date."),
        ("When are payment runs?", "Twice a month, on the 10th and 25th."),
        ("Who approves a 3,00,000 invoice?", "The Chief Financial Officer."),
        ("How long do I have to claim an expense?", "Thirty days from the expense date."),
        ("Is corporate-card personal use allowed?", "No; misuse is a disciplinary offence."),
        ("What is the hotel limit?", "4,000 per night in Tier-1 cities."),
    ], repeat=5))
    s.append(f"*{D.FICTION}*\n")
    return "\n".join(s)


# --------------------------------------------------------------- doc 06
SEC_SECTIONS = [
    ("Account and Password Policy",
     "Passwords must be at least 14 characters long, must not be reused across systems, "
     "and must be rotated every 180 days. A corporate password manager is mandatory.",
     ["Minimum length of 14 characters", "No reuse across company or personal accounts",
      "Rotation every 180 days", "Password manager use is mandatory"]),
    ("Multi-Factor Authentication",
     "MFA is mandatory for all company accounts including email, VPN, code repositories "
     "and cloud consoles. Authenticator apps or hardware keys are preferred over SMS.",
     ["MFA on all company accounts", "Hardware key for admins",
      "Lost device reported within 24 hours", "SMS avoided where possible"]),
    ("Device and Endpoint Security",
     "All laptops must be full-disk encrypted, run approved EDR software, and lock "
     "automatically after five minutes of inactivity.",
     ["Full-disk encryption", "EDR installed and current", "MDM enrolment for personal devices",
      "Five-minute auto-lock", "USB mass-storage blocked by default"]),
    ("Network and VPN",
     "Company systems must be accessed over the corporate VPN when outside an office. "
     "Public Wi-Fi must never be used without the VPN.",
     ["VPN for off-site access", "No public Wi-Fi without VPN", "Guest network isolated",
      "No personal routers on the corporate network"]),
    ("Data Classification",
     "Data is classified as Public, Internal, Confidential or Restricted. Employee salary, "
     "payroll and HR records are Confidential and restricted to People and Finance teams.",
     ["Public: marketing material", "Internal: policies and notices",
      "Confidential: employee and contract data", "Restricted: customer data and credentials"]),
    ("Email and Phishing",
     "Suspicious email must be reported to the security team and never clicked. Quarterly "
     "simulated phishing tests measure awareness.",
     ["Report suspicious mail", "Do not click unknown links", "Quarterly phishing simulations",
      "No opening unknown attachments"]),
    ("Incident Reporting",
     "Any suspected incident must be reported within one hour. Confirmed breaches are "
     "escalated to the Head of Information Security and CEO within four hours.",
     ["Report within one hour", "No self-investigation", "Escalate breach within four hours",
      "Notify customers per contract"]),
    ("Access Reviews and Offboarding",
     "Access rights are reviewed every six months. On exit, all accounts are disabled "
     "within four hours of the last working day.",
     ["Half-yearly access review", "Accounts disabled within four hours",
      "Devices returned on or before last day", "Least-privilege enforced"]),
]


def doc_security() -> str:
    s = ["# Aurora Dynamics \u2014 IT and Information Security Policy\n", BANNER + "\n"]
    s.append("## 1. Purpose and Scope\n")
    s.append(
        "This policy defines the security rules that protect Aurora Dynamics systems and\n"
        "customer data. It applies to all employees, contractors and interns, on all\n"
        "company and personal devices used for work.\n"
    )
    s.append("## 2. Policy Sections\n")
    for i, (name, body, points) in enumerate(SEC_SECTIONS, 1):
        s.append(f"### 2.{i} {name}\n")
        s.append(body + "\n")
        s.append(bullets(points) + "\n")
    s.append("## 3. System Inventory\n")
    s.append(table(["System ID", "System", "Domain", "Owner", "Classification", "MFA", "SSO", "Review"],
                   [(x["sys_id"], x["name"], x["domain"], x["owner"], x["classification"],
                     x["mfa"], x["sso"], x["review"]) for x in D.SYSTEMS]) + "\n")
    s.append("## 4. Access Control Matrix\n")
    s.append(
        "The matrix below records the default access level granted to each role for every\n"
        "system. Exceptions require the system owner's approval.\n"
    )
    acc = []
    for x in D.SYSTEMS:
        for role in D.ACCESS_ROLES:
            level = D.ACCESS_LEVELS[(int(x["sys_id"].split("-")[1]) + D.ACCESS_ROLES.index(role)) % len(D.ACCESS_LEVELS)]
            acc.append((x["sys_id"], x["name"], role, level))
    s.append(table(["System ID", "System", "Role", "Access level"], acc) + "\n")
    s.append("## 5. Control Catalogue\n")
    for dom in D.CONTROL_DOMAINS:
        rows = [(c["control_id"], c["statement"], c["frequency"], c["owner"], c["evidence"])
                for c in D.CONTROLS if c["domain"] == dom]
        if not rows:
            continue
        s.append(f"### 5.{D.CONTROL_DOMAINS.index(dom) + 1} {dom}\n")
        s.append(table(["Control ID", "Control statement", "Frequency", "Owner", "Evidence"],
                       rows) + "\n")
    s.append("## 6. Security Incident Register\n")
    inc = []
    for i in range(84):
        inc.append((f"INC-{2000 + i}", f"2026-{(i % 12) + 1:02d}-{(i % 27) + 1:02d}",
                    ["Phishing", "Malware", "Lost device", "Misconfiguration", "Brute force",
                     "Data exposure"][i % 6],
                    ["Low", "Medium", "High"][i % 3],
                    ["Closed", "Under investigation", "Contained"][i % 3],
                    f"{1 + i % 40} h"))
    s.append(table(["Incident", "Date", "Category", "Severity", "Status", "Time to resolve"], inc) + "\n")
    s.append("## 7. Training Compliance\n")
    tc = []
    for e in D.EMPLOYEES:
        for _tid, tname, freq, owner, mins in D.TRAINING_CATALOG:
            tc.append((e.emp_id, e.name, tname, freq, f"{mins} min",
                       "Completed" if tname in e.trainings else "Pending"))
    s.append(table(["Emp ID", "Name", "Training", "Frequency", "Duration", "Status"], tc) + "\n")
    s.append("## 8. Forms\n")
    for name, fields in [
        ("Incident Report", ["Date", "Category", "Systems affected", "Severity", "Description"]),
        ("Access Request", ["Employee ID", "System", "Role", "Justification", "Approver"]),
        ("Exception Request", ["Policy clause", "Reason", "Duration", "Risk accepted by"]),
    ]:
        s.append(f"### {name}\n")
        s.append(table(["Field", "Entry"], [(f, "________________") for f in fields]) + "\n")
    s.append("## 9. Frequently Asked Questions\n")
    s.append(faq_block([
        ("Is MFA mandatory?", "Yes, for every company account."),
        ("What is the minimum password length?", "Fourteen characters."),
        ("How fast must I report an incident?", "Within one hour of discovery."),
        ("Can I use a USB drive?", "USB mass storage is blocked by default and needs approval."),
        ("Who owns the security policy?", "The Head of Information Security."),
        ("Is salary data confidential?", "Yes; it is classified Confidential with need-to-know access."),
        ("Are security logs retained?", "Yes, for 90 days."),
    ], repeat=4))
    s.append(f"*{D.FICTION}*\n")
    return "\n".join(s)


# --------------------------------------------------------------- doc 07
def doc_benefits() -> str:
    s = ["# Aurora Dynamics \u2014 Benefits, Insurance and Gratuity\n", BANNER + "\n"]
    s.append("## 1. Group Health Insurance\n")
    s.append(bullets([
        "Base cover of 5,00,000 per employee per year.",
        "Optional top-up up to 10,00,000 at employer cost for L4 and above.",
        "Dependents covered: spouse, up to two children and dependent parents.",
        "Pre-existing conditions covered after a 24-month waiting period.",
        "Cashless at network hospitals; reimbursement otherwise.",
    ]) + "\n")
    s.append("## 2. Life and Accident Cover\n")
    s.append(table(["Cover", "Value", "Notes"], [
        ("Group term life", "3x annual CTC", "Automatic from date of joining"),
        ("Personal accident", "10,00,000", "24x7, on and off duty"),
        ("Critical illness (optional)", "5,00,000", "Employee-funded"),
    ]) + "\n")
    s.append("## 3. Provident Fund and Gratuity\n")
    s.append(bullets([
        "Both employee and employer contribute 12 percent of basic to the EPF.",
        "Gratuity is payable after five years of continuous service.",
        "Gratuity = (last drawn basic) x 15 / 26 x years of service.",
        "PF can be transferred using the UAN.",
    ]) + "\n")
    s.append("## 4. Wellness and Development\n")
    s.append(table(["Benefit", "Value"], [
        ("Annual wellness allowance", "15,000"),
        ("Mental-health counselling", "6 free sessions per year"),
        ("Health check-up", "5,000 reimbursable"),
        ("Learning and development budget", "40,000 per year"),
        ("Relocation support", "Up to 75,000 for out-of-city hires"),
    ]) + "\n")
    s.append("## 5. Insurer and Provider Directory\n")
    s.append(table(["Provider", "Type", "Contact", "Policy number"], [
        ("AuroraSafe Health", "Group health", "1800-000-1111", "ASH-2026-4410"),
        ("SecureLife", "Group term life", "1800-000-2222", "SL-2026-9081"),
        ("ShieldAssure", "Personal accident", "1800-000-3333", "SA-2026-1123"),
        ("MindCare", "Counselling EAP", "1800-000-4444", "MC-2026-7702"),
        ("FitPlus", "Wellness programmes", "1800-000-5555", "FP-2026-3301"),
    ]) + "\n")
    s.append("## 6. Insurance Enrolment Register\n")
    enr = []
    for e in D.EMPLOYEES:
        members = 1 + (int(e.emp_id.split('-')[1]) % 3)
        enr.append((e.emp_id, e.name, e.dept, f"{members}", money(500000),
                    "Top-up" if e.level in ("L4", "L5", "L6", "L7") else "Base",
                    "Enrolled"))
    s.append(table(["Emp ID", "Name", "Department", "Covered members", "Base cover",
                    "Tier", "Status"], enr) + "\n")
    s.append("## 7. Gratuity Computation Register\n")
    gr = []
    for e in D.EMPLOYEES:
        years = max(0, CURRENT_YEAR - int(e.doj[:4]))
        payable = e.basic * 15 / 26 * years
        gr.append((e.emp_id, e.name, e.doj, years,
                   "Eligible" if years >= 5 else "Not yet eligible", money(payable)))
    s.append(table(["Emp ID", "Name", "Date of joining", "Years of service",
                    "Gratuity eligibility", "Indicative gratuity"], gr) + "\n")
    s.append("## 8. Claim Procedures\n")
    s.append(numbered([
        "For health claims, contact the insurer helpdesk; HR provides the policy number.",
        "For cashless treatment, use a network hospital and show the e-card.",
        "For reimbursement, submit bills within 30 days of discharge.",
        "For accident claims, notify HR within 7 days.",
        "For wellness and L&D, submit through the finance portal.",
        "Track claim status with the provider reference number.",
    ]) + "\n")
    s.append("## 9. Forms\n")
    for name, fields in [
        ("Health Claim", ["Employee ID", "Hospital", "Admission date", "Amount", "Bills attached"]),
        ("Wellness Reimbursement", ["Employee ID", "Category", "Amount", "Receipt", "Approval"]),
        ("L&D Reimbursement", ["Employee ID", "Course", "Cost", "Completion proof", "Approval"]),
        ("Dependent Addition", ["Employee ID", "Dependent name", "Relationship", "Documents"]),
    ]:
        s.append(f"### {name}\n")
        s.append(table(["Field", "Entry"], [(f, "________________") for f in fields]) + "\n")
    s.append("## 10. Frequently Asked Questions\n")
    s.append(faq_block([
        ("What is the base health cover?", "5,00,000 per employee per year."),
        ("Are parents covered?", "Yes, dependent parents are covered."),
        ("When is gratuity paid?", "After five years of continuous service, at exit."),
        ("What is the PF contribution?", "Twelve percent of basic, matched by the employer."),
        ("How many counselling sessions are free?", "Six free sessions per year."),
        ("What is the L&D budget?", "40,000 per employee per year."),
    ], repeat=5))
    s.append(f"*{D.FICTION}*\n")
    return "\n".join(s)


# --------------------------------------------------------------- doc 08
CONDUCT_SECTIONS = [
    ("Anti-Harassment and Non-Discrimination",
     "Discrimination on the basis of gender, religion, caste, age, disability or sexual "
     "orientation is prohibited. Harassment is a ground for immediate disciplinary action.",
     ["Zero tolerance for harassment", "Internal Committee for complaints",
      "Confidential handling", "No retaliation"]),
    ("Conflicts of Interest",
     "Employees must disclose any outside interest that could conflict with their role. "
     "Board roles at competitors require CEO approval.",
     ["Disclose outside interests", "CEO approval for competitor boards",
      "No family in hiring decisions", "Annual conflict declaration"]),
    ("Gifts and Hospitality",
     "Gifts up to 2,000 may be accepted. Higher-value gifts must be declared and are "
     "usually donated. Cash and gift cards may never be accepted.",
     ["Gift limit of 2,000", "Declare higher-value gifts", "No cash or gift cards",
      "No bribes or facilitation payments"]),
    ("Confidentiality and Intellectual Property",
     "Company and customer information is confidential and must not be shared externally. "
     "All work created during employment belongs to the company.",
     ["Protect confidential data", "IP belongs to the company",
      "NDA required at joining", "Obligations survive exit"]),
    ("Moonlighting",
     "Full-time employees may not take paid work from a competing company. Part-time "
     "teaching, writing or open source requires disclosure.",
     ["No competing paid work", "Disclose permitted side work",
      "No use of company time or assets"]),
    ("Data Privacy",
     "Customer and employee personal data must be handled per the privacy policy and "
     "must never be copied to personal storage.",
     ["Follow data classification", "No personal-cloud copies",
      "Report breaches immediately"]),
    ("Use of Company Assets",
     "Company assets are for business use and must be returned on exit in working "
     "condition.",
     ["Business use only", "Return assets on exit", "Report loss within 24 hours"]),
    ("Social Media",
     "Employees must not speak for the company without authorization and must not post "
     "confidential information online.",
     ["No unauthorized statements", "No confidential posts", "Be respectful online"]),
]

CASE_STUDIES = [
    ("A vendor offers a Diwali gift worth 8,000 to a procurement manager.",
     "The manager declines politely and declares the offer to compliance. The gift is not accepted."),
    ("An employee receives an external part-time teaching offer.",
     "The employee discloses it to the manager; it is approved as it does not conflict."),
    ("A colleague shares a customer database export over personal email.",
     "This is a data breach; it must be reported immediately and the recipient asked to delete it."),
    ("An employee is asked to approve a payment to a relative's firm.",
     "The employee declares the conflict and recuses from the decision."),
    ("A recruiter faces pressure to hire a manager's friend without interviews.",
     "Hiring decisions must follow the structured process; the pressure is escalated to HR."),
    ("An employee notices a colleague copying source code to a USB drive.",
     "Report to security immediately; do not confront; USB use is blocked by policy."),
    ("A sales lead is offered a personal discount to close a deal.",
     "Personal inducements are prohibited; the deal must proceed on standard terms."),
    ("An employee posts a photo of a confidential dashboard on social media.",
     "The post must be removed and the incident reported; it is a confidentiality breach."),
    ("A manager asks a report to work on a competitor's paid project.",
     "This is prohibited moonlighting; the report should decline and escalate."),
    ("An employee finds a wallet with cash in the office.",
     "Hand it to security or HR and log it in the lost-and-found register."),
]


def doc_conduct() -> str:
    s = ["# Aurora Dynamics \u2014 Code of Conduct\n", BANNER + "\n"]
    s.append("## 1. Our Principles\n")
    s.append("Every employee must act with integrity, respect and professionalism. This code\n"
             "applies to all employees, interns and contractors.\n")
    s.append("## 2. Conduct Standards\n")
    for i, (name, body, points) in enumerate(CONDUCT_SECTIONS, 1):
        s.append(f"### 2.{i} {name}\n{body}\n")
        s.append(bullets(points) + "\n")
    s.append("## 3. Case Studies\n")
    for i, (scenario, action) in enumerate(CASE_STUDIES, 1):
        s.append(f"### 3.{i} Scenario\n")
        s.append(bullets([f"Situation: {scenario}", f"Expected action: {action}"]) + "\n")
    s.append("## 4. Scenario-Based Questions and Answers\n")
    qa = []
    for i in range(64):
        sc, ac = CASE_STUDIES[i % len(CASE_STUDIES)]
        qa.append((f"Q{i + 1}. What should I do if: {sc}", ac))
    for q, a in qa:
        s.append(f"**{q}**  \n**A:** {a}\n")
    s.append("## 5. Gift and Hospitality Register\n")
    gifts = []
    for i in range(48):
        gifts.append((f"GIFT-{100 + i}", D.EMPLOYEES[i % len(D.EMPLOYEES)].name,
                      f"{500 + (i * 250) % 12000}", "Declared" if i % 2 else "Donated"))
    s.append(table(["Reference", "Employee", "Value", "Outcome"], gifts) + "\n")
    s.append("## 6. Conflict-of-Interest Declarations\n")
    coi = []
    for i, e in enumerate(D.EMPLOYEES):
        coi.append((e.emp_id, e.name, "None" if i % 3 else "Disclosed",
                    "2026-05-01" if i % 2 else "Pending"))
    s.append(table(["Emp ID", "Name", "Declaration", "Date"], coi) + "\n")
    s.append("## 7. Attestation Register\n")
    att = []
    for i, e in enumerate(D.EMPLOYEES):
        att.append((e.emp_id, e.name, e.dept,
                    "2026-05-01" if i % 3 else "Pending",
                    "Signed" if i % 4 else "Pending"))
    s.append(table(["Emp ID", "Name", "Department", "Attestation date", "Status"], att) + "\n")
    s.append("## 8. Forms\n")
    for name, fields in [
        ("Gift Declaration", ["Employee ID", "Giver", "Value", "Description", "Action"]),
        ("Conflict Declaration", ["Employee ID", "Nature of interest", "Mitigation", "Approver"]),
        ("Whistleblower Report", ["Reporter (optional)", "Category", "Description", "Evidence"]),
    ]:
        s.append(f"### {name}\n")
        s.append(table(["Field", "Entry"], [(f, "________________") for f in fields]) + "\n")
    s.append("## 9. Disciplinary Process\n")
    s.append(numbered([
        "Document the alleged breach with evidence.",
        "Issue a show-cause notice and allow a written reply.",
        "Hold a fair hearing with HR present.",
        "Decide the outcome proportionate to severity.",
        "Communicate the decision in writing.",
        "Allow one appeal to the CEO within 14 days.",
    ]) + "\n")
    s.append("## 10. Frequently Asked Questions\n")
    s.append(faq_block([
        ("What is the gift limit?", "2,000; higher-value gifts must be declared."),
        ("Can I take a second job?", "Only if it does not compete and is disclosed."),
        ("What is the NDA?", "A confidentiality agreement signed at joining."),
        ("How do I report a violation?", "Write to compliance@auroradynamics.example."),
        ("Is retaliation allowed?", "No; retaliation is itself a disciplinary offence."),
        ("Can I post about work online?", "Only non-confidential general content, never company statements."),
    ], repeat=5))
    s.append(f"*{D.FICTION}*\n")
    return "\n".join(s)


DOCS = {
    "00_company_overview.md": doc_overview,
    "01_employee_handbook_hr_policy.md": doc_hr,
    "02_leave_and_attendance_policy.md": doc_leave,
    "03_employee_directory.md": doc_directory,
    "04_payroll_and_salary_structure.md": doc_payroll,
    "05_payments_and_expense_reimbursement.md": doc_payments,
    "06_it_security_policy.md": doc_security,
    "07_benefits_insurance_and_gratuity.md": doc_benefits,
    "08_code_of_conduct.md": doc_conduct,
}


def main() -> None:
    from annexures import ANNEXURES

    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in DOCS.items():
        text = fn()
        extra = ANNEXURES.get(name)
        if extra:
            text = text + "\n\n" + extra()
        (OUT / name).write_text(text, encoding="utf-8", newline="\n")
        print(f"{name}: {len(text):,} chars")


if __name__ == "__main__":
    main()
