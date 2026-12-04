"""Deterministic fictional data model for Aurora Dynamics Pvt. Ltd.

Everything here is synthetic. A fixed RNG seed makes the generated registers
stable across runs, so the Markdown/PDF outputs are reproducible.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field

RNG = random.Random(20260408)

COMPANY = "Aurora Dynamics Pvt. Ltd."
FICTION = "This document is synthetic and generated for an Agentic RAG demo."

FIRST = [
    "Meera", "Arjun", "Kavita", "Farhan", "Sneha", "Rohit", "Divya", "Tanmay",
    "Ananya", "Vikram", "Neha", "Karthik", "Pooja", "Imran", "Riya", "Sameer",
    "Lakshmi", "Dev", "Aarav", "Isha", "Nikhil", "Priya", "Rahul", "Sanya",
    "Aditya", "Manish", "Shreya", "Varun", "Deepika", "Harsh", "Nandini",
    "Siddharth", "Kritika", "Gaurav", "Megha", "Vivek", "Ritu", "Anil",
    "Swati", "Rajesh", "Payal", "Yash", "Tara", "Mohit", "Bhavna", "Sandeep",
    "Aisha", "Kabir", "Nisha", "Amit", "Preeti", "Raghav", "Sonal", "Vishal",
    "Kavya", "Naveen", "Shalini", "Abhishek", "Pallavi", "Rakesh",
]
LAST = [
    "Raghavan", "Deshpande", "Nair", "Qureshi", "Kulkarni", "Sharma", "Menon",
    "Bhat", "Iyer", "Singh", "Gupta", "Reddy", "Joshi", "Khan", "Verma", "Rao",
    "Pillai", "Patel", "Mehta", "Chopra", "Krishnan", "Malhotra", "Das",
    "Chatterjee", "Banerjee", "Mukherjee", "Naidu", "Kaur", "Saxena", "Trivedi",
]

LOCATIONS = ["Pune", "Bengaluru", "Hyderabad", "Remote"]
BLOOD = ["A+", "B+", "O+", "AB+", "A-", "O-"]
BANKS = ["HDFC Bank", "ICICI Bank", "State Bank of India", "Axis Bank", "Kotak Mahindra Bank"]

DEPARTMENTS = {
    "Engineering": ("Engineering Manager", "L5"),
    "Data & AI": ("Data Science Manager", "L5"),
    "Product": ("Product Manager", "L4"),
    "Sales": ("Regional Sales Manager", "L4"),
    "Customer Success": ("Customer Success Lead", "L4"),
    "Finance": ("Finance Manager", "L4"),
    "People (HR)": ("HR Business Partner", "L4"),
    "IT & Security": ("Security Manager", "L5"),
    "Operations": ("Operations Manager", "L4"),
    "Quality": ("QA Manager", "L4"),
}

ROLE_BY_LEVEL = {
    "L1": "Trainee / Intern",
    "L2": "Associate",
    "L3": "Engineer / Executive",
    "L4": "Senior Specialist",
    "L5": "Lead / Manager",
    "L6": "Head of Function",
    "L7": "Executive (C-Suite)",
}

BAND = {
    "L1": (2.5, 4.0), "L2": (5.0, 9.0), "L3": (10.0, 16.0), "L4": (18.0, 28.0),
    "L5": (30.0, 45.0), "L6": (50.0, 75.0), "L7": (80.0, 120.0),
}


@dataclass
class Employee:
    emp_id: str
    name: str
    dept: str
    designation: str
    level: str
    manager: str
    location: str
    doj: str
    email: str
    phone: str
    dob: str
    gender: str
    blood: str
    emergency_name: str
    emergency_phone: str
    bank: str
    account: str
    ifsc: str
    pan: str
    uan: str
    ctc: float
    status: str = "Permanent"
    assets: list = field(default_factory=list)
    trainings: list = field(default_factory=list)
    appraisals: list = field(default_factory=list)
    leave: dict = field(default_factory=dict)

    @property
    def fixed(self) -> float:
        return round(self.ctc * 0.9, 2)

    @property
    def variable(self) -> float:
        return round(self.ctc * 0.1, 2)

    @property
    def basic(self) -> float:
        return round(self.ctc * 0.40, 2)

    @property
    def hra(self) -> float:
        return round(self.ctc * 0.20, 2)

    @property
    def special(self) -> float:
        return round(self.ctc * 0.30, 2)

    @property
    def employer_pf(self) -> float:
        return round(self.basic * 0.12, 2)

    @property
    def gratuity(self) -> float:
        return round(self.basic * 0.0481, 2)


def _email(name: str) -> str:
    return name.lower().replace(" ", ".") + "@auroradynamics.example"


def build_employees() -> list[Employee]:
    rng = random.Random(777)
    employees: list[Employee] = []

    # Fixed leadership
    leadership = [
        ("AD-1001", "Meera Raghavan", "Executive", "Chief Executive Officer", "L7", "-"),
        ("AD-1002", "Arjun Deshpande", "Engineering", "Chief Technology Officer", "L7", "Meera Raghavan"),
        ("AD-1003", "Kavita Nair", "Finance", "Chief Financial Officer", "L7", "Meera Raghavan"),
        ("AD-1004", "Farhan Qureshi", "People (HR)", "Head of People", "L6", "Meera Raghavan"),
        ("AD-1005", "Sneha Kulkarni", "IT & Security", "Head of Information Security", "L6", "Arjun Deshpande"),
        ("AD-1006", "Rohit Sharma", "Engineering", "Engineering Manager", "L5", "Arjun Deshpande"),
        ("AD-1007", "Divya Menon", "Data & AI", "Lead Data Scientist", "L5", "Arjun Deshpande"),
        ("AD-1008", "Tanmay Bhat", "Engineering", "Senior Backend Engineer", "L4", "Rohit Sharma"),
        ("AD-1009", "Ananya Iyer", "Engineering", "Senior Frontend Engineer", "L4", "Rohit Sharma"),
        ("AD-1010", "Vikram Singh", "Product", "Product Manager", "L4", "Arjun Deshpande"),
        ("AD-1011", "Neha Gupta", "Sales", "Regional Sales Manager", "L4", "Meera Raghavan"),
    ]
    fixed_ids = {e[0] for e in leadership}
    fixed_names = {e[1] for e in leadership}
    location_cycle = ["Pune", "Pune", "Bengaluru", "Pune", "Bengaluru", "Pune", "Remote"]

    for emp_id, name, dept, desig, level, mgr in leadership:
        employees.append(_make_employee(rng, emp_id, name, dept, desig, level, mgr, 0))

    used_names = set(fixed_names)
    n = 118
    level_mix = (["L2"] * 34) + (["L3"] * 40) + (["L4"] * 28) + (["L5"] * 10) + (["L1"] * 2)
    rng.shuffle(level_mix)
    seq = 1012
    idx = 0
    while len(employees) < n:
        while True:
            nm = f"{rng.choice(FIRST)} {rng.choice(LAST)}"
            if nm not in used_names:
                used_names.add(nm)
                break
        dept = list(DEPARTMENTS)[idx % len(DEPARTMENTS)]
        level = level_mix[idx % len(level_mix)]
        desig = ROLE_BY_LEVEL[level]
        mgr = rng.choice([e.name for e in employees if e.level in ("L4", "L5", "L6")
                          and e.dept in (dept, "Engineering", "Executive")] or [employees[1].name])
        loc = location_cycle[idx % len(location_cycle)]
        eid = f"AD-{seq}"
        seq += 1
        idx += 1
        employees.append(_make_employee(rng, eid, nm, dept, desig, level, mgr, idx))
    return employees


def _make_employee(rng, emp_id, name, dept, desig, level, mgr, idx) -> Employee:
    lo, hi = BAND[level]
    ctc = round(rng.uniform(lo, hi), 1) * 100000
    year = 2016 + (idx % 10)
    month = rng.randint(1, 12)
    day = rng.randint(1, 28)
    doj = f"{year:04d}-{month:02d}-{day:02d}"
    dob = f"{1985 + (idx % 16):04d}-{rng.randint(1,12):02d}-{rng.randint(1,28):02d}"
    acct = "".join(str(rng.randint(0, 9)) for _ in range(12))
    ifsc = f"HDFC000{rng.randint(1000, 9999)}"
    pan = f"ABCDE{rng.randint(1000, 9999)}F"
    uan = "".join(str(rng.randint(0, 9)) for _ in range(12))
    assets = [
        f"Laptop: Dell Latitude 5440 (AUR-LT-{1000 + idx:04d})",
        f"Monitor: Dell P2422H (AUR-MN-{2000 + idx:04d})",
        f"Headset: Jabra Evolve2 (AUR-HS-{3000 + idx:04d})",
    ]
    if level in ("L4", "L5", "L6", "L7"):
        assets.append(f"Mobile: iPhone 15 (AUR-MB-{4000 + idx:04d})")
    trainings = rng.sample(
        ["Security Awareness 101", "POSH Awareness", "Code of Conduct", "Data Privacy (DPDP)",
         "Anti-Phishing Drill 2026", "Fire Safety", "First Aid", "Agile Foundations",
         "Cloud Security Essentials", "Customer Empathy", "Manager Effectiveness"],
        k=rng.randint(3, 6),
    )
    appraisals = [
        {"year": y, "rating": rng.choice([3, 3, 4, 4, 4, 5])} for y in (2023, 2024, 2025)
    ]
    leave = {
        "Casual": rng.randint(0, 12),
        "Sick": rng.randint(0, 8),
        "Earned": rng.randint(0, 30),
    }
    return Employee(
        emp_id=emp_id, name=name, dept=dept, designation=desig, level=level,
        manager=mgr, location=dpt_loc(idx), doj=doj, email=_email(name),
        phone=f"+91-9{rng.randint(100000000, 999999999)}",
        dob=dob, gender=rng.choice(["Female", "Male"]), blood=rng.choice(BLOOD),
        emergency_name=f"{rng.choice(FIRST)} {rng.choice(LAST)}",
        emergency_phone=f"+91-9{rng.randint(100000000, 999999999)}",
        bank=rng.choice(BANKS), account=acct, ifsc=ifsc, pan=pan, uan=uan, ctc=ctc,
        assets=assets, trainings=trainings, appraisals=appraisals, leave=leave,
    )


def dpt_loc(idx: int) -> str:
    return LOCATIONS[idx % len(LOCATIONS)]


EMPLOYEES = build_employees()
EMP_BY_ID = {e.emp_id: e for e in EMPLOYEES}

# ------------------------------------------------------------------ vendors
VENDOR_CATEGORIES = [
    "Cloud Infrastructure", "Office Supplies", "Travel", "Software Licences",
    "Recruitment", "Facilities", "Legal", "Audit", "Marketing", "Logistics",
]
VENDOR_PREFIX = ["Nova", "Blue", "Prime", "Vertex", "Zenith", "Orbit", "Delta", "Peak",
                 "Silver", "Iron", "Bright", "Swift", "Apex", "Core", "Fusion", "Lumen",
                 "Cobalt", "Solaris", "Quantum", "North"]
VENDOR_SUFFIX = ["Systems", "Solutions", "Enterprises", "Technologies", "Services",
                 "Industries", "Labs", "Networks", "Partners", "Traders", "Consulting"]


def build_vendors():
    rng = random.Random(4242)
    vendors = []
    for i in range(72):
        name = f"{rng.choice(VENDOR_PREFIX)} {rng.choice(VENDOR_SUFFIX)}"
        cat = rng.choice(VENDOR_CATEGORIES)
        terms = rng.choice(["Net 15", "Net 30", "Net 45", "Net 60"])
        gst = f"27ABCDE{rng.randint(1000,9999)}F1Z{rng.randint(1,9)}"
        vendors.append({
            "vendor_id": f"VEN-{3000+i}",
            "name": name,
            "category": cat,
            "terms": terms,
            "gst": gst,
            "owner": rng.choice([e.name for e in EMPLOYEES if e.level in ("L4", "L5", "L6")]),
            "annual_spend": rng.randint(200000, 12000000),
        })
    return vendors


VENDORS = build_vendors()

# ------------------------------------------------------------------ systems
SYSTEM_DOMAINS = ["Identity", "Core Banking", "Engineering", "Analytics", "HR",
                  "Finance", "Support", "Marketing", "Security", "Infrastructure"]
SYSTEM_NAMES = [
    "Okta SSO", "GitHub Enterprise", "Jenkins CI", "Jira", "Confluence", "Datadog",
    "Snowflake", "dbt Cloud", "Airflow", "Salesforce", "Zendesk", "NetSuite",
    "Gusto Payroll", "Workday", "Greenhouse", "Slack", "Zoom", "Google Workspace",
    "AWS Console", "Azure Portal", "Cloudflare", "Vault", "PagerDuty", "Grafana",
    "Prometheus", "Kubernetes Prod", "Kubernetes Staging", "Postgres Prod",
    "Redis Cache", "Kafka Cluster", "S3 Data Lake", "MLflow", "SageMaker",
    "Looker", "Tableau", "Figma", "Miro", "Notion", "DocuSign", "Concur Expenses",
    "Okta Verify", "Duo MFA", "CrowdStrike EDR", "Nessus Scanner", "Splunk SIEM",
    "Wiz CSPM", "Tenable", "Aqua Security", "Snyk", "GitHub Actions",
]
ACCESS_ROLES = ["Employee", "Manager", "Engineer", "Admin", "Auditor", "Contractor"]
ACCESS_LEVELS = ["None", "Read", "Write", "Admin"]


def build_systems():
    rng = random.Random(909)
    systems = []
    names = SYSTEM_NAMES[:]
    for i in range(68):
        name = names[i % len(names)]
        if i >= len(names):
            name = f"{name} #{1 + i - len(names)}"
        systems.append({
            "sys_id": f"SYS-{500+i}",
            "name": name,
            "domain": rng.choice(SYSTEM_DOMAINS),
            "owner": rng.choice([e.name for e in EMPLOYEES if e.dept in ("IT & Security", "Engineering")]),
            "classification": rng.choice(["Internal", "Confidential", "Restricted"]),
            "mfa": "Yes" if rng.random() > 0.12 else "No",
            "sso": "Yes" if rng.random() > 0.2 else "No",
            "review": rng.choice(["Quarterly", "Half-yearly", "Annual"]),
        })
    return systems


SYSTEMS = build_systems()

# ------------------------------------------------------------------ controls
CONTROL_DOMAINS = [
    "Access Control", "Asset Management", "Cryptography", "Physical Security",
    "Operations Security", "Communications Security", "Supplier Relations",
    "Incident Management", "Business Continuity", "Compliance", "Human Security",
    "Development Security", "Data Privacy", "Network Security", "Endpoint Security",
]
CONTROL_ACTIONS = [
    "shall be reviewed and approved by the system owner",
    "shall be enforced through automated policy controls",
    "shall be logged and retained for 90 days",
    "shall be tested at least once per audit cycle",
    "shall be documented in the control register",
    "shall be approved by the Head of Information Security",
    "shall be monitored continuously and alerted on deviation",
    "shall follow the principle of least privilege",
    "shall require multi-factor authentication",
    "shall be encrypted at rest and in transit",
]
CONTROL_FREQ = ["Continuous", "Daily", "Weekly", "Monthly", "Quarterly", "Annual"]


def build_controls():
    rng = random.Random(515)
    controls = []
    for i in range(144):
        dom = CONTROL_DOMAINS[i % len(CONTROL_DOMAINS)]
        action = CONTROL_ACTIONS[(i * 3) % len(CONTROL_ACTIONS)]
        controls.append({
            "control_id": f"CTRL-{dom[:3].upper()}-{i+1:03d}",
            "domain": dom,
            "statement": f"{dom} controls {action}.",
            "frequency": CONTROL_FREQ[i % len(CONTROL_FREQ)],
            "owner": rng.choice([e.name for e in EMPLOYEES if e.dept in ("IT & Security", "Finance", "People (HR)")]),
            "evidence": rng.choice(["Screenshot", "Log export", "Signed register", "Ticket trail", "Report"]),
        })
    return controls


CONTROLS = build_controls()

# ------------------------------------------------------------------ trainings
TRAINING_CATALOG = [
    ("TRN-001", "Security Awareness 101", "Annual", "IT & Security", 60),
    ("TRN-002", "POSH Awareness", "Annual", "People (HR)", 45),
    ("TRN-003", "Code of Conduct", "Annual", "People (HR)", 30),
    ("TRN-004", "Data Privacy (DPDP Act)", "Annual", "IT & Security", 50),
    ("TRN-005", "Anti-Phishing Drill", "Quarterly", "IT & Security", 20),
    ("TRN-006", "Fire Safety & Evacuation", "Annual", "Operations", 40),
    ("TRN-007", "First Aid Basics", "Biennial", "Operations", 90),
    ("TRN-008", "Cloud Security Essentials", "Annual", "Engineering", 120),
    ("TRN-009", "Secure Code Review", "Annual", "Engineering", 90),
    ("TRN-010", "Customer Empathy", "Annual", "Customer Success", 60),
    ("TRN-011", "Manager Effectiveness", "Annual", "People (HR)", 180),
    ("TRN-012", "Anti-Bribery & Corruption", "Annual", "Compliance", 40),
    ("TRN-013", "Insider Threat Awareness", "Annual", "IT & Security", 45),
    ("TRN-014", "Incident Response Tabletop", "Half-yearly", "IT & Security", 150),
    ("TRN-015", "Data Handling & Classification", "Annual", "IT & Security", 40),
]

# ------------------------------------------------------------------ assets
ASSET_TYPES = ["Laptop", "Monitor", "Headset", "Mobile", "Docking Station",
               "Keyboard", "Mouse", "Webcam", "Conference Device"]


def build_assets():
    rng = random.Random(321)
    assets = []
    n = 0
    for e in EMPLOYEES:
        for a in e.assets:
            n += 1
            kind = a.split(":")[0].strip()
            assets.append({
                "asset_id": f"AUR-{kind[:2].upper()}-{n:05d}",
                "type": kind,
                "assigned_to": e.name,
                "emp_id": e.emp_id,
                "purchase": f"20{rng.randint(21, 25)}-{rng.randint(1,12):02d}-{rng.randint(1,28):02d}",
                "warranty": rng.choice(["Active", "Expired", "Extended"]),
                "condition": rng.choice(["Good", "Good", "New", "Fair"]),
            })
    return assets


ASSETS = build_assets()

# ------------------------------------------------------------------ holidays
HOLIDAY_SET = [
    ("01-01", "New Year's Day"), ("01-26", "Republic Day"), ("03-14", "Holi"),
    ("05-01", "Maharashtra Day"), ("08-15", "Independence Day"),
    ("10-02", "Gandhi Jayanti"), ("10-20", "Dussehra"), ("11-08", "Diwali"),
    ("12-25", "Christmas"),
]
_WD = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def _weekday(y, m, d):
    import datetime
    return _WD[datetime.date(y, m, d).weekday()]


HOLIDAYS = {}
for year in (2024, 2025, 2026, 2027):
    rows = []
    for md, name in HOLIDAY_SET:
        mm, dd = md.split("-")
        weekday = _weekday(year, int(mm), int(dd))
        rows.append((f"{year}-{mm}-{dd}", name, weekday))
    HOLIDAYS[year] = rows


OFFICES = [
    ("Pune (HQ)", "Level 7, Sunrise Business Park, Baner, Pune 411045", 74),
    ("Bengaluru", "3rd Floor, Prestige Tech Park, Koramangala, Bengaluru 560034", 31),
    ("Remote pod", "Distributed across India", 13),
]

PRODUCTS = [
    ("AuroraSense Core", "Industrial IoT telemetry ingestion and machine-health monitoring."),
    ("AuroraSense Vision", "Computer-vision quality inspection for production lines."),
    ("AuroraSense Predict", "Predictive maintenance using vibration and thermal models."),
    ("AuroraSense Flow", "Supply-chain and throughput analytics for plant managers."),
    ("AuroraSense Edge", "On-premise edge gateway with offline buffering."),
    ("AuroraSense Cloud", "Multi-tenant SaaS control plane and dashboards."),
]

GLOSSARY = [
    ("CTC", "Cost to Company; total annual employer spend on an employee."),
    ("EL", "Earned / Privilege Leave."),
    ("POSH", "Prevention of Sexual Harassment (statutory framework)."),
    ("DPDP", "Digital Personal Data Protection Act, 2023."),
    ("EPF", "Employees' Provident Fund."),
    ("HRA", "House Rent Allowance."),
    ("IFSC", "Indian Financial System Code for bank branches."),
    ("MFA", "Multi-Factor Authentication."),
    ("RAG", "Retrieval-Augmented Generation."),
    ("SLA", "Service-Level Agreement."),
    ("TDS", "Tax Deducted at Source."),
    ("UAN", "Universal Account Number (EPF)."),
]


def dept_headcount() -> dict:
    out: dict[str, int] = {}
    for e in EMPLOYEES:
        out[e.dept] = out.get(e.dept, 0) + 1
    return dict(sorted(out.items(), key=lambda kv: -kv[1]))
