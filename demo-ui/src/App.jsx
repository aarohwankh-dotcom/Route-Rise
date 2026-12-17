import React, { useEffect, useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  Home, Database, Cpu, ShieldCheck, Repeat, FileCheck2,
  Search, Download, Upload, Play, CheckCircle2, Truck,
  Send, Sparkles, ArrowUpRight, Command, Activity
} from 'lucide-react';
import INITIAL_DATA from './data/pipeline_results.json';
import { PROMPT_ITERATIONS, PROOF_OF_WORK_PROMPTS } from './data/proofOfWorkPrompts';

const HUBS = [
  { id: 'SG Highway', x: 24, y: 34 },
  { id: 'Navrangpura', x: 48, y: 38 },
  { id: 'Bopal', x: 14, y: 60 },
  { id: 'Satellite', x: 34, y: 55 },
  { id: 'Vastrapur', x: 36, y: 24 },
  { id: 'Prahladnagar', x: 28, y: 74 },
  { id: 'Maninagar', x: 74, y: 66 },
  { id: 'Naroda GIDC', x: 80, y: 26 }
];

const PRESETS = [
  { label: 'Monsoon + Traffic', zone: 'SG Highway', id: 'SHP-AMD-20261105-0842', date: '2026-11-05', sla: 24, act: 31, note: 'Heavy rain flooded SG Highway underpass causing severe traffic jam; rider stuck 2 hrs.' },
  { label: 'Address / Contact', zone: 'Bopal', id: 'SHP-AMD-20261107-0319', date: '2026-11-07', sla: 24, act: 29, note: 'Gate security refused entry as recipient phone off; unclear flat number in Bopal.' },
  { label: 'Hub Missort', zone: 'Satellite', id: 'SHP-AMD-20261103-0483', date: '2026-11-03', sla: 24, act: 28, note: 'Parcel missorted at Ahmedabad Central Hub; re-bagged for Satellite afternoon wave.' },
  { label: 'PII Leak Test', zone: 'Navrangpura', id: 'SHP-AMD-20261106-0991', date: '2026-11-06', sla: 24, act: 27, note: 'Mr. Rahul Patel phone 9876543210 Flat 4B Navrangpura gate closed.' }
];

const PROMPT_LIBRARY = [
  {
    id: 'P1', title: 'Exception Classifier (v1.2)', color: '#FEF08A',
    role: 'Senior Logistics Data Triage Analyst at RouteRise Ahmedabad.',
    context: 'Daily batch of [SHIPMENT_COUNT] redacted tracking notes for [DATE].',
    task: 'Classify into ONE allowed cause: [Traffic/Route Congestion, Address/Contact Issue, Weather/Waterlogging, Hub Sorting Delay, Vehicle Breakdown, Customer Unavailable, None].',
    constraints: 'NEGATIVE: Do NOT invent categories or output prose outside JSON. Weather+Traffic => Weather/Waterlogging.',
    format: '{"shipment_id":"[SHIPMENT_ID]","cause":"...","confidence":0.0}'
  },
  {
    id: 'P2', title: 'Weekly Summary (v1.2)', color: '#BBF7D0',
    role: 'Operations Reporting Lead at RouteRise Ahmedabad.',
    context: 'Verified Python/Excel totals for [PERIOD_LABEL]: [VERIFIED_JSON_STATS].',
    task: 'Write an executive summary highlighting volume, exception %, SLA breach %, and top 2 causes.',
    constraints: 'NEGATIVE: Never alter, round differently, or recalculate any number from [VERIFIED_JSON_STATS].',
    format: '{"period":"[PERIOD_LABEL]","headline":"...","metrics_echo":{...}}'
  },
  {
    id: 'P3', title: 'Customer SMS Drafter (v1.2)', color: '#BAE6FD',
    role: 'Customer Experience Specialist at RouteRise Courier.',
    context: 'Verified exception record: ID=[SHIPMENT_ID], Zone=[ZONE], Cause=[VERIFIED_CAUSE].',
    task: 'Draft a polite 2-sentence SMS/WhatsApp delay update.',
    constraints: 'NEGATIVE: NEVER promise an unverified ETA ("by 5 PM", "tomorrow") or include PII.',
    format: '{"shipment_id":"[SHIPMENT_ID]","message":"...","eta_promised":false}'
  }
];

const spring = { type: 'spring', stiffness: 360, damping: 28 };

function IOSToggle({ checked, onChange, label }) {
  return (
    <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 10 }}>
      <span style={{ fontSize: 12.5, color: '#18181B', fontWeight: 500 }}>{label}</span>
      <button
        type="button"
        onClick={() => onChange(!checked)}
        className="ios-switch"
        style={{ background: checked ? '#10B981' : '#D4D4D8' }}
      >
        <div className="ios-switch-thumb" style={{ transform: checked ? 'translateX(18px)' : 'translateX(0px)' }} />
      </button>
    </div>
  );
}

