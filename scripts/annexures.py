"""Annexure generators that expand the Aurora Dynamics documents.

Each function returns extra Markdown appended to the corresponding document by
scripts/build_docs2.py. Content is synthetic and derived from company_data.
"""

from __future__ import annotations

import random

import company_data as D
from build_docs import bullets, money, numbered, table


def _rng(tag: str) -> random.Random:
    return random.Random(sum(ord(c) for c in tag))


# --------------------------------------------------------------- doc 00
def overview() -> str:
    s = ["# Annexures\n"]
    s.append("## Annexure A \u2014 Employee Master Data\n")
    s.append("Full master record for every employee in the document set.\n")
    s.append(table(["Emp ID", "Name", "Dept", "Level", "Location", "Manager", "Joined",
                    "Email", "Phone", "Blood", "Bank", "CTC"],
                   [(e.emp_id, e.name, e.dept, e.level, e.location, e.manager, e.doj,
                     e.email, e.phone, e.blood, e.bank, money(e.ctc)) for e in D.EMPLOYEES]) + "\n")

    s.append("## Annexure B \u2014 Department and Level Matrix\n")
    lvls = ["L1", "L2", "L3", "L4", "L5", "L6", "L7"]
    rows = []
    for dept in D.dept_headcount():
        counts = {l: len([e for e in D.EMPLOYEES if e.dept == dept and e.level == l]) for l in lvls}
        rows.append((dept, *[counts[l] for l in lvls], sum(counts.values())))
    s.append(table(["Department", *lvls, "Total"], rows) + "\n")

    s.append("## Annexure C \u2014 Reporting Lines\n")
    for e in D.EMPLOYEES:
        reports = [r for r in D.EMPLOYEES if r.manager == e.name]
        if reports:
            s.append(f"### {e.name} \u2014 {len(reports)} direct report(s)\n")
            s.append(table(["Emp ID", "Name", "Designation", "Level"],
                           [(r.emp_id, r.name, r.designation, r.level) for r in reports]) + "\n")

    s.append("## Annexure D \u2014 Asset Summary by Type\n")
    byt: dict[str, int] = {}
    for a in D.ASSETS:
        byt[a["type"]] = byt.get(a["type"], 0) + 1
    s.append(table(["Asset type", "Count"], sorted(byt.items(), key=lambda kv: -kv[1])) + "\n")
    s.append("## Annexure E \u2014 Asset Register (Full)\n")
    s.append(table(["Asset ID", "Type", "Assigned to", "Emp ID", "Purchased", "Warranty", "Condition"],
                   [(a["asset_id"], a["type"], a["assigned_to"], a["emp_id"], a["purchase"],
                     a["warranty"], a["condition"]) for a in D.ASSETS]) + "\n")

    s.append("## Annexure F \u2014 Service Catalogue and SLAs\n")
    services = []
    for i, (name, _d) in enumerate(D.PRODUCTS):
        services.append((f"SVC-{i+1}", name, "Business", "99.5%", "8x5", "4 hours", "P1"))
        services.append((f"SVC-{i+1}-E", name + " Enterprise", "Enterprise", "99.9%", "24x7",
                         "1 hour", "P1"))
    s.append(table(["Service ID", "Service", "Tier", "Uptime SLA", "Support window",
                    "Response", "Priority"], services) + "\n")

    s.append("## Annexure G \u2014 Risk Register\n")
    risk_cats = ["Operational", "Financial", "Security", "Compliance", "People",
                 "Technology", "Commercial", "Reputational"]
    risks = []
    for i in range(64):
        risks.append((f"RISK-{i+1:03d}", risk_cats[i % len(risk_cats)],
                      ["Low", "Medium", "High"][i % 3], ["Low", "Medium", "High"][(i * 2) % 3],
                      ["Mitigated", "Open", "Monitoring"][i % 3],
                      D.EMPLOYEES[i % len(D.EMPLOYEES)].name))
    s.append(table(["Risk ID", "Category", "Likelihood", "Impact", "Status", "Owner"], risks) + "\n")

    s.append("## Annexure H \u2014 Decision Log\n")
    dec = []
    for i in range(56):
        dec.append((f"DEC-{i+1:03d}", f"2026-{(i % 12) + 1:02d}-{(i % 27) + 1:02d}",
                    ["Adopt", "Defer", "Reject"][i % 3],
                    ["vendor renewal", "headcount plan", "product roadmap", "policy update",
                     "capital spend", "partnership", "pricing change"][i % 7],
                    D.EMPLOYEES[i % 11].name))
    s.append(table(["Ref", "Date", "Outcome", "Topic", "Decider"], dec) + "\n")

    s.append("## Annexure I \u2014 Meeting Cadence\n")
    s.append(table(["Meeting", "Frequency", "Owner", "Attendees"], [
        ("Leadership review", "Weekly", "CEO", "Founders and function heads"),
        ("All-hands", "Monthly", "CEO", "All employees"),
        ("Sprint planning", "Fortnightly", "Engineering Managers", "Engineering squads"),
        ("Sales pipeline review", "Weekly", "Regional Sales Manager", "Sales team"),
        ("Security review", "Monthly", "Head of Information Security", "IT and Security"),
        ("HR operations review", "Monthly", "Head of People", "HR team"),
        ("Finance close", "Monthly", "CFO", "Finance team"),
        ("Customer council", "Quarterly", "Customer Success", "Key customers"),
    ]) + "\n")

    s.append("## Annexure J \u2014 Vendor Summary\n")
    vend = {}
    for v in D.VENDORS:
        vend[v["category"]] = vend.get(v["category"], 0) + 1
    s.append(table(["Category", "Vendors"], sorted(vend.items(), key=lambda kv: -kv[1])) + "\n")

    s.append("## Annexure K \u2014 Extended Glossary and Acronyms\n")
    extra = [
        ("API", "Application Programming Interface."), ("CI/CD", "Continuous integration and delivery."),
        ("EPF", "Employees' Provident Fund."), ("ESOP", "Employee stock ownership plan."),
        ("FY", "Fiscal year."), ("GST", "Goods and Services Tax."),
        ("IoT", "Internet of Things."), ("ITGC", "IT general controls."),
        ("KPI", "Key performance indicator."), ("KRA", "Key result area."),
        ("LWD", "Last working day."), ("MTTR", "Mean time to resolve."),
        ("NDA", "Non-disclosure agreement."), ("OKR", "Objectives and key results."),
        ("PII", "Personally identifiable information."), ("PO", "Purchase order."),
        ("RACI", "Responsible, accountable, consulted, informed."), ("RFC", "Request for change."),
        ("ROC", "Registrar of Companies."), ("SSO", "Single sign-on."),
        ("UAT", "User acceptance testing."), ("VPN", "Virtual private network."),
    ]
    s.append(table(["Term", "Meaning"], D.GLOSSARY + extra) + "\n")

    rng = _rng("kpi")
    s.append("## Annexure L \u2014 Company Metrics by Month\n")
    mrows = []
    for y in (2024, 2025, 2026):
        for m in ["Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar"]:
            mrows.append((f"{y}-{m}", rng.randint(3, 12), rng.randint(0, 4),
                          f"{rng.randint(88, 97)}%", money(rng.randint(1500000, 9000000))))
    s.append(table(["Month", "New customers", "Churn", "Uptime", "Revenue"], mrows) + "\n")

    s.append("## Annexure M \u2014 Department Scorecards\n")
    for dept in D.dept_headcount():
        s.append(f"### {dept}\n")
        s.append(table(["Metric", "Q1", "Q2", "Q3", "Q4"],
                       [(met, *[rng.randint(60, 99) for _ in range(4)])
                        for met in ["Delivery", "Quality", "Engagement", "Cost efficiency"]]) + "\n")

    s.append("## Annexure N \u2014 Customer Reference List\n")
    industry = ["Automotive", "Textile", "Pharma", "FMCG", "Steel", "Electronics", "Cement", "Food"]
    cust = []
    for i in range(72):
        cust.append((f"CUST-{1000 + i}", f"Client {chr(65 + i % 26)}{i}",
                     industry[i % len(industry)], ["Active", "Renewal due", "Churned"][i % 3],
                     f"{rng.randint(500000, 12000000):,}"))
    s.append(table(["Customer ID", "Customer", "Industry", "Status", "ARR (INR)"], cust) + "\n")

    s.append("## Annexure O \u2014 Product Feature Matrix\n")
    feats = ["Telemetry", "Dashboards", "Alerts", "Predictive models", "Edge buffering",
             "Role-based access", "Audit logs", "SSO", "API access", "Data export"]
    frows = []
    for i, (pname, _d) in enumerate(D.PRODUCTS):
        frows.append((pname, *["Yes" if (i + j) % 3 else "No" for j in range(len(feats))]))
    s.append(table(["Product", *feats], frows) + "\n")

    s.append("## Annexure P \u2014 Seat Allocation\n")
    seat = []
    for i, e in enumerate(D.EMPLOYEES):
        seat.append((e.emp_id, e.name, e.location, f"F{(i % 8) + 1}",
                     f"Zone {chr(65 + i % 4)}", f"Seat-{100 + i}"))
    s.append(table(["Emp ID", "Name", "Location", "Floor", "Zone", "Seat"], seat) + "\n")

    s.append("## Annexure Q \u2014 Infrastructure and Capital Register\n")
    infra = []
    for i in range(64):
        infra.append((f"CAP-{400 + i}",
                      ["Server rack", "Network switch", "UPS", "Conference system",
                       "Access control panel", "CCTV node", "Edge gateway lab"][i % 7],
                      D.OFFICES[i % len(D.OFFICES)][0], money(50000 + (i * 37000) % 900000),
                      ["In use", "Under repair", "Retired"][i % 3]))
    s.append(table(["Asset", "Type", "Location", "Value", "Status"], infra) + "\n")

    s.append("## Annexure R \u2014 Customer Contact Book\n")
    cbook = []
    for i in range(72):
        cbook.append((f"CUST-{1000 + i}", f"Client {chr(65 + i % 26)}{i}",
                      f"contact{i}@client.example", f"+91-9{rng.randint(100000000, 999999999)}",
                      D.EMPLOYEES[i % len(D.EMPLOYEES)].name))
    s.append(table(["Customer ID", "Customer", "Email", "Phone", "Account owner"], cbook) + "\n")

    s.append("## Annexure S \u2014 Partner and Reseller Register\n")
    partners = []
    for i in range(48):
        partners.append((f"PART-{300 + i}", f"Partner {chr(65 + i % 26)}{i}",
                         ["Reseller", "Implementation", "OEM", "Referral"][i % 4],
                         D.OFFICES[i % len(D.OFFICES)][0],
                         ["Active", "Prospect", "Dormant"][i % 3]))
    s.append(table(["Partner ID", "Partner", "Type", "Region", "Status"], partners) + "\n")

    s.append("## Annexure T \u2014 Policy Acknowledgement Register\n")
    ack = []
    for i, e in enumerate(D.EMPLOYEES):
        ack.append((e.emp_id, e.name, e.dept, "2026-05-01" if i % 3 else "Pending",
                    "Acknowledged" if i % 4 else "Pending"))
    s.append(table(["Emp ID", "Name", "Department", "Date", "Status"], ack) + "\n")

    s.append("## Annexure U \u2014 Department Budget vs Actual\n")
    bud = []
    for dept in D.dept_headcount():
        members = [e for e in D.EMPLOYEES if e.dept == dept]
        planned = sum(m.ctc for m in members) / 12
        for m in ["Q1", "Q2", "Q3", "Q4"]:
            bud.append((dept, m, money(planned), money(planned * rng.uniform(0.9, 1.1))))
    s.append(table(["Department", "Quarter", "Planned", "Actual"], bud) + "\n")

    s.append("## Annexure V \u2014 Onboarding Cohort Register\n")
    coh = []
    for i, e in enumerate(D.EMPLOYEES):
        coh.append((e.emp_id, e.name, e.doj, e.dept, "Completed" if i % 3 else "In progress",
                    D.EMPLOYEES[i % 11].name))
    s.append(table(["Emp ID", "Name", "Joined", "Department", "Onboarding", "Buddy"], coh) + "\n")
    return "\n".join(s)


