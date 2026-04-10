import { useState, useEffect } from "react";

const css = `
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Unbounded:wght@400;700;900&family=Mulish:wght@300;400;600;700&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

:root {
  --lime:   #c8f135;
  --coral:  #ff5f4b;
  --sky:    #35d4f1;
  --amber:  #ffb830;
  --mint:   #3dffa0;
  --bg:     #f5f2eb;
  --ink:    #121212;
  --card:   #ffffff;
  --muted:  #7a7568;
  --border: #e0dbd0;
}

body {
  background: var(--bg);
  font-family: 'Mulish', sans-serif;
  color: var(--ink);
}

/* ── SCANLINE TEXTURE OVERLAY ── */
.app {
  min-height: 100vh;
  background: var(--bg);
  background-image:
    repeating-linear-gradient(
      0deg,
      transparent,
      transparent 3px,
      rgba(0,0,0,0.012) 3px,
      rgba(0,0,0,0.012) 4px
    );
  position: relative;
}

/* ── TOPBAR ── */
.topbar {
  position: sticky;
  top: 0;
  z-index: 200;
  background: var(--ink);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 2rem;
  height: 56px;
  border-bottom: 3px solid var(--lime);
}

.logo {
  font-family: 'Unbounded', sans-serif;
  font-size: 0.78rem;
  font-weight: 900;
  color: #fff;
  letter-spacing: 0.05em;
  display: flex;
  align-items: center;
  gap: 0.6rem;
}

.logo-chip {
  background: var(--lime);
  color: var(--ink);
  font-size: 0.6rem;
  padding: 0.15rem 0.45rem;
  border-radius: 3px;
  letter-spacing: 0.1em;
}

/* ── STEPPER in topbar ── */
.stepper {
  display: flex;
  align-items: center;
  gap: 0;
}

.step-btn {
  display: flex;
  align-items: center;
  gap: 0.35rem;
  padding: 0.3rem 0.75rem;
  font-family: 'Space Mono', monospace;
  font-size: 0.65rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  color: #555;
  background: transparent;
  border: none;
  cursor: default;
  transition: color 0.2s;
  position: relative;
}

.step-btn.s-done { color: var(--lime); }
.step-btn.s-active { color: #fff; }
.step-btn.s-active::after {
  content: '';
  position: absolute;
  bottom: -3px; left: 0; right: 0;
  height: 3px;
  background: var(--lime);
}

.step-sep {
  color: #333;
  font-size: 0.7rem;
}

/* ── MAIN ── */
.main {
  max-width: 860px;
  margin: 0 auto;
  padding: 3rem 1.5rem 5rem;
}

/* ── HERO ── */
.hero {
  display: grid;
  grid-template-columns: 1fr auto;
  gap: 2rem;
  align-items: center;
  margin-bottom: 3rem;
  padding-bottom: 2.5rem;
  border-bottom: 2px dashed var(--border);
}

.hero-left {}

.hero-eyebrow {
  font-family: 'Space Mono', monospace;
  font-size: 0.68rem;
  font-weight: 700;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  color: var(--coral);
  margin-bottom: 0.8rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.hero-eyebrow::before {
  content: '';
  display: inline-block;
  width: 24px;
  height: 2px;
  background: var(--coral);
}

.hero h1 {
  font-family: 'Unbounded', sans-serif;
  font-size: 2rem;
  font-weight: 900;
  line-height: 1.15;
  letter-spacing: -0.03em;
  color: var(--ink);
  margin-bottom: 0.8rem;
}

.hero h1 em {
  font-style: normal;
  color: var(--coral);
}

.hero p {
  font-size: 0.9rem;
  color: var(--muted);
  line-height: 1.7;
  font-weight: 400;
  max-width: 400px;
}

.hero-badge-stack {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  align-items: flex-end;
}

.hero-badge {
  font-family: 'Space Mono', monospace;
  font-size: 0.65rem;
  font-weight: 700;
  padding: 0.35rem 0.8rem;
  border-radius: 4px;
  letter-spacing: 0.06em;
  white-space: nowrap;
}

.hb-lime  { background: var(--lime);  color: var(--ink); }
.hb-sky   { background: var(--sky);   color: var(--ink); }
.hb-coral { background: var(--coral); color: #fff; }

/* ── PROGRESS ── */
.prog-wrap {
  margin-bottom: 2.5rem;
}

.prog-track {
  display: flex;
  gap: 6px;
  margin-bottom: 0.5rem;
}

.prog-seg {
  flex: 1;
  height: 6px;
  border-radius: 3px;
  background: var(--border);
  transition: background 0.4s;
  position: relative;
  overflow: hidden;
}

.prog-seg.filled {
  background: var(--lime);
}

.prog-seg.active-seg {
  background: linear-gradient(90deg, var(--lime) 0%, var(--amber) 100%);
  animation: shimmer 1.5s infinite;
}

@keyframes shimmer {
  0%   { opacity: 1; }
  50%  { opacity: 0.7; }
  100% { opacity: 1; }
}

.prog-label {
  font-family: 'Space Mono', monospace;
  font-size: 0.65rem;
  color: var(--muted);
  letter-spacing: 0.08em;
}

.prog-label span { color: var(--ink); font-weight: 700; }

/* ── STAGE CARD ── */
.scard {
  background: var(--card);
  border: 2px solid var(--border);
  border-radius: 16px;
  margin-bottom: 1.25rem;
  overflow: hidden;
  transition: border-color 0.25s, box-shadow 0.25s;
}

.scard.sc-active {
  border-color: var(--ink);
  box-shadow: 6px 6px 0 var(--ink);
}

.scard.sc-done {
  border-color: var(--lime);
  box-shadow: 4px 4px 0 var(--lime);
}

.scard.sc-locked {
  opacity: 0.5;
  filter: grayscale(0.4);
}

/* CARD HEADER */
.sc-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1.1rem 1.4rem;
}

.sc-head-left {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.stage-num-box {
  width: 40px;
  height: 40px;
  border-radius: 10px;
  border: 2px solid var(--ink);
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: 'Unbounded', sans-serif;
  font-size: 0.75rem;
  font-weight: 900;
  color: var(--ink);
  background: #fff;
  flex-shrink: 0;
  transition: background 0.2s;
}

.stage-num-box.nb-done {
  background: var(--lime);
  border-color: var(--lime);
}

.stage-num-box.nb-locked {
  border-color: #ccc;
  color: #ccc;
}

.sc-title {
  font-family: 'Unbounded', sans-serif;
  font-size: 0.82rem;
  font-weight: 700;
  color: var(--ink);
  letter-spacing: -0.01em;
}

.sc-sub {
  font-size: 0.75rem;
  color: var(--muted);
  margin-top: 0.2rem;
  font-weight: 400;
}

.sc-tag {
  font-family: 'Space Mono', monospace;
  font-size: 0.62rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  padding: 0.3rem 0.7rem;
  border-radius: 4px;
  border: 1.5px solid;
  text-transform: uppercase;
}

.tag-active { border-color: var(--ink); color: var(--ink); background: var(--amber); }
.tag-done   { border-color: var(--lime); color: var(--ink); background: var(--lime); }
.tag-locked { border-color: #ccc; color: #aaa; background: transparent; }

/* CARD BODY */
.sc-body {
  padding: 0 1.4rem 1.4rem;
  border-top: 2px solid var(--border);
}

/* ── CONTROLS ── */
.ctrl-row {
  display: flex;
  gap: 1rem;
  align-items: flex-end;
  margin: 1.2rem 0;
  flex-wrap: wrap;
}

.ctrl-group { flex: 1; min-width: 160px; }

.ctrl-label {
  font-family: 'Space Mono', monospace;
  font-size: 0.65rem;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--muted);
  margin-bottom: 0.45rem;
  display: block;
}

.sel {
  width: 100%;
  background: #fff;
  border: 2px solid var(--ink);
  border-radius: 8px;
  font-family: 'Mulish', sans-serif;
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--ink);
  padding: 0.55rem 0.9rem;
  outline: none;
  cursor: pointer;
  appearance: none;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8' viewBox='0 0 12 8'%3E%3Cpath d='M1 1l5 5 5-5' stroke='%23121212' stroke-width='2' fill='none' stroke-linecap='round'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: right 0.8rem center;
}

.range-wrap { padding: 0.2rem 0; }

.range-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.4rem;
}

.range-val-chip {
  font-family: 'Space Mono', monospace;
  font-size: 0.75rem;
  font-weight: 700;
  background: var(--amber);
  color: var(--ink);
  padding: 0.15rem 0.5rem;
  border-radius: 4px;
}

input[type=range] {
  width: 100%;
  accent-color: var(--ink);
  cursor: pointer;
}

/* ── NARRATIVE ── */
.narr {
  background: var(--ink);
  color: #e8e4dc;
  border-radius: 10px;
  padding: 1rem 1.2rem;
  font-size: 0.82rem;
  line-height: 1.7;
  margin: 1.2rem 0;
  position: relative;
}

.narr::before {
  content: '💡';
  position: absolute;
  top: -10px;
  left: 14px;
  background: var(--amber);
  border-radius: 50%;
  width: 22px;
  height: 22px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.7rem;
  line-height: 1;
  padding: 3px;
}

.narr strong { color: var(--lime); }

/* ── STAT GRID ── */
.stat-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 0.75rem;
  margin: 1.2rem 0;
}

.stat-box {
  border: 2px solid var(--ink);
  border-radius: 10px;
  padding: 0.85rem 0.5rem;
  text-align: center;
  background: #fff;
  transition: transform 0.15s;
}

.stat-box:hover { transform: translateY(-2px); }

.stat-box-label {
  font-family: 'Space Mono', monospace;
  font-size: 0.58rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--muted);
  margin-bottom: 0.4rem;
}

.stat-box-val {
  font-family: 'Unbounded', sans-serif;
  font-size: 1.5rem;
  font-weight: 900;
  line-height: 1;
}

.sv-lime  { color: var(--ink); }
.sv-coral { color: var(--coral); }
.sv-sky   { color: #0b8fa8; }
.sv-mint  { color: #0a9a52; }

/* ── DATA TABLE ── */
.dtable {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.78rem;
  border: 2px solid var(--ink);
  border-radius: 8px;
  overflow: hidden;
  margin: 1rem 0;
}

.dtable th {
  background: var(--ink);
  color: var(--lime);
  font-family: 'Space Mono', monospace;
  font-size: 0.6rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  padding: 0.5rem 0.75rem;
  text-align: left;
}

.dtable td {
  padding: 0.45rem 0.75rem;
  color: var(--ink);
  border-bottom: 1px solid var(--border);
  font-weight: 600;
}

.dtable tr:last-child td { border-bottom: none; }
.dtable tr:nth-child(even) td { background: #faf8f4; }

/* ── TABS ── */
.tabs {
  display: flex;
  gap: 0;
  border: 2px solid var(--ink);
  border-radius: 8px;
  overflow: hidden;
  margin-bottom: 1rem;
  width: fit-content;
}

.tab-btn {
  font-family: 'Space Mono', monospace;
  font-size: 0.65rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  padding: 0.45rem 1rem;
  background: #fff;
  color: var(--muted);
  border: none;
  cursor: pointer;
  transition: all 0.15s;
  border-right: 2px solid var(--ink);
}

.tab-btn:last-child { border-right: none; }

.tab-btn.t-active {
  background: var(--ink);
  color: var(--lime);
}

/* ── BUTTONS ── */
.btn {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  font-family: 'Mulish', sans-serif;
  font-size: 0.85rem;
  font-weight: 700;
  padding: 0.65rem 1.4rem;
  border-radius: 8px;
  border: 2px solid var(--ink);
  cursor: pointer;
  transition: all 0.15s;
  letter-spacing: 0.01em;
}

.btn:active { transform: translate(2px, 2px); }

.btn-lime {
  background: var(--lime);
  color: var(--ink);
  box-shadow: 3px 3px 0 var(--ink);
}

.btn-lime:hover {
  box-shadow: 5px 5px 0 var(--ink);
  transform: translate(-1px, -1px);
}

.btn-coral {
  background: var(--coral);
  color: #fff;
  box-shadow: 3px 3px 0 var(--ink);
  width: 100%;
  justify-content: center;
  padding: 0.85rem;
  font-size: 0.95rem;
  border-radius: 10px;
  margin-top: 0.5rem;
}

.btn-coral:hover {
  box-shadow: 5px 5px 0 var(--ink);
  transform: translate(-1px, -1px);
}

.btn-sky {
  background: var(--sky);
  color: var(--ink);
  box-shadow: 3px 3px 0 var(--ink);
}

.btn-sky:hover {
  box-shadow: 5px 5px 0 var(--ink);
  transform: translate(-1px, -1px);
}

/* ── METRIC CARDS ── */
.metric-row {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  margin: 1.2rem 0;
}

.metric-card {
  border: 2px solid var(--ink);
  border-radius: 12px;
  padding: 1.1rem;
  text-align: center;
  background: #fff;
}

.metric-card.mc-lime  { background: var(--lime);  box-shadow: 4px 4px 0 var(--ink); }
.metric-card.mc-sky   { background: var(--sky);   box-shadow: 4px 4px 0 var(--ink); }
.metric-card.mc-amber { background: var(--amber); box-shadow: 4px 4px 0 var(--ink); }

.mc-label {
  font-family: 'Space Mono', monospace;
  font-size: 0.58rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: rgba(0,0,0,0.5);
  margin-bottom: 0.5rem;
}

.mc-val {
  font-family: 'Unbounded', sans-serif;
  font-size: 1.6rem;
  font-weight: 900;
  color: var(--ink);
  line-height: 1;
}

/* ── CONFUSION MATRIX ── */
.matrix-wrap {
  display: grid;
  grid-template-columns: repeat(4, 48px);
  gap: 4px;
}

.mx-cell {
  width: 48px;
  height: 48px;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: 'Unbounded', sans-serif;
  font-size: 0.75rem;
  font-weight: 900;
}

.mx-head {
  background: transparent;
  font-family: 'Space Mono', monospace;
  font-size: 0.55rem;
  font-weight: 700;
  color: var(--muted);
  letter-spacing: 0.06em;
}

.mx-hi  { background: var(--ink); color: var(--lime); }
.mx-med { background: #fde68a; color: var(--ink); }
.mx-lo  { background: var(--border); color: #aaa; }

/* ── REPORT BOX ── */
.report-box {
  background: var(--ink);
  border-radius: 12px;
  padding: 1.4rem;
  margin-top: 1.2rem;
  color: #ccc;
  font-size: 0.83rem;
  line-height: 1.75;
  border: 2px solid var(--ink);
  position: relative;
}

.report-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1rem;
}

.report-title {
  font-family: 'Unbounded', sans-serif;
  font-size: 0.7rem;
  font-weight: 900;
  color: var(--lime);
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.report-box strong { color: var(--sky); }

/* ── SPLIT VISUALISER ── */
.split-vis {
  display: flex;
  height: 12px;
  border-radius: 6px;
  overflow: hidden;
  border: 2px solid var(--ink);
  margin: 0.8rem 0;
}

.split-train {
  background: var(--lime);
  transition: width 0.3s;
}

.split-test {
  background: var(--coral);
  flex: 1;
}

.split-legend {
  display: flex;
  gap: 1.2rem;
  font-family: 'Space Mono', monospace;
  font-size: 0.65rem;
  font-weight: 700;
  margin-top: 0.5rem;
}

.leg-dot {
  display: inline-block;
  width: 8px;
  height: 8px;
  border-radius: 2px;
  margin-right: 0.35rem;
  border: 1.5px solid var(--ink);
}

/* ── BEFORE/AFTER SCALER ── */
.ba-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
  margin: 1rem 0;
}

.ba-panel {
  border: 2px solid var(--ink);
  border-radius: 8px;
  padding: 0.8rem;
}

.ba-title {
  font-family: 'Space Mono', monospace;
  font-size: 0.6rem;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  margin-bottom: 0.6rem;
}

.ba-before { color: var(--muted); }
.ba-after  { color: var(--ink); background: #fffbe6; }

.ba-bar-row {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 0.4rem;
}

.ba-feat {
  font-size: 0.65rem;
  width: 60px;
  color: var(--muted);
  font-weight: 600;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.ba-bar-bg {
  flex: 1;
  height: 8px;
  background: var(--border);
  border-radius: 4px;
  overflow: hidden;
}

.ba-bar-fill {
  height: 100%;
  border-radius: 4px;
  background: var(--coral);
}

.ba-bar-fill.scaled { background: var(--sky); }
`;

