"""Generate the 9 expanded Aurora Dynamics Markdown documents.

Run:  python scripts/build_docs.py
Writes Markdown to company_docs/. Convert with scripts/md_to_pdf.py.
All content is synthetic (see scripts/company_data.py).
"""

from __future__ import annotations

import random
from pathlib import Path

import company_data as D

OUT = Path("company_docs")
BANNER = (
    "> **Fictional company notice.** Aurora Dynamics Pvt. Ltd. does not exist in the\n"
    "> market. Every name, employee ID, salary and figure here is synthetic and\n"
    "> generated for an Agentic RAG demonstration. Do not treat it as real data."
)


# --------------------------------------------------------------- helpers
def money(n: float) -> str:
    return f"\u20b9{n:,.0f}"


def table(headers, rows) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(out)


def bullets(items) -> str:
    return "\n".join(f"- {i}" for i in items)


def numbered(items) -> str:
    return "\n".join(f"{i}. {t}" for i, t in enumerate(items, 1))


RACI_ROLES = ["Employee", "Manager", "HR", "IT", "Finance", "Security"]


def raci_table(owner: str = "HR") -> str:
    rng = random.Random(sum(ord(c) for c in owner))
    rows = []
    for role in RACI_ROLES:
        v = "Responsible" if role == owner else rng.choice(["Accountable", "Consulted", "Informed", "Responsible"])
        rows.append((role, v, rng.choice(["Always", "On request", "At review", "On exception"])))
    return table(["Role", "RACI", "Engagement"], rows)


def checklist_table(items) -> str:
    return table(["#", "Control point", "Evidence", "Frequency"],
                 [(i, t, "Register entry", "Per event" if i % 2 else "Monthly")
                  for i, t in enumerate(items, 1)])


def revision_table(base_year: int = 2024) -> str:
    return table(["Version", "Effective date", "Author", "Summary of change"], [
        ("1.0", f"{base_year}-04-01", "Head of People", "Initial issue"),
        ("2.0", f"{base_year+1}-04-01", "Head of People", "Annual review and clarifications"),
        ("3.0", f"{base_year+2}-04-01", "Head of People", "Regulatory alignment and restructure"),
    ])


def policy(num, code, name, purpose, scope, definitions, procedure,
           responsibilities, exceptions, faqs, checklist) -> str:
    parts = [
        f"## Policy {num}. {name} ({code})\n",
        f"**Purpose.** {purpose}\n",
        f"**Scope.** {scope}\n",
        f"**Definitions.**\n{bullets(definitions)}\n",
        f"**Procedure.**\n{numbered(procedure)}\n",
        f"**Responsibilities.**\n{bullets(responsibilities)}\n",
        f"**Exceptions and Escalations.**\n{bullets(exceptions)}\n",
    ]
    for q, a in faqs:
        parts.append(f"**Q:** {q}  \n**A:** {a}\n")
    parts.append(f"**RACI matrix.**\n{raci_table()}\n")
    parts.append(f"**Compliance checklist.**\n{checklist_table(checklist)}\n")
    parts.append("**Revision history.**\n" + revision_table() + "\n")
    return "\n".join(parts)


def faq_block(faqs, repeat=1) -> str:
    out = []
    for _ in range(repeat):
        for q, a in faqs:
            out.append(f"**Q:** {q}  \n**A:** {a}\n")
    return "\n".join(out)


def profile_table(e: D.Employee, show_pay: bool = True) -> str:
    rows = [
        ("Employee ID", e.emp_id),
        ("Full name", e.name),
        ("Department", e.dept),
        ("Designation", e.designation),
        ("Level", e.level),
        ("Reporting manager", e.manager),
        ("Base location", e.location),
        ("Date of joining", e.doj),
        ("Employment status", e.status),
        ("Work email", e.email),
        ("Work phone", e.phone),
        ("Date of birth", e.dob),
        ("Blood group", e.blood),
        ("Emergency contact", f"{e.emergency_name} ({e.emergency_phone})"),
    ]
    if show_pay:
        rows += [
            ("Annual CTC", money(e.ctc)),
            ("Bank", f"{e.bank} ({e.account}, {e.ifsc})"),
            ("PAN", e.pan),
            ("UAN", e.uan),
        ]
    return table(["Field", "Value"], rows)