# --------------------------------------------------------------- doc 01
def hr() -> str:
    s = ["# Annexures\n"]
    s.append("## Annexure A \u2014 Policy Applicability Matrix\n")
    depts = list(D.dept_headcount())
    rows = []
    from build_docs import POLICIES
    for p in POLICIES:
        rows.append((p["code"], p["name"], *["Yes"] * len(depts)))
    s.append(table(["Code", "Policy", *depts], rows) + "\n")

    s.append("## Annexure B \u2014 Training Compliance Matrix (All Employees)\n")
    tc = []
    for e in D.EMPLOYEES:
        for _tid, tname, freq, owner, mins in D.TRAINING_CATALOG:
            tc.append((e.emp_id, e.name, tname, freq, f"{mins} min",
                       "Completed" if tname in e.trainings else "Pending"))
    s.append(table(["Emp ID", "Name", "Training", "Frequency", "Duration", "Status"], tc) + "\n")

    s.append("## Annexure C \u2014 Policy Attestation Register\n")
    att = []
    for i, e in enumerate(D.EMPLOYEES):
        att.append((e.emp_id, e.name, e.dept, "2026-05-01" if i % 3 else "Pending",
                    "Signed" if i % 4 else "Pending"))
    s.append(table(["Emp ID", "Name", "Department", "Attestation date", "Status"], att) + "\n")

    s.append("## Annexure D \u2014 HR Service Desk Log\n")
    rng = _rng("hrdesk")
    log = []
    for i in range(120):
        log.append((f"HR-{4000 + i}", D.EMPLOYEES[i % len(D.EMPLOYEES)].name,
                    ["Leave query", "Payslip", "Policy question", "Onboarding", "Offboarding",
                     "Insurance"][i % 6], ["Closed", "Open", "Escalated"][i % 3],
                    f"{rng.randint(1, 20)} h"))
    s.append(table(["Ticket", "Employee", "Category", "Status", "Turnaround"], log) + "\n")

    s.append("## Annexure E \u2014 HR Metrics by Month\n")
    metrics = []
    for m in ["Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar"]:
        metrics.append((m, rng.randint(1, 12), rng.randint(0, 4), f"{92 + rng.randint(0, 6)}%",
                        rng.randint(0, 25), rng.randint(0, 15)))
    s.append(table(["Month", "Hires", "Exits", "Retention", "Open roles", "Referrals"], metrics) + "\n")

    s.append("## Annexure F \u2014 Role Descriptions\n")
    rng2 = _rng("roles")
    for level in ["L1", "L2", "L3", "L4", "L5", "L6", "L7"]:
        s.append(f"### Level {level} \u2014 {D.ROLE_BY_LEVEL[level]}\n")
        s.append(bullets([
            f"Scope: {['task execution', 'guided delivery', 'independent delivery', 'component ownership', 'team ownership', 'function ownership', 'company ownership'][int(level[1])-1]}",
            "Typical experience: " + f"{int(level[1]) * 2} years",
            "Decision rights: " + ["none", "limited", "moderate", "significant", "senior", "executive", "board"][int(level[1])-1],
            "Reports: " + ("individual contributor" if int(level[1]) < 5 else "manages a team or function"),
            "Key skills: technical depth, communication, ownership.",
        ]) + "\n")
        s.append(table(["Competency", "Expectation"],
                       [(c, rng2.choice(["Developing", "Proficient", "Advanced", "Expert"]))
                        for c in ["Technical", "Communication", "Ownership", "Collaboration", "Impact"]]) + "\n")
    return "\n".join(s)


