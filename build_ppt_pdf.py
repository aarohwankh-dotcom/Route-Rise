#!/usr/bin/env python3
"""
Builds RouteRise_CaseStudy_125_Presentation.pdf in a bold Swiss/editorial pitch-deck
style inspired by the user's reference, using the RouteRise 2.0 color palette
(#18181B Obsidian, #F4F3EF Alabaster, #FDE047 Sun-Yellow, #10B981 Emerald).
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
<title>RouteRise 2.0 — Editorial 10-Slide Deck</title>
<style>
  @page {{ size: 13.333in 7.5in; margin: 0; }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", sans-serif;
    background: #18181B;
    color: #F4F3EF;
  }}
  .slide {{
    width: 13.333in;
    height: 7.5in;
    padding: 0.48in 0.65in;
    page-break-after: always;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: relative;
    overflow: hidden;
  }}
  .s-dark {{ background: radial-gradient(circle at 80% 20%, #27272A 0%, #141416 65%, #09090B 100%); color: #F4F3EF; }}
  .s-light {{ background: #F4F3EF; color: #18181B; }}
  .s-yellow {{ background: #FDE047; color: #18181B; }}
  .s-emerald {{ background: #064E3B; color: #ECFDF5; }}

  .topbar {{
    display: flex; justify-content: space-between; align-items: center;
    font-size: 9pt; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase;
    opacity: 0.78;
  }}
  .foot {{
    display: flex; justify-content: space-between; align-items: center;
    font-size: 8.5pt; font-weight: 600; opacity: 0.65;
    border-top: 1px solid currentColor; padding-top: 8px;
  }}

  .hero-num {{
    font-size: 136pt;
    font-weight: 900;
    line-height: 0.85;
    letter-spacing: -0.05em;
    margin: 0;
  }}
  .h-title {{
    font-size: 38pt;
    font-weight: 800;
    line-height: 1.05;
    letter-spacing: -0.03em;
    margin: 0;
  }}
  .h-sub {{
    font-size: 14pt;
    font-weight: 500;
    opacity: 0.78;
    margin-top: 10px;
  }}

  .spec-list {{ display: flex; flex-direction: column; gap: 16px; }}
  .spec-item {{
    border-bottom: 1px solid rgba(255,255,255,0.22);
    padding-bottom: 10px;
    font-size: 14pt;
    font-weight: 600;
    display: flex;
    justify-content: space-between;
  }}
  .s-light .spec-item {{ border-bottom-color: rgba(24,24,27,0.2); }}

  .grid2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 32px; align-items: center; flex: 1; }}
  .grid3 {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 20px; align-items: stretch; flex: 1; margin: 22px 0; }}

  .card-dark {{
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 20px;
    padding: 22px;
  }}
  .card-light {{
    background: #FFFFFF;
    border: 1px solid rgba(24,24,27,0.08);
    border-radius: 20px;
    padding: 22px;
    box-shadow: 0 12px 30px rgba(0,0,0,0.05);
  }}
  table {{ width: 100%; border-collapse: collapse; font-size: 10.5pt; }}
  th, td {{ padding: 10px 12px; text-align: left; border-bottom: 1px solid rgba(255,255,255,0.14); }}
  .s-light th, .s-light td {{ border-bottom-color: rgba(24,24,27,0.12); }}
  th {{ font-size: 9pt; text-transform: uppercase; letter-spacing: 0.06em; opacity: 0.7; }}
  code {{ font-family: "SF Mono", Menlo, monospace; font-size: 9.5pt; background: rgba(253,224,71,0.22); padding: 2px 6px; border-radius: 4px; }}
</style>
</head>
<body>

<!-- SLIDE 1: BOLD EDITORIAL COVER -->
<div class="slide s-dark">
  <div class="topbar">
    <span>ITM SKILLS UNIVERSITY &bull; SCHOOL OF FUTURE TECH</span>
    <span>CASE STUDY #125 • VARIANT E</span>
  </div>
  <div style="margin:auto 0;">
    <div style="font-size:12pt;font-weight:700;color:#FDE047;letter-spacing:0.12em;margin-bottom:10px;">ROUTERISE LOGISTICS • AHMEDABAD</div>
    <div class="h-title" style="font-size:44pt;">Zero-Trust Shipment<br>Exception &amp; Customer<br>Update Workflow.</div>
    <div class="h-sub">AI Tools &amp; Prompt Engineering (Sem II) — Aaroh Wankhade • Roll No: 150096726175 • Batch 2025–2029</div>
  </div>
  <div class="foot">
    <span>1,200 Shipments / Day &bull; 33,600 Synthetic Records</span>
    <span>01 / 10</span>
  </div>
</div>

<!-- SLIDE 2: MASSIVE SCALE & THE PROBLEM -->
<div class="slide s-light">
  <div class="topbar">
    <span>02 • THE PROBLEM WE ARE SOLVING</span>
    <span>MANUAL EXCEPTION REPORTING</span>
  </div>
  <div class="grid2">
    <div>
      <div class="hero-num" style="color:#18181B;">1,200</div>
      <div style="font-size:18pt;font-weight:800;margin-top:8px;">Shipments every single day.</div>
      <div class="h-sub" style="font-size:12.5pt;">Staff manually read unstructured tracking notes, count delays, and write customer updates — causing late reports, miscounts, and risky ETA promises.</div>
    </div>
    <div class="spec-list">
      <div class="spec-item"><span>Manual Triage Time</span><span style="color:#EF4444;">~105 min / day</span></div>
      <div class="spec-item"><span>Counting Risk</span><span>116 vs 114 mismatch</span></div>
      <div class="spec-item"><span>ETA Hallucination</span><span>False delivery promises</span></div>
      <div class="spec-item"><span>Privacy Risk</span><span>Customer PII exposure</span></div>
    </div>
  </div>
  <div class="foot">
    <span>Aaroh Wankhade (150096726175) • ITM Skills University</span>
    <span>02 / 10</span>
  </div>
</div>

<!-- SLIDE 3: OFFICIAL CASE PARAMETERS & SCALE (WORLD/NETWORK STYLE) -->
<div class="slide s-emerald">
  <div class="topbar">
    <span>03 • OFFICIAL CASE PARAMETERS</span>
    <span>VARIANT E — AHMEDABAD</span>
  </div>
  <div class="grid2">
    <div>
      <div style="font-size:12pt;font-weight:700;color:#FDE047;margin-bottom:6px;">28 DAYS &times; 1,200 SHIPMENTS/DAY</div>
      <div class="hero-num" style="font-size:108pt;color:#FFFFFF;">33,600</div>
      <div style="font-size:16pt;font-weight:700;margin-top:10px;color:#A7F3D0;">Total Synthetic Records Verified</div>
      <div style="margin-top:18px;display:inline-block;background:#FFFFFF;color:#064E3B;padding:10px 16px;border-radius:12px;font-weight:800;font-size:11.5pt;">
        Business Question: Do week-on-week summaries stay consistent?
      </div>
    </div>
    <div class="spec-list">
      <div class="spec-item"><span>City &amp; Hubs</span><span>Ahmedabad (8 Zones)</span></div>
      <div class="spec-item"><span>Free-Tier Tools</span><span>Gemini 2.5 Flash vs ChatGPT</span></div>
      <div class="spec-item"><span>Reliability Test</span><span>10 Weekly Prompt Runs</span></div>
      <div class="spec-item"><span>Audit Target</span><span>&ge; 30 Scored Test Cases</span></div>
    </div>
  </div>
  <div class="foot">
    <span>Case Study #125 • School of Future Tech</span>
    <span>03 / 10</span>
  </div>
</div>

<!-- SLIDE 4: OUR SOLUTION — ZERO-TRUST ARITHMETIC (SUN-YELLOW BOLD) -->
<div class="slide s-yellow">
  <div class="topbar">
    <span>04 • PROPOSED SOLUTION</span>
    <span>ZERO-TRUST ARITHMETIC ARCHITECTURE</span>
  </div>
  <div style="margin:auto 0;">
    <div class="h-title" style="font-size:40pt;max-width:10.5in;">You don't trust an LLM to do math.<br>You let AI read language, and Python verify every number.</div>
    <div class="grid3" style="margin-top:28px;">
      <div class="card-light">
        <div style="font-size:10pt;font-weight:800;color:#0284C7;">01 • AI (SEMANTIC)</div>
        <h3 style="margin:6px 0;">Understand Notes</h3>
        <p style="font-size:11pt;margin:0;color:#52525B;">Classifies redacted notes into fixed causes and drafts structured JSON summaries &amp; SMS updates.</p>
      </div>
      <div class="card-light">
        <div style="font-size:10pt;font-weight:800;color:#059669;">02 • PYTHON &amp; EXCEL (MATH)</div>
        <h3 style="margin:6px 0;">Verify Every Count</h3>
        <p style="font-size:11pt;margin:0;color:#52525B;">Recalculates counts, percentages, and <code>actual &gt; sla</code> flags, blocking any mismatch.</p>
      </div>
      <div class="card-light" style="background:#18181B;color:#FFFFFF;">
        <div style="font-size:10pt;font-weight:800;color:#FDE047;">03 • OPS MANAGER (HITL)</div>
        <h3 style="margin:6px 0;color:#FFFFFF;">Approve &amp; Send</h3>
        <p style="font-size:11pt;margin:0;color:#A1A1AA;">Human-in-the-Loop review before dispatching customer updates via Mail App.</p>
      </div>
    </div>
  </div>
  <div class="foot">
    <span>Aaroh Wankhade (150096726175) • RouteRise 2.0</span>
    <span>04 / 10</span>
  </div>
</div>

<!-- SLIDE 5: SYSTEM ARCHITECTURE & TECH STACK -->
<div class="slide s-dark">
  <div class="topbar">
    <span>05 • SYSTEM ARCHITECTURE</span>
    <span>END-TO-END STACK</span>
  </div>
  <div class="grid2">
    <div>
      <div class="h-title" style="font-size:32pt;">Modular, Auditable Stack.</div>
      <div class="h-sub" style="font-size:12.5pt;">Live Gemini 2.5 Flash mode (via <code>.env</code>) cleanly separated from Offline Deterministic Fallback mode.</div>
      <div class="spec-list" style="margin-top:24px;">
        <div class="spec-item"><span>Ingestion &amp; PII Gate</span><span>Python 3 (<code>server.py</code>)</span></div>
        <div class="spec-item"><span>AI Triage Engine</span><span>Gemini 2.5 Flash + Fallback</span></div>
        <div class="spec-item"><span>Deterministic Gate</span><span>Python + Excel Formulas</span></div>
        <div class="spec-item"><span>Command Center UI</span><span>React 18 + Framer Motion</span></div>
      </div>
    </div>
    <div class="card-dark">
      <div style="font-size:10pt;font-weight:800;color:#FDE047;margin-bottom:12px;">DATA FLOW &amp; INTERFACE CONTRACTS</div>
      <p style="font-size:11.5pt;line-height:1.6;color:#E4E4E7;margin:0;">
        1. Synthetic CSV (33,600 rows)<br>
        &rarr; 2. Schema, Dup &amp; PII Redaction Gate<br>
        &rarr; 3. Prompt P1 Classification (JSON)<br>
        &rarr; 4. Python / Excel Match Gate<br>
        &rarr; 5. Prompt P2 Summary &amp; P3 Customer Draft<br>
        &rarr; 6. Ops Manager HITL &amp; Mail Dispatch
      </p>
    </div>
  </div>
  <div class="foot">
    <span>ITM Skills University • School of Future Tech</span>
    <span>05 / 10</span>
  </div>
</div>

<!-- SLIDE 6: FOUR-STAGE WORKFLOW DIAGRAM -->
<div class="slide s-light">
  <div class="topbar">
    <span>06 • FOUR-STAGE WORKFLOW</span>
    <span>VALIDATION GATES &amp; HUMAN CHECKPOINT</span>
  </div>
  <div>
    <div class="h-title" style="font-size:28pt;">Four-Stage Workflow with Zero-Trust Gates</div>
  </div>
  <div style="flex:1;display:flex;align-items:center;justify-content:center;">
    <svg viewBox="0 0 760 140" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:sans-serif;border:1px solid #cbd5e1;border-radius:18px;padding:16px;background:#FFFFFF;">
      <rect x="6" y="42" width="76" height="44" rx="22" fill="#18181B" stroke="#18181B" stroke-width="1.5"/>
      <text x="44" y="61" font-size="8.5" font-weight="700" text-anchor="middle" fill="#FDE047">START</text>
      <text x="44" y="73" font-size="7.2" text-anchor="middle" fill="#E4E4E7">1,200/d CSV</text>
      <line x1="82" y1="64" x2="102" y2="64" stroke="#18181B" stroke-width="1.5" marker-end="url(#arr)"/>
      <rect x="104" y="36" width="114" height="56" rx="8" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.5"/>
      <text x="161" y="54" font-size="8.5" font-weight="700" text-anchor="middle" fill="#1E3A8A">1. Synthetic Data</text>
      <text x="161" y="66" font-size="7.5" text-anchor="middle" fill="#1E40AF">&amp; PII Redact Gate</text>
      <line x1="218" y1="64" x2="238" y2="64" stroke="#18181B" stroke-width="1.5" marker-end="url(#arr)"/>
      <rect x="240" y="36" width="114" height="56" rx="8" fill="#FEFCE8" stroke="#CA8A04" stroke-width="1.5"/>
      <text x="297" y="54" font-size="8.5" font-weight="700" text-anchor="middle" fill="#854D0E">2. AI Summarise</text>
      <text x="297" y="66" font-size="7.5" text-anchor="middle" fill="#A16207">P1 JSON Contract</text>
      <line x1="354" y1="64" x2="374" y2="64" stroke="#18181B" stroke-width="1.5" marker-end="url(#arr)"/>
      <polygon points="424,24 474,64 424,104 374,64" fill="#FEF2F2" stroke="#B91C1C" stroke-width="1.5"/>
      <text x="424" y="61" font-size="8" font-weight="700" text-anchor="middle" fill="#991B1B">3. Verify</text>
      <text x="424" y="72" font-size="7" text-anchor="middle" fill="#991B1B">Match?</text>
      <path d="M424,104 L424,126 L297,126 L297,94" fill="none" stroke="#B91C1C" stroke-width="1.3" stroke-dasharray="3,2" marker-end="url(#arrRed)"/>
      <text x="360" y="136" font-size="7.2" font-weight="700" text-anchor="middle" fill="#B91C1C">NO (MISMATCH: Block)</text>
      <line x1="474" y1="64" x2="498" y2="64" stroke="#059669" stroke-width="1.5" marker-end="url(#arr)"/>
      <text x="486" y="56" font-size="7" font-weight="700" text-anchor="middle" fill="#059669">YES</text>
      <polygon points="512,36 594,36 608,64 594,92 512,92 498,64" fill="#ECFDF5" stroke="#059669" stroke-width="1.5"/>
      <text x="553" y="57" font-size="8.2" font-weight="700" text-anchor="middle" fill="#065F46">Human Review</text>
      <text x="553" y="69" font-size="7.2" text-anchor="middle" fill="#047857">Ops Manager HITL</text>
      <line x1="608" y1="64" x2="628" y2="64" stroke="#18181B" stroke-width="1.5" marker-end="url(#arr)"/>
      <rect x="630" y="38" width="124" height="52" rx="22" fill="#18181B" stroke="#18181B" stroke-width="1.5"/>
      <text x="692" y="58" font-size="8.2" font-weight="700" text-anchor="middle" fill="#10B981">4. END: Verified</text>
      <text x="692" y="70" font-size="7.2" text-anchor="middle" fill="#E4E4E7">PDF Report &amp; Mail</text>
      <defs>
        <marker id="arr" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#18181B"/></marker>
        <marker id="arrRed" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#B91C1C"/></marker>
      </defs>
    </svg>
  </div>
  <div class="foot">
    <span>Aaroh Wankhade (150096726175) • Case Study #125</span>
    <span>06 / 10</span>
  </div>
</div>

<!-- SLIDE 7: LIVE DEMONSTRATION (ACTUAL UI SCREENSHOT) -->
<div class="slide s-dark">
  <div class="topbar">
    <span>07 • LIVE PROJECT DEMONSTRATION</span>
    <span>HTTP://127.0.0.1:8765</span>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:flex-end;">
    <div class="h-title" style="font-size:26pt;">RouteRise 2.0 Command Center</div>
    <div style="font-size:11pt;color:#FDE047;font-weight:700;">6 Functional Modules &bull; Live PDF &amp; Mail Dispatch</div>
  </div>
  <div style="flex:1;display:flex;align-items:center;justify-content:center;margin:8px 0;">
    <img src="file://{UI_IMG}" style="max-height:4.9in;border-radius:16px;border:1px solid rgba(255,255,255,0.18);box-shadow:0 20px 50px rgba(0,0,0,0.5);" />
  </div>
  <div class="foot">
    <span>Aaroh Wankhade (150096726175) • Live Viva Demo</span>
    <span>07 / 10</span>
  </div>
</div>

<!-- SLIDE 8: PROMPT ENGINEERING (6 BLOCKS + P1/P2/P3) -->
<div class="slide s-light">
  <div class="topbar">
    <span>08 • PROMPT ENGINEERING</span>
    <span>6 BUILDING BLOCKS &amp; CHAINING</span>
  </div>
  <div>
    <div class="h-title" style="font-size:28pt;">Three Modular Prompts. Strict JSON Contracts.</div>
    <div class="h-sub" style="font-size:12pt;">Role &bull; Context &bull; Task &bull; Constraints (Negative) &bull; Examples &bull; Format + <code>[PLACEHOLDERS]</code></div>
  </div>
  <div class="grid3">
    <div class="card-light" style="background:#FEF08A;">
      <div style="font-size:10pt;font-weight:800;">P1 • CLASSIFIER (v1.2)</div>
      <h3 style="margin:6px 0;">Cause Extraction</h3>
      <p style="font-size:10.5pt;">Maps <code>[SHIPMENT_COUNT]</code> notes to 6 fixed causes + None. <strong>Negative:</strong> Never invent categories; weather-precedence rule.</p>
    </div>
    <div class="card-light" style="background:#BBF7D0;">
      <div style="font-size:10pt;font-weight:800;">P2 • SUMMARY (v1.2)</div>
      <h3 style="margin:6px 0;">Verified Reporting</h3>
      <p style="font-size:10.5pt;">Uses <code>[VERIFIED_JSON_STATS]</code> from Python/Excel. <strong>Negative:</strong> Never alter or recalculate verified figures.</p>
    </div>
    <div class="card-light" style="background:#BAE6FD;">
      <div style="font-size:10pt;font-weight:800;">P3 • CUSTOMER SMS (v1.2)</div>
      <h3 style="margin:6px 0;">Safe Communication</h3>
      <p style="font-size:10.5pt;">Drafts 2-sentence update for <code>[SHIPMENT_ID]</code>. <strong>Negative:</strong> Never promise unverified ETAs or leak PII.</p>
    </div>
  </div>
  <div class="foot">
    <span>Aaroh Wankhade (150096726175) • Case Study #125</span>
    <span>08 / 10</span>
  </div>
</div>

<!-- SLIDE 9: TESTING & VALIDATION (BOLD BAR CHART + STATS) -->
<div class="slide s-dark">
  <div class="topbar">
    <span>09 • TESTING &amp; VALIDATION</span>
    <span>4-WEEK CONSISTENCY &amp; AUDIT</span>
  </div>
  <div class="grid2">
    <div>
      <div style="font-size:11pt;color:#FDE047;font-weight:700;margin-bottom:8px;">WEEKLY EXCEPTION RATES (33,600 RECORDS)</div>
      <div style="display:flex;align-items:flex-end;gap:20px;height:260px;padding-top:20px;border-bottom:1px solid rgba(255,255,255,0.2);">
        <div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;">
          <div style="font-size:11pt;font-weight:800;margin-bottom:6px;">{W[0]['exception_pct']}%</div>
          <div style="width:100%;height:68%;background:#FFFFFF;border-radius:8px 8px 0 0;"></div>
          <div style="font-size:10pt;margin-top:8px;color:#A1A1AA;">Wk 1</div>
        </div>
        <div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;">
          <div style="font-size:11pt;font-weight:800;margin-bottom:6px;">{W[1]['exception_pct']}%</div>
          <div style="width:100%;height:71%;background:#FFFFFF;border-radius:8px 8px 0 0;"></div>
          <div style="font-size:10pt;margin-top:8px;color:#A1A1AA;">Wk 2</div>
        </div>
        <div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;">
          <div style="font-size:11pt;font-weight:800;margin-bottom:6px;">{W[2]['exception_pct']}%</div>
          <div style="width:100%;height:73%;background:#FFFFFF;border-radius:8px 8px 0 0;"></div>
          <div style="font-size:10pt;margin-top:8px;color:#A1A1AA;">Wk 3</div>
        </div>
        <div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;">
          <div style="font-size:11pt;font-weight:800;color:#FDE047;margin-bottom:6px;">{W[3]['exception_pct']}%</div>
          <div style="width:100%;height:92%;background:#FDE047;border-radius:8px 8px 0 0;"></div>
          <div style="font-size:10pt;margin-top:8px;color:#FDE047;font-weight:700;">Wk 4</div>
        </div>
      </div>
    </div>
    <div class="spec-list">
      <div class="spec-item"><span>35-Case Audit (Offline)</span><span style="color:#10B981;">34 Correct • 1 Partly</span></div>
      <div class="spec-item"><span>10-Run Live LLM</span><span style="color:#FDE047;">NOT_EXECUTED (No AIza key)</span></div>
      <div class="spec-item"><span>+2 Drift Fault Gate</span><span style="color:#EF4444;">MISMATCH Blocked</span></div>
      <div class="spec-item"><span>SLA Compliance</span><span>{OV['sla_compliance_pct']}% Verified</span></div>
    </div>
  </div>
  <div class="foot">
    <span>Aaroh Wankhade (150096726175) • RouteRise 2.0</span>
    <span>09 / 10</span>
  </div>
</div>

<!-- SLIDE 10: RESPONSIBLE AI, SYLLABUS & CONCLUSION -->
<div class="slide s-light">
  <div class="topbar">
    <span>10 • RESPONSIBLE AI, SYLLABUS &amp; CONCLUSION</span>
    <span>ITM SKILLS UNIVERSITY • SCHOOL OF FUTURE TECH</span>
  </div>
  <div class="grid2">
    <div>
      <div style="font-size:11pt;font-weight:800;color:#059669;letter-spacing:0.08em;">GO WITH HITL APPROVAL</div>
      <div class="h-title" style="font-size:32pt;margin-top:6px;">Consistent, Verifiable,<br>and Human-Safe.</div>
      <div class="h-sub" style="font-size:12pt;">Weeks 1–3 stay steady (9.67%–10.01%) while Week 4 surfaces a real 11.96% weather spike. Zero-PII redaction + Mail App HITL keeps customers safe.</div>
    </div>
    <div class="spec-list">
      <div class="spec-item"><span>CO1 • Tool Selection</span><span>Gemini 2.5 Flash vs ChatGPT</span></div>
      <div class="spec-item"><span>CO2 • Prompt Engineering</span><span>6-Block P1/P2/P3 Chain</span></div>
      <div class="spec-item"><span>CO3 • AI Applications</span><span>PDF Reports &amp; React UI</span></div>
      <div class="spec-item"><span>CO4 • AI Workflows</span><span>4-Stage Verified Pipeline</span></div>
      <div class="spec-item"><span>CO5 • Responsible AI</span><span>PII Gate, ETA Gate &amp; HITL</span></div>
    </div>
  </div>
  <div class="foot">
    <span>Aaroh Wankhade • ID: 150096726175 • B.Tech CSE 2025–2029 (Sem II)</span>
    <span>10 / 10</span>
  </div>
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
print(f"Generated Editorial 10-Slide Presentation PDF -> {PDF_PATH}")