# --------------------------------------------------------------- policies
POLICIES = [
    dict(code="HR-01", name="Working Hours and Hybrid Work",
         purpose="Define standard working hours, core collaboration windows and the hybrid attendance model.",
         scope="All full-time, probationary and contract employees in all locations.",
         definitions=["Standard day: 09:30 to 18:30, Monday to Friday.",
                      "Core hours: 10:30 to 16:30, when all employees must be reachable.",
                      "Hybrid mandate: at least three in-office days per week."],
         procedure=["Mark attendance in the HR portal by 10:00 daily.",
                    "Plan in-office days with your manager each week; Tuesday and Thursday are anchor days.",
                    "Apply for remote work in advance for any week with fewer than three office days.",
                    "Record the reason for any late arrival before end of day.",
                    "Escalate persistent scheduling conflicts to the reporting manager.",
                    "Review quarterly attendance dashboards with your team."],
         responsibilities=["Managers approve weekly in-office plans and flag non-compliance.",
                           "HR monitors attendance dashboards monthly.",
                           "IT provides badge and VPN access for hybrid work.",
                           "Security enforces badge and network policy."],
         exceptions=["Fully remote status requires Head of People approval.",
                     "Emergency remote work may be granted retroactively for up to two days."],
         faqs=[("Can I work fully remote?", "Fully remote status requires Head of People and manager approval and is reviewed annually."),
               ("Are core hours mandatory?", "Yes. You must be reachable during 10:30 to 16:30 unless on approved leave.")],
         checklist=["Attendance marked daily", "Weekly in-office plan submitted", "Remote-week approval on file",
                    "Late arrivals explained", "Anchor-day compliance verified", "Quarterly dashboard reviewed"]),
    dict(code="HR-02", name="Probation and Confirmation",
         purpose="Describe the probation period, review points and the confirmation process.",
         scope="All newly hired full-time employees and converted contractors.",
         definitions=["Probation: the first six months of full-time employment.",
                      "Confirmation: conversion to permanent status after a successful review."],
         procedure=["Set measurable probation goals within the first two weeks.",
                    "Hold 30-day, 90-day and 150-day check-ins with the manager.",
                    "Submit a probation review recommendation to HR before day 170.",
                    "Issue a confirmation letter or an extension decision before probation ends.",
                    "Record the outcome in the employee file.",
                    "Notify payroll of any status change before the payroll cut-off."],
         responsibilities=["Managers conduct reviews and recommend confirmation, extension or exit.",
                           "HR issues confirmation letters and updates the HR system.",
                           "Employees raise concerns through the grievance channel.",
                           "Finance processes payroll changes on confirmation."],
         exceptions=["Probation may be extended once by up to three months with written notice.",
                     "Poor performance may lead to an exit decision during probation."],
         faqs=[("Is probation paid?", "Yes, probationers receive full salary and eligible benefits."),
               ("Does probation affect leave?", "Probationers accrue leave but use it as approved by their manager.")],
         checklist=["Probation goals recorded", "30-day check-in held", "90-day check-in held",
                    "150-day check-in held", "Review recommendation submitted", "Confirmation letter issued"]),
    dict(code="HR-03", name="Performance Management",
         purpose="Define how performance is measured, reviewed and improved.",
         scope="All permanent employees after confirmation.",
         definitions=["Appraisal cycle: annual review effective 1 April.",
                      "Rating scale: 1 (below expectations) to 5 (exceptional).",
                      "PIP: Performance Improvement Plan."],
         procedure=["Set goals at the start of the cycle in the HR portal.",
                    "Hold quarterly check-ins and record progress notes.",
                    "Complete self-assessment before 15 March.",
                    "Manager completes the rating and calibration by 25 March.",
                    "Publish outcomes and letters by 5 April.",
                    "For a rating below 3 for two cycles, initiate a PIP of 60 to 90 days.",
                    "Review PIP progress weekly and close with a documented decision."],
         responsibilities=["Managers set goals, rate and coach.",
                           "Employees complete self-assessment and goal updates.",
                           "HR runs calibration and issues letters.",
                           "Finance applies approved revisions."],
         exceptions=["Exceptional ratings may trigger retention review.",
                     "Medical or statutory leave adjusts cycle timelines."],
         faqs=[("When are promotions decided?", "Promotions are decided in the annual cycle with Head of People approval."),
               ("Can ratings be appealed?", "Yes, through the grievance process within 14 days of publication.")],
         checklist=["Goals set", "Quarterly check-ins recorded", "Self-assessment submitted",
                    "Manager rating completed", "Calibration attended", "Letter issued"]),
    dict(code="HR-04", name="Notice Period and Separation",
         purpose="Define notice periods, resignation handling and final settlement.",
         scope="All employees leaving the organisation voluntarily or otherwise.",
         definitions=["Notice period: the time between resignation and last working day.",
                      "F&F: full and final settlement."],
         procedure=["Submit resignation in writing to the manager and HR.",
                    "Serve the applicable notice period for your level.",
                    "Complete knowledge transfer and asset handover.",
                    "Return all company assets on or before the last working day.",
                    "HR runs exit clearance across departments.",
                    "Finance processes the F&F settlement within 45 days.",
                    "Complete the exit interview with HR."],
         responsibilities=["Employees serve notice and hand over cleanly.",
                           "Managers accept resignation and plan backfill.",
                           "HR coordinates clearance and exit interview.",
                           "Finance settles dues and recovers notice pay if unserved."],
         exceptions=["Notice may be bought out with manager and HR approval.",
                     "During probation, notice is 15 days on either side."],
         faqs=[("What is the notice period for L4 and above?", "60 days for L4 and L5, and 90 days for L6 and above."),
               ("When is F&F paid?", "Within 45 days of the last working day.")],
         checklist=["Resignation logged", "Notice served or bought out", "Knowledge transfer plan signed",
                    "Assets returned", "Clearance form signed", "F&F processed"]),
    dict(code="HR-05", name="Grievance Redressal",
         purpose="Give every employee a fair and timely channel to raise concerns.",
         scope="All employees, interns and contractors.",
         definitions=["Grievance: a complaint about treatment, process or environment.",
                      "IC: Internal Committee for POSH matters."],
         procedure=["Raise the grievance with your reporting manager first.",
                    "If unresolved in 7 days, escalate to the Head of People.",
                    "HR acknowledges within 3 working days and assigns an owner.",
                    "An investigation is completed within 21 days.",
                    "The outcome is communicated in writing.",
                    "Appeals go to the CEO within 14 days of the outcome."],
         responsibilities=["Managers attempt resolution at first level.",
                           "HR owns the process and record-keeping.",
                           "The IC handles all POSH complaints.",
                           "All parties maintain confidentiality."],
         exceptions=["Safety or harassment concerns may be raised directly with HR or the IC.",
                     "Anonymous grievances are accepted but may limit investigation."],
         faqs=[("Will my manager know?", "Not if you request confidentiality or raise it directly with HR."),
               ("How long does it take?", "Most grievances are resolved within 21 days.")],
         checklist=["Grievance logged", "Acknowledgement sent", "Owner assigned",
                    "Investigation completed", "Outcome communicated", "Appeal window tracked"]),
    dict(code="HR-06", name="Prevention of Sexual Harassment (POSH)",
         purpose="Provide a safe workplace free of harassment in line with statutory requirements.",
         scope="All employees, contractors, interns and visitors.",
         definitions=["Sexual harassment: unwelcome physical, verbal or non-verbal conduct.",
                      "IC: Internal Committee constituted under the law."],
         procedure=["Report any incident to the IC at posh@auroradynamics.example.",
                    "The IC acknowledges within 48 hours.",
                    "The IC conducts a fair inquiry with both parties heard.",
                    "Findings and recommendations are issued within 90 days.",
                    "The employer acts on the recommendations.",
                    "Records are kept confidential and secure."],
         responsibilities=["Every employee reports and does not retaliate.",
                           "The IC investigates impartially.",
                           "HR supports the process and tracks outcomes.",
                           "Leadership enforces consequences."],
         exceptions=["Urgent safety concerns are escalated to Security immediately.",
                     "Retaliation is itself a disciplinary offence."],
         faqs=[("Can I report anonymously?", "Yes, though a named complaint enables a fuller inquiry."),
               ("What are the consequences?", "Outcomes range from warning to termination, per severity.")],
         checklist=["Complaint received", "Acknowledgement within 48h", "IC convened",
                    "Both parties heard", "Findings issued within 90 days", "Action taken"]),
    dict(code="HR-07", name="Anti-Discrimination and Equal Opportunity",
         purpose="Ensure fair treatment and equal opportunity for all employees.",
         scope="All hiring, promotion, pay and workplace decisions.",
         definitions=["Discrimination: adverse treatment based on a protected characteristic.",
                      "Equal opportunity: fair access to roles, pay and growth."],
         procedure=["Base hiring and promotion decisions on role criteria only.",
                    "Run structured, bias-aware interviews.",
                    "Review pay equity annually by level and gender.",
                    "Investigate discrimination complaints within 21 days.",
                    "Report diversity metrics to leadership quarterly.",
                    "Provide reasonable accommodations on request."],
         responsibilities=["Managers apply fair criteria consistently.",
                           "HR maintains metrics and equity reviews.",
                           "Employees report discrimination without fear.",
                           "Leadership sponsors the programme."],
         exceptions=["Positive action programmes may be used to improve representation.",
                     "Statutory quotas are applied where the law requires."],
         faqs=[("Is pay equity reviewed?", "Yes, annually by level and gender, with corrective action where gaps exist."),
               ("How do I request accommodation?", "Contact HR; most requests are addressed within 10 working days.")],
         checklist=["Structured interviews used", "Pay equity review run", "Diversity metrics reported",
                    "Complaints investigated in 21 days", "Accommodations tracked", "Training completed"]),
    dict(code="HR-08", name="Recruitment and Referrals",
         purpose="Define how roles are opened, filled and how referrals are rewarded.",
         scope="All hiring managers, recruiters and employees.",
         definitions=["Requisition: an approved request to hire.",
                      "Referral: an employee-submitted candidate."],
         procedure=["Raise a requisition with role, level and budget.",
                    "Obtain approval from the department head and finance.",
                    "Post internally for 5 working days before external sourcing.",
                    "Run structured interviews with a defined scorecard.",
                    "Complete a background check for final candidates.",
                    "Issue the offer and record acceptance.",
                    "Pay referral bonus after the referred hire completes 6 months."],
         responsibilities=["Hiring managers define criteria and interview.",
                           "Recruiters source and coordinate.",
                           "HR approves offers and referral payouts.",
                           "Finance processes bonuses."],
         exceptions=["Critical roles may be exempted from the internal-posting window.",
                     "Referral bonus is forfeited if the hire leaves within 6 months."],
         faqs=[("How much is the referral bonus?", "25,000 for L1 to L3 roles and 50,000 for L4 and above."),
               ("Are referrals prioritised?", "Referred candidates are reviewed first but are not exempt from the process.")],
         checklist=["Requisition approved", "Internal posting done", "Scorecard used",
                    "Background check completed", "Offer accepted", "Referral bonus processed"]),
    dict(code="HR-09", name="Learning and Development",
         purpose="Support continuous learning with a funded development budget.",
         scope="All permanent employees after confirmation.",
         definitions=["L&D budget: 40,000 per employee per year.",
                      "Clawback: repayment if a funded certification is followed by early exit."],
         procedure=["Identify development goals in the annual plan.",
                    "Request courses or certifications in the HR portal.",
                    "Obtain manager approval and budget confirmation.",
                    "Complete the learning and submit proof of completion.",
                    "Claim reimbursement within 30 days of completion.",
                    "For certifications above 40,000, sign a clawback agreement."],
         responsibilities=["Employees plan and complete learning.",
                           "Managers approve relevant development.",
                           "HR tracks budget and completion.",
                           "Finance processes reimbursements."],
         exceptions=["Statutory training is mandatory and funded regardless of the cap.",
                     "Clawback applies if the employee leaves within 12 months."],
         faqs=[("What is the L&D budget?", "40,000 per employee per year."),
               ("Is the budget transferable?", "No, it is per employee and does not roll over beyond the fiscal year.")],
         checklist=["Development goal set", "Request approved", "Budget confirmed",
                    "Learning completed", "Proof submitted", "Reimbursed"]),
    dict(code="HR-10", name="Employee Wellbeing",
         purpose="Promote physical and mental wellbeing at work.",
         scope="All employees.",
         definitions=["Wellbeing allowance: 15,000 per year.",
                      "Counselling: six free sessions per year."],
         procedure=["Use the wellbeing allowance for fitness, wellness or ergonomic needs.",
                    "Access counselling confidentially through the provider.",
                    "Report unsafe working conditions to Operations.",
                    "Request ergonomic assessment through IT.",
                    "Participate in company wellbeing drives.",
                    "Raise wellbeing concerns with HR in confidence."],
         responsibilities=["Employees use benefits responsibly.",
                           "HR runs wellbeing programmes.",
                           "IT provides ergonomic equipment.",
                           "Managers watch for burnout signals."],
         exceptions=["Counselling records are confidential and held by the provider.",
                     "Urgent mental-health crisis support is available 24x7."],
         faqs=[("Is counselling confidential?", "Yes. The provider keeps records confidential and employer-invisible."),
               ("Can I split the wellbeing allowance?", "Yes, across multiple eligible claims within the year.")],
         checklist=["Allowance tracked", "Counselling access shared", "Ergonomic requests handled",
                    "Wellbeing drives held", "Crisis line published", "Burnout signals escalated"]),
    dict(code="HR-11", name="Remote and Distributed Teams",
         purpose="Define expectations for employees working outside an office.",
         scope="Employees with approved remote or hybrid status.",
         definitions=["Remote-first: role performed fully off-site.",
                      "Distributed pod: a team spread across locations."],
         procedure=["Confirm remote status with HR and the manager.",
                    "Set a consistent working window with core-hour availability.",
                    "Maintain a reliable internet connection of at least 50 Mbps.",
                    "Use approved tools for all collaboration.",
                    "Attend team rituals and quarterly onsites.",
                    "Report any change of base location to HR."],
         responsibilities=["Employees stay reachable and productive.",
                           "Managers run inclusive rituals.",
                           "IT provisions and secures equipment.",
                           "HR maintains base-location records."],
         exceptions=["Base-location change may affect tax deduction and is reviewed by Finance.",
                     "Remote status may be revoked for sustained performance issues."],
         faqs=[("Do I need my own internet?", "You must maintain at least 50 Mbps; a monthly internet allowance is reimbursable."),
               ("Are onsite visits mandatory?", "Yes, for quarterly team onsites unless exempted.")],
         checklist=["Remote status approved", "Working window agreed", "Equipment secured",
                    "Rituals attended", "Onsite attended", "Base location recorded"]),
    dict(code="HR-12", name="Travel and Business Trips",
         purpose="Define how business travel is approved and reimbursed.",
         scope="All employees travelling on company business.",
         definitions=["Travel advance: funds given before a trip.",
                      "Per-diem: daily allowance for meals and incidentals."],
         procedure=["Raise a travel request with purpose and budget.",
                    "Obtain manager and finance approval.",
                    "Request a travel advance if needed.",
                    "Book through the approved travel desk.",
                    "Submit expense claims within 30 days of return.",
                    "Settle any advance within 15 days of return."],
         responsibilities=["Employees follow the travel policy and claim on time.",
                           "Managers approve business necessity.",
                           "Finance approves budgets and settles claims.",
                           "HR handles travel-related grievances."],
         exceptions=["Emergency travel may be approved retrospectively within 48 hours.",
                     "Out-of-policy bookings require department-head approval."],
         faqs=[("What is the hotel limit?", "4,000 per night in Tier-1 cities and 2,500 elsewhere."),
               ("When must advances be settled?", "Within 15 days of returning from the trip.")],
         checklist=["Travel request approved", "Budget confirmed", "Advance issued",
                    "Trip completed", "Claim submitted", "Advance settled"]),
    dict(code="HR-13", name="Employee Data Privacy",
         purpose="Protect personal data of employees handled across HR systems.",
         scope="All employees who access HR or payroll data.",
         definitions=["Personal data: any information relating to an identifiable person.",
                      "SPDI: Sensitive personal data or information."],
         procedure=["Collect only the data needed for HR purposes.",
                    "Store employee data in approved secure systems.",
                    "Restrict salary and medical data to need-to-know roles.",
                    "Obtain consent for any new use of personal data.",
                    "Retain records per the retention schedule.",
                    "Report any suspected data breach immediately."],
         responsibilities=["HR owns lawful processing and records.",
                           "IT secures systems and logs access.",
                           "Managers do not copy HR data to personal storage.",
                           "Employees may request access and correction."],
         exceptions=["Statutory retention overrides deletion requests.",
                     "Legal holds suspend deletion."],
         faqs=[("Who can see salaries?", "Only HR, Finance and the employee's management chain as needed."),
               ("How do I request my data?", "Write to people@auroradynamics.example; requests are met within 30 days.")],
         checklist=["Data minimisation applied", "Access restricted", "Consent recorded",
                    "Retention schedule followed", "Breach reporting channel live", "Requests tracked"]),
    dict(code="HR-14", name="Disciplinary Process",
         purpose="Provide a fair, documented process for handling misconduct.",
         scope="All employees.",
         definitions=["Misconduct: a breach of policy or expected conduct.",
                      "Show-cause: a written request for the employee's explanation."],
         procedure=["Document the alleged breach with evidence.",
                    "Issue a show-cause notice and allow a written reply.",
                    "Hold a fair hearing with HR present.",
                    "Decide the outcome proportionate to severity.",
                    "Communicate the decision in writing.",
                    "Allow one appeal to the CEO within 14 days."],
         responsibilities=["Managers report and document issues.",
                           "HR runs a fair process.",
                           "Employees respond honestly.",
                           "Leadership approves severe outcomes."],
         exceptions=["Serious misconduct may justify immediate suspension pending inquiry.",
                     "Criminal matters are referred to authorities."],
         faqs=[("Can I appeal?", "Yes, one appeal to the CEO within 14 days of the decision."),
               ("Is the process confidential?", "Yes; details are shared only with those who need to know.")],
         checklist=["Breach documented", "Show-cause issued", "Reply received",
                    "Hearing conducted", "Decision communicated", "Appeal window tracked"]),
    dict(code="HR-15", name="Asset Custody and Handover",
         purpose="Ensure company assets are tracked, cared for and returned.",
         scope="All employees issued company assets.",
         definitions=["Asset: any company-owned device or equipment.",
                      "Custody: responsibility for an assigned asset."],
         procedure=["Acknowledge asset receipt in the asset register.",
                    "Use assets for business purposes only.",
                    "Report loss or damage to IT within 24 hours.",
                    "Return assets on change of role or on exit.",
                    "Complete the handover form with IT.",
                    "Confirm condition and clear liability in the register."],
         responsibilities=["Employees protect assigned assets.",
                           "IT maintains the asset register.",
                           "HR records handover on exit.",
                           "Finance recovers unreturned asset value."],
         exceptions=["Reasonable wear and tear is accepted.",
                     "Loss due to negligence may be recovered."],
         faqs=[("Can I use my own device?", "Only with MDM enrolment and IT approval."),
               ("What if an asset is stolen?", "Report to IT and police within 24 hours; provide the FIR.")],
         checklist=["Receipt acknowledged", "Register updated", "Incidents reported",
                    "Handover completed", "Condition verified", "Liability cleared"]),
    dict(code="HR-16", name="Dress Code and Workplace Etiquette",
         purpose="Set clear, inclusive expectations for workplace conduct and appearance.",
         scope="All employees present in company offices.",
         definitions=["Business casual: professional but comfortable attire.",
                      "Client-facing: formal attire for customer meetings."],
         procedure=["Follow business casual on regular office days.",
                    "Wear formal attire for client meetings.",
                    "Follow safety gear rules on plant visits.",
                    "Keep shared spaces clean and quiet-friendly.",
                    "Respect meeting-room bookings and calendars.",
                    "Raise etiquette concerns with HR."],
         responsibilities=["Employees maintain professional conduct.",
                           "Managers model etiquette.",
                           "Operations maintains facilities.",
                           "HR communicates any updates."],
         exceptions=["Religious or cultural attire is welcomed and protected.",
                     "Casual dress may be allowed on designated days."],
         faqs=[("Is formal wear always required?", "No, only for client-facing meetings and formal events."),
               ("What about plant visits?", "Full safety gear as specified by the site is mandatory.")],
         checklist=["Dress code communicated", "Client-day compliance", "Safety gear verified",
                    "Spaces kept clean", "Rooms booked properly", "Concerns logged"]),
    dict(code="HR-17", name="Relocation Assistance",
         purpose="Support employees moving cities for a new role.",
         scope="Out-of-city hires and internal transfers.",
         definitions=["Relocation support: a capped allowance for moving costs.",
                      "Clawback: repayment if the employee leaves early."],
         procedure=["Confirm relocation eligibility with HR.",
                    "Obtain the written relocation offer.",
                    "Incur eligible moving expenses and keep receipts.",
                    "Submit claims within 30 days of joining.",
                    "Receive reimbursement with the next payroll.",
                    "Sign the clawback agreement where applicable."],
         responsibilities=["HR confirms eligibility and documents the offer.",
                           "Finance reimburses eligible costs.",
                           "Employees keep receipts.",
                           "Managers plan the start date."],
         exceptions=["Support is capped at 75,000.",
                     "Relocation clawback applies on exit within 12 months."],
         faqs=[("What is the relocation cap?", "75,000 for out-of-city hires."),
               ("Is there a clawback?", "Yes, if you leave within 12 months of relocating.")],
         checklist=["Eligibility confirmed", "Offer documented", "Receipts collected",
                    "Claim submitted", "Reimbursed", "Clawback signed"]),
    dict(code="HR-18", name="Exit Interviews and Alumni Programme",
         purpose="Learn from departures and maintain goodwill with former employees.",
         scope="All employees leaving the company.",
         definitions=["Exit interview: a structured conversation on departure.",
                      "Alumni: former employees in good standing."],
         procedure=["Schedule the exit interview before the last working day.",
                    "Cover role, manager, culture and suggestions.",
                    "Record themes anonymously for leadership.",
                    "Offer alumni-network enrolment.",
                    "Confirm NDA and confidentiality obligations.",
                    "Follow up six months later with an alumni survey."],
         responsibilities=["HR conducts and records interviews.",
                           "Managers act on recurring themes.",
                           "Employees give honest feedback.",
                           "Security confirms access revocation."],
         exceptions=["Interviews may be waived for very short tenures.",
                     "Negative-exit cases may skip the alumni offer."],
         faqs=[("Is feedback attributed?", "No, themes are aggregated anonymously."),
               ("Is the alumni network open to all?", "It is open to former employees in good standing.")],
         checklist=["Interview scheduled", "Themes recorded", "Alumni offer made",
                    "NDA confirmed", "Access revoked", "6-month survey sent"]),
]

