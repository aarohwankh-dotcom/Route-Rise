# RouteRise 2.0 — Zero-Trust Shipment Exception & Customer Update Workflow

**Case Study #125 (Variant E)** • **ITM Skills University — School of Future Tech**  
**Student:** Aaroh Wankhade (`150096726175`) • **Batch:** B.Tech CSE 2025–2029 (Semester II) • **Course:** AI Tools & Prompt Engineering  
**Live Demo:** **[https://route-rise.onrender.com/](https://route-rise.onrender.com/)**

---

## Live Command Center Preview

🔗 **Try the Live App:** **[https://route-rise.onrender.com/](https://route-rise.onrender.com/)**

![RouteRise 2.0 Command Center](data/ui_map_preview.png)

---

## Core Concept: Zero-Trust Arithmetic Architecture

RouteRise (Ahmedabad) handles **1,200 shipments/day** (**33,600 synthetic records** over 4 weeks across 8 Ahmedabad hubs). Instead of trusting an LLM to both read unstructured tracking notes and perform arithmetic, RouteRise 2.0 separates responsibilities:

1. **AI (Semantic Layer):** Reads PII-redacted tracking notes, classifies delay causes via Prompt `P1`, and drafts summaries (`P2`) and policy-safe customer updates (`P3`) in strict JSON.
2. **Python & Excel (Deterministic Math Layer):** Independently recomputes every count, percentage, and `actual_hours > sla_hours` late flag, blocking any `MISMATCH` before publication.
3. **Operations Manager (Human-in-the-Loop):** Reviews verified outputs and dispatches approved customer emails via macOS Mail (`aarohwankh@gmail.com`).

---

## 4-Stage Workflow

`START (1,200/day CSV)` → **Stage 1: Schema, Duplicate & PII Redaction Gate** → **Stage 2: AI Summarisation (`P1` JSON)** → **Stage 3: Python/Excel Verification Gate (`MATCH` / `MISMATCH`)** → **Stage 4: Ops Manager HITL & PDF Report / Mail Dispatch** → `END`

---

## Verified Dataset & Audit Metrics

| Metric | Value | Source |
| :--- | :--- | :--- |
| **Total Synthetic Shipments** | `33,600` (`1,200/day × 28 days`) | `data/routerise_ahmedabad_4weeks.csv` |
| **Total Exceptions / Late Flags** | `3,490` (`10.39%`) / `3,072` (`9.14%`) | Independently measured in Python |
| **Week 1 – Week 4 Exception Rates** | `9.67%`, `9.90%`, `10.01%`, `11.96%` | Week 4 reflects monsoon/congestion spike |
| **35-Case Audit (Offline Fallback)** | `34 Correct`, `1 Partly correct`, `0 Wrong` | `data/test_cases_35.csv` |
| **10-Run Live LLM Reliability** | `NOT_EXECUTED` without `AIza...` key | `routerise_pipeline.py` (never fabricated) |

---

## Deliverables Included

- **3-Page Executive Report PDF:** `RouteRise_CaseStudy_125_Report.pdf`
- **10-Slide Editorial Presentation PDF:** `RouteRise_CaseStudy_125_Presentation.pdf`
- **Excel Verification Workbook:** `RouteRise_Verification_Workbook.xlsx`
- **Viva & Speaker Script:** `RouteRise_Viva_and_Speaker_Script.md`
- **Live React + Python Command Center:** `server.py` + `demo-ui/`

---

## Quick Start

```bash
# Optional: enable live Gemini 2.5 Flash mode (never commit .env)
echo 'GEMINI_API_KEY=your_aiza_key_here' > .env

# Start backend + React UI at http://127.0.0.1:8765
python3 server.py
```
Or double-click `start_demo.command` on macOS.
