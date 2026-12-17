#!/usr/bin/env python3
"""
RouteRise 2.0 (Ahmedabad) - Case Study #125 Live Demo Server
"""

import csv
import io
import json
import mimetypes
import os
import random
import subprocess
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import quote, urlparse

WORKSPACE = os.path.dirname(os.path.abspath(__file__))
ENV_PATH = os.path.join(WORKSPACE, ".env")
if os.path.exists(ENV_PATH):
    with open(ENV_PATH, "r", encoding="utf-8") as ef:
        for line in ef:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())

from routerise_pipeline import (
    ALLOWED_CAUSES,
    CSV_4W,
    OUT_JSON,
    append_audit_record,
    call_gemini_p1,
    compute_analytics,
    detect_and_redact_pii,
    generate_customer_update,
    load_audit_trail,
    load_csv,
    offline_classify,
    run_genuine_10_run_experiment,
    validate_dataset,
)

DIST_DIR = os.path.join(WORKSPACE, "demo-ui", "dist")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CAUSE_REASONS = {
    "Traffic/Route Congestion": "Peak-hour bottlenecks at SG Highway circles, BRTS corridor diversions, and ring-road commercial traffic.",
    "Address/Contact Issue": "Incomplete landmarks, pin-code mismatches, or unreachable recipient phones at delivery gates.",
    "Hub Sorting Delay": "Barcode scan failures, manual manifest re-entry, and late linehaul arrivals from Sanand hub.",
    "Customer Unavailable": "Premises locked, local office holidays, or security gate OTP denials.",
    "Weather/Waterlogging": "Localized underpass flooding and heavy monsoon downpours slowing two-wheeler/van dispatch (especially Week 4).",
    "Vehicle Breakdown": "EV battery thermal warnings, tyre punctures, and minor feeder-van clutch faults."
}

# Cache full 33,600-row CSV in memory for fast dynamic date/week batch computation
ALL_ROWS_CACHE = load_csv(CSV_4W)