# --------------------------------------------------------------- doc 02
def leave() -> str:
    s = ["# Annexures\n"]
    s.append("## Annexure A \u2014 Monthly Leave Ledger (All Employees)\n")
    rng = _rng("ledger")
    rows = []
    for e in D.EMPLOYEES:
        for m in ["Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar"]:
            taken = rng.randint(0, 3)
            rows.append((e.emp_id, e.name, e.dept, m, taken,
                         rng.randint(0, 3), rng.randint(0, 4), "Approved" if taken < 3 else "LWP"))
    s.append(table(["Emp ID", "Name", "Department", "Month", "CL taken", "SL taken",
                    "EL taken", "Status"], rows) + "\n")

    s.append("## Annexure B \u2014 Holiday Calendars (2020 to 2030)\n")
    for year in range(2020, 2031):
        s.append(f"### {year}\n")
        rows = []
        for md, name in D.HOLIDAY_SET:
            mm, dd = md.split("-")
            rows.append((f"{year}-{mm}-{dd}", name, D._weekday(year, int(mm), int(dd))))
        s.append(table(["Date", "Holiday", "Weekday"], rows) + "\n")

    s.append("## Annexure C \u2014 Leave Application Register\n")
    rng3 = _rng("apps")
    apps = []
    for i in range(180):
        e = D.EMPLOYEES[i % len(D.EMPLOYEES)]
        apps.append((f"LV-{6000 + i}", e.emp_id, e.name,
                     ["Casual", "Sick", "Earned", "Comp-off"][i % 4],
                     f"2026-{(i % 12) + 1:02d}-{(i % 27) + 1:02d}",
                     rng3.randint(1, 5), ["Approved", "Pending", "Rejected"][i % 3]))
    s.append(table(["Ref", "Emp ID", "Name", "Type", "Date", "Days", "Status"], apps) + "\n")

    s.append("## Annexure D \u2014 Compensatory Off Register\n")
    co = []
    for i in range(90):
        e = D.EMPLOYEES[i % len(D.EMPLOYEES)]
        co.append((f"CO-{300 + i}", e.emp_id, e.name,
                   f"2026-{(i % 12) + 1:02d}-{(i % 27) + 1:02d}", rng3.randint(1, 2),
                   ["Used", "Available", "Expired"][i % 3]))
    s.append(table(["Ref", "Emp ID", "Name", "Date earned", "Days", "Status"], co) + "\n")

    s.append("## Annexure E \u2014 Leave Encashment Register\n")
    enc = []
    for e in D.EMPLOYEES:
        enc.append((e.emp_id, e.name, e.leave["Earned"], money(e.basic / 30 * e.leave["Earned"]),
                    "Eligible" if e.leave["Earned"] > 0 else "Nil"))
    s.append(table(["Emp ID", "Name", "EL balance", "Indicative encashment", "Status"], enc) + "\n")

    s.append("## Annexure F \u2014 Attendance Exception Report\n")
    exc = []
    for i in range(100):
        e = D.EMPLOYEES[i % len(D.EMPLOYEES)]
        exc.append((e.emp_id, e.name, e.dept, f"2026-{(i % 12) + 1:02d}-{(i % 27) + 1:02d}",
                    ["Late arrival", "Missing punch", "Unauthorised absence"][i % 3],
                    ["Explained", "Warning issued", "Under review"][i % 3]))
    s.append(table(["Emp ID", "Name", "Department", "Date", "Exception", "Action"], exc) + "\n")

    rng = _rng("balanced")
    s.append("## Annexure G \u2014 Leave Balance Movement\n")
    bal = []
    for e in D.EMPLOYEES:
        opening = e.leave["Earned"]
        accrued = 18
        used = rng.randint(0, 15)
        bal.append((e.emp_id, e.name, opening, accrued, used,
                    max(0, opening + accrued - used), "Within cap" if opening <= 30 else "Above cap"))
    s.append(table(["Emp ID", "Name", "Opening EL", "Accrued", "Used", "Closing EL", "Cap"], bal) + "\n")

    s.append("## Annexure H \u2014 Work From Home Register\n")
    wfh = []
    for i in range(160):
        e = D.EMPLOYEES[i % len(D.EMPLOYEES)]
        wfh.append((f"WFH-{900 + i}", e.emp_id, e.name,
                    f"2026-{(i % 12) + 1:02d}-{(i % 27) + 1:02d}",
                    ["Approved", "Not approved"][i % 2], e.manager))
    s.append(table(["Ref", "Emp ID", "Name", "Date", "Status", "Approver"], wfh) + "\n")

    s.append("## Annexure I \u2014 Shift and Roster Register\n")
    shifts = ["General 09:30-18:30", "Early 08:00-17:00", "Late 11:00-20:00", "On-call"]
    ros = []
    for i, e in enumerate(D.EMPLOYEES):
        ros.append((e.emp_id, e.name, e.dept, shifts[i % len(shifts)],
                    ["Mon-Fri", "Tue-Sat"][i % 2], "Active"))
    s.append(table(["Emp ID", "Name", "Department", "Shift", "Week", "Status"], ros) + "\n")
    return "\n".join(s)