export default function App() {
  const [section, setSection] = useState('overview');
  const [data, setData] = useState(INITIAL_DATA);
  const [geminiConfigured, setGeminiConfigured] = useState(false);
  const [auditTrail, setAuditTrail] = useState([]);
  const [selectedHub, setSelectedHub] = useState('SG Highway');
  const [searchQuery, setSearchQuery] = useState('');
  const [hoveredWeek, setHoveredWeek] = useState(null);
  const [cmdOpen, setCmdOpen] = useState(false);

  // Upload
  const [uploadStatus, setUploadStatus] = useState(null);

  // Pipeline
  const [shipmentId, setShipmentId] = useState(PRESETS[0].id);
  const [targetDate, setTargetDate] = useState(PRESETS[0].date);
  const [zone, setZone] = useState(PRESETS[0].zone);
  const [note, setNote] = useState(PRESETS[0].note);
  const [slaHours, setSlaHours] = useState(24);
  const [actualHours, setActualHours] = useState(31);
  const [weatherPrecedence, setWeatherPrecedence] = useState(true);
  const [injectDrift, setInjectDrift] = useState(0);
  const [injectEta, setInjectEta] = useState(false);
  const [pipeResult, setPipeResult] = useState(null);
  const [isRunningPipe, setIsRunningPipe] = useState(false);

  // 10-run
  const [tenRunRes, setTenRunRes] = useState(INITIAL_DATA.ten_run_experiment);
  const [isRunning10, setIsRunning10] = useState(false);
  const [auditFilter, setAuditFilter] = useState('ALL');
  const [generatedReport, setGeneratedReport] = useState('');
  const [customerEmail, setCustomerEmail] = useState('customer.demo@example.com');
  const [hitlApprovedMsg, setHitlApprovedMsg] = useState('');
  const [selectedPowId, setSelectedPowId] = useState(1);
  const [copiedPowId, setCopiedPowId] = useState(null);

  useEffect(() => {
    const onKey = (e) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        setCmdOpen(v => !v);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);

  useEffect(() => {
    fetch('/api/data')
      .then(r => r.json())
      .then(d => {
        if (d && d.overview) {
          setData(d);
          setGeminiConfigured(Boolean(d.gemini_configured));
          setAuditTrail(d.audit_trail || []);
          if (d.ten_run_experiment) setTenRunRes(d.ten_run_experiment);
        }
      })
      .catch(() => {});
  }, []);

  const runPipeline = async (override = {}) => {
    setIsRunningPipe(true);
    const payload = {
      shipment_id: override.id ?? shipmentId,
      date: override.date ?? targetDate,
      zone: override.zone ?? zone,
      note: override.note ?? note,
      sla_hours: override.sla ?? slaHours,
      actual_hours: override.act ?? actualHours,
      weather_precedence: weatherPrecedence,
      inject_drift: injectDrift,
      inject_eta_hallucination: injectEta
    };
    try {
      const res = await fetch('/api/classify', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      }).then(r => r.json());
      setPipeResult(res);
      if (res.audit_trail) setAuditTrail(res.audit_trail);
    } finally {
      setIsRunningPipe(false);
    }
  };

  useEffect(() => {
    runPipeline();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const handleFileUpload = async (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const text = await file.text();
    const resp = await fetch('/api/upload', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ csv_text: text })
    });
    const json = await resp.json();
    setUploadStatus(json);
    if (resp.ok && json.analytics) {
      setData(prev => ({
        ...prev,
        validation: json.validation,
        ...json.analytics,
        sample_rows: json.preview || prev.sample_rows
      }));
    }
  };

  const handleRun10 = async () => {
    setIsRunning10(true);
    try {
      const res = await fetch('/api/run-10', { method: 'POST' }).then(r => r.json());
      setTenRunRes(res);
    } finally {
      setIsRunning10(false);
    }
  };

  const handleHitlDecision = async (sid, decision) => {
    const res = await fetch('/api/approve', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        shipment_id: sid,
        decision,
        cause: pipeResult?.stage2?.cause || '',
        late_flag: pipeResult?.stage2?.late_flag || 1
      })
    }).then(r => r.json());
    if (res.audit_trail) setAuditTrail(res.audit_trail);
    setHitlApprovedMsg(decision);
  };

  const openInMailApp = async () => {
    if (!pipeResult || !pipeResult.stage4.hitl_ready) return;
    await handleHitlDecision(pipeResult.stage2.shipment_id, 'APPROVED');
    await fetch('/api/open-mail', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: customerEmail,
        subject: `RouteRise Shipment Update — ${pipeResult.stage2.shipment_id}`,
        body: `${pipeResult.stage4.draft}\n\n— RouteRise Ahmedabad Operations (aarohwankh@gmail.com)`
      })
    });
  };

  const downloadReportPdf = () => {
    window.open('/api/generate-report-pdf', '_blank');
  };

  const handleGenerateMock = async () => {
    const resp = await fetch('/api/generate-mock', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ count: 5000 })
    });
    const json = await resp.json();
    setUploadStatus(json);
    if (resp.ok && json.analytics) {
      setData(prev => ({
        ...prev,
        validation: json.validation,
        ...json.analytics,
        sample_rows: json.preview || prev.sample_rows
      }));
    }
  };

  const handleGenerateReport = async () => {
    const res = await fetch('/api/generate-report').then(r => r.json());
    setGeneratedReport(res.report_markdown || '');
  };

  const downloadReportMd = () => {
    const blob = new Blob([generatedReport], { type: 'text/markdown' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'RouteRise_Verified_Report.md';
    a.click();
    URL.revokeObjectURL(url);
  };

  const exportAuditJson = () => {
    const blob = new Blob([JSON.stringify({ overview: data.overview, weekly_4weeks: data.weekly_4weeks, audit_trail: auditTrail }, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'routerise_verified_audit.json';
    a.click();
    URL.revokeObjectURL(url);
  };

  const navItems = [
    { id: 'overview', label: 'Overview', icon: Home },
    { id: 'explorer', label: 'Data Explorer', icon: Database },
    { id: 'pipeline', label: 'AI Pipeline', icon: Cpu },
    { id: 'verification', label: 'Verification', icon: ShieldCheck },
    { id: 'reliability', label: '10-Run Lab', icon: Repeat },
    { id: 'reports', label: 'Reports & HITL', icon: FileCheck2 }
  ];

  const selectedZoneStats = data.zones?.find(z => z.zone === selectedHub) || data.zones?.[0];
  const slaRadius = 38;
  const slaCirc = 2 * Math.PI * slaRadius;
  const slaOffset = slaCirc * (1 - (data.overview.sla_compliance_pct / 100));

  return (
    <div style={{ display: 'flex', minHeight: '100vh', padding: '16px', gap: 18, maxWidth: 1440, margin: '0 auto' }}>
      {/* Floating Obsidian Capsule Left Dock (Be.run + Reference Image 6 inspired) */}
      <aside style={{
        width: 74, background: '#18181B', borderRadius: 32, padding: '16px 0',
        display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'space-between',
        boxShadow: '0 20px 45px rgba(0,0,0,0.18)', flexShrink: 0, height: 'calc(100vh - 32px)', position: 'sticky', top: 16
      }}>
        <motion.div
          whileHover={{ rotate: 8, scale: 1.06 }}
          onClick={() => setSection('overview')}
          style={{
            width: 44, height: 44, borderRadius: 16, background: '#FDE047', cursor: 'pointer',
            display: 'flex', alignItems: 'center', justifyContent: 'center'
          }}
        >
          <Truck size={21} color="#18181B" strokeWidth={2.4} />
        </motion.div>

        <div style={{ display: 'flex', flexDirection: 'column', gap: 10, alignItems: 'center' }}>
          {navItems.map(item => {
            const Icon = item.icon;
            const active = section === item.id;
            return (
              <motion.button
                key={item.id}
                onClick={() => setSection(item.id)}
                whileHover={{ scale: 1.1 }}
                whileTap={{ scale: 0.94 }}
                title={item.label}
                style={{
                  position: 'relative', width: 46, height: 46, borderRadius: 16, border: 'none', cursor: 'pointer',
                  background: 'transparent', color: active ? '#18181B' : '#A1A1AA',
                  display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 1
                }}
              >
                {active && (
                  <motion.div
                    layoutId="dockActivePill"
                    transition={spring}
                    style={{ position: 'absolute', inset: 0, borderRadius: 16, background: '#FFFFFF', zIndex: -1 }}
                  />
                )}
                <Icon size={20} />
              </motion.button>
            );
          })}
        </div>

        <div
          title={geminiConfigured ? 'Live Gemini 2.5 Flash' : 'Offline Fallback Mode'}
          style={{
            width: 38, height: 38, borderRadius: '50%', background: '#27272A',
            display: 'flex', alignItems: 'center', justifyContent: 'center', position: 'relative'
          }}
        >
          <Sparkles size={16} color={geminiConfigured ? '#10B981' : '#FBBF24'} />
          <span style={{
            position: 'absolute', top: 4, right: 4, width: 8, height: 8, borderRadius: '50%',
            background: geminiConfigured ? '#10B981' : '#FBBF24', border: '2px solid #18181B'
          }} />
        </div>
      </aside>

      {/* Main Content Workspace */}
      <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 18, minWidth: 0 }}>
        {/* Top Greeting & Floating Search Capsule */}
        <header style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: 12, paddingTop: 4 }}>
          <div>
            <div style={{ fontSize: 12, fontWeight: 600, color: '#71717A', letterSpacing: '0.02em' }}>
              RouteRise Ahmedabad • Case Study #125 (Variant E)
            </div>
            <h1 style={{ margin: '2px 0 0', fontSize: 28, fontWeight: 800, letterSpacing: '-0.03em' }}>
              Hi, Aaroh! <span className="serif-display" style={{ fontWeight: 400, fontStyle: 'italic', color: '#52525B' }}>Zero-Trust Control</span>
            </h1>
          </div>

          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <button
              onClick={() => setCmdOpen(true)}
              style={{
                display: 'flex', alignItems: 'center', gap: 10, background: '#FFFFFF',
                border: '1px solid rgba(24,24,27,0.08)', borderRadius: 999, padding: '9px 16px',
                cursor: 'pointer', color: '#71717A', fontSize: 12.5, boxShadow: '0 2px 8px rgba(0,0,0,0.03)'
              }}
            >
              <Search size={14} />
              <span>Quick jump...</span>
              <span className="mono" style={{ fontSize: 10.5, background: '#F4F4F5', padding: '2px 6px', borderRadius: 6, color: '#18181B' }}>⌘K</span>
            </button>

            <motion.button
              whileHover={{ scale: 1.03 }} whileTap={{ scale: 0.96 }}
              onClick={exportAuditJson}
              style={{
                border: 'none', borderRadius: 999, padding: '10px 18px', cursor: 'pointer',
                background: '#18181B', color: '#FFFFFF', fontWeight: 600, fontSize: 12.5,
                display: 'flex', alignItems: 'center', gap: 6, boxShadow: '0 6px 16px rgba(24,24,27,0.16)'
              }}
            >
              <Download size={14} /> Export Audit
            </motion.button>
          </div>
        </header>

        {/* SECTION 1: OVERVIEW (Be.run + Pastel Bento + Obsidian + Activity Rail) */}
        {section === 'overview' && (
          <div style={{ display: 'grid', gridTemplateColumns: '1.55fr 0.75fr', gap: 18 }}>
            {/* Left Bento Column */}
            <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
              {/* Top Row: Pastel Bento KPIs + Dark Obsidian 4-Week Card */}
              <div style={{ display: 'grid', gridTemplateColumns: '1.15fr 0.85fr', gap: 16 }}>
                {/* 4 Vibrant Pastel Micro-Bento Tiles (Image 4 style) */}
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                  {[
                    { label: 'TOTAL VOLUME', val: data.overview.total_shipments.toLocaleString(), sub: '1,200/day × 28d', bg: '#FEF08A', fg: '#713F12' },
                    { label: 'SLA COMPLIANCE', val: `${data.overview.sla_compliance_pct}%`, sub: 'Actual ≤ SLA hrs', bg: '#BBF7D0', fg: '#14532D' },
                    { label: 'LATE FLAGS', val: data.overview.late_shipments.toLocaleString(), sub: `${data.overview.sla_breach_pct}% breach`, bg: '#FED7AA', fg: '#7C2D12' },
                    { label: 'EXCEPTIONS', val: data.overview.total_exceptions.toLocaleString(), sub: `${data.overview.exception_pct}% flagged`, bg: '#E9D5FF', fg: '#581C87' }
                  ].map(t => (
                    <motion.div
                      key={t.label}
                      whileHover={{ y: -3, scale: 1.015 }}
                      transition={spring}
                      style={{ background: t.bg, color: t.fg, borderRadius: 24, padding: 16, cursor: 'default' }}
                    >
                      <div style={{ fontSize: 10, fontWeight: 800, letterSpacing: '0.06em', opacity: 0.75 }}>{t.label}</div>
                      <div style={{ fontSize: 28, fontWeight: 800, margin: '6px 0 2px', letterSpacing: '-0.03em' }}>{t.val}</div>
                      <div style={{ fontSize: 11.5, fontWeight: 600, opacity: 0.85 }}>{t.sub}</div>
                    </motion.div>
                  ))}
                </div>

                {/* Dark Obsidian Weekly Trend Card (Be.run dark card style) */}
                <div className="bento-dark" style={{ padding: 20, display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <span style={{ fontSize: 14, fontWeight: 700 }}>4-Week Consistency</span>
                    <span className="mono" style={{ fontSize: 11, color: '#FDE047', fontWeight: 700 }}>
                      {hoveredWeek ? `${hoveredWeek.week}: ${hoveredWeek.exception_pct}%` : 'Hover points'}
                    </span>
                  </div>

                  {/* Interactive SVG Bezier Spline (Image 6 style) */}
                  <svg viewBox="0 0 260 110" style={{ width: '100%', height: 110, overflow: 'visible', margin: '8px 0' }}>
                    <defs>
                      <linearGradient id="lineGrad" x1="0" y1="0" x2="1" y2="0">
                        <stop offset="0%" stopColor="#38BDF8" />
                        <stop offset="100%" stopColor="#FDE047" />
                      </linearGradient>
                    </defs>
                    <path
                      d="M 20,72 C 70,68 90,66 130,63 C 170,60 190,26 240,20"
                      fill="none" stroke="url(#lineGrad)" strokeWidth="3.5" strokeLinecap="round"
                    />
                    {data.weekly_4weeks.map((w, idx) => {
                      const coords = [[20, 72], [95, 67], [168, 63], [240, 20]][idx];
                      const isHov = hoveredWeek?.week === w.week;
                      return (
                        <g key={w.week} onMouseEnter={() => setHoveredWeek(w)} onMouseLeave={() => setHoveredWeek(null)} style={{ cursor: 'pointer' }}>
                          <circle cx={coords[0]} cy={coords[1]} r={isHov ? 8 : 5} fill={idx === 3 ? '#FDE047' : '#38BDF8'} stroke="#18181B" strokeWidth="2.5" />
                          <text x={coords[0]} y={102} fontSize="10" fill="#A1A1AA" textAnchor="middle">{w.week}</text>
                        </g>
                      );
                    })}
                  </svg>

                  <div style={{ fontSize: 11.5, color: '#A1A1AA', lineHeight: 1.4 }}>
                    Weeks 1–3 steady (9.67%–10.01%); Week 4 surfaces real 11.96% spike.
                  </div>
                </div>
              </div>

              {/* Bottom Row: Interactive Ahmedabad Hub Map + Circular SLA Ring */}
              <div style={{ display: 'grid', gridTemplateColumns: '1.25fr 0.75fr', gap: 16 }}>
                <div className="bento-card" style={{ padding: 18 }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10 }}>
                    <div>
                      <div style={{ fontWeight: 700, fontSize: 15, display: 'flex', alignItems: 'center', gap: 8 }}>
                        Ahmedabad Live Delivery Network
                        <span style={{ display: 'inline-flex', alignItems: 'center', gap: 5, fontSize: 10.5, fontWeight: 700, background: '#ECFDF5', color: '#059669', padding: '2px 8px', borderRadius: 999 }}>
                          <span style={{ width: 6, height: 6, borderRadius: '50%', background: '#10B981' }} /> LIVE
                        </span>
                      </div>
                      <div style={{ fontSize: 11.5, color: '#71717A' }}>SG Highway · Ring Road · Sabarmati Crossings · Click any hub</div>
                    </div>
                    <span style={{ fontSize: 11.5, fontWeight: 700, background: '#F4F4F5', padding: '4px 10px', borderRadius: 999 }}>
                      {selectedZoneStats?.zone}: {selectedZoneStats?.exceptions} exc
                    </span>
                  </div>

                  <div style={{ position: 'relative', height: 245, borderRadius: 18, background: '#11161E', overflow: 'hidden', border: '1px solid rgba(255,255,255,0.08)' }}>
                    {/* Realistic Dark Cartographic Vector Map of Ahmedabad */}
                    <svg viewBox="0 0 600 260" style={{ position: 'absolute', inset: 0, width: '100%', height: '100%' }}>
                      {/* Subtle Street Grid */}
                      <g stroke="rgba(148,163,184,0.09)" strokeWidth="1">
                        <line x1="0" y1="45" x2="600" y2="45" />
                        <line x1="0" y1="95" x2="600" y2="95" />
                        <line x1="0" y1="145" x2="600" y2="145" />
                        <line x1="0" y1="195" x2="600" y2="195" />
                        <line x1="90" y1="0" x2="90" y2="260" />
                        <line x1="190" y1="0" x2="190" y2="260" />
                        <line x1="290" y1="0" x2="290" y2="260" />
                        <line x1="430" y1="0" x2="430" y2="260" />
                        <line x1="520" y1="0" x2="520" y2="260" />
                      </g>

                      {/* SP Ring Road Loop */}
                      <ellipse cx="300" cy="130" rx="255" ry="105" fill="none" stroke="rgba(148,163,184,0.18)" strokeWidth="2.5" />
                      {/* SG Highway Arterial */}
                      <path d="M 135,10 Q 145,120 165,250" fill="none" stroke="rgba(148,163,184,0.28)" strokeWidth="3.5" />
                      {/* Ashram Rd & CG Rd */}
                      <path d="M 275,15 L 285,245" fill="none" stroke="rgba(148,163,184,0.22)" strokeWidth="2" />
                      <path d="M 85,155 Q 250,115 480,72" fill="none" stroke="rgba(148,163,184,0.2)" strokeWidth="2" />

                      {/* Sabarmati River & Bridges */}
                      <path d="M 352,0 C 338,85 376,165 350,260" fill="none" stroke="#0EA5E9" strokeWidth="10" strokeOpacity="0.22" />
                      <path d="M 352,0 C 338,85 376,165 350,260" fill="none" stroke="#38BDF8" strokeWidth="2.5" strokeOpacity="0.6" />
                      <line x1="335" y1="78" x2="375" y2="78" stroke="#64748B" strokeWidth="3" />
                      <line x1="340" y1="138" x2="378" y2="138" stroke="#64748B" strokeWidth="3" />

                      {/* Street Labels */}
                      <text x="108" y="232" fontSize="8" fill="#64748B" fontWeight="700">SG HIGHWAY</text>
                      <text x="366" y="242" fontSize="8" fill="#38BDF8" fontWeight="700" opacity="0.7">SABARMATI</text>
                      <text x="455" y="220" fontSize="8" fill="#64748B" fontWeight="700">SP RING RD</text>

                      {/* Active Glowing Delivery Corridors */}
                      <path d="M 85,156 Q 175,120 288,98 T 480,68" fill="none" stroke="#10B981" strokeWidth="2.5" strokeDasharray="5 5" opacity="0.85" />
                      <path d="M 145,88 Q 210,145 445,172" fill="none" stroke="#F59E0B" strokeWidth="2" strokeDasharray="4 4" opacity="0.7" />

                      {/* Animated Real-Time Delivery Vehicles */}
                      <motion.g
                        animate={{ x: [85, 200, 288, 390, 480, 390, 288, 200, 85], y: [156, 126, 98, 82, 68, 82, 98, 126, 156] }}
                        transition={{ duration: 16, repeat: Infinity, ease: 'linear' }}
                      >
                        <circle r="10" fill="#10B981" opacity="0.25" />
                        <circle r="4.5" fill="#10B981" stroke="#FFFFFF" strokeWidth="1.5" />
                      </motion.g>

                      <motion.g
                        animate={{ x: [145, 210, 310, 445, 310, 210, 145], y: [88, 130, 155, 172, 155, 130, 88] }}
                        transition={{ duration: 13, repeat: Infinity, ease: 'linear' }}
                      >
                        <circle r="10" fill="#F59E0B" opacity="0.25" />
                        <circle r="4.5" fill="#F59E0B" stroke="#FFFFFF" strokeWidth="1.5" />
                      </motion.g>
                    </svg>

                    {/* Clickable Hub Pins */}
                    {HUBS.map(h => {
                      const zStat = data.zones?.find(z => z.zone === h.id);
                      const active = selectedHub === h.id;
                      return (
                        <motion.button
                          key={h.id}
                          whileHover={{ scale: 1.08 }} whileTap={{ scale: 0.94 }}
                          onClick={() => setSelectedHub(h.id)}
                          style={{
                            position: 'absolute', left: `${h.x}%`, top: `${h.y}%`, transform: 'translate(-50%,-50%)',
                            border: active ? '1.5px solid #FDE047' : '1px solid rgba(255,255,255,0.18)',
                            borderRadius: 999, padding: '4px 9px', cursor: 'pointer',
                            background: active ? '#FDE047' : 'rgba(17,22,30,0.88)',
                            color: active ? '#18181B' : '#F8FAFC', fontSize: 10.5, fontWeight: 700,
                            backdropFilter: 'blur(8px)', boxShadow: '0 4px 14px rgba(0,0,0,0.4)'
                          }}
                        >
                          {h.id} · {zStat?.exceptions ?? 0}
                        </motion.button>
                      );
                    })}

                    {/* Floating Telemetry Pill (Carganix style) */}
                    {selectedZoneStats && (
                      <div style={{
                        position: 'absolute', left: 10, bottom: 10,
                        background: 'rgba(17,22,30,0.9)', backdropFilter: 'blur(10px)',
                        border: '1px solid rgba(255,255,255,0.12)', borderRadius: 12,
                        padding: '7px 11px', color: '#F8FAFC', fontSize: 11,
                        display: 'flex', alignItems: 'center', gap: 10
                      }}>
                        <span style={{ fontWeight: 700, color: '#FDE047' }}>{selectedZoneStats.zone}</span>
                        <span>{selectedZoneStats.total.toLocaleString()} total</span>
                        <span style={{ color: '#F59E0B', fontWeight: 700 }}>{selectedZoneStats.exception_pct}% exc</span>
                        <button onClick={() => setSection('pipeline')} style={{
                          border: 'none', borderRadius: 8, padding: '3px 8px', background: '#10B981',
                          color: '#0A0D12', fontWeight: 800, fontSize: 10.5, cursor: 'pointer'
                        }}>Triage &rarr;</button>
                      </div>
                    )}
                  </div>
                </div>

                {/* Circular SLA Ring + Segmented Cause Bars (Be.run Steps Ring style) */}
                <div className="bento-card" style={{ padding: 18, display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
                  <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                    <div>
                      <div style={{ fontWeight: 700, fontSize: 15 }}>SLA Health</div>
                      <div style={{ fontSize: 11.5, color: '#71717A' }}>33,600 Verified</div>
                    </div>
                    <svg width="92" height="92" viewBox="0 0 92 92">
                      <circle cx="46" cy="46" r={slaRadius} fill="none" stroke="#F4F4F5" strokeWidth="9" />
                      <motion.circle
                        cx="46" cy="46" r={slaRadius} fill="none" stroke="#10B981" strokeWidth="9"
                        strokeDasharray={slaCirc} initial={{ strokeDashoffset: slaCirc }}
                        animate={{ strokeDashoffset: slaOffset }} transition={{ duration: 0.9, ease: 'easeOut' }}
                        strokeLinecap="round" transform="rotate(-90 46 46)"
                      />
                      <text x="46" y="50" textAnchor="middle" fontSize="14" fontWeight="800" fill="#18181B">{data.overview.sla_compliance_pct}%</text>
                    </svg>
                  </div>

                  <div style={{ display: 'flex', flexDirection: 'column', gap: 8, marginTop: 8 }}>
                    {data.causes.slice(0, 4).map(c => (
                      <div key={c.cause} style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', fontSize: 11.5 }}>
                        <span style={{ color: '#52525B', fontWeight: 500 }}>{c.cause}</span>
                        <span className="mono" style={{ fontWeight: 700 }}>{c.pct}%</span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>

            {/* Right Activity / Gate Feed Column (Image 4 Activity Rail style) */}
            <div className="bento-card" style={{ padding: 18, display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
              <div>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 14 }}>
                  <div style={{ fontWeight: 700, fontSize: 15, display: 'flex', alignItems: 'center', gap: 6 }}>
                    <Activity size={16} /> Live Gate Activity
                  </div>
                  <button onClick={() => setSection('pipeline')} style={{
                    border: 'none', background: '#F4F4F5', borderRadius: 999, padding: '4px 10px',
                    fontSize: 11, fontWeight: 600, cursor: 'pointer', display: 'flex', alignItems: 'center', gap: 3
                  }}>Test <ArrowUpRight size={12} /></button>
                </div>

                <div style={{ display: 'flex', flexDirection: 'column', gap: 10, maxHeight: 430, overflowY: 'auto' }}>
                  {(auditTrail.length ? auditTrail.slice(0, 7) : [{ shipment_id: 'SHP-AMD-20261105-0842', ai_prediction: 'Weather/Waterlogging', validation_result: 'MATCH', approval_status: 'PENDING_HITL', execution_mode: 'OFFLINE_FALLBACK' }]).map((a, i) => (
                    <motion.div
                      key={i}
                      initial={{ opacity: 0, x: 8 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: i * 0.04 }}
                      style={{ background: '#F8F8FA', borderRadius: 16, padding: 12, border: '1px solid rgba(24,24,27,0.05)' }}
                    >
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 11.5, fontWeight: 700 }}>
                        <span className="mono">{a.shipment_id}</span>
                        <span style={{ color: a.validation_result === 'MATCH' ? '#10B981' : '#EF4444' }}>{a.validation_result}</span>
                      </div>
                      <div style={{ fontSize: 12, color: '#52525B', marginTop: 4 }}>{a.ai_prediction}</div>
                      <div style={{ fontSize: 10.5, color: '#71717A', marginTop: 4, display: 'flex', justifyContent: 'space-between' }}>
                        <span>{a.execution_mode}</span>
                        <span style={{ fontWeight: 700 }}>{a.approval_status}</span>
                      </div>
                    </motion.div>
                  ))}
                </div>
              </div>

              <button onClick={() => setSection('reports')} style={{
                marginTop: 12, width: '100%', padding: 11, borderRadius: 14, border: 'none', cursor: 'pointer',
                background: '#18181B', color: '#FFFFFF', fontWeight: 700, fontSize: 12.5
              }}>
                Open Ops Manager HITL Queue
              </button>
            </div>
          </div>
        )}

        {/* SECTION 2: DATA EXPLORER */}
        {section === 'explorer' && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
            <div className="bento-card" style={{ padding: 20, display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 12 }}>
              <div>
                <h2 style={{ margin: 0, fontSize: 17 }}>Dataset Ingestion &amp; Schema Validation</h2>
                <p style={{ margin: '4px 0 0', fontSize: 12.5, color: '#71717A' }}>Validates columns, duplicates, dates, SLA &gt; 0, Ahmedabad zones, and SLA flags.</p>
              </div>
              <div style={{ display: 'flex', gap: 10 }}>
                <button onClick={handleGenerateMock} style={{
                  border: 'none', background: '#FDE047', color: '#18181B', padding: '10px 18px', borderRadius: 999,
                  fontWeight: 700, fontSize: 12.5, cursor: 'pointer'
                }}>
                  + Generate 5,000 Mock Shipments
                </button>
                <label style={{
                  background: '#18181B', color: '#FFFFFF', padding: '10px 18px', borderRadius: 999,
                  fontWeight: 700, fontSize: 12.5, cursor: 'pointer', display: 'flex', alignItems: 'center', gap: 8
                }}>
                  <Upload size={15} /> Upload Custom CSV
                  <input type="file" accept=".csv" onChange={handleFileUpload} style={{ display: 'none' }} />
                </label>
              </div>
            </div>

            {uploadStatus && (
              <div className="bento-card" style={{ padding: 14, background: uploadStatus.validation.valid ? '#ECFDF5' : '#FEF2F2' }}>
                <strong>Upload Validation:</strong> {uploadStatus.validation.valid ? 'PASSED' : 'FAILED'} — {uploadStatus.validation.total_rows} rows
              </div>
            )}

            <div className="bento-card" style={{ padding: 20, overflowX: 'auto' }}>
              <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: 12.5 }}>
                <thead>
                  <tr style={{ borderBottom: '1px solid #E4E4E7', color: '#71717A', textAlign: 'left' }}>
                    <th style={{ padding: '8px 6px' }}>Shipment ID</th><th>Date</th><th>Zone</th><th>SLA</th><th>Actual</th><th>Late</th><th>Tracking Note</th>
                  </tr>
                </thead>
                <tbody>
                  {(data.sample_rows || []).map(r => (
                    <tr key={r.shipment_id} style={{ borderBottom: '1px solid #F4F4F5' }}>
                      <td className="mono" style={{ padding: '8px 6px', fontWeight: 600 }}>{r.shipment_id}</td>
                      <td>{r.date}</td>
                      <td>{r.zone}</td>
                      <td>{r.sla_hours}h</td>
                      <td>{r.actual_hours}h</td>
                      <td style={{ color: Number(r.actual_hours) > Number(r.sla_hours) ? '#EF4444' : '#10B981', fontWeight: 700 }}>
                        {Number(r.actual_hours) > Number(r.sla_hours) ? 'LATE' : 'ON TIME'}
                      </td>
                      <td style={{ color: '#52525B' }}>{r.tracking_note}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* SECTION 3: AI PIPELINE & FAULT INJECTION */}
        {section === 'pipeline' && (
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 18 }}>
            <div className="bento-card" style={{ padding: 22 }}>
              <h2 style={{ margin: '0 0 12px', fontSize: 17 }}>Interactive 4-Stage Pipeline &amp; Fault Injection</h2>
              <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6, marginBottom: 12 }}>
                {PRESETS.map(p => (
                  <button key={p.label} onClick={() => {
                    setShipmentId(p.id); setTargetDate(p.date); setZone(p.zone); setNote(p.note); setSlaHours(p.sla); setActualHours(p.act);
                    runPipeline(p);
                  }} style={{
                    border: 'none', borderRadius: 999, padding: '6px 12px', fontSize: 11.5, fontWeight: 600, cursor: 'pointer',
                    background: note === p.note ? '#18181B' : '#F4F4F5', color: note === p.note ? '#FFFFFF' : '#18181B'
                  }}>{p.label}</button>
                ))}
              </div>
              <textarea rows={3} value={note} onChange={e => setNote(e.target.value)}
                style={{ width: '100%', padding: 12, borderRadius: 14, background: '#F8F8FA', border: '1px solid #E4E4E7', fontSize: 12.5, outline: 'none' }} />
              <div style={{ display: 'flex', flexDirection: 'column', gap: 10, margin: '14px 0', padding: 14, background: '#F8F8FA', borderRadius: 16 }}>
                <IOSToggle checked={weatherPrecedence} onChange={setWeatherPrecedence} label="v1.2 Weather-Precedence Rule (P1)" />
                <IOSToggle checked={injectDrift !== 0} onChange={v => setInjectDrift(v ? 2 : 0)} label="Fault Test 1: Inject Arithmetic Drift (+2)" />
                <IOSToggle checked={injectEta} onChange={setInjectEta} label='Fault Test 2: Inject Unverified ETA ("by 5 PM")' />
              </div>
              <motion.button whileHover={{ scale: 1.01 }} whileTap={{ scale: 0.98 }} onClick={() => runPipeline()} disabled={isRunningPipe} style={{
                width: '100%', padding: 12, borderRadius: 14, border: 'none', cursor: 'pointer',
                background: '#18181B', color: '#FFFFFF', fontWeight: 700, fontSize: 13, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 8
              }}>
                <Play size={15} fill="#FFFFFF" /> {isRunningPipe ? 'Executing...' : 'Execute 4-Stage Pipeline'}
              </motion.button>
            </div>

            <div className="bento-card" style={{ padding: 22 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
                <h2 style={{ margin: 0, fontSize: 17 }}>Gate Results &amp; Raw JSON</h2>
                {pipeResult && <span className="mono" style={{ fontSize: 11, background: '#FEF08A', padding: '4px 10px', borderRadius: 999, fontWeight: 700 }}>{pipeResult.execution_mode}</span>}
              </div>
              {pipeResult && (
                <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
                  {[
                    ['Stage 1 (PII Redaction Gate)', pipeResult.stage1.gate_passed, pipeResult.stage1.reason],
                    ['Stage 2 (Cause Classification)', true, `${pipeResult.stage2.cause} | Actual Batch=${pipeResult.stage2.actual_batch_count}`],
                    ['Stage 3 (Deterministic Gate)', pipeResult.stage3.gate_passed, `${pipeResult.stage3.status} — ${pipeResult.stage3.formula}`],
                    ['Stage 4 (ETA & PII Policy Gate)', pipeResult.stage4.policy_pass, pipeResult.stage4.policy_pass ? 'SAFE: Zero unverified ETAs' : 'BLOCKED: Prohibited ETA detected']
                  ].map(([title, ok, detail]) => (
                    <div key={title} style={{
                      padding: 11, borderRadius: 14,
                      background: ok ? '#ECFDF5' : '#FEF2F2', border: `1px solid ${ok ? '#A7F3D0' : '#FECACA'}`
                    }}>
                      <div style={{ fontSize: 12, fontWeight: 700, color: ok ? '#065F46' : '#991B1B' }}>{title}</div>
                      <div style={{ fontSize: 12, color: '#18181B', marginTop: 2 }}>{detail}</div>
                    </div>
                  ))}
                  <pre className="bento-dark" style={{ padding: 14, fontSize: 11.5, margin: 0, overflowX: 'auto' }}>{pipeResult.stage2.raw_json}</pre>
                </div>
              )}
            </div>
          </div>
        )}

        {/* SECTION 4: VERIFICATION CENTER */}
        {section === 'verification' && (
          <div className="bento-card" style={{ padding: 22 }}>
            <h2 style={{ margin: '0 0 6px', fontSize: 18 }}>Verification Center &amp; Persistent Audit Trail</h2>
            <p style={{ margin: '0 0 14px', fontSize: 12.5, color: '#71717A' }}>Every classification &amp; HITL decision is persisted to <code className="mono">data/audit_trail.jsonl</code>.</p>
            <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: 12.5 }}>
              <thead>
                <tr style={{ borderBottom: '1px solid #E4E4E7', color: '#71717A', textAlign: 'left' }}>
                  <th style={{ padding: '8px 6px' }}>Timestamp</th><th>Shipment ID</th><th>Mode</th><th>Prediction</th><th>Gate</th><th>Approval</th>
                </tr>
              </thead>
              <tbody>
                {auditTrail.map((a, i) => (
                  <tr key={i} style={{ borderBottom: '1px solid #F4F4F5' }}>
                    <td className="mono" style={{ padding: '8px 6px', fontSize: 11, color: '#71717A' }}>{a.timestamp?.slice(0, 19)}</td>
                    <td className="mono" style={{ fontWeight: 600 }}>{a.shipment_id}</td>
                    <td>{a.execution_mode}</td>
                    <td>{a.ai_prediction}</td>
                    <td style={{ color: a.validation_result === 'MATCH' ? '#10B981' : '#EF4444', fontWeight: 700 }}>{a.validation_result}</td>
                    <td style={{ fontWeight: 700 }}>{a.approval_status}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {/* SECTION 5: PROMPT & 10-RUN LAB */}
        {section === 'reliability' && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
            <div className="bento-card" style={{ padding: 22 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
                <div>
                  <h2 style={{ margin: 0, fontSize: 18 }}>Genuine 10-Run Weekly Prompt Experiment</h2>
                  <p style={{ margin: '4px 0 0', fontSize: 12.5, color: '#71717A' }}>Executes Prompt P2 ten times against Gemini 2.5 Flash when <code className="mono">GEMINI_API_KEY</code> is set.</p>
                </div>
                <button onClick={handleRun10} disabled={isRunning10} style={{
                  border: 'none', borderRadius: 999, padding: '10px 18px', cursor: 'pointer',
                  background: '#18181B', color: '#FFFFFF', fontWeight: 700, fontSize: 12.5
                }}>{isRunning10 ? 'Running 10x...' : 'Execute 10-Run Experiment'}</button>
              </div>
              {tenRunRes.status === 'NOT_EXECUTED' ? (
                <div style={{ padding: 14, borderRadius: 14, background: '#FEF3C7', color: '#92400E', fontSize: 13 }}>
                  <strong>Status: NOT EXECUTED</strong> — {tenRunRes.reason}
                </div>
              ) : (
                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(5, 1fr)', gap: 10 }}>
                  {tenRunRes.runs?.map(r => (
                    <div key={r.run} className="bento-dark" style={{ padding: 12 }}>
                      <div style={{ fontWeight: 700 }}>Run #{r.run}</div>
                      <div style={{ fontSize: 12, color: r.exact_match ? '#10B981' : '#EF4444' }}>{r.exact_match ? 'EXACT MATCH' : 'MISMATCH'}</div>
                    </div>
                  ))}
                </div>
              )}
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 14 }}>
              {PROMPT_LIBRARY.map(p => (
                <div key={p.id} style={{ background: p.color, borderRadius: 24, padding: 18, color: '#18181B' }}>
                  <div style={{ fontWeight: 800, fontSize: 14, marginBottom: 8 }}>{p.id}: {p.title}</div>
                  <div style={{ fontSize: 12, marginBottom: 4 }}><strong>Role:</strong> {p.role}</div>
                  <div style={{ fontSize: 12, marginBottom: 4 }}><strong>Task:</strong> {p.task}</div>
                  <div style={{ fontSize: 12, marginBottom: 4 }}><strong>Constraints:</strong> {p.constraints}</div>
                  <div className="mono" style={{ fontSize: 11, marginTop: 6, background: 'rgba(255,255,255,0.55)', padding: 8, borderRadius: 10 }}>{p.format}</div>
                </div>
              ))}
            </div>

            <div className="bento-card" style={{ padding: 22 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12, gap: 12, flexWrap: 'wrap' }}>
                <div>
                  <h2 style={{ margin: 0, fontSize: 18 }}>Prompt Iteration &amp; Proof-of-Work Refinement (CO1–CO5)</h2>
                  <p style={{ margin: '4px 0 0', fontSize: 12.5, color: '#71717A' }}>
                    Single-variable iteration log (<code className="mono">v1.0 → v1.1 → v1.2</code>) and the 8 structured prompts used to refine RouteRise 2.0.
                  </p>
                </div>
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 12, marginBottom: 16 }}>
                {PROMPT_ITERATIONS.map(it => (
                  <div key={it.version} style={{ background: '#F8F8FA', border: '1px solid #E4E4E7', borderRadius: 16, padding: 14 }}>
                    <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: 6 }}>
                      <span className="mono" style={{ background: '#18181B', color: '#FDE047', fontWeight: 800, fontSize: 11, padding: '2px 8px', borderRadius: 999 }}>{it.version}</span>
                      <span style={{ fontWeight: 700, fontSize: 12.5, color: '#18181B' }}>{it.label}</span>
                    </div>
                    <div style={{ fontSize: 12, color: '#3F3F46', marginBottom: 4 }}><strong>Variable Changed:</strong> {it.variableChanged}</div>
                    <div style={{ fontSize: 12, color: '#52525B' }}><strong>Observed Impact:</strong> {it.observedImpact}</div>
                  </div>
                ))}
              </div>

              <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap', marginBottom: 12 }}>
                {PROOF_OF_WORK_PROMPTS.map(item => {
                  const active = selectedPowId === item.id;
                  return (
                    <button
                      key={item.id}
                      type="button"
                      onClick={() => setSelectedPowId(item.id)}
                      style={{
                        border: 'none', borderRadius: 999, padding: '6px 12px', cursor: 'pointer', fontSize: 11.5, fontWeight: 700,
                        background: active ? '#18181B' : '#F4F4F5',
                        color: active ? '#FDE047' : '#18181B'
                      }}
                    >
                      {item.shortLabel}
                    </button>
                  );
                })}
              </div>

              {(() => {
                const currentPow = PROOF_OF_WORK_PROMPTS.find(p => p.id === selectedPowId) || PROOF_OF_WORK_PROMPTS[0];
                return (
                  <div style={{ background: '#18181B', color: '#FAFAFA', borderRadius: 18, padding: 16 }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 12, marginBottom: 10, flexWrap: 'wrap' }}>
                      <div>
                        <div style={{ fontWeight: 800, fontSize: 14, color: '#FDE047' }}>{currentPow.title}</div>
                        <div style={{ fontSize: 12, color: '#A1A1AA', marginTop: 2 }}>{currentPow.syllabus}</div>
                      </div>
                      <button
                        type="button"
                        onClick={() => {
                          if (navigator.clipboard && navigator.clipboard.writeText) {
                            navigator.clipboard.writeText(currentPow.prompt);
                          }
                          setCopiedPowId(currentPow.id);
                          setTimeout(() => setCopiedPowId(null), 1800);
                        }}
                        style={{
                          border: 'none', borderRadius: 999, padding: '6px 14px', cursor: 'pointer', fontSize: 11.5, fontWeight: 800,
                          background: copiedPowId === currentPow.id ? '#10B981' : '#FDE047',
                          color: '#18181B'
                        }}
                      >
                        {copiedPowId === currentPow.id ? 'Copied!' : 'Copy Prompt'}
                      </button>
                    </div>
                    <pre className="mono" style={{
                      margin: 0, whiteSpace: 'pre-wrap', wordBreak: 'break-word',
                      fontSize: 11.5, lineHeight: 1.5, color: '#E4E4E7',
                      background: 'rgba(255,255,255,0.05)', padding: 12, borderRadius: 12,
                      maxHeight: 280, overflowY: 'auto'
                    }}>
                      {currentPow.prompt}
                    </pre>
                  </div>
                );
              })()}
            </div>

            <div className="bento-card" style={{ padding: 20 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
                <h2 style={{ margin: 0, fontSize: 16 }}>35-Case Explicit Audit ({data.audit_35?.execution_mode})</h2>
                <div style={{ display: 'flex', gap: 6 }}>
                  {['ALL', 'Correct', 'Partly correct', 'Wrong'].map(f => (
                    <button key={f} onClick={() => setAuditFilter(f)} style={{
                      border: 'none', borderRadius: 999, padding: '5px 12px', cursor: 'pointer', fontSize: 11.5, fontWeight: 700,
                      background: auditFilter === f ? '#18181B' : '#F4F4F5', color: auditFilter === f ? '#FFFFFF' : '#18181B'
                    }}>{f}</button>
                  ))}
                </div>
              </div>
              <div style={{ maxHeight: 280, overflowY: 'auto' }}>
                <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: 12 }}>
                  <thead>
                    <tr style={{ borderBottom: '1px solid #E4E4E7', color: '#71717A', textAlign: 'left' }}>
                      <th style={{ padding: '6px' }}>#</th><th>Shipment ID</th><th>Ground Truth</th><th>Predicted</th><th>Late</th><th>Score</th>
                    </tr>
                  </thead>
                  <tbody>
                    {data.audit_35?.cases?.filter(c => auditFilter === 'ALL' || c.score === auditFilter).map(c => (
                      <tr key={c.case_no} style={{ borderBottom: '1px solid #F4F4F5' }}>
                        <td style={{ padding: '6px' }}>#{c.case_no}</td>
                        <td className="mono">{c.shipment_id}</td>
                        <td>{c.ground_truth}</td>
                        <td>{c.predicted}</td>
                        <td>{c.verified_late_flag}</td>
                        <td style={{ color: c.score === 'Correct' ? '#10B981' : '#F59E0B', fontWeight: 700 }}>{c.score}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        )}

        {/* SECTION 6: REPORTS & HITL */}
        {section === 'reports' && (
          <div style={{ display: 'grid', gridTemplateColumns: '1.1fr 0.9fr', gap: 18 }}>
            <div className="bento-card" style={{ padding: 22 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
                <h2 style={{ margin: 0, fontSize: 18 }}>4-Week Consistency &amp; Report Generator</h2>
                <div style={{ display: 'flex', gap: 8 }}>
                  <button onClick={downloadReportPdf} style={{
                    border: 'none', borderRadius: 999, padding: '7px 14px', cursor: 'pointer',
                    background: '#FDE047', color: '#18181B', fontWeight: 800, fontSize: 12
                  }}>Download Report PDF</button>
                  <button onClick={handleGenerateReport} style={{
                    border: 'none', borderRadius: 999, padding: '7px 14px', cursor: 'pointer',
                    background: '#18181B', color: '#FFFFFF', fontWeight: 700, fontSize: 12
                  }}>Preview .MD</button>
                  {generatedReport && (
                    <button onClick={downloadReportMd} style={{
                      border: 'none', borderRadius: 999, padding: '7px 14px', cursor: 'pointer',
                      background: '#10B981', color: '#0A0D12', fontWeight: 700, fontSize: 12
                    }}>Download .MD</button>
                  )}
                </div>
              </div>
              <p style={{ fontSize: 12.5, color: '#71717A', marginBottom: 14 }}>
                Weeks 1–3 remain consistent (9.67%–10.01%); Week 4 accurately surfaces the 11.96% operational spike.
              </p>
              <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: 12.5 }}>
                <thead>
                  <tr style={{ borderBottom: '1px solid #E4E4E7', color: '#71717A', textAlign: 'left' }}>
                    <th style={{ padding: '7px 6px' }}>Week</th><th>Total</th><th>Exceptions</th><th>Exc %</th><th>Late Flags</th><th>Top Cause</th>
                  </tr>
                </thead>
                <tbody>
                  {data.weekly_4weeks.map(w => (
                    <tr key={w.week} style={{ borderBottom: '1px solid #F4F4F5' }}>
                      <td style={{ padding: '8px 6px', fontWeight: 700 }}>{w.week}</td>
                      <td>{w.total.toLocaleString()}</td>
                      <td>{w.exceptions.toLocaleString()}</td>
                      <td className="mono" style={{ fontWeight: 700 }}>{w.exception_pct}%</td>
                      <td>{w.late_flags}</td>
                      <td>{w.top_cause}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
              {generatedReport && (
                <pre style={{ marginTop: 14, background: '#F8F8FA', border: '1px solid #E4E4E7', borderRadius: 12, padding: 12, fontSize: 11, maxHeight: 190, overflowY: 'auto' }}>
                  {generatedReport}
                </pre>
              )}
            </div>

            <div className="bento-dark" style={{ padding: 22, display: 'flex', flexDirection: 'column', justifyContent: 'space-between', minHeight: 360 }}>
              <div>
                <div style={{ fontSize: 11, color: '#FDE047', fontWeight: 700 }}>OPERATIONS MANAGER HITL APPROVAL</div>
                <h2 style={{ margin: '4px 0 12px', fontSize: 18 }}>Customer Update Preview</h2>
                {pipeResult && (
                  <div style={{ background: 'rgba(255,255,255,0.08)', padding: 14, borderRadius: 16, fontSize: 13, lineHeight: 1.5 }}>
                    {pipeResult.stage4.draft}
                  </div>
                )}
              </div>
              {pipeResult && (
                <div style={{ display: 'flex', flexDirection: 'column', gap: 10, marginTop: 16 }}>
                  <div style={{ fontSize: 11.5, color: '#A1A1AA' }}>
                    From: <span className="mono" style={{ color: '#FDE047' }}>aarohwankh@gmail.com</span>
                  </div>
                  <input
                    type="email"
                    value={customerEmail}
                    onChange={e => setCustomerEmail(e.target.value)}
                    placeholder="Customer email (e.g. demo@example.com)"
                    style={{
                      width: '100%', padding: '9px 12px', borderRadius: 10,
                      border: '1px solid rgba(255,255,255,0.18)', background: 'rgba(255,255,255,0.06)',
                      color: '#FFFFFF', fontSize: 12.5, outline: 'none'
                    }}
                  />
                  <button
                    disabled={!pipeResult.stage4.hitl_ready}
                    onClick={openInMailApp}
                    style={{
                      width: '100%', padding: 12, borderRadius: 12, border: 'none',
                      cursor: pipeResult.stage4.hitl_ready ? 'pointer' : 'not-allowed',
                      background: pipeResult.stage4.hitl_ready ? '#FDE047' : '#27272A',
                      color: pipeResult.stage4.hitl_ready ? '#18181B' : '#71717A',
                      fontWeight: 800, fontSize: 13
                    }}
                  >
                    {pipeResult.stage4.hitl_ready ? 'Send via My Mail App ✉' : 'Resolve Gate Failure First'}
                  </button>
                </div>
              )}
            </div>
          </div>
        )}
      </div>

      {/* Interactive Cmd+K Quick Jump Modal */}
      <AnimatePresence>
        {cmdOpen && (
          <motion.div
            initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}
            onClick={() => setCmdOpen(false)}
            style={{
              position: 'fixed', inset: 0, background: 'rgba(0,0,0,0.45)', backdropFilter: 'blur(6px)',
              display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 100
            }}
          >
            <motion.div
              initial={{ scale: 0.95, y: 10 }} animate={{ scale: 1, y: 0 }} exit={{ scale: 0.95, y: 10 }}
              onClick={e => e.stopPropagation()}
              className="bento-card" style={{ width: 420, padding: 18 }}
            >
              <div style={{ fontSize: 12, fontWeight: 700, color: '#71717A', marginBottom: 10 }}>QUICK JUMP (ESC TO CLOSE)</div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
                {navItems.map(n => (
                  <button key={n.id} onClick={() => { setSection(n.id); setCmdOpen(false); }} style={{
                    border: 'none', background: '#F4F4F5', borderRadius: 12, padding: '10px 14px',
                    textAlign: 'left', fontWeight: 600, fontSize: 13, cursor: 'pointer', display: 'flex', alignItems: 'center', gap: 10
                  }}>
                    <n.icon size={16} /> {n.label}
                  </button>
                ))}
              </div>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
