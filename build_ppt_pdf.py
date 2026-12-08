#!/usr/bin/env python3
"""
Builds RouteRise_CaseStudy_125_Presentation.pdf — Exact 10-Slide Academic Deck
with ITM Skills University & School of Future Tech branding, Aaroh Wankhade
(ID: 150096726175, Batch 2025-2029 Sem II), architecture/workflow SVG,
and actual RouteRise 2.0 UI screenshot on Slide 7.
"""

import json
import os
import subprocess

WORKSPACE = os.path.dirname(os.path.abspath(__file__))
RESULTS_JSON = os.path.join(WORKSPACE, "data", "pipeline_results.json")
UI_IMG = os.path.join(WORKSPACE, "data", "ui_map_preview.png")
HTML_PATH = os.path.join(WORKSPACE, "data", "presentation.html")
PDF_PATH = os.path.join(WORKSPACE, "RouteRise_CaseStudy_125_Presentation.pdf")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

with open(RESULTS_JSON, "r", encoding="utf-8") as f:
    DATA = json.load(f)

OV = DATA["overview"]
W = DATA["weekly_4weeks"]

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>RouteRise 2.0 — 10-Slide Presentation</title>
<style>
  @page {{ size: 13.333in 7.5in; margin: 0; }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", sans-serif; color: #0f172a; background: #fff; }}
  .slide {{
    width: 13.333in; height: 7.5in; padding: 0.46in 0.62in;
    page-break-after: always; display: flex; flex-direction: column; justify-content: space-between;
  }}
  .dark {{ background: linear-gradient(135deg, #0A0D12 0%, #151B24 100%); color: #F8FAFC; }}
  .top {{ display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px; }}
  .dark .top {{ border-bottom-color: rgba(255,255,255,0.14); }}
  .pill {{ background: #10B981; color: #0A0D12; font-size: 9.5pt; font-weight: 800; padding: 4px 12px; border-radius: 999px; }}
  .brand {{ font-size: 9.5pt; font-weight: 700; color: #991b1b; }}
  .dark .brand {{ color: #FDE047; }}
  h1 {{ font-size: 22pt; font-weight: 800; margin: 8px 0 4px; letter-spacing: -0.02em; }}
  .dark h1 {{ font-size: 30pt; color: #F8FAFC; }}
  .sub {{ font-size: 12.5pt; color: #475569; margin-bottom: 12px; }}
  .dark .sub {{ color: #94A3B8; font-size: 14.5pt; }}
  .grid2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; flex: 1; align-items: stretch; }}
  .grid3 {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 15px; flex: 1; }}
  .card {{ background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 14px; padding: 16px; }}
  .card h3 {{ margin: 0 0 8px; font-size: 12.5pt; color: #0f172a; }}
  .card p, .card li {{ font-size: 10.5pt; line-height: 1.42; margin: 4px 0; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 10pt; }}
  th, td {{ border: 1px solid #cbd5e1; padding: 7px 9px; text-align: left; }}
  th {{ background: #0f172a; color: #fff; }}
  .foot {{ display: flex; justify-content: space-between; font-size: 9pt; color: #64748b; border-top: 1px solid #e2e8f0; padding-top: 7px; }}
  .dark .foot {{ border-top-color: rgba(255,255,255,0.12); color: #94A3B8; }}
  code {{ font-family: "SF Mono", Menlo, monospace; font-size: 9.5pt; background: #e2e8f0; padding: 1px 4px; border-radius: 4px; color: #0f172a; }}
</style>
</head>
<body>

<!-- SLIDE 1: PROJECT INTRODUCTION -->
<div class="slide dark">
  <div class="top">
    <span class="pill">01 • PROJECT INTRODUCTION</span>
    <span class="brand">ITM SKILLS UNIVERSITY &bull; SCHOOL OF FUTURE TECH</span>
  </div>
  <div style="margin:auto 0;">
    <h1>RouteRise 2.0: Zero-Trust Shipment<br>Exception &amp; Customer Update Workflow</h1>
    <div class="sub">Case Study #125 (Variant E) — RouteRise Logistics, Ahmedabad &bull; AI Tools &amp; Prompt Engineering (Sem II)</div>
    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:26px;">
      <div style="background:#1E293B;padding:14px;border-radius:12px;"><div style="font-size:9pt;color:#94A3B8;">CITY &amp; SCALE</div><div style="font-size:13.5pt;font-weight:800;margin-top:4px;">Ahmedabad<br>1,200 / day</div></div>
      <div style="background:#1E293B;padding:14px;border-radius:12px;"><div style="font-size:9pt;color:#94A3B8;">SYNTHETIC DATA</div><div style="font-size:13.5pt;font-weight:800;margin-top:4px;">4 Weeks (28 Days)<br>{OV['total_shipments']:,} Records</div></div>
      <div style="background:#1E293B;padding:14px;border-radius:12px;"><div style="font-size:9pt;color:#94A3B8;">SPECIAL REQ.</div><div style="font-size:13.5pt;font-weight:800;margin-top:4px;">10-Run Weekly<br>Reliability Test</div></div>
      <div style="background:#1E293B;padding:14px;border-radius:12px;"><div style="font-size:9pt;color:#94A3B8;">STUDENT &amp; BATCH</div><div style="font-size:13.5pt;font-weight:800;margin-top:4px;">Aaroh Wankhade<br>ID: 150096726175 (2025–29)</div></div>
    </div>
  </div>
  <div class="foot"><span>ITM Skills University • B.Tech CSE 2025–2029 • Semester II</span><span>Slide 1 of 10</span></div>
</div>

<!-- SLIDE 2: PROBLEM BEING SOLVED -->
<div class="slide">
  <div class="top"><span class="pill">02 • PROBLEM STATEMENT</span><span class="brand">ITM SKILLS UNIVERSITY • SCHOOL OF FUTURE TECH</span></div>
  <div><h1>Manual Shipment Exception Reporting</h1><div class="sub">Operations staff manually read raw tracking notes for 1,200 shipments/day</div></div>
  <div class="grid2">
    <div class="card"><h3>Operational Pain Points</h3><ul><li><strong>Manual Reading:</strong> ~120 daily exceptions read one-by-one.</li><li><strong>Unstructured Notes:</strong> Free-text delays across 8 Ahmedabad zones.</li><li><strong>Late Reporting:</strong> Daily summaries miss management SLAs.</li></ul></div>
    <div class="card" style="border-left:5px solid #EF4444;"><h3>Data &amp; Communication Risks</h3><ul><li><strong>Calculation Mismatches:</strong> Reported totals don't match shipment logs.</li><li><strong>Hallucinated ETAs:</strong> Promising unsupported delivery times to customers.</li><li><strong>PII Exposure:</strong> Risk of leaking names, phones, or addresses.</li></ul></div>
  </div>
  <div class="foot"><span>Aaroh Wankhade (150096726175) • RouteRise Case Study #125</span><span>Slide 2 of 10</span></div>
</div>

<!-- SLIDE 3: OFFICIAL CASE PARAMETERS & OBJECTIVES -->
<div class="slide">
  <div class="top"><span class="pill">03 • CASE PARAMETERS &amp; OBJECTIVES</span><span class="brand">ITM SKILLS UNIVERSITY • SCHOOL OF FUTURE TECH</span></div>
  <div><h1>Understanding Case Study #125 (Variant E)</h1><div class="sub">Business Question: "Do week-on-week summaries stay consistent?"</div></div>
  <div class="grid2">
    <table>
      <tr><th>Parameter</th><th>Specification</th></tr>
      <tr><td>City &amp; Scale</td><td>Ahmedabad — 1,200 shipments/day</td></tr>
      <tr><td>Input Data</td><td>4 weeks synthetic data (33,600 rows)</td></tr>
      <tr><td>Tools to Compare</td><td>2 Free-Tier Tools (Gemini vs ChatGPT)</td></tr>
      <tr><td>Special Req.</td><td>Run weekly prompt 10 times</td></tr>
    </table>
    <div class="card"><h3>Core Objectives</h3><ul><li>Problem Canvas &amp; 4-Stage Workflow Map.</li><li>6-Block Prompt Library &amp; Prompt Chaining.</li><li>Spreadsheet &amp; Python Verification Gate.</li><li>35-Case Audit, 10-Run Reliability &amp; Responsible AI.</li></ul></div>
  </div>
  <div class="foot"><span>Aaroh Wankhade (150096726175) • RouteRise Case Study #125</span><span>Slide 3 of 10</span></div>
</div>

<!-- SLIDE 4: PROPOSED SOLUTION & ZERO-TRUST ARITHMETIC -->
<div class="slide">
  <div class="top"><span class="pill">04 • PROPOSED SOLUTION</span><span class="brand">ITM SKILLS UNIVERSITY • SCHOOL OF FUTURE TECH</span></div>
  <div><h1>Zero-Trust Arithmetic Architecture</h1><div class="sub">AI understands language; Python &amp; Excel verify the math; Operations Manager approves</div></div>
  <div class="grid3">
    <div class="card" style="border-top:4px solid #38BDF8;"><h3>1. AI (Semantic)</h3><p>Reads redacted tracking notes, classifies delay causes into fixed categories, and drafts structured JSON summaries &amp; customer emails.</p></div>
    <div class="card" style="border-top:4px solid #10B981;"><h3>2. Python &amp; Excel (Math)</h3><p>Independently recalculates every count, percentage, and <code>actual &gt; sla</code> late flag, blocking any <code>MISMATCH</code>.</p></div>
    <div class="card" style="border-top:4px solid #F59E0B;"><h3>3. Ops Manager (HITL)</h3><p>Reviews verified totals and policy-checked customer updates before dispatching via Mail App (<code>aarohwankh@gmail.com</code>).</p></div>
  </div>
  <div class="foot"><span>Aaroh Wankhade (150096726175) • RouteRise Case Study #125</span><span>Slide 4 of 10</span></div>
</div>

<!-- SLIDE 5: SYSTEM ARCHITECTURE & TECH STACK -->
<div class="slide">
  <div class="top"><span class="pill">05 • SYSTEM ARCHITECTURE</span><span class="brand">ITM SKILLS UNIVERSITY • SCHOOL OF FUTURE TECH</span></div>
  <div><h1>Technology Stack &amp; Data Flow</h1><div class="sub">Clearly distinguishing Live Gemini 2.5 Flash mode from Offline Deterministic Fallback</div></div>
  <div class="grid2">
    <div class="card"><h3>End-to-End Pipeline</h3><p>Synthetic CSV &rarr; Python Backend &rarr; Schema &amp; PII Redaction &rarr; Gemini 2.5 Flash / Offline Fallback (P1 JSON) &rarr; Python/Excel Recompute Gate &rarr; P2 Summary &amp; P3 Update &rarr; Ops Manager HITL &rarr; PDF Report &amp; Mail App.</p></div>
    <table>
      <tr><th>Layer</th><th>Technology</th></tr>
      <tr><td>Backend &amp; Gates</td><td>Python 3 (<code>server.py</code>, <code>routerise_pipeline.py</code>)</td></tr>
      <tr><td>Verification</td><td><code>openpyxl</code> Excel Formulas + Python Recompute</td></tr>
      <tr><td>AI Engine</td><td>Gemini 2.5 Flash (via <code>.env</code>) + Offline Fallback</td></tr>
      <tr><td>Frontend UI</td><td>React 18 + Vite + Framer Motion Command Center</td></tr>
    </table>
  </div>
  <div class="foot"><span>Aaroh Wankhade (150096726175) • RouteRise Case Study #125</span><span>Slide 5 of 10</span></div>
</div>

<!-- SLIDE 6: FOUR-STAGE WORKFLOW -->
<div class="slide">
  <div class="top"><span class="pill">06 • FOUR-STAGE WORKFLOW</span><span class="brand">ITM SKILLS UNIVERSITY • SCHOOL OF FUTURE TECH</span></div>
  <div><h1>Four-Stage Workflow with Validation &amp; HITL Gates</h1><div class="sub">Start/End (ovals), Process (rectangles), Decision Gate (diamond), Human-Review (hexagon)</div></div>
  <div style="flex:1;display:flex;align-items:center;justify-content:center;">
    <svg viewBox="0 0 760 140" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:sans-serif;border:1px solid #cbd5e1;border-radius:12px;padding:12px;background:#f8fafc;">
      <rect x="6" y="42" width="76" height="44" rx="22" fill="#f1f5f9" stroke="#334155" stroke-width="1.5"/>
      <text x="44" y="61" font-size="8.5" font-weight="700" text-anchor="middle">START</text>
      <text x="44" y="73" font-size="7.2" text-anchor="middle" fill="#475569">1,200/d CSV</text>
      <line x1="82" y1="64" x2="102" y2="64" stroke="#334155" stroke-width="1.5" marker-end="url(#arr)"/>
      <rect x="104" y="36" width="114" height="56" rx="6" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.5"/>
      <text x="161" y="54" font-size="8.5" font-weight="700" text-anchor="middle" fill="#1e3a8a">1. Synthetic Data</text>
      <text x="161" y="66" font-size="7.5" text-anchor="middle" fill="#1e40af">&amp; PII Redact Gate</text>
      <line x1="218" y1="64" x2="238" y2="64" stroke="#334155" stroke-width="1.5" marker-end="url(#arr)"/>
      <rect x="240" y="36" width="114" height="56" rx="6" fill="#fefce8" stroke="#ca8a04" stroke-width="1.5"/>
      <text x="297" y="54" font-size="8.5" font-weight="700" text-anchor="middle" fill="#854d0e">2. AI Summarise</text>
      <text x="297" y="66" font-size="7.5" text-anchor="middle" fill="#a16207">P1 JSON Contract</text>
      <line x1="354" y1="64" x2="374" y2="64" stroke="#334155" stroke-width="1.5" marker-end="url(#arr)"/>
      <polygon points="424,24 474,64 424,104 374,64" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.5"/>
      <text x="424" y="61" font-size="8" font-weight="700" text-anchor="middle" fill="#991b1b">3. Verify</text>
      <text x="424" y="72" font-size="7" text-anchor="middle" fill="#991b1b">Match?</text>
      <path d="M424,104 L424,126 L297,126 L297,94" fill="none" stroke="#b91c1c" stroke-width="1.2" stroke-dasharray="3,2" marker-end="url(#arrRed)"/>
      <text x="360" y="136" font-size="7.2" font-weight="700" text-anchor="middle" fill="#b91c1c">NO (MISMATCH: Block)</text>
      <line x1="474" y1="64" x2="498" y2="64" stroke="#15803d" stroke-width="1.5" marker-end="url(#arr)"/>
      <text x="486" y="56" font-size="7" font-weight="700" text-anchor="middle" fill="#15803d">YES</text>
      <polygon points="512,36 594,36 608,64 594,92 512,92 498,64" fill="#f0fdf4" stroke="#15803d" stroke-width="1.5"/>
      <text x="553" y="57" font-size="8.2" font-weight="700" text-anchor="middle" fill="#14532d">Human Review</text>
      <text x="553" y="69" font-size="7.2" text-anchor="middle" fill="#166534">Ops Manager HITL</text>
      <line x1="608" y1="64" x2="628" y2="64" stroke="#334155" stroke-width="1.5" marker-end="url(#arr)"/>
      <rect x="630" y="38" width="124" height="52" rx="22" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.5"/>
      <text x="692" y="58" font-size="8.2" font-weight="700" text-anchor="middle">4. END: Verified</text>
      <text x="692" y="70" font-size="7.2" text-anchor="middle" fill="#334155">PDF Report &amp; Mail</text>
      <defs>
        <marker id="arr" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#334155"/></marker>
        <marker id="arrRed" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#b91c1c"/></marker>
      </defs>
    </svg>
  </div>
  <div class="foot"><span>Aaroh Wankhade (150096726175) • RouteRise Case Study #125</span><span>Slide 6 of 10</span></div>
</div>

<!-- SLIDE 7: LIVE WORKING PROJECT DEMONSTRATION -->
<div class="slide">
  <div class="top"><span class="pill">07 • LIVE PROJECT DEMONSTRATION</span><span class="brand">ITM SKILLS UNIVERSITY • SCHOOL OF FUTURE TECH</span></div>
  <div><h1>RouteRise 2.0 Command Center (http://127.0.0.1:8765)</h1><div class="sub">Actual live application screenshot — 6 functional sections, live PDF report &amp; Mail dispatch</div></div>
  <div style="flex:1;display:flex;align-items:center;justify-content:center;overflow:hidden;">
    <img src="file://{UI_IMG}" style="max-height:4.7in;border-radius:12px;border:1px solid #cbd5e1;box-shadow:0 10px 30px rgba(0,0,0,0.12);" />
  </div>
  <div class="foot"><span>Aaroh Wankhade (150096726175) • RouteRise Case Study #125</span><span>Slide 7 of 10</span></div>
</div>

<!-- SLIDE 8: PROMPT ENGINEERING -->
<div class="slide">
  <div class="top"><span class="pill">08 • PROMPT ENGINEERING</span><span class="brand">ITM SKILLS UNIVERSITY • SCHOOL OF FUTURE TECH</span></div>
  <div><h1>6 Building Blocks, P1/P2/P3 &amp; Prompt Chaining</h1><div class="sub">Role, Context, Task, Constraints (negative), Examples, Strict JSON Format + [PLACEHOLDERS]</div></div>
  <div class="grid3">
    <div class="card"><h3>P1: Exception Classifier</h3><p>Maps <code>[SHIPMENT_COUNT]</code> notes to 6 fixed causes + None. <strong>Negative constraint:</strong> Never invent new causes; weather-precedence rule.</p></div>
    <div class="card"><h3>P2: Summary Generator</h3><p>Receives <code>[VERIFIED_JSON_STATS]</code> from Python/Excel. <strong>Negative constraint:</strong> Never alter or recalculate any verified number.</p></div>
    <div class="card"><h3>P3: Customer Drafter</h3><p>Drafts 2-sentence update for <code>[SHIPMENT_ID]</code>. <strong>Negative constraint:</strong> Never promise unverified ETAs or include PII.</p></div>
  </div>
  <div class="foot"><span>Aaroh Wankhade (150096726175) • RouteRise Case Study #125</span><span>Slide 8 of 10</span></div>
</div>

<!-- SLIDE 9: TESTING, VALIDATION & RESULTS -->
<div class="slide">
  <div class="top"><span class="pill">09 • TESTING &amp; VALIDATION</span><span class="brand">ITM SKILLS UNIVERSITY • SCHOOL OF FUTURE TECH</span></div>
  <div><h1>35-Case Audit, 10-Run Status &amp; Weekly Consistency</h1><div class="sub">Independently verified metrics + honest separation of Offline Fallback vs. Live Gemini</div></div>
  <div class="grid2">
    <table>
      <tr><th>Week</th><th>Shipments</th><th>Exceptions</th><th>Exc %</th><th>Late Flags</th></tr>
      <tr><td>Week 1</td><td>{W[0]['total']:,}</td><td>{W[0]['exceptions']:,}</td><td>{W[0]['exception_pct']}%</td><td>{W[0]['late_flags']:,}</td></tr>
      <tr><td>Week 2</td><td>{W[1]['total']:,}</td><td>{W[1]['exceptions']:,}</td><td>{W[1]['exception_pct']}%</td><td>{W[1]['late_flags']:,}</td></tr>
      <tr><td>Week 3</td><td>{W[2]['total']:,}</td><td>{W[2]['exceptions']:,}</td><td>{W[2]['exception_pct']}%</td><td>{W[2]['late_flags']:,}</td></tr>
      <tr><td>Week 4</td><td>{W[3]['total']:,}</td><td>{W[3]['exceptions']:,}</td><td>{W[3]['exception_pct']}%</td><td>{W[3]['late_flags']:,}</td></tr>
    </table>
    <div class="card"><h3>Audit &amp; Fault-Injection Results</h3><ul><li><strong>35-Case Audit (Offline Fallback):</strong> 34 Correct, 1 Partly correct, 0 Wrong.</li><li><strong>10-Run Live LLM:</strong> Recorded as <code>NOT_EXECUTED</code> without an active <code>AIza...</code> key (never fabricated).</li><li><strong>Fault Gates:</strong> +2 drift (&rarr; <code>MISMATCH</code>), ETA hallucination, and PII leaks are all blocked.</li></ul></div>
  </div>
  <div class="foot"><span>Aaroh Wankhade (150096726175) • RouteRise Case Study #125</span><span>Slide 9 of 10</span></div>
</div>

<!-- SLIDE 10: RESPONSIBLE AI, SYLLABUS MAPPING & CONCLUSION -->
<div class="slide dark">
  <div class="top"><span class="pill">10 • RESPONSIBLE AI, SYLLABUS &amp; CONCLUSION</span><span class="brand">ITM SKILLS UNIVERSITY • SCHOOL OF FUTURE TECH</span></div>
  <div style="margin:auto 0;">
    <h1>Responsible AI, CO1–CO5 &amp; Conclusion</h1>
    <div class="grid2" style="margin-top:16px;">
      <div style="background:#1E293B;padding:18px;border-radius:14px;">
        <h3 style="color:#FDE047;margin-top:0;">Syllabus Mapping (CO1–CO5)</h3>
        <p style="font-size:10.5pt;line-height:1.5;"><strong>CO1:</strong> Gemini vs ChatGPT tool selection.<br><strong>CO2:</strong> 6-block P1/P2/P3 prompt chaining.<br><strong>CO3:</strong> Python/Excel/React &amp; PDF reports.<br><strong>CO4:</strong> 4-stage Input &rarr; AI &rarr; Gate &rarr; Output.<br><strong>CO5:</strong> PII redaction, ETA gate &amp; HITL.</p>
      </div>
      <div style="background:#1E293B;padding:18px;border-radius:14px;border-left:4px solid #10B981;">
        <h3 style="color:#10B981;margin-top:0;">Business Question &amp; Go Decision</h3>
        <p style="font-size:10.5pt;line-height:1.5;">Weeks 1–3 stay consistent (9.67%–10.01%) while Week 4 surfaces a real 11.96% spike. <strong>Decision: GO</strong> with mandatory Python/Excel verification and Operations Manager HITL approval.</p>
      </div>
    </div>
  </div>
  <div class="foot"><span>Aaroh Wankhade (150096726175) • B.Tech CSE 2025–2029 (Sem II)</span><span>Slide 10 of 10</span></div>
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
print(f"Generated 10-Slide Presentation PDF -> {PDF_PATH}")