HR_SUMMARY = [
    ("HR-01", "Working Hours and Hybrid Work", "Head of People", "Annual"),
    ("HR-02", "Probation and Confirmation", "Head of People", "Annual"),
    ("HR-03", "Performance Management", "Head of People", "Annual"),
    ("HR-04", "Notice Period and Separation", "Head of People", "Annual"),
    ("HR-05", "Grievance Redressal", "Head of People", "Annual"),
    ("HR-06", "Prevention of Sexual Harassment", "Head of People", "Annual"),
    ("HR-07", "Anti-Discrimination", "Head of People", "Annual"),
    ("HR-08", "Recruitment and Referrals", "Head of People", "Annual"),
    ("HR-09", "Learning and Development", "Head of People", "Annual"),
    ("HR-10", "Employee Wellbeing", "Head of People", "Annual"),
    ("HR-11", "Remote and Distributed Teams", "Head of People", "Annual"),
    ("HR-12", "Travel and Business Trips", "Head of People", "Annual"),
    ("HR-13", "Employee Data Privacy", "Head of People", "Annual"),
    ("HR-14", "Disciplinary Process", "Head of People", "Annual"),
    ("HR-15", "Asset Custody and Handover", "Head of People", "Annual"),
    ("HR-16", "Dress Code and Etiquette", "Head of People", "Annual"),
    ("HR-17", "Relocation Assistance", "Head of People", "Annual"),
    ("HR-18", "Exit Interviews and Alumni", "Head of People", "Annual"),
]


