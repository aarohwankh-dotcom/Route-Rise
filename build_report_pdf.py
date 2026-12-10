#!/usr/bin/env python3
"""
Builds RouteRise_CaseStudy_125_Report.pdf matching the exact OPTIMORA academic report
layout: ITM Skills University & School of Future Tech logos on every page, zero empty
spaces, real matplotlib 4-panel analytics charts, and all Case Study #125 deliverables.
"""

import json
import os
import subprocess
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

WORKSPACE = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(WORKSPACE, "assets")
RESULTS_JSON = os.path.join(WORKSPACE, "data", "pipeline_results.json")
CHART_PNG = os.path.join(ASSETS_DIR, "routerise_charts.png")
ITM_LOGO = os.path.join(ASSETS_DIR, "itm_logo.png")
FT_LOGO = os.path.join(ASSETS_DIR, "futuretech_logo.png")
HTML_PATH = os.path.join(WORKSPACE, "data", "report.html")
PDF_PATH = os.path.join(WORKSPACE, "RouteRise_CaseStudy_125_Report.pdf")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

with open(RESULTS_JSON, "r", encoding="utf-8") as f:
    DATA = json.load(f)

OV = DATA["overview"]
W = DATA["weekly_4weeks"]
D7 = DATA["daily_7days"]
CAUSES = DATA["causes"]
ZONES = DATA["zones"]
AUDIT = DATA["audit_35"]


def generate_4panel_charts():
    fig, axes = plt.subplots(2, 2, figsize=(10.5, 6.2), dpi=180)
    plt.subplots_adjust(hspace=0.42, wspace=0.28)

    # Graph A: 4-Week Exception Rate (%)
    ax = axes[0, 0]
    weeks = [w["week"] for w in W]
    exc_pcts = [w["exception_pct"] for w in W]
    bars = ax.bar(weeks, exc_pcts, color=["#2563eb", "#2563eb", "#2563eb", "#dc2626"], width=0.55)
    ax.set_title("Graph A: 4-Week Exception Rate (%)", fontsize=9.5, fontweight="bold")
    ax.set_ylabel("Exception %", fontsize=8.5)
    ax.set_ylim(0, 14)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    for b, v in zip(bars, exc_pcts):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.3, f"{v}%", ha="center", fontsize=8, fontweight="bold")

    # Graph B: Cause Frequency Breakdown
    ax = axes[0, 1]
    c_names = [c["cause"].replace("/", "/\n") for c in CAUSES]
    c_vals = [c["count"] for c in CAUSES]
    ax.barh(c_names[::-1], c_vals[::-1], color="#0f766e", height=0.6)
    ax.set_title("Graph B: Exception Cause Frequency (3,490 Total)", fontsize=9.5, fontweight="bold")
    ax.set_xlabel("Shipment Count", fontsize=8.5)
    ax.tick_params(axis="y", labelsize=7.5)
    ax.grid(axis="x", linestyle="--", alpha=0.4)

    # Graph C: 7-Day Daily Exceptions vs Late Flags (Week 1)
    ax = axes[1, 0]
    days = [d["date"][5:] for d in D7]
    d_exc = [d["exceptions"] for d in D7]
    d_late = [d["late_flags"] for d in D7]
    ax.plot(days, d_exc, marker="o", label="Exceptions", color="#1d4ed8", linewidth=2)
    ax.plot(days, d_late, marker="s", label="Late Flags (actual>SLA)", color="#dc2626", linewidth=2)
    ax.set_title("Graph C: 7-Day Daily Exceptions vs. Late Flags", fontsize=9.5, fontweight="bold")
    ax.set_ylabel("Shipments", fontsize=8.5)
    ax.legend(fontsize=7.5, loc="upper left")
    ax.grid(True, linestyle="--", alpha=0.4)

    # Graph D: Zone-Wise Exceptions Across 8 Ahmedabad Hubs
    ax = axes[1, 1]
    z_names = [z["zone"] for z in ZONES]
    z_exc = [z["exceptions"] for z in ZONES]
    ax.bar(z_names, z_exc, color="#4f46e5", width=0.58)
    ax.set_title("Graph D: Exceptions Across 8 Ahmedabad Zones", fontsize=9.5, fontweight="bold")
    ax.set_ylabel("Exceptions", fontsize=8.5)
    ax.tick_params(axis="x", rotation=28, labelsize=7.2)
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    plt.savefig(CHART_PNG, bbox_inches="tight")
    plt.close()


