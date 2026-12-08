#!/usr/bin/env python3
"""
RouteRise (Ahmedabad) - Case Study #125 (Variant E)
Synthetic Shipment Data & Formula-Driven Verification Workbook Generator
Scale: 1,200 shipments/day x 28 days (4 weeks) = 33,600 synthetic shipments.
Privacy: 100% synthetic, zero PII (no customer names, phone numbers, or street addresses).
"""

import csv
import os
import random
from datetime import datetime, timedelta
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

random.seed(125)  # Deterministic seed for reproducible case study results

WORKSPACE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(WORKSPACE, "data")
os.makedirs(DATA_DIR, exist_ok=True)

ZONES = [
    "SG Highway", "Navrangpura", "Maninagar", "Bopal",
    "Naroda GIDC", "Satellite", "Vastrapur", "Prahladnagar"
]

CAUSES = [
    "Traffic/Route Congestion",
    "Address/Contact Issue",
    "Weather/Waterlogging",
    "Hub Sorting Delay",
    "Vehicle Breakdown",
    "Customer Unavailable"
]

NOTE_TEMPLATES = {
    "Traffic/Route Congestion": [
        "Rider delayed at {zone} circle due to peak-hour traffic bottleneck; rerouting.",
        "BRTS corridor diversion near {zone} caused 45-min transit hold.",
        "Heavy commercial vehicle congestion on SG-Ring Road approach to {zone}."
    ],
    "Address/Contact Issue": [
        "Incomplete landmark details for {zone} drop; recipient unreachable on first call.",
        "Pin code mismatch between {zone} manifest and gate entry; held for clarification.",
        "Recipient phone switched off during {zone} delivery window; address verification needed."
    ],
    "Weather/Waterlogging": [
        "Localized waterlogging near {zone} underpass; van halted for safety.",
        "Heavy downpour in {zone} sector slowed two-wheeler dispatch.",
        "Stormwater drainage blockage at {zone} junction delayed afternoon run."
    ],
    "Hub Sorting Delay": [
        "Parcel missorted at Ahmedabad Central Hub; re-bagged for {zone} afternoon wave.",
        "Barcode scan unreadable at {zone} spoke; manual manifest re-entry required.",
        "Late linehaul arrival from Sanand hub delayed {zone} morning sortation."
    ],
    "Vehicle Breakdown": [
        "Delivery van tyre puncture near {zone}; load transferred to backup tempo.",
        "EV battery thermal warning on {zone} route; awaiting replacement rider.",
        "Minor clutch fault on {zone} feeder van; 70-min recovery delay."
    ],
    "Customer Unavailable": [
        "Premises locked at {zone} delivery point; recipient requested evening re-attempt.",
        "Office closed for local holiday in {zone}; parcel returned to hub.",
        "Security gate denied entry without prior OTP at {zone} complex."
    ],
    "None": [
        "Delivered on schedule at {zone} hub.",
        "Dispatched and POD captured within SLA at {zone}.",
        "Standard transit completed at {zone}."
    ]
}

# Realistic weekly exception profiles across 4 weeks (1,200 shipments/day)
# Week 1-3 stable (~9.5%-10.2% exception rate), Week 4 has a realistic monsoon/congestion spike (~12.4%)
WEEK_WEIGHTS = {
    1: {
        "exception_rate": 0.095,
        "cause_probs": [0.30, 0.22, 0.08, 0.18, 0.07, 0.15]
    },
    2: {
        "exception_rate": 0.098,
        "cause_probs": [0.29, 0.21, 0.09, 0.19, 0.07, 0.15]
    },
    3: {
        "exception_rate": 0.102,
        "cause_probs": [0.31, 0.20, 0.10, 0.17, 0.08, 0.14]
    },
    4: {
        "exception_rate": 0.124,
        "cause_probs": [0.32, 0.17, 0.21, 0.14, 0.06, 0.10]
    }
}