def doc_hr() -> str:
    s = ["# Aurora Dynamics \u2014 Employee Handbook and HR Policy Manual\n", BANNER + "\n"]
    s.append("## Introduction\n")
    s.append(
        "This handbook is the primary reference for employment terms, workplace rules\n"
        "and expectations at Aurora Dynamics. It applies to every employee, intern and\n"
        "contractor. Where a policy and a contract conflict, the contract prevails.\n"
    )
    s.append("## How to Use This Handbook\n")
    s.append(numbered([
        "Locate the policy by code or by the index below.",
        "Read the purpose, scope and procedure before acting.",
        "Use the RACI matrix to find who is responsible.",
        "Use the compliance checklist during audits.",
        "Raise questions through HR or your manager.",
    ]) + "\n")
    s.append("## Policy Index\n")
    s.append(table(["Code", "Policy", "Owner", "Review"], HR_SUMMARY) + "\n")
    s.append("## Part A \u2014 Policies\n")
    for i, p in enumerate(POLICIES, 1):
        s.append(policy(i, p["code"], p["name"], p["purpose"], p["scope"],
                        p["definitions"], p["procedure"], p["responsibilities"],
                        p["exceptions"], p["faqs"], p["checklist"]))
    s.append("## Part B \u2014 HR Calendar\n")
    s.append(table(["Month", "Activity", "Owner"], [
        ("April", "Appraisal letters and salary revision", "HR and Finance"),
        ("May", "Policy attestation drive", "HR"),
        ("June", "Mid-year engagement survey", "HR"),
        ("July", "Mandatory training refresh", "HR and Security"),
        ("August", "Pay equity review", "HR and Finance"),
        ("September", "Promotion nominations open", "Managers"),
        ("October", "Festival bonus processing", "Finance"),
        ("November", "Insurance renewal", "HR"),
        ("December", "Succession planning review", "Leadership"),
        ("January", "Goal setting for next cycle", "Managers"),
        ("February", "Internal audit of HR records", "HR and Audit"),
        ("March", "Appraisal calibration", "HR and Leadership"),
    ]) + "\n")
    s.append("## Part C \u2014 Onboarding Checklist\n")
    s.append(numbered([
        "Sign the offer and complete background verification.",
        "Submit identity, education and bank documents.",
        "Receive the welcome kit and asset allocation.",
        "Complete IT setup, MFA enrolment and VPN access.",
        "Attend induction covering culture, security and POSH.",
        "Meet the buddy and the reporting manager.",
        "Set 30-60-90 day goals with the manager.",
        "Complete mandatory training within 30 days.",
    ]) + "\n")
    s.append("## Part D \u2014 Offboarding Checklist\n")
    s.append(numbered([
        "Resignation accepted and last working day confirmed.",
        "Knowledge transfer plan documented and signed.",
        "Assets returned and condition verified.",
        "Access revoked and accounts disabled within 4 hours of exit.",
        "Exit interview completed.",
        "Full and final settlement processed within 45 days.",
    ]) + "\n")
    s.append("## Part E \u2014 Standard Forms\n")
    forms = [
        ("Leave Application", ["Employee ID and name", "Leave type and dates", "Reason",
                               "Handover notes", "Manager approval"]),
        ("Resignation Submission", ["Employee ID and name", "Date of resignation",
                                    "Proposed last working day", "Reason (optional)",
                                    "Manager acknowledgement"]),
        ("Grievance Form", ["Employee ID and name", "Category", "Description",
                            "Preferred resolution", "Confidentiality requested (Y/N)"]),
        ("Referral Form", ["Referrer ID", "Candidate name", "Role", "Relationship",
                           "Declaration of no conflict"]),
        ("PIP Form", ["Employee ID", "Performance gap", "Goals and measures",
                      "Timeline (60-90 days)", "Review dates"]),
        ("Asset Handover Form", ["Asset IDs", "Condition", "Return date",
                                 "IT verification", "Liability status"]),
        ("Expense Claim Form", ["Employee ID", "Category", "Amount", "Receipt attached",
                                "Manager approval"]),
    ]
    for name, fields in forms:
        s.append(f"### {name}\n")
        s.append(table(["Field", "Entry"], [(f, "________________") for f in fields]) + "\n")
    s.append("## Part F \u2014 Mandatory Training Matrix\n")
    train_rows = []
    for e in D.EMPLOYEES[:60]:
        for _tid, tname, _freq, towner, tmins in D.TRAINING_CATALOG[:6]:
            train_rows.append((e.emp_id, e.name, tname, towner, f"{tmins} min",
                               "Completed" if tname in e.trainings else "Pending"))
    s.append(table(["Emp ID", "Name", "Training", "Owner", "Duration", "Status"], train_rows) + "\n")
    s.append("## Part G \u2014 Attestation Register\n")
    att = []
    for e in D.EMPLOYEES:
        att.append((e.emp_id, e.name, e.dept, "2026-05-01" if int(e.emp_id.split("-")[1]) % 3 else "Pending",
                    "Signed" if int(e.emp_id.split("-")[1]) % 4 else "Pending"))
    s.append(table(["Emp ID", "Name", "Department", "Attestation date", "Status"], att) + "\n")
    s.append("## Part H \u2014 Frequently Asked Questions\n")
    s.append(faq_block([
        ("Who do I contact for HR queries?", "Write to people@auroradynamics.example or reach your HR business partner."),
        ("Where is the leave policy?", "See the Leave and Attendance Policy document (HR-02)."),
        ("How do I raise a POSH complaint?", "Write to posh@auroradynamics.example; the Internal Committee handles it."),
        ("What is the notice period?", "30 to 90 days depending on your level."),
        ("How do I claim expenses?", "Use the expense claim form and the finance portal within 30 days."),
        ("Is the handbook binding?", "Yes, once attested, along with your employment contract."),
    ], repeat=4))
    s.append(f"*{D.FICTION}*\n")
    return "\n".join(s)