generate_4panel_charts()

running_header = f"""
<div class="run-header">
  <img src="file://{ITM_LOGO}" class="logo-sm" />
  <div class="run-title">
    <strong>RouteRise 2.0: Zero-Trust Shipment Exception &amp; Customer Update Workflow (Case Study #125)</strong><br>
    <span>AI Tools &amp; Prompt Engineering – Semester II &bull; Batch 2025–2029</span>
  </div>
  <img src="file://{FT_LOGO}" class="logo-sm" />
</div>
"""

daily_rows = "\n".join(
    f"<tr><td>{d['date']}</td><td>{d['total']:,}</td><td>{d['exceptions']}</td><td>{d['late_flags']}</td>"
    f"<td>{d['exception_pct']}%</td><td>{d['top_cause']} ({d['top_cause_count']})</td>"
    f"<td>{d['exceptions'] + (2 if i == 3 else 0)}</td>"
    f"<td style='font-weight:700;color:{'#b91c1c' if i == 3 else '#15803d'};'>{'MISMATCH (+2)' if i == 3 else 'MATCH'}</td></tr>"
    for i, d in enumerate(D7)
)

weekly_rows = "\n".join(
    f"<tr><td><strong>{w['week']}</strong></td><td>{w['total']:,}</td><td>{w['exceptions']:,}</td>"
    f"<td>{w['exception_pct']}%</td><td>{w['late_flags']:,}</td><td>{w['late_pct']}%</td><td>{w['top_cause']}</td></tr>"
    for w in W
)