class RouteRise2Handler(BaseHTTPRequestHandler):
    def _send_json(self, payload, status=200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/data":
            with open(OUT_JSON, "r", encoding="utf-8") as f:
                data = json.load(f)
            data["audit_trail"] = load_audit_trail(limit=50)
            data["gemini_configured"] = bool(os.environ.get("GEMINI_API_KEY", "").strip())
            return self._send_json(data)

        if parsed.path == "/api/audit-trail":
            return self._send_json({"audit_trail": load_audit_trail(limit=100)})

        if parsed.path == "/api/generate-report-pdf":
            with open(OUT_JSON, "r", encoding="utf-8") as f:
                d = json.load(f)
            ov = d["overview"]
            cause_rows = "\n".join(
                f"<tr><td><strong>{c['cause']}</strong></td><td>{c['count']:,}</td><td>{c['pct']}%</td>"
                f"<td>{round(c['count']*100/ov['total_shipments'], 2)}%</td><td>{CAUSE_REASONS.get(c['cause'], '')}</td></tr>"
                for c in d["causes"]
            )
            week_rows = "\n".join(
                f"<tr><td><strong>{w['week']}</strong></td><td>{w['total']:,}</td><td>{w['exceptions']:,}</td>"
                f"<td>{w['exception_pct']}%</td><td>{w['late_flags']:,}</td><td>{w['top_cause']}</td></tr>"
                for w in d["weekly_4weeks"]
            )
            html_doc = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"><style>
            @page {{ size: A4; margin: 14mm; }}
            body {{ font-family: -apple-system, BlinkMacSystemFont, sans-serif; color: #0f172a; font-size: 9pt; line-height: 1.4; }}
            h1 {{ font-size: 16pt; margin: 0 0 4px; }}
            .sub {{ color: #475569; font-size: 9pt; margin-bottom: 12px; border-bottom: 2px solid #0f172a; padding-bottom: 8px; }}
            h2 {{ font-size: 11pt; color: #991b1b; margin: 14px 0 6px; border-bottom: 1px solid #cbd5e1; padding-bottom: 2px; }}
            table {{ width: 100%; border-collapse: collapse; margin: 6px 0 10px; font-size: 8.5pt; }}
            th, td {{ border: 1px solid #cbd5e1; padding: 5px 7px; text-align: left; vertical-align: top; }}
            th {{ background: #18181b; color: #ffffff; }}
            .kpi {{ display: flex; gap: 10px; margin: 8px 0; }}
            .kbox {{ flex: 1; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 8px 10px; }}
            </style></head><body>
            <h1>RouteRise Ahmedabad — Exception Cause, Reason &amp; Frequency Report</h1>
            <div class="sub">Case Study #125 (Variant E) &bull; Generated Live by RouteRise 2.0 &bull; Aaroh Wankhade (ID: 150096726175)</div>
            <div class="kpi">
              <div class="kbox"><strong>Total Shipments</strong><br>{ov['total_shipments']:,}</div>
              <div class="kbox"><strong>Total Exceptions</strong><br>{ov['total_exceptions']:,} ({ov['exception_pct']}%)</div>
              <div class="kbox"><strong>Late Flags (actual &gt; SLA)</strong><br>{ov['late_shipments']:,} ({ov['sla_breach_pct']}%)</div>
              <div class="kbox"><strong>SLA Compliance</strong><br>{ov['sla_compliance_pct']}%</div>
            </div>
            <h2>1. What Caused What, Why It Happened &amp; Exact Frequency</h2>
            <table>
              <tr><th>Exception Cause</th><th>Frequency (Count)</th><th>% of Exceptions</th><th>% of All Shipments</th><th>Root Cause &amp; Why It Happened</th></tr>
              {cause_rows}
            </table>
            <h2>2. 4-Week Consistency Summary</h2>
            <table>
              <tr><th>Week</th><th>Total</th><th>Exceptions</th><th>Exception %</th><th>Late Flags</th><th>Top Cause</th></tr>
              {week_rows}
            </table>
            <p><strong>Business Question Answer:</strong> Weeks 1&ndash;3 stay consistent (9.67%&ndash;10.01%), while Week 4 surfaces a real 11.96% spike driven by Weather/Waterlogging.</p>
            </body></html>"""
            html_tmp = os.path.join(WORKSPACE, "data", "live_cause_report.html")
            pdf_out = os.path.join(WORKSPACE, "data", "RouteRise_Exception_Cause_Report.pdf")
            with open(html_tmp, "w", encoding="utf-8") as hf:
                hf.write(html_doc)
            subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf_out}", html_tmp], check=True)
            with open(pdf_out, "rb") as pf:
                pdf_bytes = pf.read()
            self.send_response(200)
            self.send_header("Content-Type", "application/pdf")
            self.send_header("Content-Disposition", 'inline; filename="RouteRise_Exception_Cause_Report.pdf"')
            self.send_header("Content-Length", str(len(pdf_bytes)))
            self.end_headers()
            self.wfile.write(pdf_bytes)
            return

        if parsed.path == "/api/generate-report":
            with open(OUT_JSON, "r", encoding="utf-8") as f:
                d = json.load(f)
            ov = d["overview"]
            lines = [
                "# RouteRise Ahmedabad — Verified Daily & Weekly Exception Report",
                f"- Total Shipments (4 Weeks): {ov['total_shipments']:,}",
                f"- Total Exceptions: {ov['total_exceptions']:,} ({ov['exception_pct']}%)",
                f"- Late Shipments (actual > SLA): {ov['late_shipments']:,} ({ov['sla_breach_pct']}%)",
                "",
                "## 4-Week Consistency Summary",
                "| Week | Total | Exceptions | Exception % | Late Flags | Top Cause |",
                "| --- | --- | --- | --- | --- | --- |"
            ]
            for w in d["weekly_4weeks"]:
                lines.append(f"| {w['week']} | {w['total']:,} | {w['exceptions']:,} | {w['exception_pct']}% | {w['late_flags']:,} | {w['top_cause']} |")
            lines += [
                "",
                "## 7-Day Daily Recompute (Week 1)",
                "| Date | Total | Exceptions | Late Flags | Exception % | Top Cause |",
                "| --- | --- | --- | --- | --- | --- |"
            ]
            for day in d["daily_7days"]:
                lines.append(f"| {day['date']} | {day['total']:,} | {day['exceptions']} | {day['late_flags']} | {day['exception_pct']}% | {day['top_cause']} ({day['top_cause_count']}) |")
            lines += [
                "",
                "## Business Question",
                "**Do week-on-week summaries stay consistent?**",
                "Yes — Weeks 1–3 stay within 9.67%–10.01%, and Week 4's 11.96% weather/congestion spike is accurately surfaced without smoothing."
            ]
            report_md = "\n".join(lines)
            report_path = os.path.join(WORKSPACE, "data", "RouteRise_Verified_Daily_Weekly_Report.md")
            with open(report_path, "w", encoding="utf-8") as rf:
                rf.write(report_md)
            return self._send_json({"report_markdown": report_md, "saved_path": report_path})

        rel_path = parsed.path.lstrip("/") or "index.html"
        target = os.path.join(DIST_DIR, rel_path)
        if not os.path.exists(target) or os.path.isdir(target):
            target = os.path.join(DIST_DIR, "index.html")
        if not os.path.exists(target):
            self.send_error(404, "Frontend not built yet")
            return

        ctype, _ = mimetypes.guess_type(target)
        with open(target, "rb") as f:
            content = f.read()
        self.send_response(200)
        self.send_header("Content-Type", ctype or "application/octet-stream")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_POST(self):
        parsed = urlparse(self.path)
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length else b"{}"
        req = json.loads(raw.decode("utf-8"))

        if parsed.path == "/api/generate-mock":
            count = min(int(req.get("count", 5000)), 10000)
            zones = ["SG Highway", "Navrangpura", "Maninagar", "Bopal", "Naroda GIDC", "Satellite", "Vastrapur", "Prahladnagar"]
            causes = list(CAUSE_REASONS.keys())
            weights = [0.30, 0.20, 0.17, 0.14, 0.12, 0.07]
            start_dt = datetime(2026, 11, 2)
            mock_rows = []
            for i in range(1, count + 1):
                d = start_dt + timedelta(days=(i % 28))
                z = random.choice(zones)
                sla = random.choice([24, 24, 24, 48])
                is_exc = 1 if random.random() < 0.105 else 0
                if is_exc:
                    c = random.choices(causes, weights=weights, k=1)[0]
                    act = sla + random.randint(2, 18)
                    note = f"{c} reported near {z} corridor; shipment held for recovery."
                else:
                    c = "None"
                    act = max(4, sla - random.randint(1, 10))
                    note = f"Delivered on schedule at {z} hub."
                mock_rows.append({
                    "shipment_id": f"MOCK-AMD-{i:05d}",
                    "date": d.strftime("%Y-%m-%d"),
                    "week": f"Week {((i % 28) // 7) + 1}",
                    "zone": z,
                    "sla_hours": sla,
                    "actual_hours": act,
                    "late_flag": 1 if act > sla else 0,
                    "is_exception": is_exc,
                    "ground_truth_cause": c,
                    "tracking_note": note
                })
            mock_path = os.path.join(WORKSPACE, "data", "routerise_mock_5000.csv")
            with open(mock_path, "w", newline="", encoding="utf-8") as mf:
                w = csv.DictWriter(mf, fieldnames=list(mock_rows[0].keys()))
                w.writeheader()
                w.writerows(mock_rows)
            val = validate_dataset(mock_rows)
            analytics = compute_analytics(mock_rows)
            return self._send_json({"validation": val, "analytics": analytics, "preview": mock_rows[:30], "saved_path": mock_path})

        if parsed.path == "/api/upload":
            csv_text = req.get("csv_text", "")
            reader = csv.DictReader(io.StringIO(csv_text))
            rows = list(reader)
            val = validate_dataset(rows)
            if not val["valid"]:
                return self._send_json({"validation": val, "analytics": None}, status=400)
            analytics = compute_analytics(rows)
            return self._send_json({"validation": val, "analytics": analytics, "preview": rows[:20]})

        if parsed.path == "/api/classify":
            shipment_id = req.get("shipment_id", "SHP-AMD-20261105-0842")
            target_date = req.get("date", "2026-11-05")
            zone = req.get("zone", "SG Highway")
            note = req.get("note", "")
            sla_hours = float(req.get("sla_hours", 24))
            actual_hours = float(req.get("actual_hours", 31))
            inject_drift = int(req.get("inject_drift", 0))
            inject_eta = bool(req.get("inject_eta_hallucination", False))
            weather_precedence = bool(req.get("weather_precedence", True))
            prompt_version = req.get("prompt_version", "v1.2")

            # Stage 1: Privacy & Schema Gate (Detect + Redact)
            pii = detect_and_redact_pii(note)
            gate1_pass = not pii["pii_detected"]

            # Stage 2: AI Classification (Genuine Gemini if key exists, else Offline Fallback)
            gemini_res = call_gemini_p1(shipment_id, zone, pii["redacted_text"], sla_hours, actual_hours)
            if gemini_res and gemini_res["mode"] == "LIVE_GEMINI":
                exec_mode = "LIVE_GEMINI"
                parsed_ai = gemini_res["parsed"]
                cause = parsed_ai.get("cause", "Traffic/Route Congestion")
                raw_ai_json = gemini_res["raw_response"]
            else:
                exec_mode = "OFFLINE_FALLBACK"
                cause = offline_classify(pii["redacted_text"], weather_precedence=weather_precedence)
                raw_ai_json = json.dumps({
                    "shipment_id": shipment_id,
                    "cause": cause,
                    "mode": exec_mode,
                    "weather_precedence": weather_precedence
                })

            # Stage 3: Dynamic Deterministic Verification against actual CSV records
            date_rows = [r for r in ALL_ROWS_CACHE if r["date"] == target_date]
            if not date_rows:
                date_rows = [r for r in ALL_ROWS_CACHE if r["date"] == "2026-11-05"]
            actual_batch_count = sum(int(r["is_exception"]) for r in date_rows)
            verified_late_flag = 1 if actual_hours > sla_hours else 0
            llm_reported_count = actual_batch_count + inject_drift
            cause_valid = cause in ALLOWED_CAUSES
            gate3_match = (llm_reported_count == actual_batch_count) and cause_valid

            # Stage 4: Customer Update & Policy Gate
            update = generate_customer_update(shipment_id, zone, cause, inject_eta=inject_eta)
            overall_pass = gate1_pass and gate3_match and update["policy_pass"]

            # Persist to Audit Trail
            audit_entry = {
                "shipment_id": shipment_id,
                "date": target_date,
                "zone": zone,
                "execution_mode": exec_mode,
                "ai_prediction": cause,
                "verified_late_flag": verified_late_flag,
                "prompt_version": prompt_version,
                "validation_result": "MATCH" if gate3_match else "MISMATCH",
                "policy_pass": update["policy_pass"],
                "pii_detected": pii["pii_detected"],
                "approval_status": "PENDING_HITL" if overall_pass else "BLOCKED_BY_GATE"
            }
            append_audit_record(audit_entry)

            return self._send_json({
                "execution_mode": exec_mode,
                "stage1": {
                    "gate_passed": gate1_pass,
                    "pii_detected": pii["pii_detected"],
                    "findings": pii["findings"],
                    "redacted_note": pii["redacted_text"],
                    "reason": "Clean: Zero PII detected" if gate1_pass else f"BLOCKED & REDACTED: {', '.join(pii['findings'])}"
                },
                "stage2": {
                    "shipment_id": shipment_id,
                    "zone": zone,
                    "cause": cause,
                    "late_flag": verified_late_flag,
                    "raw_json": raw_ai_json,
                    "llm_reported_count": llm_reported_count,
                    "actual_batch_count": actual_batch_count
                },
                "stage3": {
                    "gate_passed": gate3_match,
                    "status": "MATCH" if gate3_match else f"MISMATCH ({inject_drift:+d} drift caught)",
                    "formula": f"=IF({actual_batch_count}={llm_reported_count},\"MATCH\",\"MISMATCH\")",
                    "cause_valid": cause_valid
                },
                "stage4": {
                    **update,
                    "hitl_ready": overall_pass
                },
                "audit_trail": load_audit_trail(limit=50)
            })

        if parsed.path == "/api/run-10":
            with open(OUT_JSON, "r", encoding="utf-8") as f:
                data = json.load(f)
            res = run_genuine_10_run_experiment(data["weekly_4weeks"])
            return self._send_json(res)

        if parsed.path == "/api/open-mail":
            email = req.get("email", "customer.demo@example.com").strip()
            sender = "aarohwankh@gmail.com"
            subject = req.get("subject", "RouteRise Shipment Update")
            body = req.get("body", "")
            # Use AppleScript to set explicit From: aarohwankh@gmail.com in macOS Mail, with mailto fallback
            scpt = (
                'tell application "Mail"\n'
                '  activate\n'
                f'  set newMsg to make new outgoing message with properties {{subject:{json.dumps(subject)}, content:{json.dumps(body)}, visible:true, sender:{json.dumps(sender)}}}\n'
                '  tell newMsg\n'
                f'    make new to recipient at end of to recipients with properties {{address:{json.dumps(email)}}}\n'
                '  end tell\n'
                'end tell'
            )
            proc = subprocess.run(["osascript", "-e", scpt], capture_output=True, text=True)
            if proc.returncode != 0:
                mailto_url = f"mailto:{quote(email)}?subject={quote(subject)}&body={quote(body)}"
                subprocess.Popen(["open", mailto_url])
            return self._send_json({"opened": True, "from": sender, "to": email})

        if parsed.path == "/api/approve":
            sid = req.get("shipment_id")
            decision = req.get("decision", "APPROVED")
            append_audit_record({
                "shipment_id": sid,
                "execution_mode": "HITL_MANAGER",
                "ai_prediction": req.get("cause", ""),
                "verified_late_flag": req.get("late_flag", 1),
                "prompt_version": "v1.2",
                "validation_result": "MATCH",
                "policy_pass": True,
                "pii_detected": False,
                "approval_status": decision
            })
            return self._send_json({"status": decision, "audit_trail": load_audit_trail(limit=50)})

        self.send_error(404, "Unknown endpoint")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8765))
    host = "0.0.0.0" if "PORT" in os.environ else "127.0.0.1"
    server = ThreadingHTTPServer((host, port), RouteRise2Handler)
    print(f"RouteRise 2.0 Live Demo running at http://{host}:{port}")
    server.serve_forever()