# --------------------------------------------------------------- doc 04
def payroll() -> str:
    s = ["# Annexures\n"]
    s.append("## Annexure A \u2014 Statutory and Tax Reference\n")
    s.append(table(["Item", "Value", "Notes"], [
        ("Standard deduction", "50,000", "Per year"),
        ("Tax rebate threshold", "7,00,000", "Under the new regime"),
        ("PF wage ceiling", "15,000", "Monthly"),
        ("Professional tax", "200 per month", "Maharashtra"),
        ("Gratuity formula", "Basic x 15 / 26 x years", "Statutory"),
    ]) + "\n")
    s.append("## Annexure B \u2014 Salary Band Midpoints\n")
    s.append(table(["Level", "Min (LPA)", "Max (LPA)", "Midpoint (LPA)"], [
        (lvl, f"{D.BAND[lvl][0]:.1f}", f"{D.BAND[lvl][1]:.1f}",
         f"{(D.BAND[lvl][0] + D.BAND[lvl][1]) / 2:.2f}") for lvl in D.BAND]) + "\n")
    s.append("## Annexure C \u2014 Payroll by Department\n")
    rows = []
    for dept in D.dept_headcount():
        members = [e for e in D.EMPLOYEES if e.dept == dept]
        rows.append((dept, len(members), money(sum(m.ctc for m in members)),
                     money(sum(m.ctc for m in members) / len(members))))
    s.append(table(["Department", "Headcount", "Total CTC", "Average CTC"], rows) + "\n")
    s.append("## Annexure D \u2014 Salary Revision Register\n")
    rev = []
    rng = _rng("rev")
    for e in D.EMPLOYEES:
        old = e.ctc * (1 + rng.uniform(0.04, 0.12) / 1.0) / (1 + rng.uniform(0.04, 0.12))
        rev.append((e.emp_id, e.name, e.level, money(old), money(e.ctc),
                    f"{rng.uniform(4, 12):.1f}%", "2026-04-01"))
    s.append(table(["Emp ID", "Name", "Level", "Previous CTC", "Revised CTC", "Increment", "Effective"], rev) + "\n")
    s.append("## Annexure E \u2014 Payslip Release Log\n")
    log = []
    for i, e in enumerate(D.EMPLOYEES):
        log.append((e.emp_id, e.name, f"2026-{(i % 12) + 1:02d}", money(e.ctc / 12), "Released"))
    s.append(table(["Emp ID", "Name", "Month", "Net credited", "Status"], log) + "\n")
    return "\n".join(s)