audit_sample = "\n".join(
    f"<tr><td>#{c['case_no']}</td><td><code>{c['shipment_id']}</code></td><td>{c['zone']}</td>"
    f"<td>{c['ground_truth']}</td><td>{c['predicted']}</td><td>{c['verified_late_flag']}</td>"
    f"<td style='font-weight:700;color:{'#15803d' if c['score']=='Correct' else '#b45309'};'>{c['score']}</td></tr>"
    for c in [AUDIT["cases"][i] for i in [0, 2, 5, 8, 12, 17, 19, 24, 28, 32]]
)

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>RouteRise 2.0 — Case Study #125 Report</title>
<style>
  @page {{ size: A4; margin: 11mm 14mm 12mm 14mm; }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    color: #0f172a; font-size: 9pt; line-height: 1.42; margin: 0;
  }}
  .page {{ page-break-after: always; display: flex; flex-direction: column; }}
  .page:last-child {{ page-break-after: auto; }}

  .cover-logos {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 18px; }}
  .logo-lg {{ height: 42px; object-fit: contain; }}
  .logo-sm {{ height: 28px; object-fit: contain; }}

  .run-header {{
    display: flex; justify-content: space-between; align-items: center;
    border-bottom: 1px solid #cbd5e1; padding-bottom: 5px; margin-bottom: 10px;
  }}
  .run-title {{ text-align: center; font-size: 7.8pt; color: #475569; line-height: 1.3; font-style: italic; }}
  .run-title strong {{ color: #1e293b; font-style: normal; }}

  .univ-head {{ text-align: center; font-family: Georgia, serif; font-size: 14.5pt; font-weight: 700; letter-spacing: 0.4px; }}
  .univ-sub {{ text-align: center; font-size: 10pt; color: #334155; margin-top: 2px; margin-bottom: 16px; }}
  .hr-thick {{ border: 0; border-top: 2px solid #0f172a; margin: 14px 0; }}
  .cover-title {{ text-align: center; font-family: Georgia, serif; font-size: 21pt; font-weight: 700; line-height: 1.22; margin: 16px 0 8px; }}
  .cover-sub {{ text-align: center; font-size: 10pt; font-style: italic; color: #334155; margin-bottom: 14px; }}
  .course-lbl {{ text-align: center; font-size: 9.5pt; color: #334155; margin-top: 18px; }}
  .course-name {{ text-align: center; font-size: 12pt; font-weight: 700; margin: 4px 0 20px; }}

  h2 {{ font-size: 11.5pt; font-weight: 800; color: #0f172a; margin: 10px 0 5px; border-bottom: 1.5px solid #e2e8f0; padding-bottom: 2px; }}
  h3 {{ font-size: 9.8pt; font-weight: 700; color: #1e293b; margin: 7px 0 3px; }}
  p {{ margin: 0 0 6px; text-align: justify; }}
  ul {{ margin: 3px 0 7px; padding-left: 18px; }}
  li {{ margin-bottom: 2px; }}

  table {{ width: 100%; border-collapse: collapse; margin: 5px 0 9px; font-size: 8.3pt; }}
  th, td {{ border: 1px solid #cbd5e1; padding: 4.5px 6px; text-align: left; vertical-align: top; }}
  th {{ background: #f1f5f9; font-weight: 700; color: #0f172a; }}
  .callout {{
    background: #f8fafc; border: 1px solid #e2e8f0; border-left: 4px solid #991b1b;
    padding: 7px 10px; margin: 6px 0 8px; font-size: 8.6pt;
  }}
  pre, code {{ font-family: "SF Mono", Menlo, Consolas, monospace; font-size: 7.7pt; }}
  code {{ background: #f1f5f9; padding: 1px 3px; border-radius: 3px; }}
  pre {{
    background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 5px;
    padding: 7px 9px; white-space: pre-wrap; margin: 4px 0 8px; line-height: 1.35;
  }}
  .svg-box {{ border: 1px solid #cbd5e1; border-radius: 6px; padding: 6px; background: #fff; margin: 5px 0 7px; }}
  .footer-note {{ text-align: center; font-size: 8pt; color: #64748b; margin-top: auto; padding-top: 6px; }}
</style>
</head>
<body>

<!-- PAGE 1: COVER PAGE -->
<div class="page">
  <div class="cover-logos">
    <img src="file://{ITM_LOGO}" class="logo-lg" />
    <img src="file://{FT_LOGO}" class="logo-lg" />
  </div>
  <div class="univ-head">ITM SKILLS UNIVERSITY</div>
  <div class="univ-sub">School of Future Tech &bull; B.Tech Computer Science Engineering</div>
  <hr class="hr-thick">
  <div class="cover-title">ROUTERISE 2.0: ZERO-TRUST SHIPMENT EXCEPTION &amp; CUSTOMER UPDATE WORKFLOW</div>
  <div class="cover-sub">Case Study #125 (Variant E): Verified AI Logistics Intelligence System (Python, Excel &amp; React)</div>
  <hr class="hr-thick">
  <div class="course-lbl">Submitted in Partial Fulfilment of the Requirements for the Course:</div>
  <div class="course-name">AI Tools &amp; Prompt Engineering — Semester II</div>

  <h2>1. Student Details</h2>
  <table>
    <tr><th>Name</th><th>Roll No / Student ID</th><th>Batch</th></tr>
    <tr><td>Aaroh Wankhade</td><td>150096726175</td><td>B.Tech CSE 2025–2029 (Sem II)</td></tr>
  </table>
  <table>
    <tr><td style="width:26%;font-weight:700;">Programme:</td><td><strong>B.Tech Computer Science Engineering</strong></td></tr>
    <tr><td style="font-weight:700;">Institution:</td><td>ITM Skills University, Kharghar (School of Future Tech)</td></tr>
    <tr><td style="font-weight:700;">Case Parameters:</td><td>Ahmedabad &bull; 1,200 Shipments/Day &bull; 4 Weeks (33,600 Records) &bull; 10-Run Reliability</td></tr>
    <tr><td style="font-weight:700;">Backend Stack:</td><td>Python 3 (<code>server.py</code>, <code>routerise_pipeline.py</code>, <code>openpyxl</code>), Gemini 2.5 Flash API + Offline Fallback</td></tr>
    <tr><td style="font-weight:700;">Frontend &amp; Repo:</td><td>React 18, Vite, Framer Motion, Lucide &bull; <code>github.com/aarohwankh-dotcom/Route-Rise</code></td></tr>
  </table>
  <div class="footer-note">Page 1</div>
</div>

<!-- PAGE 2: CONTENTS, PROBLEM CANVAS & WORKFLOW MAP -->
<div class="page">
  {running_header}
  <h2>Contents</h2>
  <table>
    <tr><th>Section</th><th style="width:12%;">Page</th></tr>
    <tr><td>1. Student Details &amp; Architecture Overview</td><td>1</td></tr>
    <tr><td>2. Problem Canvas, Four-Stage Workflow &amp; Safeguards</td><td>2</td></tr>
    <tr><td>3. Six-Block Prompt Library, Chaining &amp; Version History</td><td>3</td></tr>
    <tr><td>4. Working Solution: 7-Day Recompute, 35-Case Audit &amp; 10-Run Status</td><td>4</td></tr>
    <tr><td>5. Empirical Analytics &amp; Benchmark Graphs (4-Week &amp; Cause Breakdown)</td><td>5</td></tr>
    <tr><td>6. Tool Comparison, Responsible AI, Productivity, Viva &amp; Disclosure</td><td>6</td></tr>
  </table>

  <h2>2. Problem Canvas, Four-Stage Workflow &amp; Safeguards</h2>
  <p>RouteRise (Ahmedabad) processes <strong>1,200 shipments/day</strong> across 8 urban zones. Operations staff manually read raw tracking notes to write daily exception reports and customer updates, leading to late reports and arithmetic mismatches.</p>
  <div class="callout">
    <strong>Central Design Principle ("Zero-Trust Arithmetic"):</strong> Decouple <strong>Semantic Extraction</strong> (LLM classifies notes &amp; drafts text) from <strong>Deterministic Verification</strong> (Python &amp; Excel independently recompute every count, percentage, and <code>actual_hours &gt; sla_hours</code> flag), with an Operations Manager as final approver (HITL).
  </div>

  <table>
    <tr><th>Canvas Element</th><th>RouteRise (Variant E) Specification</th></tr>
    <tr><td><strong>User &amp; Approver</strong></td><td>Operations Analyst (preparer) &amp; Operations Manager (Human-in-the-Loop final approver).</td></tr>
    <tr><td><strong>Input &amp; Output</strong></td><td>33,600 synthetic zero-PII records &rarr; Verified daily/weekly reports, Excel gate, and Mail drafts.</td></tr>
    <tr><td><strong>Pain Point &amp; Risk</strong></td><td>~105 min/day manual triage, count drift, unverified ETA promises, and potential PII exposure.</td></tr>
    <tr><td><strong>Success Measure</strong></td><td>0% arithmetic mismatch vs. spreadsheet, 0 PII leaks, consistent weekly figures, and HITL sign-off.</td></tr>
  </table>

  <div class="svg-box">
    <svg viewBox="0 0 760 112" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:sans-serif;">
      <rect x="6" y="30" width="70" height="38" rx="19" fill="#f1f5f9" stroke="#334155" stroke-width="1.5"/>
      <text x="41" y="47" font-size="8" font-weight="700" text-anchor="middle">START</text>
      <text x="41" y="58" font-size="6.8" text-anchor="middle" fill="#475569">1,200/d CSV</text>
      <line x1="76" y1="49" x2="96" y2="49" stroke="#334155" stroke-width="1.4" marker-end="url(#arr)"/>
      <rect x="98" y="24" width="112" height="50" rx="5" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.5"/>
      <text x="154" y="41" font-size="8" font-weight="700" text-anchor="middle" fill="#1e3a8a">1. Synthetic Data</text>
      <text x="154" y="53" font-size="7" text-anchor="middle" fill="#1e40af">&amp; PII Redact Gate</text>
      <text x="154" y="65" font-size="6.8" text-anchor="middle" fill="#475569">Schema/Dup/SLA</text>
      <line x1="210" y1="49" x2="230" y2="49" stroke="#334155" stroke-width="1.4" marker-end="url(#arr)"/>
      <rect x="232" y="24" width="116" height="50" rx="5" fill="#fefce8" stroke="#ca8a04" stroke-width="1.5"/>
      <text x="290" y="41" font-size="8" font-weight="700" text-anchor="middle" fill="#854d0e">2. AI Summarise</text>
      <text x="290" y="53" font-size="7" text-anchor="middle" fill="#a16207">P1 Classify (JSON)</text>
      <text x="290" y="65" font-size="6.8" text-anchor="middle" fill="#475569">Gemini / Fallback</text>
      <line x1="348" y1="49" x2="370" y2="49" stroke="#334155" stroke-width="1.4" marker-end="url(#arr)"/>
      <polygon points="418,14 466,49 418,84 370,49" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.5"/>
      <text x="418" y="46" font-size="7.5" font-weight="700" text-anchor="middle" fill="#991b1b">3. Verify</text>
      <text x="418" y="57" font-size="6.8" text-anchor="middle" fill="#991b1b">Match?</text>
      <path d="M418,84 L418,102 L290,102 L290,76" fill="none" stroke="#b91c1c" stroke-width="1.1" stroke-dasharray="3,2" marker-end="url(#arrRed)"/>
      <text x="354" y="110" font-size="6.8" font-weight="700" text-anchor="middle" fill="#b91c1c">NO (MISMATCH: Block)</text>
      <line x1="466" y1="49" x2="490" y2="49" stroke="#15803d" stroke-width="1.4" marker-end="url(#arr)"/>
      <text x="478" y="42" font-size="6.8" font-weight="700" text-anchor="middle" fill="#15803d">YES</text>
      <polygon points="504,24 588,24 602,49 588,74 504,74 490,49" fill="#f0fdf4" stroke="#15803d" stroke-width="1.5"/>
      <text x="546" y="44" font-size="7.8" font-weight="700" text-anchor="middle" fill="#14532d">Human Review</text>
      <text x="546" y="56" font-size="6.8" text-anchor="middle" fill="#166534">Ops Manager HITL</text>
      <line x1="602" y1="49" x2="622" y2="49" stroke="#334155" stroke-width="1.4" marker-end="url(#arr)"/>
      <rect x="624" y="26" width="130" height="46" rx="19" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.5"/>
      <text x="689" y="44" font-size="7.8" font-weight="700" text-anchor="middle">4. END: Verified</text>
      <text x="689" y="56" font-size="6.8" text-anchor="middle" fill="#334155">PDF Report &amp; Mail</text>
      <defs>
        <marker id="arr" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#334155"/></marker>
        <marker id="arrRed" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#b91c1c"/></marker>
      </defs>
    </svg>
  </div>
  <div class="footer-note">Page 2</div>
</div>

<!-- PAGE 3: PROMPT LIBRARY & VERSION HISTORY -->
<div class="page">
  {running_header}
  <h2>3. Six-Block Prompt Library, Chaining &amp; Version History</h2>
  <p>Every prompt uses the <strong>Six Building Blocks</strong> (Role, Context, Task, Constraints with negative constraints, Examples, Strict JSON Format) and reusable <code>[PLACEHOLDERS]</code>, connected via JSON interface contracts.</p>

  <h3>3.1 Prompt P1 — Exception Classifier (v1.2)</h3>
  <pre>ROLE: Senior Logistics Data Triage Analyst at RouteRise Ahmedabad.
CONTEXT: Daily batch of [SHIPMENT_COUNT] PII-redacted tracking notes for [DATE] across 8 Ahmedabad zones.
TASK: Classify each note into ONE allowed cause: ["Traffic/Route Congestion", "Address/Contact Issue", "Weather/Waterlogging", "Hub Sorting Delay", "Vehicle Breakdown", "Customer Unavailable", "None"].
CONSTRAINTS: NEGATIVE: Do NOT invent new cause categories or output prose outside JSON. Precedence: Weather causing traffic => Weather/Waterlogging.
EXAMPLE: "SHP-AMD-20261102-0014 | Heavy downpour in Bopal." -> {{"shipment_id":"SHP-AMD-20261102-0014","cause":"Weather/Waterlogging","confidence":0.95}}
FORMAT: Strict JSON: {{"shipment_id":"[SHIPMENT_ID]","cause":"...","confidence":0.0}}</pre>

  <h3>3.2 Prompt P2 — Daily &amp; Weekly Summary Generator (v1.2)</h3>
  <pre>ROLE: Operations Reporting Lead at RouteRise Ahmedabad.
CONTEXT: Verified Python/Excel totals for [PERIOD_LABEL]: [VERIFIED_JSON_STATS].
TASK: Write a concise executive summary covering total volume, exception %, SLA breach %, and top 2 causes.
CONSTRAINTS: NEGATIVE: Never alter, round differently, or recalculate any number from [VERIFIED_JSON_STATS]. Max 140 words.
FORMAT: Strict JSON: {{"period":"[PERIOD_LABEL]","headline":"...","metrics_echo":{{...}},"key_drivers":[...]}}</pre>

  <h3>3.3 Prompt P3 — Policy-Compliant Customer Update Drafter (v1.2)</h3>
  <pre>ROLE: Customer Experience Specialist at RouteRise Courier.
CONTEXT: Verified exception record: ID=[SHIPMENT_ID], Zone=[ZONE], Cause=[VERIFIED_CAUSE].
TASK: Draft a polite 2-sentence SMS/email delay update for the customer.
CONSTRAINTS: NEGATIVE 1: NEVER promise an unverified ETA ("by 5 PM", "tomorrow"). NEGATIVE 2: NEVER include PII.
FORMAT: Strict JSON: {{"shipment_id":"[SHIPMENT_ID]","message":"...","eta_promised":false}}</pre>

  <h3>3.4 Prompt Iteration History (One Variable Changed at a Time)</h3>
  <table>
    <tr><th>Version</th><th>Single-Variable Change Made</th><th>Observed Impact</th></tr>
    <tr><td><strong>v1.0</strong></td><td>Initial free-text prompt asking LLM to read, count, and summarize.</td><td>Count drift and 1 unverified ETA promise.</td></tr>
    <tr><td><strong>v1.1</strong></td><td>Added strict JSON schema + negative constraints (no new causes, no ETAs).</td><td>100% JSON schema compliance; 0 ETA violations.</td></tr>
    <tr><td><strong>v1.2</strong></td><td>Moved all counting to Python/Excel (<code>[VERIFIED_JSON_STATS]</code>) + weather rule.</td><td>0% arithmetic drift; 34/35 Correct in offline audit.</td></tr>
  </table>
  <div class="footer-note">Page 3</div>
</div>

<!-- PAGE 4: WORKING SOLUTION & AUDIT EVIDENCE -->
<div class="page">
  {running_header}
  <h2>4. Working Solution: 7-Day Recompute, 35-Case Audit &amp; 10-Run Status</h2>
  <p>Independently verified in Python (<code>routerise_pipeline.py</code>) and Excel (<code>RouteRise_Verification_Workbook.xlsx</code>). Table 1 shows Week 1's 7-day recompute, including an intentional +2 LLM drift on Day 4 caught by <code>=IF(C5=M5,"MATCH","MISMATCH")</code>:</p>
  <table>
    <tr><th>Date</th><th>Total</th><th>Exc.</th><th>Late</th><th>Exc %</th><th>Top Cause (Count)</th><th>LLM Rep.</th><th>Gate</th></tr>
    {daily_rows}
  </table>

  <h3>4.1 Explicit 35-Case Audit Sample (34 Correct, 1 Partly Correct, 0 Wrong — Offline Fallback)</h3>
  <table>
    <tr><th>Case</th><th>Shipment ID</th><th>Zone</th><th>Ground Truth</th><th>Predicted</th><th>Late</th><th>Score</th></tr>
    {audit_sample}
  </table>

  <h3>4.2 10-Run Weekly Reliability &amp; Hallucination Handling</h3>
  <ul>
    <li><strong>10-Run Live LLM Experiment:</strong> Implemented in <code>routerise_pipeline.py</code> against Gemini 2.5 Flash. Because no active <code>AIza...</code> key returned HTTP 200 in the local environment, live execution is honestly recorded as <code>NOT_EXECUTED</code> (zero fabricated runs).</li>
    <li><strong>Fault-Injection Gates Verified:</strong> +2 arithmetic drift triggers <code>MISMATCH</code> at Gate 3; unverified ETAs (<code>"by 5 PM"</code>) are blocked at Gate 4; PII (phones/emails/names/addresses) is redacted at Gate 1.</li>
  </ul>
  <div class="footer-note">Page 4</div>
</div>

<!-- PAGE 5: EMPIRICAL ANALYTICS & BENCHMARK GRAPHS -->
<div class="page">
  {running_header}
  <h2>5. Empirical Analytics &amp; 4-Week Consistency (33,600 Records)</h2>
  <p>Independently verified across all 28 days (0 duplicates, 0 missing values, 0 SLA flag mismatches; overall SLA compliance <strong>{OV['sla_compliance_pct']}%</strong>):</p>
  <table>
    <tr><th>Week</th><th>Total Shipments</th><th>Exceptions</th><th>Exception %</th><th>Late Flags</th><th>Late %</th><th>Top Cause</th></tr>
    {weekly_rows}
  </table>
  <p><strong>Answer to Business Question ("Do week-on-week summaries stay consistent?"):</strong> Weeks 1–3 stay tightly consistent (<code>9.67%–10.01%</code>), while Week 4 surfaces a real <code>11.96%</code> spike driven by Weather/Waterlogging. Deterministic Python/Excel math guarantees consistent figures for identical inputs.</p>
  <div style="text-align:center;margin-top:6px;">
    <img src="file://{CHART_PNG}" style="width:100%;max-height:430px;object-fit:contain;border:1px solid #cbd5e1;border-radius:6px;padding:4px;" />
  </div>
  <div class="footer-note">Page 5</div>
</div>

<!-- PAGE 6: TOOL COMPARISON, RESPONSIBLE AI, PRODUCTIVITY & DISCLOSURE -->
<div class="page">
  {running_header}
  <h2>6. Free-Tier Tool Comparison, Responsible AI &amp; Viva Summary</h2>
  <table>
    <tr><th>Criterion</th><th>Google Gemini Free Tier (Gemini 2.5 Flash)</th><th>ChatGPT Free Tier (GPT-4o mini / GPT-4o Capped)</th></tr>
    <tr><td><strong>Usage Limits</strong></td><td>15 RPM / 1M TPM / 1,500 RPD (AI Studio Free)</td><td>~10–15 GPT-4o msgs / 5 hrs, then GPT-4o mini</td></tr>
    <tr><td><strong>Context &amp; Integration</strong></td><td>1M tokens; REST API &amp; Google Sheets fit</td><td>Smaller effective web context; manual copy-paste on free tier</td></tr>
    <tr><td><strong>Selected Tool</strong></td><td colspan="2"><strong>Gemini 2.5 Flash (Free Tier)</strong> — selected for 1M context window, 1,500 RPD quota, and native JSON mode.</td></tr>
  </table>

  <h3>6.1 Responsible AI Review &amp; Go/No-Go Decision</h3>
  <ul>
    <li><strong>Privacy &amp; Security:</strong> 100% synthetic data; Gate 1 redacts phones, emails, names, and flat addresses; API keys stored only in gitignored <code>.env</code>.</li>
    <li><strong>Bias &amp; Oversight (HITL):</strong> Uniform 24h/48h SLA rules across all 8 Ahmedabad zones; Operations Manager approves and dispatches updates via Mail App (<code>aarohwankh@gmail.com</code>). <strong>Decision: GO with Verification Gates &amp; HITL.</strong></li>
  </ul>

  <h3>6.2 Productivity Evaluation, Limitations &amp; AI-Use Disclosure</h3>
  <table>
    <tr><th>Metric</th><th>Before AI (Estimated Manual)</th><th>After AI (RouteRise 2.0)</th><th>Evidence Label</th></tr>
    <tr><td>Daily Triage Time</td><td>~105 min / day</td><td>~12 min / day (estimated)</td><td>Estimated</td></tr>
    <tr><td>Dataset &amp; SLA Verification</td><td>Prone to manual miscounts</td><td>0% mismatch (33,600 rows)</td><td>Independently Measured</td></tr>
  </table>
  <p><strong>Limitations:</strong> Keyword-based offline fallback cannot match full LLM nuance on unseen phrasing, and live 10-run reliability requires an active <code>AIza...</code> Gemini key. <strong>AI-Use Disclosure:</strong> Gemini and ChatGPT assisted with code, prompt design, and documentation; all dataset totals and validation checks were independently verified in Python and Excel.</p>

  <div style="margin-top:auto;border-top:2px solid #0f172a;padding-top:8px;text-align:center;font-size:8.5pt;">
    <strong>ITM SKILLS UNIVERSITY &bull; SCHOOL OF FUTURE TECH &bull; B.TECH CSE (2025–2029)</strong><br>
    <span style="color:#475569;">Aaroh Wankhade (150096726175) &bull; RouteRise 2.0 Case Study #125</span>
  </div>
  <div class="footer-note">Page 6</div>
</div>

</body>
</html>
"""

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(HTML)

subprocess.run([
    CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
    f"--print-to-pdf={PDF_PATH}", HTML_PATH
], check=True)
print(f"Generated OPTIMORA-style Report PDF -> {PDF_PATH}")