def doc_leave() -> str:
    s = ["# Aurora Dynamics \u2014 Leave, Attendance and Holiday Policy\n", BANNER + "\n"]
    s.append("## 1. Purpose and Scope\n")
    s.append(
        "This document defines leave entitlements, attendance expectations, holiday\n"
        "calendars and the procedures for applying for and approving leave. It applies\n"
        "to all employees across Pune, Bengaluru, Hyderabad and remote locations.\n"
    )
    s.append("## 2. Leave Entitlements\n")
    s.append(table(["Leave type", "Days per year", "Paid", "Carry-forward", "Encashable"], [
        ("Casual Leave (CL)", "12", "Yes", "No", "No"),
        ("Sick Leave (SL)", "8", "Yes", "No", "No"),
        ("Earned / Privilege Leave (EL)", "18", "Yes", "Up to 30 days", "Yes"),
        ("Maternity Leave", "26 weeks", "Yes", "No", "No"),
        ("Paternity Leave", "10 days", "Yes", "No", "No"),
        ("Bereavement Leave", "5 days", "Yes", "No", "No"),
        ("Marriage Leave", "5 days", "Yes", "No", "No"),
        ("Compensatory Off", "As earned", "Yes", "Expires in 90 days", "No"),
    ]) + "\n")
    s.append("## 3. Applying for Leave\n")
    s.append(numbered([
        "Apply through the HR portal at least two days before planned leave.",
        "Inform your manager before 10:00 on the day for sick leave.",
        "Attach a medical certificate for sick leave of three or more days.",
        "Ensure no more than three people from your team are on leave on the same day.",
        "Obtain Head of People approval for more than five consecutive days.",
        "Record handover notes for any leave longer than three days.",
    ]) + "\n")
    s.append("## 4. Attendance Rules\n")
    s.append(bullets([
        "Mark attendance in the HR portal by 10:00 AM daily.",
        "Late arrival after 10:30 AM more than four times a month triggers a written reminder.",
        "Hybrid employees must be in the office at least three days a week.",
        "Attendance records are reviewed monthly by HR.",
        "Persistent absence without approval is treated as Leave Without Pay.",
    ]) + "\n")
    s.append("## 5. Leave Without Pay and Encashment\n")
    s.append(table(["Scenario", "Rule"], [
        ("Exhausted all paid leave", "Additional absence is Leave Without Pay and deducted from salary."),
        ("Earned leave above cap", "Encashed at the basic-salary rate."),
        ("Exit with balance", "Earned leave balance is encashed in full and final settlement."),
        ("Compensatory off expiry", "Lapses after 90 days if unused."),
    ]) + "\n")
    for year, rows in D.HOLIDAYS.items():
        s.append(f"## 6.{list(D.HOLIDAYS).index(year)+1} Public Holidays {year}\n")
        s.append(f"Aurora Dynamics observes the following holidays in {year}:\n")
        s.append(table(["Date", "Holiday", "Weekday"], rows) + "\n")
    s.append("## 7. Floating Holidays\n")
    s.append(bullets([
        "Two of the listed holidays are floating and may be moved with manager approval.",
        "Floating holidays must be used within the same calendar year.",
        "If a public holiday falls on a weekend, no compensating day is given.",
        "Floating holiday requests must be raised at least five days in advance.",
    ]) + "\n")
    s.append("## 8. Team Leave Register (Sample)\n")
    reg = []
    for e in D.EMPLOYEES:
        cl, sl, el = e.leave["Casual"], e.leave["Sick"], e.leave["Earned"]
        reg.append((e.emp_id, e.name, e.dept, "12" if e.level in ("L1", "L2") else "18",
                    cl, sl, el, f"{cl+sl+el}"))
    s.append(table(["Emp ID", "Name", "Department", "EL entitlement", "CL balance",
                    "SL balance", "EL balance", "Total balance"], reg) + "\n")
    s.append("## 9. Leave Trend by Department\n")
    trend = []
    for dept, count in D.dept_headcount().items():
        for month in ["Apr", "May", "Jun", "Jul", "Aug", "Sep"]:
            trend.append((dept, month, (count + len(month)) % 14, (count * 2 + len(month)) % 20))
    s.append(table(["Department", "Month", "Leave days taken", "Leave days approved"], trend) + "\n")
    s.append("## 10. Leave Forms\n")
    s.append(table(["Field", "Entry"], [(f, "________________") for f in [
        "Employee ID", "Name", "Leave type", "From date", "To date",
        "Number of days", "Reason", "Handover notes", "Manager signature"]]))
    s.append("\n## 11. Frequently Asked Questions\n")
    s.append(faq_block([
        ("How many casual leave days do I get?", "12 casual leave days per year, which lapse at year end."),
        ("Can I carry forward earned leave?", "Yes, up to 30 days; anything above is encashed."),
        ("What if I fall sick during leave?", "Inform your manager and convert the leave to sick leave where eligible."),
        ("Is sick leave paid?", "Yes, up to eight days per year."),
        ("How do I move a floating holiday?", "Raise a request at least five days ahead for manager approval."),
        ("Do holidays carry over?", "No, holidays must be used within the calendar year."),
        ("Can I encash casual leave?", "No, casual leave is not encashable."),
    ], repeat=5))
    s.append("## 12. Revision History\n")
    s.append(table(["Version", "Date", "Author", "Change"], [
        ("1.0", "2024-04-01", "Head of People", "Initial issue"),
        ("2.0", "2025-04-01", "Head of People", "Holiday list updated"),
        ("3.0", "2026-04-01", "Head of People", "Floating holiday clause added"),
    ]) + "\n")
    s.append(f"*{D.FICTION}*\n")
    return "\n".join(s)