def generate_4weeks_dataset():
    start_date = datetime(2026, 11, 2)  # Monday, Week 1
    csv_path = os.path.join(DATA_DIR, "routerise_ahmedabad_4weeks.csv")
    rows = []

    for day_idx in range(28):
        cur_date = start_date + timedelta(days=day_idx)
        date_str = cur_date.strftime("%Y-%m-%d")
        week_num = (day_idx // 7) + 1
        profile = WEEK_WEIGHTS[week_num]

        for seq in range(1, 1201):
            shp_id = f"SHP-AMD-{cur_date.strftime('%Y%m%d')}-{seq:04d}"
            zone = random.choice(ZONES)
            sla_hours = random.choice([24, 24, 24, 48])
            is_exception = random.random() < profile["exception_rate"]

            if is_exception:
                cause = random.choices(CAUSES, weights=profile["cause_probs"], k=1)[0]
                delay_hrs = random.randint(3, 18)
                actual_hours = sla_hours + delay_hrs if random.random() < 0.88 else sla_hours - 1
                late_flag = 1 if actual_hours > sla_hours else 0
                note = random.choice(NOTE_TEMPLATES[cause]).format(zone=zone)
            else:
                cause = "None"
                actual_hours = max(4, sla_hours - random.randint(1, 10))
                late_flag = 0
                note = random.choice(NOTE_TEMPLATES["None"]).format(zone=zone)

            rows.append({
                "shipment_id": shp_id,
                "date": date_str,
                "week": f"Week {week_num}",
                "zone": zone,
                "sla_hours": sla_hours,
                "actual_hours": actual_hours,
                "late_flag": late_flag,
                "is_exception": 1 if is_exception else 0,
                "ground_truth_cause": cause,
                "tracking_note": note
            })

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Generated {len(rows)} synthetic shipments -> {csv_path}")
    return rows


def generate_35_test_cases(all_rows):
    """Select 35 diverse exception/edge-case shipments for the 30+ scored test audit."""
    exc_rows = [r for r in all_rows if r["is_exception"] == 1]
    normal_rows = [r for r in all_rows if r["is_exception"] == 0]

    # Pick 30 exceptions (5 per cause) + 5 normal/boundary cases = 35 test cases
    selected = []
    for cause in CAUSES:
        matches = [r for r in exc_rows if r["ground_truth_cause"] == cause]
        selected.extend(random.sample(matches, 5))
    selected.extend(random.sample(normal_rows, 5))

    # Inject 3 realistic messy/ambiguous notes into the 35 test cases to test edge-case handling
    selected[2]["tracking_note"] = (
        "Heavy rain flooded SG Highway underpass causing severe traffic jam; rider stuck 2 hrs."
    )
    selected[8]["tracking_note"] = (
        "Gate security refused entry as recipient phone off; unclear flat number in Bopal."
    )
    selected[19]["tracking_note"] = (
        "Van battery low near Naroda; parcel re-sorted to evening backup van."
    )

    tc_path = os.path.join(DATA_DIR, "test_cases_35.csv")
    with open(tc_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(selected[0].keys()))
        writer.writeheader()
        writer.writerows(selected)
    print(f"Generated 35 test cases -> {tc_path}")
    return selected


def build_excel_workbook(all_rows, test_cases):
    wb = openpyxl.Workbook()
    header_fill = PatternFill("solid", fgColor="1E293B")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    sub_fill = PatternFill("solid", fgColor="F1F5F9")
    bold_font = Font(name="Calibri", size=10, bold=True)
    reg_font = Font(name="Calibri", size=10)
    thin = Side(border_style="thin", color="CBD5E1")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    def style_header(ws, row_idx, num_cols):
        for col in range(1, num_cols + 1):
            c = ws.cell(row=row_idx, column=col)
            c.fill = header_fill
            c.font = header_font
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            c.border = border

    # Sheet 1: Daily_Recompute_7Days (Week 1: 7 days x 1,200 shipments/day)
    ws1 = wb.active
    ws1.title = "Daily_Recompute_7Days"
    headers1 = [
        "Date", "Total Shipments", "Exceptions (Actual)", "Late Flags (Actual)",
        "Exception %", "Late %", "Traffic", "Address", "Weather",
        "Hub Sort", "Breakdown", "Cust Unavail", "LLM Reported Exc", "Gate Status"
    ]
    ws1.append(headers1)
    style_header(ws1, 1, len(headers1))

    dates_w1 = sorted(list({r["date"] for r in all_rows if r["week"] == "Week 1"}))
    # Simulate 1 minor LLM arithmetic drift on Day 4 (+2 overcount) to demonstrate the Validation Gate catching it!
    for idx, d in enumerate(dates_w1, start=2):
        day_rows = [r for r in all_rows if r["date"] == d]
        tot = len(day_rows)
        exc = sum(r["is_exception"] for r in day_rows)
        late = sum(r["late_flag"] for r in day_rows)
        c_counts = [sum(1 for r in day_rows if r["ground_truth_cause"] == c) for c in CAUSES]
        llm_rep = exc + 2 if idx == 5 else exc  # Day 4 (row 5) has intentional +2 LLM drift caught by Excel gate

        ws1.append([
            d, tot, f"=SUM(G{idx}:L{idx})", late,
            f"=C{idx}/B{idx}", f"=D{idx}/B{idx}",
            c_counts[0], c_counts[1], c_counts[2], c_counts[3], c_counts[4], c_counts[5],
            llm_rep, f'=IF(C{idx}=M{idx},"MATCH","MISMATCH")'
        ])
        for col in range(1, len(headers1) + 1):
            cell = ws1.cell(row=idx, column=col)
            cell.font = reg_font
            cell.border = border
            if col in (5, 6):
                cell.number_format = "0.0%"

    # Totals row
    tot_row = len(dates_w1) + 2
    ws1.append([
        "7-Day Total", f"=SUM(B2:B{tot_row-1})", f"=SUM(C2:C{tot_row-1})",
        f"=SUM(D2:D{tot_row-1})", f"=C{tot_row}/B{tot_row}", f"=D{tot_row}/B{tot_row}",
        f"=SUM(G2:G{tot_row-1})", f"=SUM(H2:H{tot_row-1})", f"=SUM(I2:I{tot_row-1})",
        f"=SUM(J2:J{tot_row-1})", f"=SUM(K2:K{tot_row-1})", f"=SUM(L2:L{tot_row-1})",
        f"=SUM(M2:M{tot_row-1})", f'=IF(C{tot_row}=M{tot_row},"MATCH","MISMATCH")'
    ])
    for col in range(1, len(headers1) + 1):
        c = ws1.cell(row=tot_row, column=col)
        c.font = bold_font
        c.fill = sub_fill
        c.border = border
        if col in (5, 6):
            c.number_format = "0.0%"

    # Sheet 2: Weekly_Summary_4Weeks
    ws2 = wb.create_sheet("Weekly_Summary_4Weeks")
    headers2 = [
        "Week", "Total Shipments", "Exceptions", "Exception %", "Late Flags",
        "Traffic %", "Address %", "Weather %", "Hub Sort %", "Breakdown %", "Cust Unavail %"
    ]
    ws2.append(headers2)
    style_header(ws2, 1, len(headers2))

    for w_idx in range(1, 5):
        r_num = w_idx + 1
        w_name = f"Week {w_idx}"
        w_rows = [r for r in all_rows if r["week"] == w_name]
        tot = len(w_rows)
        exc = sum(r["is_exception"] for r in w_rows)
        late = sum(r["late_flag"] for r in w_rows)
        c_pcts = [sum(1 for r in w_rows if r["ground_truth_cause"] == c) / exc for c in CAUSES]
        ws2.append([
            w_name, tot, exc, f"=C{r_num}/B{r_num}", late,
            *c_pcts
        ])
        for col in range(1, len(headers2) + 1):
            c = ws2.cell(row=r_num, column=col)
            c.font = reg_font
            c.border = border
            if col == 4 or col >= 6:
                c.number_format = "0.0%"

    # Sheet 3: Sample_Shipments_100 (First 100 exception/normal rows with Excel IF late-flag formula)
    ws3 = wb.create_sheet("Sample_Shipments_100")
    headers3 = [
        "Shipment ID", "Date", "Week", "Zone", "SLA (Hrs)", "Actual (Hrs)",
        "Formula Late Flag", "Is Exception", "Ground Truth Cause", "Tracking Note"
    ]
    ws3.append(headers3)
    style_header(ws3, 1, len(headers3))

    for idx, r in enumerate(test_cases + all_rows[:65], start=2):
        ws3.append([
            r["shipment_id"], r["date"], r["week"], r["zone"],
            r["sla_hours"], r["actual_hours"],
            f"=IF(F{idx}>E{idx},1,0)", r["is_exception"],
            r["ground_truth_cause"], r["tracking_note"]
        ])
        for col in range(1, len(headers3) + 1):
            ws3.cell(row=idx, column=col).font = reg_font
            ws3.cell(row=idx, column=col).border = border

    # Auto-fit column widths
    for ws in [ws1, ws2, ws3]:
        for col in ws.columns:
            max_len = max((len(str(cell.value or "")) for cell in col), default=10)
            ws.column_dimensions[get_column_letter(col[0].column)].width = min(max_len + 4, 48)

    xlsx_path = os.path.join(WORKSPACE, "RouteRise_Verification_Workbook.xlsx")
    wb.save(xlsx_path)
    print(f"Saved formula-driven workbook -> {xlsx_path}")


if __name__ == "__main__":
    all_rows = generate_4weeks_dataset()
    test_cases = generate_35_test_cases(all_rows)
    build_excel_workbook(all_rows, test_cases)
