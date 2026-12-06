"""Wrap known legal numbers in <span data-v="key"> and include /values.js.
Usage: python3 tools/mark_values.py  (idempotent)"""
import re, glob, os
ROOT = os.path.join(os.path.dirname(__file__), "..", "public")
# (file glob relative to public, [(literal number as written, key)])
MAP = [
  ("**/Step6c.html", [("710", "permit_fee_nursing+dependency_assessment_fee"), ("370", "permit_fee_nursing"), ("340", "dependency_assessment_fee")]),
  ("**/Step4c.html", [("248", "care_hour_value")]),
  ("caregivers/*.html", [("150%", "weekly_rest_pay_rate"), ("25%", "deduction_total_cap"), ("12.5%", "pension_replacement_total_rate"),
                         ("6.5%", "pension_employer_component_rate"), ("6%", "severance_employer_component"), ("1.5", "sick_accrual_monthly"),
                         ("90", "sick_balance_cap"), ("16", "vacation_days_gross_years_1_5"), ("25", "weekly_rest_hours")]),
  ("**/Step5.html", [("60", "btl_appeal_days")]),
  ("**/Step10a.html", [("60", "permit_renewal_days_before")]),
  ("**/Step10b.html", [("30", "hospitalization_termination_days")]),
  ("**/Step10c.html", [("90", "new_employer_search_days"), ("7", "post_employment_stay_days")]),
  ("**/Step4c.html", [("17", "care_hours_level_3_cash"), ("14", "care_hours_level_3")]),
  ("D2.html", [("60%", "special_services_min_disability_with_general"), ("75%", "special_services_min_disability"), ("112%", "special_services_committee_threshold"), ("100%", "child_allowance_min_rate_for_permit"), ("17", "idf_companion_hours_min")]),
  ("D5.html", [("112%", "special_services_committee_threshold"), ("60", "permit_renewal_days_before"), ("63", "worker_max_stay_months"), ("4", "permit_max_years")]),
  ("D4.html", [("1,943", "special_services_50"), ("4,501", "special_services_112"), ("7,181", "special_services_188"), ("9,126", "special_services_235")]),
]
def mark_text(text, lit, key):
    """lit may end with '%' (only numbers followed by %) and may contain '.' (matches . or , as decimal mark)."""
    pct = lit.endswith("%"); core = lit.rstrip("%")
    p = re.escape(core).replace(r"\.", "[.,]")
    pat = re.compile(r"(?<![\d.,\w>])(" + p + r")(?![\d]|[.,]\d)" + (r"(?=\s?%)" if pct else r"(?!\w)"))
    return pat.sub(lambda m: f'<span data-v="{key}">{m.group(1)}</span>', text)
def process(path, pairs):
    s = open(path, encoding="utf-8").read(); orig = s
    head, body = s.split("<body", 1) if "<body" in s else ("", s)
    parts = re.split(r"(<script[\s\S]*?</script>|<style[\s\S]*?</style>|<[^>]+>)", body)
    n = 0
    for i in range(0, len(parts), 2):
        t = parts[i]
        if i > 0 and parts[i - 1].startswith("<span data-v="):
            continue
        for lit, key in pairs:
            new = mark_text(t, lit, key); n += new != t; t = new
        parts[i] = t
    body = "".join(parts)
    s = (head + "<body" + body) if head else body
    if 'src="/values.js"' not in s and "data-v=" in s:
        s = s.replace("</body>", '<script src="/values.js" defer></script>\n</body>', 1)
    if s != orig: open(path, "w", encoding="utf-8").write(s)
    return s.count("data-v=")
for g, pairs in MAP:
    for f in sorted(glob.glob(os.path.join(ROOT, g), recursive=True)):
        print(os.path.relpath(f, ROOT), process(f, pairs))