const stages = [
  { id: 1, label: "Dataset",       icon: "01" },
  { id: 2, label: "Splitting",     icon: "02" },
  { id: 3, label: "Normalisation", icon: "03" },
  { id: 4, label: "Model",         icon: "04" },
  { id: 5, label: "Evaluation",    icon: "05" },
];

export default function App() {
  const [completed, setCompleted]     = useState([]);
  const [active, setActive]           = useState(1);
  const [dataset, setDataset]         = useState("");
  const [loaded, setLoaded]           = useState(false);
  const [activeTab, setActiveTab]     = useState("preview");
  const [split, setSplit]             = useState(80);
  const [scaler, setScaler]           = useState("StandardScaler");
  const [model, setModel]             = useState("Decision Tree");
  const [maxDepth, setMaxDepth]       = useState(5);
  const [kNeighbors, setKNeighbors]   = useState(5);
  const [trained, setTrained]         = useState(false);

  const done = (id) => {
    if (!completed.includes(id)) setCompleted(p => [...p, id]);
    setActive(id + 1);
  };

  const status = (id) => {
    if (completed.includes(id)) return "done";
    if (id === active) return "active";
    return "locked";
  };

  const trainSamples = Math.round(150 * split / 100);

  return (
    <>
      <style>{css}</style>
      <div className="app">

        {/* TOPBAR */}
        <div className="topbar">
          <div className="logo">
            <span className="logo-chip">ML</span>
            LIFECYCLE TOOLKIT
          </div>
          <div className="stepper">
            {stages.map((s, i) => (
              <span key={s.id} style={{ display: "flex", alignItems: "center" }}>
                <span className={`step-btn s-${status(s.id)}`}>
                  {status(s.id) === "done" ? "✓" : s.icon} {s.label}
                </span>
                {i < stages.length - 1 && <span className="step-sep">/</span>}
              </span>
            ))}
          </div>
          <div style={{ width: 180 }} />
        </div>

        <div className="main">

          {/* HERO */}
          <div className="hero">
            <div className="hero-left">
              <div className="hero-eyebrow">Interactive Simulation</div>
              <h1>Learn ML by<br/><em>doing it.</em></h1>
              <p>Make every pipeline decision yourself. See how each choice shapes your model's accuracy — step by step, no code needed.</p>
            </div>
            <div className="hero-badge-stack">
              <span className="hero-badge hb-lime">No-Code</span>
              <span className="hero-badge hb-sky">5 Stages</span>
              <span className="hero-badge hb-coral">Live Feedback</span>
            </div>
          </div>

          {/* PROGRESS TRACK */}
          <div className="prog-wrap">
            <div className="prog-track">
              {stages.map(s => (
                <div key={s.id}
                  className={`prog-seg ${completed.includes(s.id) ? "filled" : s.id === active ? "active-seg" : ""}`}
                />
              ))}
            </div>
            <div className="prog-label">
              Stage <span>{active} of 5</span> — {["Dataset Selection","Data Splitting","Normalisation","Model Selection","Evaluation"][active - 1]}
            </div>
          </div>

          {/* ══════════════ STAGE 1 ══════════════ */}
          {(() => {
            const s = status(1);
            return (
              <div className={`scard sc-${s}`}>
                <div className="sc-head">
                  <div className="sc-head-left">
                    <div className={`stage-num-box ${s === "done" ? "nb-done" : s === "locked" ? "nb-locked" : ""}`}>
                      {s === "done" ? "✓" : "01"}
                    </div>
                    <div>
                      <div className="sc-title">🗂 Dataset Selection</div>
                      <div className="sc-sub">Choose and inspect your data source</div>
                    </div>
                  </div>
                  <span className={`sc-tag ${s === "active" ? "tag-active" : s === "done" ? "tag-done" : "tag-locked"}`}>
                    {s === "done" ? "✓ Done" : s === "active" ? "● Active" : "🔒 Locked"}
                  </span>
                </div>

                {s !== "locked" && (
                  <div className="sc-body">
                    <div className="ctrl-row">
                      <div className="ctrl-group">
                        <label className="ctrl-label">Choose a dataset</label>
                        <select className="sel" value={dataset} onChange={e => { setDataset(e.target.value); setLoaded(false); }}>
                          <option value="">— Select —</option>
                          <option>Iris</option>
                          <option>Breast Cancer Wisconsin</option>
                          <option>Upload CSV</option>
                        </select>
                      </div>
                      <button className="btn btn-lime" disabled={!dataset} onClick={() => setLoaded(true)}>
                        Load Dataset →
                      </button>
                    </div>

                    {loaded && dataset && (
                      <>
                        <div className="stat-grid">
                          {[
                            ["Samples", dataset === "Iris" ? "150" : "569", "sv-lime"],
                            ["Features", dataset === "Iris" ? "4" : "30", "sv-coral"],
                            ["Classes", dataset === "Iris" ? "3" : "2", "sv-sky"],
                            ["Missing", "0", "sv-mint"],
                          ].map(([l, v, c]) => (
                            <div className="stat-box" key={l}>
                              <div className="stat-box-label">{l}</div>
                              <div className={`stat-box-val ${c}`}>{v}</div>
                            </div>
                          ))}
                        </div>

                        <div className="tabs">
                          {["preview", "distribution"].map(t => (
                            <button key={t} className={`tab-btn ${activeTab === t ? "t-active" : ""}`} onClick={() => setActiveTab(t)}>
                              {t === "preview" ? "First 5 Rows" : "Class Split"}
                            </button>
                          ))}
                        </div>

                        {activeTab === "preview" && (
                          <table className="dtable">
                            <thead>
                              <tr>{["#", "sepal L", "sepal W", "petal L", "petal W", "target"].map(h => <th key={h}>{h}</th>)}</tr>
                            </thead>
                            <tbody>
                              {[[0,5.1,3.5,1.4,0.2,0],[1,4.9,3.0,1.4,0.2,0],[2,4.7,3.2,1.3,0.2,0],[3,4.6,3.1,1.5,0.2,0],[4,5.0,3.6,1.4,0.2,0]].map(r => (
                                <tr key={r[0]}>{r.map((c, i) => <td key={i}>{c}</td>)}</tr>
                              ))}
                            </tbody>
                          </table>
                        )}

                        {activeTab === "distribution" && (
                          <div style={{ display: "flex", gap: "0.75rem", margin: "0.5rem 0 1rem" }}>
                            {(dataset === "Iris"
                              ? [["Setosa","50","sv-lime"],["Versicolor","50","sv-coral"],["Virginica","50","sv-sky"]]
                              : [["Benign","357","sv-lime"],["Malignant","212","sv-coral"]]
                            ).map(([n, v, c]) => (
                              <div className="stat-box" key={n} style={{ flex: 1 }}>
                                <div className="stat-box-label">{n}</div>
                                <div className={`stat-box-val ${c}`}>{v}</div>
                              </div>
                            ))}
                          </div>
                        )}

                        <div className="narr">
                          <strong>What just happened?</strong> You loaded the <strong>{dataset}</strong> dataset — {dataset === "Iris" ? "150 samples, 4 features, 3 balanced classes. No missing values. A perfect clean slate." : "569 samples, 30 features, binary classification. No missing values. Slightly imbalanced toward benign."}
                        </div>

                        {s !== "done" && (
                          <button className="btn btn-lime" onClick={() => done(1)}>
                            Confirm Dataset & Continue →
                          </button>
                        )}
                      </>
                    )}
                  </div>
                )}
              </div>
            );
          })()}

          {/* ══════════════ STAGE 2 ══════════════ */}
          {(() => {
            const s = status(2);
            const nSamples = dataset === "Breast Cancer Wisconsin" ? 569 : 150;
            const trainN = Math.round(nSamples * split / 100);
            return (
              <div className={`scard sc-${s}`}>
                <div className="sc-head">
                  <div className="sc-head-left">
                    <div className={`stage-num-box ${s === "done" ? "nb-done" : s === "locked" ? "nb-locked" : ""}`}>
                      {s === "done" ? "✓" : "02"}
                    </div>
                    <div>
                      <div className="sc-title">✂️ Data Splitting</div>
                      <div className="sc-sub">Divide data into train and test sets</div>
                    </div>
                  </div>
                  <span className={`sc-tag ${s === "active" ? "tag-active" : s === "done" ? "tag-done" : "tag-locked"}`}>
                    {s === "done" ? "✓ Done" : s === "active" ? "● Active" : "🔒 Stage 1 first"}
                  </span>
                </div>
                {s !== "locked" && (
                  <div className="sc-body">
                    <div className="ctrl-group" style={{ margin: "1.2rem 0" }}>
                      <div className="range-row">
                        <label className="ctrl-label" style={{ margin: 0 }}>Train / Test ratio</label>
                        <span className="range-val-chip">{split} / {100 - split}</span>
                      </div>
                      <div className="range-wrap">
                        <input type="range" min={60} max={90} step={10} value={split} onChange={e => setSplit(Number(e.target.value))} />
                      </div>
                    </div>

                    <div className="split-vis">
                      <div className="split-train" style={{ width: `${split}%` }} />
                      <div className="split-test" />
                    </div>
                    <div className="split-legend">
                      <span><span className="leg-dot" style={{ background: "var(--lime)" }} />Train: {trainN} samples</span>
                      <span><span className="leg-dot" style={{ background: "var(--coral)" }} />Test: {nSamples - trainN} samples</span>
                    </div>

                    <div className="narr">
                      <strong>Why does this matter?</strong> A <strong>{split}/{100-split} split</strong> gives the model {trainN} examples to learn from. {split >= 80 ? "Good for learning, but a smaller test set means your accuracy score is less statistically reliable." : "A more even split gives you a more trustworthy accuracy estimate."}
                    </div>

                    {s !== "done" && (
                      <button className="btn btn-lime" onClick={() => done(2)}>Apply Split & Continue →</button>
                    )}
                  </div>
                )}
              </div>
            );
          })()}

          {/* ══════════════ STAGE 3 ══════════════ */}
          {(() => {
            const s = status(3);
            const bars = [["sepal L", 72, 45], ["sepal W", 38, 52], ["petal L", 88, 60], ["petal W", 25, 48]];
            return (
              <div className={`scard sc-${s}`}>
                <div className="sc-head">
                  <div className="sc-head-left">
                    <div className={`stage-num-box ${s === "done" ? "nb-done" : s === "locked" ? "nb-locked" : ""}`}>
                      {s === "done" ? "✓" : "03"}
                    </div>
                    <div>
                      <div className="sc-title">⚖️ Normalisation</div>
                      <div className="sc-sub">Scale features for better model performance</div>
                    </div>
                  </div>
                  <span className={`sc-tag ${s === "active" ? "tag-active" : s === "done" ? "tag-done" : "tag-locked"}`}>
                    {s === "done" ? "✓ Done" : s === "active" ? "● Active" : "🔒 Stage 2 first"}
                  </span>
                </div>
                {s !== "locked" && (
                  <div className="sc-body">
                    <div className="ctrl-row">
                      <div className="ctrl-group">
                        <label className="ctrl-label">Scaling method</label>
                        <select className="sel" value={scaler} onChange={e => setScaler(e.target.value)}>
                          <option>StandardScaler</option>
                          <option>MinMaxScaler</option>
                          <option>None</option>
                        </select>
                      </div>
                    </div>

                    {scaler !== "None" && (
                      <div className="ba-grid">
                        <div className="ba-panel">
                          <div className="ba-title ba-before">Before scaling</div>
                          {bars.map(([f, pct]) => (
                            <div className="ba-bar-row" key={f}>
                              <span className="ba-feat">{f}</span>
                              <div className="ba-bar-bg"><div className="ba-bar-fill" style={{ width: `${pct}%` }} /></div>
                            </div>
                          ))}
                        </div>
                        <div className="ba-panel ba-after">
                          <div className="ba-title" style={{ color: "#0b8fa8" }}>After {scaler}</div>
                          {bars.map(([f, , pct2]) => (
                            <div className="ba-bar-row" key={f}>
                              <span className="ba-feat">{f}</span>
                              <div className="ba-bar-bg"><div className="ba-bar-fill scaled" style={{ width: `${pct2}%` }} /></div>
                            </div>
                          ))}
                        </div>
                      </div>
                    )}

                    <div className="narr">
                      {scaler === "StandardScaler" && <><strong>StandardScaler</strong> centres each feature to mean 0, std 1. Perfect for <strong>Logistic Regression</strong> and <strong>SVM</strong> where gradient-based learning is scale-sensitive.</>}
                      {scaler === "MinMaxScaler" && <><strong>MinMaxScaler</strong> squishes values to [0, 1]. Great for <strong>KNN</strong> where bounded distances matter, and when you know there are no extreme outliers.</>}
                      {scaler === "None" && <>No scaling applied. This is fine for <strong>Decision Trees</strong> which split on thresholds and are inherently scale-invariant. Risky for KNN or SVM.</>}
                    </div>

                    {s !== "done" && (
                      <button className="btn btn-lime" onClick={() => done(3)}>Apply & Continue →</button>
                    )}
                  </div>
                )}
              </div>
            );
          })()}

          {/* ══════════════ STAGE 4 ══════════════ */}
          {(() => {
            const s = status(4);
            return (
              <div className={`scard sc-${s}`}>
                <div className="sc-head">
                  <div className="sc-head-left">
                    <div className={`stage-num-box ${s === "done" ? "nb-done" : s === "locked" ? "nb-locked" : ""}`}>
                      {s === "done" ? "✓" : "04"}
                    </div>
                    <div>
                      <div className="sc-title">🤖 Model Selection</div>
                      <div className="sc-sub">Pick and tune your classifier</div>
                    </div>
                  </div>
                  <span className={`sc-tag ${s === "active" ? "tag-active" : s === "done" ? "tag-done" : "tag-locked"}`}>
                    {s === "done" ? "✓ Done" : s === "active" ? "● Active" : "🔒 Stage 3 first"}
                  </span>
                </div>
                {s !== "locked" && (
                  <div className="sc-body">
                    <div className="ctrl-row">
                      <div className="ctrl-group">
                        <label className="ctrl-label">Classifier</label>
                        <select className="sel" value={model} onChange={e => setModel(e.target.value)}>
                          <option>Decision Tree</option>
                          <option>K-Nearest Neighbours</option>
                          <option>Logistic Regression</option>
                          <option>SVM</option>
                        </select>
                      </div>
                      {model === "Decision Tree" && (
                        <div className="ctrl-group">
                          <div className="range-row">
                            <label className="ctrl-label" style={{ margin: 0 }}>max_depth</label>
                            <span className="range-val-chip">{maxDepth}</span>
                          </div>
                          <div className="range-wrap">
                            <input type="range" min={1} max={20} value={maxDepth} onChange={e => setMaxDepth(Number(e.target.value))} />
                          </div>
                        </div>
                      )}
                      {model === "K-Nearest Neighbours" && (
                        <div className="ctrl-group">
                          <div className="range-row">
                            <label className="ctrl-label" style={{ margin: 0 }}>n_neighbors</label>
                            <span className="range-val-chip">{kNeighbors}</span>
                          </div>
                          <div className="range-wrap">
                            <input type="range" min={1} max={20} value={kNeighbors} onChange={e => setKNeighbors(Number(e.target.value))} />
                          </div>
                        </div>
                      )}
                    </div>

                    <div className="narr">
                      {model === "Decision Tree" && <><strong>Decision Tree</strong> — a flowchart of yes/no splits. <strong>max_depth={maxDepth}</strong>: {maxDepth <= 3 ? "shallow tree, may underfit but generalises well." : maxDepth >= 10 ? "deep tree, risks memorising training noise (overfitting)." : "balanced depth — good starting point."}</>}
                      {model === "K-Nearest Neighbours" && <><strong>KNN</strong> classifies by majority vote of {kNeighbors} nearest neighbours. Small K = complex, noisy boundary. Large K = smoother but may miss local patterns. <strong>Requires good scaling.</strong></>}
                      {model === "Logistic Regression" && <><strong>Logistic Regression</strong> draws a linear boundary between classes. Fast, interpretable, and great as a baseline. Works best when classes are roughly linearly separable.</>}
                      {model === "SVM" && <><strong>SVM</strong> finds the widest possible margin between class boundaries. Powerful in high-dimensional spaces and robust to outliers. Slower to train on large datasets.</>}
                    </div>

                    {s !== "done" && (
                      <button className="btn btn-lime" onClick={() => done(4)}>Confirm Model & Continue →</button>
                    )}
                  </div>
                )}
              </div>
            );
          })()}

          {/* ══════════════ STAGE 5 ══════════════ */}
          {(() => {
            const s = status(5);
            return (
              <div className={`scard sc-${s}`}>
                <div className="sc-head">
                  <div className="sc-head-left">
                    <div className={`stage-num-box ${s === "done" ? "nb-done" : s === "locked" ? "nb-locked" : ""}`}>
                      {s === "done" ? "✓" : "05"}
                    </div>
                    <div>
                      <div className="sc-title">📊 Evaluation</div>
                      <div className="sc-sub">Train, test, and dissect your model</div>
                    </div>
                  </div>
                  <span className={`sc-tag ${s === "active" ? "tag-active" : s === "done" ? "tag-done" : "tag-locked"}`}>
                    {s === "done" ? "✓ Done" : s === "active" ? "● Active" : "🔒 Stage 4 first"}
                  </span>
                </div>
                {s !== "locked" && (
                  <div className="sc-body">
                    {!trained ? (
                      <button className="btn btn-coral" onClick={() => { setTrained(true); done(5); }}>
                        🚀 Train & Evaluate Model
                      </button>
                    ) : (
                      <>
                        <div className="metric-row">
                          <div className="metric-card mc-lime">
                            <div className="mc-label">Train Accuracy</div>
                            <div className="mc-val">100%</div>
                          </div>
                          <div className="metric-card mc-sky">
                            <div className="mc-label">Test Accuracy</div>
                            <div className="mc-val">91.67%</div>
                          </div>
                          <div className="metric-card mc-amber">
                            <div className="mc-label">Accuracy Gap</div>
                            <div className="mc-val">8.33%</div>
                          </div>
                        </div>

                        <div style={{ display: "flex", gap: "2rem", flexWrap: "wrap", alignItems: "flex-start", margin: "1.2rem 0" }}>
                          <div>
                            <div className="ctrl-label" style={{ marginBottom: "0.6rem" }}>Confusion Matrix</div>
                            <div className="matrix-wrap">
                              {["","Set.","Ver.","Vir."].map((h,i) => <div key={i} className="mx-cell mx-head">{h}</div>)}
                              <div className="mx-cell mx-head">Set.</div>
                              <div className="mx-cell mx-hi">20</div>
                              <div className="mx-cell mx-lo">0</div>
                              <div className="mx-cell mx-lo">0</div>
                              <div className="mx-cell mx-head">Ver.</div>
                              <div className="mx-cell mx-lo">0</div>
                              <div className="mx-cell mx-hi">19</div>
                              <div className="mx-cell mx-med">1</div>
                              <div className="mx-cell mx-head">Vir.</div>
                              <div className="mx-cell mx-lo">0</div>
                              <div className="mx-cell mx-med">4</div>
                              <div className="mx-cell mx-hi">16</div>
                            </div>
                          </div>

                          <div style={{ flex: 1, minWidth: 200 }}>
                            <div className="ctrl-label" style={{ marginBottom: "0.6rem" }}>Classification Report</div>
                            <table className="dtable">
                              <thead><tr><th>Class</th><th>Prec.</th><th>Recall</th><th>F1</th></tr></thead>
                              <tbody>
                                <tr><td>Setosa</td><td>1.00</td><td>1.00</td><td>1.00</td></tr>
                                <tr><td>Versicolor</td><td>0.83</td><td>0.95</td><td>0.88</td></tr>
                                <tr><td>Virginica</td><td>0.94</td><td>0.80</td><td>0.86</td></tr>
                                <tr><td style={{color:"var(--muted)"}}>Avg</td><td>0.92</td><td>0.92</td><td>0.92</td></tr>
                              </tbody>
                            </table>
                          </div>
                        </div>

                        <div className="narr">
                          <strong>Mild overfitting detected.</strong> Train accuracy is 100% but test is 91.67% — a gap of 8.33%. The model has memorised some training noise. Try reducing <strong>max_depth</strong> or increasing your training split to close this gap.
                        </div>

                        <div className="report-box">
                          <div className="report-header">
                            <div className="report-title">📄 ML Process Report</div>
                            <button className="btn btn-sky" style={{ fontSize: "0.78rem", padding: "0.4rem 0.9rem" }}>
                              ⬇ Download PDF
                            </button>
                          </div>
                          In this experiment, the <strong>{dataset || "Iris"}</strong> dataset was used for a classification task. Data was split <strong>{split}/{100-split}</strong> and features were scaled using <strong>{scaler}</strong>. A <strong>{model}</strong> classifier{model === "Decision Tree" ? ` (max_depth=${maxDepth})` : model === "K-Nearest Neighbours" ? ` (k=${kNeighbors})` : ""} achieved a test accuracy of <strong>91.67%</strong>, indicating strong performance with mild overfitting.
                        </div>
                      </>
                    )}
                  </div>
                )}
              </div>
            );
          })()}
        </div>
      </div>
    </>
  );
}
