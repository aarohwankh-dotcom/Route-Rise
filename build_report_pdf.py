#!/usr/bin/env python3
"""
Builds RouteRise_CaseStudy_125_Report.pdf (3 pages, Case Study #125 Variant E)
with ITM Skills University & School of Future Tech branding, Aaroh Wankhade's
Roll No / Batch, 4-Stage Workflow SVG, and all verified deliverables.
"""

import json
import os
import subprocess

WORKSPACE = os.path.dirname(os.path.abspath(__file__))
RESULTS_JSON = os.path.join(WORKSPACE, "data", "pipeline_results.json")
HTML_PATH = os.path.join(WORKSPACE, "data", "report.html")
PDF_PATH = os.path.join(WORKSPACE, "RouteRise_CaseStudy_125_Report.pdf")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

with open(RESULTS_JSON, "r", encoding="utf-8") as f:
    DATA = json.load(f)

OV = DATA["overview"]
W = DATA["weekly_4weeks"]

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>RouteRise 2.0 — Case Study #125 Report</title>
<style>
  @page {{ size: A4; margin: 12mm 13mm; }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    color: #0f172a; font-size: 8.6pt; line-height: 1.36; margin: 0;
  }}
  .inst-bar {{
    display: flex; justify-content: space-between; align-items: center;
    border-bottom: 2px solid #0f172a; padding-bottom: 6px; margin-bottom: 8px;
  }}
  .inst-left {{ font-weight: 800; font-size: 10pt; color: #991b1b; }}
  .inst-right {{ font-weight: 800; font-size: 9.5pt; color: #b45309; text-align: right; }}
  .title {{ font-size: 14pt; font-weight: 800; margin: 0; }}
  .sub {{ font-size: 8.4pt; color: #475569; margin: 2px 0 6px; }}
  .student-strip {{
    background: #f1f5f9; border: 1px solid #cbd5e1; border-radius: 5px;
    padding: 5px 9px; font-size: 8.2pt; display: flex; justify-content: space-between; margin-bottom: 8px;
  }}
  h2 {{
    font-size: 9.8pt; font-weight: 800; color: #991b1b;
    border-bottom: 1px solid #cbd5e1; padding-bottom: 2px; margin: 8px 0 4px;
    page-break-after: avoid;
  }}
  p {{ margin: 0 0 4px; text-align: justify; }}
  ul {{ margin: 2px 0 5px; padding-left: 16px; }}
  li {{ margin-bottom: 1.5px; }}
  table {{ width: 100%; border-collapse: collapse; margin: 4px 0 6px; font-size: 7.9pt; page-break-inside: avoid; }}
  th, td {{ border: 1px solid #cbd5e1; padding: 3.5px 5px; text-align: left; vertical-align: top; }}
  th {{ background: #1e293b; color: #ffffff; font-weight: 700; }}
  code {{ font-family: "SF Mono", Menlo, monospace; font-size: 7.5pt; background: #f1f5f9; padding: 1px 3px; border-radius: 3px; }}
  .svg-box {{ border: 1px solid #cbd5e1; border-radius: 6px; padding: 5px; background: #ffffff; margin: 4px 0 6px; }}
  .page-break {{ page-break-before: always; }}
</style>
</head>
<body>

<!-- PAGE 1 -->
<div class="inst-bar">
  <div class="inst-left">ITM SKILLS UNIVERSITY<br><span style="font-size:7.5pt;color:#475569;font-weight:600;">B.TECH COMPUTER SCIENCE ENGINEERING</span></div>
  <div class="inst-right">SCHOOL OF FUTURE TECH<br><span style="font-size:7.5pt;color:#475569;font-weight:600;">BATCH 2025–2029 • SEMESTER II</span></div>
</div>

<div class="title">RouteRise 2.0: Zero-Trust Shipment Exception &amp; Customer Update Workflow</div>
<div class="sub">Case Study #125 (Variant E): Ahmedabad | 1,200 Shipments/Day | 4 Weeks Synthetic Data (33,600 Records) | AI Tools &amp; Prompt Engineering</div>

<div class="student-strip">
  <span><strong>Student Name:</strong> Aaroh Wankhade</span>
  <span><strong>Roll No / ID:</strong> 150096726175</span>
  <span><strong>Batch:</strong> B.Tech CSE 2025–2029 (Sem II)</span>
</div>

<h2>1. Problem Canvas &amp; Four-Stage Workflow Map</h2>
<p>RouteRise (Ahmedabad) handles <strong>1,200 shipments/day</strong> across 8 zones. Staff manually read tracking notes to write exception reports and customer updates, causing late reports and number mismatches. Our <strong>Zero-Trust Arithmetic Architecture</strong> separates semantic extraction (LLM) from deterministic verification (Python &amp; Excel).</p>
<table>
  <tr><th>User</th><th>Input</th><th>Output</th><th>Pain Point &amp; Risk</th><th>Success Measure</th></tr>
  <tr>
    <td>Ops Analyst &amp; Ops Manager (HITL)</td>
    <td>33,600 synthetic rows (28d &times; 1,200/d)</td>
    <td>Verified daily/weekly report, Excel gate, Mail drafts</td>
    <td>Manual triage delays; LLM count drift &amp; ETA hallucinations</td>
    <td>0% arithmetic mismatch; 0 PII leaks; HITL approval</td>
  </tr>
</table>

<div class="svg-box">
  <svg viewBox="0 0 760 118" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:sans-serif;">
    <rect x="6" y="34" width="70" height="38" rx="19" fill="#f1f5f9" stroke="#334155" stroke-width="1.5"/>
    <text x="41" y="51" font-size="8" font-weight="700" text-anchor="middle">START</text>
    <text x="41" y="62" font-size="6.8" text-anchor="middle" fill="#475569">1,200/d CSV</text>
    <line x1="76" y1="53" x2="96" y2="53" stroke="#334155" stroke-width="1.4" marker-end="url(#arr)"/>
    <rect x="98" y="28" width="112" height="50" rx="5" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.5"/>
    <text x="154" y="45" font-size="8" font-weight="700" text-anchor="middle" fill="#1e3a8a">1. Synthetic Data</text>
    <text x="154" y="57" font-size="7" text-anchor="middle" fill="#1e40af">&amp; PII Redact Gate</text>
    <text x="154" y="69" font-size="6.8" text-anchor="middle" fill="#475569">Schema/Dup/SLA</text>
    <line x1="210" y1="53" x2="230" y2="53" stroke="#334155" stroke-width="1.4" marker-end="url(#arr)"/>
    <rect x="232" y="28" width="116" height="50" rx="5" fill="#fefce8" stroke="#ca8a04" stroke-width="1.5"/>
    <text x="290" y="45" font-size="8" font-weight="700" text-anchor="middle" fill="#854d0e">2. AI Summarise</text>
    <text x="290" y="57" font-size="7" text-anchor="middle" fill="#a16207">P1 Classify (JSON)</text>
    <text x="290" y="69" font-size="6.8" text-anchor="middle" fill="#475569">Gemini / Fallback</text>
    <line x1="348" y1="53" x2="370" y2="53" stroke="#334155" stroke-width="1.4" marker-end="url(#arr)"/>
    <polygon points="418,18 466,53 418,88 370,53" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.5"/>
    <text x="418" y="50" font-size="7.5" font-weight="700" text-anchor="middle" fill="#991b1b">3. Verify</text>
    <text x="418" y="61" font-size="6.8" text-anchor="middle" fill="#991b1b">Match?</text>
    <path d="M418,88 L418,108 L290,108 L290,80" fill="none" stroke="#b91c1c" stroke-width="1.1" stroke-dasharray="3,2" marker-end="url(#arrRed)"/>
    <text x="354" y="116" font-size="6.8" font-weight="700" text-anchor="middle" fill="#b91c1c">NO (MISMATCH: Block)</text>
    <line x1="466" y1="53" x2="490" y2="53" stroke="#15803d" stroke-width="1.4" marker-end="url(#arr)"/>
    <text x="478" y="46" font-size="6.8" font-weight="700" text-anchor="middle" fill="#15803d">YES</text>
    <polygon points="504,28 588,28 602,53 588,78 504,78 490,53" fill="#f0fdf4" stroke="#15803d" stroke-width="1.5"/>
    <text x="546" y="48" font-size="7.8" font-weight="700" text-anchor="middle" fill="#14532d">Human Review</text>
    <text x="546" y="60" font-size="6.8" text-anchor="middle" fill="#166534">Ops Manager HITL</text>
    <line x1="602" y1="53" x2="622" y2="53" stroke="#334155" stroke-width="1.4" marker-end="url(#arr)"/>
    <rect x="624" y="30" width="130" height="46" rx="19" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.5"/>
    <text x="689" y="48" font-size="7.8" font-weight="700" text-anchor="middle">4. END: Verified</text>
    <text x="689" y="60" font-size="6.8" text-anchor="middle" fill="#334155">PDF Report &amp; Mail</text>
    <defs>
      <marker id="arr" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#334155"/></marker>
      <marker id="arrRed" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#b91c1c"/></marker>
    </defs>
  </svg>
</div>

<h2>2. Prompt Library (6 Building Blocks) &amp; Two Improvement Iterations</h2>
<p>Prompts <code>P1</code> (Exception Classifier), <code>P2</code> (Daily/Weekly Summary), and <code>P3</code> (Customer Update Drafter) implement all 6 blocks (Role, Context, Task, Constraints with negative constraints, Examples, Strict JSON Format) and <code>[PLACEHOLDERS]</code>:</p>
<ul>
  <li><strong>Iteration 1 (v1.0 &rarr; v1.1):</strong> Added strict JSON schema + negative constraints (no invented cause categories, no unverified delivery ETAs).</li>
  <li><strong>Iteration 2 (v1.1 &rarr; v1.2):</strong> Removed arithmetic counting from the LLM (Python/Excel injects <code>[VERIFIED_JSON_STATS]</code> into P2) and added a weather-precedence rule in P1.</li>
</ul>

<!-- PAGE 2 -->
<div class="page-break"></div>
<h2>3. Measured Dataset Verification &amp; 4-Week Consistency</h2>
<p>Independently verified across all <strong>{OV['total_shipments']:,}</strong> synthetic records (0 duplicates, 0 missing values, 0 SLA flag mismatches; 7-day Week 1 daily recompute in <code>RouteRise_Verification_Workbook.xlsx</code>):</p>
<table>
  <tr><th>Week</th><th>Total Shipments</th><th>Exceptions (Measured)</th><th>Exception %</th><th>Late Flags (actual &gt; SLA)</th><th>Top Cause</th></tr>
  <tr><td><strong>Week 1</strong></td><td>{W[0]['total']:,}</td><td>{W[0]['exceptions']:,}</td><td>{W[0]['exception_pct']}%</td><td>{W[0]['late_flags']:,}</td><td>{W[0]['top_cause']}</td></tr>
  <tr><td><strong>Week 2</strong></td><td>{W[1]['total']:,}</td><td>{W[1]['exceptions']:,}</td><td>{W[1]['exception_pct']}%</td><td>{W[1]['late_flags']:,}</td><td>{W[1]['top_cause']}</td></tr>
  <tr><td><strong>Week 3</strong></td><td>{W[2]['total']:,}</td><td>{W[2]['exceptions']:,}</td><td>{W[2]['exception_pct']}%</td><td>{W[2]['late_flags']:,}</td><td>{W[2]['top_cause']}</td></tr>
  <tr><td><strong>Week 4</strong></td><td>{W[3]['total']:,}</td><td>{W[3]['exceptions']:,}</td><td>{W[3]['exception_pct']}%</td><td>{W[3]['late_flags']:,}</td><td>{W[3]['top_cause']}</td></tr>
</table>
<p><strong>Answer to Business Question ("Do week-on-week summaries stay consistent?"):</strong> Weeks 1–3 remain tightly consistent (<code>9.67%–10.01%</code>), while Week 4 surfaces a real <code>11.96%</code> spike driven by weather/waterlogging. Because Python/Excel computes every number deterministically, verified figures remain 100% consistent across repeated runs.</p>

<h2>4. Validation Evidence: 35-Case Audit, 10-Run Status &amp; Hallucinations</h2>
<ul>
  <li><strong>35-Case Scored Audit (Explicit Rule Comparison, Offline Fallback Mode):</strong> <code>34 Correct</code>, <code>1 Partly correct</code> (dual-cause weather+traffic overlap), <code>0 Wrong</code>, <code>0 Unverifiable</code>.</li>
  <li><strong>10-Run Weekly Reliability Test:</strong> Implemented in <code>routerise_pipeline.py</code> against Gemini 2.5 Flash. Without an active <code>AIza...</code> key returning HTTP 200, live 10-run API execution is recorded as <code>NOT_EXECUTED</code> (zero fabricated runs).</li>
  <li><strong>Hallucination &amp; Fault-Injection Handling:</strong> Live dashboard tests prove <code>+2</code> arithmetic drift triggers <code>MISMATCH</code> at Gate 3, unverified ETAs (<code>"by 5 PM"</code>) are blocked at Gate 4, and PII (phones/emails/names/addresses) is redacted at Gate 1.</li>
</ul>

<h2>5. Free-Tier Tool Comparison</h2>
<table>
  <tr><th>Criterion</th><th>Google Gemini Free Tier (Gemini 2.5 Flash)</th><th>ChatGPT Free Tier (GPT-4o mini / GPT-4o Capped)</th></tr>
  <tr><td><strong>Usage Limits</strong></td><td>15 RPM / 1M TPM / 1,500 RPD (AI Studio Free)</td><td>~10–15 GPT-4o msgs / 5 hrs, then GPT-4o mini</td></tr>
  <tr><td><strong>Context &amp; Integration</strong></td><td>1M tokens; direct REST API &amp; Google Sheets fit</td><td>Smaller effective web context; manual copy-paste on free tier</td></tr>
  <tr><td><strong>Final Choice</strong></td><td colspan="2"><strong>Gemini 2.5 Flash (Free Tier)</strong> — selected for 1M context window, 1,500 RPD quota, and native JSON mode.</td></tr>
</table>

<!-- PAGE 3 -->
<div class="page-break"></div>
<h2>6. Responsible AI Review &amp; Oversight Decision</h2>
<ul>
  <li><strong>Privacy &amp; Data:</strong> 100% synthetic data; Gate 1 detects and redacts phones, emails, names, and flat/street addresses before external API calls. Secrets are stored in gitignored <code>.env</code>.</li>
  <li><strong>Bias &amp; Truthfulness:</strong> Uniform 24h/48h SLA thresholds across all 8 Ahmedabad zones; strict negative constraints block unsupported delivery ETAs.</li>
  <li><strong>Oversight Level — Human-in-the-Loop (HITL):</strong> The Operations Manager reviews verified reports and triggers Mail dispatch (<code>aarohwankh@gmail.com</code>) only after all safety gates pass.</li>
  <li><strong>Go / No-Go Recommendation:</strong> <strong>GO</strong> with mandatory Python/Excel verification gate and Ops Manager HITL approval.</li>
</ul>

<h2>7. Productivity Evaluation, Limitations &amp; Reflection</h2>
<table>
  <tr><th>Metric</th><th>Before AI (Estimated Manual)</th><th>After AI (RouteRise 2.0)</th><th>Label</th></tr>
  <tr><td>Daily Triage &amp; Reporting Time</td><td>~105 min / day</td><td>~12 min / day (estimated)</td><td>Estimated</td></tr>
  <tr><td>Dataset &amp; SLA Verification</td><td>Prone to manual miscounts</td><td>0% mismatch (33,600 rows)</td><td>Independently Measured</td></tr>
</table>
<p><strong>What worked:</strong> Decoupling LLM language classification from Python/Excel arithmetic prevents silent count drift. <strong>Limitations:</strong> Keyword-based offline fallback cannot match full LLM nuance on unseen phrasing, and live 10-run reliability requires an active Google AI Studio <code>AIza...</code> key.</p>

<h2>8. AI-Use Disclosure</h2>
<p>This project, code, and documentation were developed with AI-assisted coding and prompt engineering support (Gemini / ChatGPT). All dataset totals (33,600 records), validation checks, and audit records were independently computed and verified in Python and Excel (<code>RouteRise_Verification_Workbook.xlsx</code>), with offline-fallback vs. unexecuted live-API states transparently disclosed.</p>

</body>
</html>
"""

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(HTML)

subprocess.run([
    CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
    f"--print-to-pdf={PDF_PATH}", HTML_PATH
], check=True)
print(f"Generated 3-page Report PDF -> {PDF_PATH}")