# --------------------------------------------------------------- doc 05
def payments() -> str:
    s = ["# Annexures\n"]
    s.append("## Annexure A \u2014 Vendor Detail Sheets\n")
    for v in D.VENDORS:
        s.append(f"### {v['vendor_id']} \u2014 {v['name']}\n")
        s.append(table(["Field", "Value"], [
            ("Category", v["category"]), ("Payment terms", v["terms"]),
            ("GSTIN", v["gst"]), ("Relationship owner", v["owner"]),
            ("Annual spend", money(v["annual_spend"])),
            ("Onboarding status", "Active"), ("Compliance check", "Passed"),
        ]) + "\n")
    s.append("## Annexure B \u2014 Purchase Order Register\n")
    po = []
    for i, v in enumerate(D.VENDORS):
        po.append((f"PO-{7000 + i}", v["vendor_id"], v["name"], money(v["annual_spend"] / 12),
                   f"2026-{(i % 12) + 1:02d}-01", ["Open", "Received", "Closed"][i % 3]))
    s.append(table(["PO", "Vendor ID", "Vendor", "Value", "Raised", "Status"], po) + "\n")
    s.append("## Annexure C \u2014 Payment Run Register\n")
    runs = []
    for i in range(120):
        v = D.VENDORS[i % len(D.VENDORS)]
        runs.append((f"PAY-{5000 + i}", v["vendor_id"], v["name"],
                     f"2026-{(i % 12) + 1:02d}-{10 if i % 2 else 25:02d}",
                     money(10000 + (i * 733) % 900000), ["Paid", "Queued", "On hold"][i % 3]))
    s.append(table(["Payment ref", "Vendor ID", "Vendor", "Date", "Amount", "Status"], runs) + "\n")
    s.append("## Annexure D \u2014 Approval Audit Log\n")
    log = []
    for i in range(100):
        e = D.EMPLOYEES[i % len(D.EMPLOYEES)]
        log.append((f"APV-{1000 + i}", e.name, e.level,
                    money(5000 + (i * 1234) % 900000),
                    ["Manager", "Dept head", "CFO", "CEO and CFO"][i % 4], "Approved"))
    s.append(table(["Ref", "Approver", "Level", "Amount", "Approval tier", "Decision"], log) + "\n")
    s.append("## Annexure E \u2014 GST and Tax Summary\n")
    s.append(table(["Category", "Taxable value", "GST rate", "GST amount", "Vendor count"],
                   [(c, money(500000 + i * 210000), "18%", money((500000 + i * 210000) * 0.18),
                     len([v for v in D.VENDORS if v["category"] == c]))
                    for i, c in enumerate(D.VENDOR_CATEGORIES)]) + "\n")

    rng = _rng("paygen")
    s.append("## Annexure F \u2014 Vendor Contract Register\n")
    con = []
    for i, v in enumerate(D.VENDORS):
        con.append((f"CNT-{200 + i}", v["vendor_id"], v["name"],
                    f"2026-{(i % 12) + 1:02d}-01", f"2027-{(i % 12) + 1:02d}-01",
                    money(v["annual_spend"]), v["terms"],
                    ["Renewal due", "Active", "Under negotiation"][i % 3]))
    s.append(table(["Contract", "Vendor ID", "Vendor", "Start", "End", "Value", "Terms", "Status"], con) + "\n")

    s.append("## Annexure G \u2014 Vendor Performance Scorecards\n")
    perf = []
    for i, v in enumerate(D.VENDORS):
        perf.append((v["vendor_id"], v["name"], v["category"],
                     f"{rng.randint(70, 99)}/100", f"{rng.randint(70, 99)}/100",
                     f"{rng.randint(70, 99)}/100",
                     ["Preferred", "Approved", "Watchlist"][i % 3]))
    s.append(table(["Vendor ID", "Vendor", "Category", "Quality", "Delivery", "Compliance", "Tier"], perf) + "\n")

    s.append("## Annexure H \u2014 Category Spend by Month\n")
    spend = []
    for c in D.VENDOR_CATEGORIES:
        base = 200000 + (D.VENDOR_CATEGORIES.index(c) * 90000)
        for m in ["Apr", "May", "Jun", "Jul", "Aug", "Sep"]:
            spend.append((c, m, money(base + rng.randint(0, 300000))))
    s.append(table(["Category", "Month", "Spend"], spend) + "\n")

    s.append("## Annexure I \u2014 Bank Reconciliation Register\n")
    rec = []
    for i in range(120):
        rec.append((f"BR-{300 + i}", f"2026-{(i % 12) + 1:02d}-{10 if i % 2 else 25:02d}",
                    money(50000 + (i * 3111) % 900000),
                    ["Reconciled", "Variance", "Pending"][i % 3]))
    s.append(table(["Ref", "Date", "Amount", "Status"], rec) + "\n")

    s.append("## Annexure J \u2014 Travel Advance Register\n")
    adv = []
    for i in range(90):
        e = D.EMPLOYEES[i % len(D.EMPLOYEES)]
        adv.append((f"ADV-{700 + i}", e.emp_id, e.name, money(rng.randint(5000, 25000)),
                    ["Settled", "Outstanding", "Recovered"][i % 3]))
    s.append(table(["Ref", "Emp ID", "Name", "Advance", "Status"], adv) + "\n")

    s.append("## Annexure K \u2014 Invoice Exception Log\n")
    exl = []
    for i in range(120):
        v = D.VENDORS[i % len(D.VENDORS)]
        exl.append((f"EXC-{500 + i}", v["vendor_id"], v["name"],
                    ["No PO", "Price mismatch", "Quantity mismatch", "Duplicate", "Bank mismatch"][i % 5],
                    ["Resolved", "Open"][i % 2]))
    s.append(table(["Ref", "Vendor ID", "Vendor", "Exception", "Status"], exl) + "\n")

    s.append("## Annexure L \u2014 Payment Aging Report\n")
    aging = []
    for v in D.VENDORS:
        aging.append((v["vendor_id"], v["name"], money(v["annual_spend"] / 12),
                      money(v["annual_spend"] / 24), money(0), money(0)))
    s.append(table(["Vendor ID", "Vendor", "0-30 days", "31-60 days", "61-90 days", "90+ days"], aging) + "\n")

    s.append("## Annexure M \u2014 Vendor Bank Mandate Register\n")
    bank = []
    for i, v in enumerate(D.VENDORS):
        bank.append((v["vendor_id"], v["name"],
                     ["HDFC Bank", "ICICI Bank", "State Bank of India", "Axis Bank"][i % 4],
                     "XXXXXX" + str(1000 + i), f"HDFC000{i % 9000 + 1000}",
                     ["Verified", "Pending"][i % 5 == 0]))
    s.append(table(["Vendor ID", "Vendor", "Bank", "Account", "IFSC", "Verification"], bank) + "\n")

    s.append("## Annexure N \u2014 Employee Expense Summary\n")
    esum = []
    for i, e in enumerate(D.EMPLOYEES):
        esum.append((e.emp_id, e.name, money(rng.randint(1000, 18000)),
                     money(rng.randint(0, 40000)), money(rng.randint(0, 12000))))
    s.append(table(["Emp ID", "Name", "Travel YTD", "Hotel YTD", "Other YTD"], esum) + "\n")

    s.append("## Annexure O \u2014 Duplicate Payment Check Register\n")
    dup = []
    for i in range(120):
        v = D.VENDORS[i % len(D.VENDORS)]
        dup.append((f"DUP-{800 + i}", v["vendor_id"], v["name"],
                    ["Clear", "Possible duplicate", "Blocked"][i % 3],
                    money(10000 + (i * 511) % 400000)))
    s.append(table(["Ref", "Vendor ID", "Vendor", "Result", "Amount"], dup) + "\n")

    s.append("## Annexure P \u2014 Reimbursement Exception Log\n")
    rex = []
    for i in range(120):
        e = D.EMPLOYEES[i % len(D.EMPLOYEES)]
        rex.append((f"REX-{600 + i}", e.emp_id, e.name,
                    ["Late claim", "Missing receipt", "Over limit", "No approval"][i % 4],
                    ["Resolved", "Rejected", "Open"][i % 3]))
    s.append(table(["Ref", "Emp ID", "Name", "Exception", "Status"], rex) + "\n")

    s.append("## Annexure Q \u2014 Payment Approval SLA Report\n")
    sla = []
    for i in range(60):
        v = D.VENDORS[i % len(D.VENDORS)]
        sla.append((f"SLA-{100 + i}", v["vendor_id"], v["name"],
                    f"{rng.randint(1, 72)} h", "Within SLA" if i % 4 else "Breach"))
    s.append(table(["Ref", "Vendor ID", "Vendor", "Approval time", "SLA result"], sla) + "\n")
    return "\n".join(s)