def doc_directory() -> str:
    s = ["# Aurora Dynamics \u2014 Employee Directory and Personnel Records\n", BANNER + "\n"]
    s.append("## 1. Introduction\n")
    s.append(
        "This directory contains the personnel record of every employee in the demo\n"
        "subset. Each profile includes role, contact and asset details. Salary details\n"
        "appear only where the reader is authorised to see them.\n"
    )
    s.append("## 2. How to Read a Profile\n")
    s.append(bullets([
        "Employee ID format is AD-XXXX.",
        "Work emails follow firstname.lastname@auroradynamics.example.",
        "Level maps to a salary band described in the payroll document.",
        "Manager is the direct reporting line.",
    ]) + "\n")
    s.append("## 3. Summary Tables\n")
    s.append("### 3.1 Roster by Department\n")
    s.append(table(["Department", "Headcount"], D.dept_headcount().items()) + "\n")
    s.append("### 3.2 Roster by Location\n")
    loc = {}
    for e in D.EMPLOYEES:
        loc[e.location] = loc.get(e.location, 0) + 1
    s.append(table(["Location", "Headcount"], sorted(loc.items(), key=lambda kv: -kv[1])) + "\n")
    s.append("### 3.3 Contact Register\n")
    s.append(table(["Emp ID", "Name", "Work email", "Work phone"],
                   [(e.emp_id, e.name, e.email, e.phone) for e in D.EMPLOYEES]) + "\n")
    s.append("## 4. Employee Profiles\n")
    for i, e in enumerate(D.EMPLOYEES, 1):
        s.append(f"### 4.{i} {e.emp_id} \u2014 {e.name}\n")
        s.append(profile_table(e) + "\n")
        s.append("**Asset assignment.**\n")
        s.append(table(["Asset", "Detail"], [(a.split(":")[0], a.split(":", 1)[1].strip()) for a in e.assets]) + "\n")
        s.append("**Training record.**\n")
        s.append(table(["Training", "Status"], [(t, "Completed") for t in e.trainings]) + "\n")
        s.append("**Appraisal history.**\n")
        s.append(table(["Year", "Rating"], [(a["year"], a["rating"]) for a in e.appraisals]) + "\n")
        s.append("**Leave balance.**\n")
        s.append(table(["Leave type", "Balance"], e.leave.items()) + "\n")
    s.append("## 5. Emergency Contact Register\n")
    s.append(table(["Emp ID", "Name", "Emergency contact", "Phone"],
                   [(e.emp_id, e.name, e.emergency_name, e.emergency_phone) for e in D.EMPLOYEES]) + "\n")
    s.append("## 6. Asset Custody Register\n")
    s.append(table(["Asset ID", "Type", "Assigned to", "Emp ID", "Warranty", "Condition"],
                   [(a["asset_id"], a["type"], a["assigned_to"], a["emp_id"], a["warranty"], a["condition"])
                    for a in D.ASSETS]) + "\n")
    s.append(f"*{D.FICTION}*\n")
    return "\n".join(s)


