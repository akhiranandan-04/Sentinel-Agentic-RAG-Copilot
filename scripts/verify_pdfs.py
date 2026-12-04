"""Validate the generated PDFs: page count, range, and readable text."""

from pathlib import Path
import sys

try:
    from pypdf import PdfReader
except ImportError:  # pragma: no cover
    from PyPDF2 import PdfReader

PDF_DIR = Path("company_docs_pdf")
MIN_PAGES, MAX_PAGES = 50, 150

# Each PDF must contain these facts somewhere (case-insensitive).
EXPECTED = {
    "00_company_overview.pdf": ["aurora dynamics", "meera raghavan", "engineering", "\u20b9"],
    "01_employee_handbook_hr_policy.pdf": ["probation", "notice period", "posh", "grievance"],
    "02_leave_and_attendance_policy.pdf": ["casual leave", "sick leave", "floating"],
    "03_employee_directory.pdf": ["ad-1008", "tanmay bhat", "emergency contact", "\u20b9"],
    "04_payroll_and_salary_structure.pdf": ["payroll", "basic", "tds", "\u20b9"],
    "05_payments_and_expense_reimbursement.pdf": ["vendor", "reimbursement", "net 30", "\u20b9"],
    "06_it_security_policy.pdf": ["multi-factor authentication", "password", "control"],
    "07_benefits_insurance_and_gratuity.pdf": ["gratuity", "health", "provident fund", "\u20b9"],
    "08_code_of_conduct.pdf": ["conflicts of interest", "gifts", "attestation"],
}

ok = True
print(f"{'file':<44}{'pages':>7} {'range':<6} {'chars':>9}  missing")
for pdf_path in sorted(PDF_DIR.glob("*.pdf")):
    reader = PdfReader(str(pdf_path))
    n = len(reader.pages)
    in_range = MIN_PAGES <= n <= MAX_PAGES
    text = "".join((page.extract_text() or "") for page in reader.pages).lower()
    missing = [t for t in EXPECTED.get(pdf_path.name, []) if t not in text]
    ok = ok and in_range and not missing
    print(f"{pdf_path.name:<44}{n:>7} {'OK' if in_range else 'OUT':<6} "
          f"{len(text):>9}  {missing if missing else '-'}")

print("\nResult:", "ALL PASS" if ok else "FAILURES PRESENT")
sys.exit(0 if ok else 1)