# --------------------------------------------------------------- doc 07
def benefits() -> str:
    s = ["# Annexures\n"]
    s.append("## Annexure A \u2014 Employee Benefit Statements\n")
    rng = _rng("benefits")
    for e in D.EMPLOYEES:
        members = 1 + (int(e.emp_id.split('-')[1]) % 3)
        s.append(f"### {e.emp_id} \u2014 {e.name}\n")
        s.append(table(["Benefit", "Entitlement", "Status"], [
            ("Group health cover", money(500000), "Active"),
            ("Top-up cover", "10,00,000" if e.level in ("L4", "L5", "L6", "L7") else "Not opted", "Active"),
            ("Covered dependents", str(members), "Enrolled"),
            ("Group term life", money(e.ctc * 3), "Active"),
            ("Personal accident", money(1000000), "Active"),
            ("Wellness allowance", money(15000), "Available"),
            ("L&D budget", money(40000), "Available"),
            ("Provident fund", money(e.employer_pf), "Contributing"),
        ]) + "\n")
    s.append("## Annexure B \u2014 Insurance Claims Register\n")
    claims = []
    for i in range(150):
        e = D.EMPLOYEES[i % len(D.EMPLOYEES)]
        claims.append((f"CLM-{8000 + i}", e.emp_id, e.name,
                       ["Hospitalisation", "Day care", "OPD", "Accident"][i % 4],
                       money(5000 + (i * 937) % 300000), ["Settled", "Under review", "Rejected"][i % 3]))
    s.append(table(["Claim", "Emp ID", "Name", "Type", "Amount", "Status"], claims) + "\n")
    s.append("## Annexure C \u2014 Wellness Reimbursement Register\n")
    wel = []
    for i, e in enumerate(D.EMPLOYEES):
        wel.append((f"WLN-{400 + i}", e.emp_id, e.name,
                    ["Fitness", "Ergonomics", "Health check-up", "Counselling"][i % 4],
                    money(rng.randint(1000, 15000)), "Approved" if i % 5 else "Pending"))
    s.append(table(["Ref", "Emp ID", "Name", "Category", "Amount", "Status"], wel) + "\n")
    s.append("## Annexure D \u2014 L&D Reimbursement Register\n")
    lnd = []
    for i, e in enumerate(D.EMPLOYEES):
        lnd.append((f"LND-{600 + i}", e.emp_id, e.name,
                    ["Cloud certification", "Agile course", "Data course", "Security course"][i % 4],
                    money(rng.randint(5000, 40000)), "Reimbursed" if i % 4 else "Pending"))
    s.append(table(["Ref", "Emp ID", "Name", "Course", "Cost", "Status"], lnd) + "\n")
    s.append("## Annexure E \u2014 Gratuity Projection\n")
    proj = []
    for e in D.EMPLOYEES:
        years = max(1, 2026 - int(e.doj[:4]))
        for y in range(1, 6):
            proj.append((e.emp_id, e.name, years + y, money(e.basic * 15 / 26 * (years + y)),
                         "Projected"))
    s.append(table(["Emp ID", "Name", "Projected years", "Projected gratuity", "Basis"], proj[:300]) + "\n")
    s.append("## Annexure F \u2014 Plan Comparison\n")
    s.append(table(["Feature", "Base plan", "Top-up plan"], [
        ("Sum insured", "5,00,000", "10,00,000"),
        ("Room rent", "Single private", "Single private"),
        ("Waiting period", "24 months", "24 months"),
        ("Maternity", "Covered after 9 months", "Covered after 9 months"),
        ("Dependents", "Spouse and children", "Plus parents"),
    ]) + "\n")

    rng = _rng("deps")
    s.append("## Annexure G \u2014 Dependent Register\n")
    deps = []
    for i, e in enumerate(D.EMPLOYEES):
        for rel in ["Spouse", "Child 1", "Child 2", "Parent"][: 1 + (i % 3)]:
            deps.append((e.emp_id, e.name, rel, "Covered", "Active"))
    s.append(table(["Emp ID", "Employee", "Dependent", "Relationship", "Status"],
                   [(d[0], d[1], d[3], d[2], d[4]) for d in deps]) + "\n")

    s.append("## Annexure H \u2014 Insurance Premium Schedule\n")
    prem = []
    for i, e in enumerate(D.EMPLOYEES):
        prem.append((e.emp_id, e.name,
                     money(12000 + (i % 5) * 2500),
                     money(9000 + (i % 4) * 1800),
                     money(rng.randint(1500, 6000)), "Paid by employer"))
    s.append(table(["Emp ID", "Name", "Health premium", "Life premium", "Accident premium", "Payer"], prem) + "\n")
    return "\n".join(s)