def doc_payroll() -> str:
    s = ["# Aurora Dynamics \u2014 Payroll and Salary Structure\n", BANNER + "\n"]
    s.append("## 1. Pay Cycle\n")
    s.append(bullets([
        "Salary is paid monthly on the last working day.",
        "The payroll cut-off is the 24th of each month.",
        "If the last day is a holiday, salary is credited the previous working day.",
        "Salary is credited by NEFT to the registered bank account.",
    ]) + "\n")
    s.append("## 2. Salary Components\n")
    s.append(table(["Component", "Share of CTC", "Notes"], [
        ("Basic Salary", "40%", "Fully taxable"),
        ("HRA", "20%", "50% for metro employees"),
        ("Special Allowance", "30%", "Fully taxable"),
        ("Employer PF", "12% of Basic", "Statutory"),
        ("Gratuity provision", "4.81% of Basic", "Payable after 5 years"),
        ("Group insurance", "18,000 per year", "Employer paid"),
    ]) + "\n")
    s.append("## 3. Salary Bands by Level\n")
    s.append(table(["Level", "Role family", "CTC range"], [
        ("L1", "Trainee / Intern", "2.5 to 4.0 LPA"),
        ("L2", "Associate", "5.0 to 9.0 LPA"),
        ("L3", "Engineer / Executive", "10.0 to 16.0 LPA"),
        ("L4", "Senior Specialist", "18.0 to 28.0 LPA"),
        ("L5", "Lead / Manager", "30.0 to 45.0 LPA"),
        ("L6", "Head of Function", "50.0 to 75.0 LPA"),
        ("L7", "Executive", "80.0 to 120.0 LPA"),
    ]) + "\n")
    s.append("## 4. Variable Pay and Bonuses\n")
    s.append(bullets([
        "Variable pay is paid after the annual cycle using a rating multiplier.",
        "Rating 5 pays 120 percent, rating 4 pays 100 percent, rating 3 pays 70 percent.",
        "A festival bonus of one month's basic is paid in October after 12 months of service.",
        "Joining bonuses apply only to L4 and above with a 12-month clawback.",
    ]) + "\n")
    s.append("## 5. Statutory Deductions\n")
    s.append(table(["Deduction", "Rate", "Notes"], [
        ("Employee PF", "12% of Basic", "Matched by employer"),
        ("Professional Tax", "200 per month", "Maharashtra rules"),
        ("TDS", "As per slab", "Based on declared investments"),
    ]) + "\n")
    s.append("## 6. Individual Salary Structure Sheets\n")
    for i, e in enumerate(D.EMPLOYEES, 1):
        s.append(f"### 6.{i} {e.emp_id} \u2014 {e.name}\n")
        s.append(table(["Component", "Annual", "Monthly"], [
            ("Basic", money(e.basic), money(e.basic / 12)),
            ("HRA", money(e.hra), money(e.hra / 12)),
            ("Special Allowance", money(e.special), money(e.special / 12)),
            ("Employer PF", money(e.employer_pf), money(e.employer_pf / 12)),
            ("Gratuity provision", money(e.gratuity), money(e.gratuity / 12)),
            ("Fixed pay", money(e.fixed), money(e.fixed / 12)),
            ("Variable pay", money(e.variable), money(e.variable / 12)),
            ("Total CTC", money(e.ctc), money(e.ctc / 12)),
        ]) + "\n")
        gross = e.basic + e.hra + e.special
        pf = e.basic * 0.12
        pt = 200 * 12
        tds = max(0, (e.ctc - 600000) * 0.15)
        s.append("**Monthly deduction preview.**\n")
        s.append(table(["Item", "Monthly"], [
            ("Gross", money(gross / 12)),
            ("Employee PF", money(pf / 12)),
            ("Professional tax", "200"),
            ("Estimated TDS", money(tds / 12)),
            ("Net (indicative)", money((gross - pf - pt - tds) / 12)),
        ]) + "\n")
    s.append("## 7. Payroll Calendar\n")
    s.append(table(["Date", "Activity"], [
        ("1st", "Payroll period opens"),
        ("24th", "Payroll cut-off; inputs frozen"),
        ("25th-28th", "Validation and approvals"),
        ("Last working day", "Salary credited and payslips released"),
    ]) + "\n")
    s.append("## 8. Bank Mandate Register\n")
    s.append(table(["Emp ID", "Name", "Bank", "Account", "IFSC"],
                   [(e.emp_id, e.name, e.bank, e.account, e.ifsc) for e in D.EMPLOYEES]) + "\n")
    s.append("## 9. Frequently Asked Questions\n")
    s.append(faq_block([
        ("When is salary credited?", "On the last working day of each month."),
        ("What is the payroll cut-off?", "The 24th of the month."),
        ("How is variable pay calculated?", "It is a share of CTC paid on the annual rating multiplier."),
        ("Where do I find my payslip?", "In the HR portal, available for the last two financial years."),
        ("Who do I contact for payroll issues?", "Write to payroll@auroradynamics.example."),
    ], repeat=4))
    s.append(f"*{D.FICTION}*\n")
    return "\n".join(s)