# --------------------------------------------------------------- doc 08
def conduct() -> str:
    s = ["# Annexures\n"]
    s.append("## Annexure A \u2014 Extended Case Studies\n")
    scenarios = [
        "A supplier offers a fully paid holiday trip to an employee.",
        "An employee is asked to share pricing with a friend at a competitor.",
        "A manager pressures a report to inflate a performance rating.",
        "An employee discovers a colleague falsifying expense receipts.",
        "A teammate uses a company licence for personal freelance work.",
        "An employee is offered a gift card for expediting an approval.",
        "A colleague leaks a customer list to a former employer.",
        "An employee is asked to backdate a contract for a vendor.",
        "A team member downloads customer data before resigning.",
        "An employee posts an internal roadmap on a public forum.",
    ]
    for i in range(1, 201):
        sc = scenarios[i % len(scenarios)]
        s.append(f"### A.{i} Case Study\n")
        s.append(bullets([f"Situation: {sc}",
                          "Expected action: decline, report to compliance or security, and document the event.",
                          "Risk if ignored: disciplinary action up to termination."]) + "\n")

    s.append("## Annexure B \u2014 Scenario Question Bank\n")
    for i in range(1, 401):
        sc = scenarios[i % len(scenarios)]
        s.append(f"**Q{i}. What should I do if: {sc}**  ")
        s.append("**A:** Decline the action, disclose it to compliance@auroradynamics.example, "
                 "and cooperate with any review.\n")

    s.append("## Annexure C \u2014 Whistleblower Register\n")
    rng = _rng("wb")
    wb = []
    for i in range(80):
        wb.append((f"WB-{200 + i}", ["Anonymous", D.EMPLOYEES[i % len(D.EMPLOYEES)].name][i % 2],
                   ["Fraud", "Harassment", "Bribery", "Data misuse", "Conflict"][i % 5],
                   ["Closed", "Investigating", "Referred"][i % 3], f"{rng.randint(3, 45)} days"))
    s.append(table(["Ref", "Reporter", "Category", "Status", "Duration"], wb) + "\n")

    s.append("## Annexure D \u2014 Policy Acknowledgement by Department\n")
    for dept in D.dept_headcount():
        members = [e for e in D.EMPLOYEES if e.dept == dept]
        s.append(f"### {dept}\n")
        s.append(table(["Emp ID", "Name", "Code of Conduct", "POSH", "Data Privacy"],
                       [(m.emp_id, m.name, "Acknowledged" if i % 3 else "Pending",
                         "Acknowledged" if i % 2 else "Pending",
                         "Acknowledged" if i % 4 else "Pending")
                        for i, m in enumerate(members)]) + "\n")

    rng = _rng("conduct")
    s.append("## Annexure E \u2014 Conduct Training Attendance\n")
    trow = []
    for i, e in enumerate(D.EMPLOYEES):
        for t in ["Code of Conduct", "POSH Awareness", "Anti-Bribery & Corruption", "Data Privacy (DPDP Act)"]:
            trow.append((e.emp_id, e.name, t, f"2026-{(i % 12) + 1:02d}-15",
                         "Present" if (i + len(t)) % 4 else "Absent", f"{rng.randint(70, 98)}%"))
    s.append(table(["Emp ID", "Name", "Training", "Date", "Attendance", "Score"], trow) + "\n")

    s.append("## Annexure F \u2014 Disciplinary Case Register\n")
    dr = []
    for i in range(80):
        e = D.EMPLOYEES[i % len(D.EMPLOYEES)]
        dr.append((f"DISC-{100 + i}", e.emp_id, e.name,
                   ["Minor", "Moderate", "Serious"][i % 3],
                   ["Warning", "Written warning", "Suspension", "Terminated", "Closed"][i % 5],
                   "Closed" if i % 4 else "Open"))
    s.append(table(["Case", "Emp ID", "Name", "Severity", "Outcome", "Status"], dr) + "\n")

    s.append("## Annexure G \u2014 Gift Register (Full)\n")
    gr = []
    for i in range(96):
        e = D.EMPLOYEES[i % len(D.EMPLOYEES)]
        gr.append((f"GR-{200 + i}", e.name, e.dept, money(500 + (i * 190) % 15000),
                   ["Declared", "Donated", "Returned"][i % 3]))
    s.append(table(["Ref", "Employee", "Department", "Value", "Outcome"], gr) + "\n")
    return "\n".join(s)


ANNEXURES = {
    "00_company_overview.md": overview,
    "01_employee_handbook_hr_policy.md": hr,
    "02_leave_and_attendance_policy.md": leave,
    "04_payroll_and_salary_structure.md": payroll,
    "05_payments_and_expense_reimbursement.md": payments,
    "07_benefits_insurance_and_gratuity.md": benefits,
    "08_code_of_conduct.md": conduct,
}
