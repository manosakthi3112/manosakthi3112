<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>MANOSAKTHI T. — AI Engineer</title>
<link href="https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700;900&family=JetBrains+Mono:wght@300;400;700&display=swap" rel="stylesheet"/>
<style>
:root {
  --green: #00ff41;
  --green2: #39ff14;
  --green-dim: #00cc33;
  --green-dark: #003300;
  --green-glow: rgba(0,255,65,0.18);
  --green-glow2: rgba(57,255,20,0.35);
  --bg: #000000;
  --bg2: #050f05;
  --bg3: #0a1a0a;
  --card-bg: #020d02;
  --border: #00ff4133;
  --border-hot: #00ff41;
  --text: #00cc33;
  --text-dim: #006622;
  --white: #e8ffe8;
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html { scroll-behavior: smooth; }

body {
  background: var(--bg);
  color: var(--green);
  font-family: 'Share Tech Mono', monospace;
  overflow-x: hidden;
  position: relative;
}

/* ── MATRIX RAIN CANVAS ── */
#matrix-canvas {
  position: fixed;
  top: 0; left: 0;
  width: 100%; height: 100%;
  z-index: 0;
  opacity: 0.07;
  pointer-events: none;
}

/* ── SCAN LINE OVERLAY ── */
body::after {
  content: '';
  position: fixed;
  top: 0; left: 0;
  width: 100%; height: 100%;
  background: repeating-linear-gradient(
    0deg,
    transparent,
    transparent 2px,
    rgba(0,255,65,0.015) 2px,
    rgba(0,255,65,0.015) 4px
  );
  pointer-events: none;
  z-index: 1;
}

/* ── LAYOUT ── */
.wrapper {
  position: relative;
  z-index: 2;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px 80px;
}

/* ── HERO ── */
.hero {
  text-align: center;
  padding: 80px 0 48px;
  position: relative;
}

.hero-eyebrow {
  font-family: 'Share Tech Mono', monospace;
  font-size: 13px;
  color: var(--text-dim);
  letter-spacing: 4px;
  margin-bottom: 16px;
  animation: fadeInDown 0.6s ease both;
}

.hero-name {
  font-family: 'Orbitron', monospace;
  font-size: clamp(42px, 8vw, 88px);
  font-weight: 900;
  color: var(--green);
  text-shadow:
    0 0 20px var(--green),
    0 0 60px rgba(0,255,65,0.4),
    0 0 120px rgba(0,255,65,0.2);
  letter-spacing: 6px;
  line-height: 1;
  animation: fadeInDown 0.7s ease 0.1s both;
  position: relative;
}

.hero-name::before {
  content: attr(data-text);
  position: absolute;
  left: 2px; top: 2px;
  color: var(--green2);
  opacity: 0;
  animation: nameGlitch 6s infinite 2s;
}

@keyframes nameGlitch {
  0%,94%,100% { opacity:0; clip-path:none; }
  95% { opacity:0.6; clip-path:polygon(0 20%,100% 20%,100% 40%,0 40%); transform:translate(-3px,0); }
  96% { opacity:0.6; clip-path:polygon(0 60%,100% 60%,100% 80%,0 80%); transform:translate(3px,0); }
  97% { opacity:0; }
}

.hero-sub {
  font-family: 'Share Tech Mono', monospace;
  font-size: clamp(13px, 2vw, 16px);
  color: var(--green-dim);
  margin-top: 20px;
  letter-spacing: 2px;
  animation: fadeInDown 0.7s ease 0.2s both;
}

.hero-badges {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px;
  margin-top: 28px;
  animation: fadeInDown 0.7s ease 0.3s both;
}

.badge {
  background: var(--card-bg);
  border: 1px solid var(--border);
  color: var(--green-dim);
  font-family: 'Share Tech Mono', monospace;
  font-size: 11px;
  padding: 5px 14px;
  letter-spacing: 1.5px;
  transition: all 0.2s;
  cursor: default;
}
.badge:hover {
  border-color: var(--green);
  color: var(--green);
  box-shadow: 0 0 12px var(--green-glow2);
}

.hero-links {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 12px;
  margin-top: 28px;
  animation: fadeInDown 0.7s ease 0.4s both;
}

.link-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: transparent;
  border: 1px solid var(--green);
  color: var(--green);
  font-family: 'Share Tech Mono', monospace;
  font-size: 12px;
  padding: 8px 20px;
  letter-spacing: 2px;
  text-decoration: none;
  transition: all 0.2s;
  position: relative;
  overflow: hidden;
}
.link-btn::before {
  content: '';
  position: absolute;
  left: -100%; top: 0;
  width: 100%; height: 100%;
  background: linear-gradient(90deg, transparent, rgba(0,255,65,0.12), transparent);
  transition: left 0.4s;
}
.link-btn:hover::before { left: 100%; }
.link-btn:hover {
  background: rgba(0,255,65,0.08);
  box-shadow: 0 0 20px var(--green-glow2), inset 0 0 20px rgba(0,255,65,0.05);
  text-shadow: 0 0 8px var(--green);
}

/* ── SECTION HEADER ── */
.section {
  margin-top: 72px;
}

.section-header {
  font-family: 'Orbitron', monospace;
  font-size: 11px;
  color: var(--text-dim);
  letter-spacing: 4px;
  margin-bottom: 6px;
}

.section-title {
  font-family: 'Share Tech Mono', monospace;
  font-size: 22px;
  color: var(--green);
  border-left: 3px solid var(--green);
  padding-left: 16px;
  margin-bottom: 32px;
  text-shadow: 0 0 12px rgba(0,255,65,0.4);
}

/* ══════════════════════════════════
   ANIMATED CARD
══════════════════════════════════ */
.card {
  background: var(--card-bg);
  border: 1px solid var(--border);
  padding: 28px;
  position: relative;
  overflow: hidden;
  transition: border-color 0.2s, box-shadow 0.2s, transform 0.2s;
  animation: cardFadeIn 0.6s ease both;
}

/* corner accents */
.card::before, .card::after {
  content: '';
  position: absolute;
  width: 14px; height: 14px;
  border-color: var(--green);
  border-style: solid;
  transition: width 0.3s, height 0.3s, opacity 0.3s;
  opacity: 0.6;
}
.card::before { top: -1px; left: -1px; border-width: 2px 0 0 2px; }
.card::after  { bottom: -1px; right: -1px; border-width: 0 2px 2px 0; }

/* scan sweep on hover */
.card .scan-line {
  position: absolute;
  top: -100%; left: 0;
  width: 100%; height: 2px;
  background: linear-gradient(90deg, transparent, var(--green), transparent);
  opacity: 0;
  pointer-events: none;
  transition: none;
}

.card:hover {
  border-color: var(--green);
  box-shadow: 0 0 24px var(--green-glow2), 0 0 60px var(--green-glow), inset 0 0 30px rgba(0,255,65,0.03);
  transform: translateY(-3px);
}
.card:hover::before, .card:hover::after {
  width: 22px; height: 22px; opacity: 1;
}
.card:hover .scan-line {
  animation: scanSweep 0.5s ease-out forwards;
  opacity: 1;
}

@keyframes scanSweep {
  0%   { top: -2px; }
  100% { top: 102%; }
}

/* glitch on hover */
.card:hover .card-title {
  animation: glitchText 0.4s steps(2) 1;
}

@keyframes glitchText {
  0%   { text-shadow: 2px 0 var(--green2), -2px 0 #ff003c; clip-path: polygon(0 0,100% 0,100% 33%,0 33%); }
  33%  { text-shadow: -2px 0 var(--green2), 2px 0 #ff003c; clip-path: polygon(0 33%,100% 33%,100% 66%,0 66%); }
  66%  { text-shadow: 2px 0 var(--green2), 0 0 transparent; clip-path: polygon(0 66%,100% 66%,100% 100%,0 100%); }
  100% { text-shadow: 0 0 8px var(--green); clip-path: none; }
}

.card-title {
  font-family: 'Orbitron', monospace;
  font-size: 15px;
  font-weight: 700;
  color: var(--green);
  letter-spacing: 2px;
  margin-bottom: 10px;
  text-shadow: 0 0 8px rgba(0,255,65,0.4);
}

.card-label {
  font-size: 10px;
  color: var(--text-dim);
  letter-spacing: 3px;
  margin-bottom: 16px;
  font-family: 'Share Tech Mono', monospace;
}

.card p, .card li {
  font-family: 'JetBrains Mono', monospace;
  font-size: 13px;
  color: var(--text);
  line-height: 1.7;
}

.card ul { list-style: none; padding: 0; }
.card ul li::before { content: '▸ '; color: var(--green2); }

/* stagger delays */
.card:nth-child(1) { animation-delay: 0.05s; }
.card:nth-child(2) { animation-delay: 0.10s; }
.card:nth-child(3) { animation-delay: 0.15s; }
.card:nth-child(4) { animation-delay: 0.20s; }
.card:nth-child(5) { animation-delay: 0.25s; }
.card:nth-child(6) { animation-delay: 0.30s; }
.card:nth-child(7) { animation-delay: 0.35s; }
.card:nth-child(8) { animation-delay: 0.40s; }

@keyframes cardFadeIn {
  from { opacity:0; transform:translateY(24px); }
  to   { opacity:1; transform:translateY(0); }
}

/* ── GRID LAYOUTS ── */
.grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
.grid-3 { display: grid; grid-template-columns: repeat(3,1fr); gap: 20px; }
.grid-auto { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 20px; }

/* ── CODE BLOCK ── */
.code-block {
  background: #010801;
  border: 1px solid var(--green-dark);
  padding: 20px;
  font-family: 'JetBrains Mono', monospace;
  font-size: 12px;
  color: var(--green-dim);
  line-height: 1.8;
  overflow-x: auto;
  position: relative;
}
.code-block .keyword { color: #00ff41; }
.code-block .string  { color: #39ff14; }
.code-block .comment { color: #2a5c2a; }
.code-block .key     { color: #00cc33; }

/* ── SKILL BAR ── */
.skill-row {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-bottom: 14px;
}
.skill-name {
  font-family: 'Share Tech Mono', monospace;
  font-size: 12px;
  color: var(--text);
  min-width: 170px;
}
.skill-track {
  flex: 1;
  height: 6px;
  background: var(--green-dark);
  position: relative;
  overflow: hidden;
}
.skill-fill {
  position: absolute;
  top: 0; left: 0; height: 100%;
  background: linear-gradient(90deg, var(--green-dark), var(--green));
  width: 0;
  transition: width 1.2s cubic-bezier(0.4,0,0.2,1);
  box-shadow: 0 0 8px var(--green);
}
.skill-fill.animate { /* triggered by JS */ }
.skill-pct {
  font-size: 11px;
  color: var(--text-dim);
  min-width: 36px;
  text-align: right;
  font-family: 'Share Tech Mono', monospace;
}
.skill-tier {
  font-size: 10px;
  min-width: 80px;
  color: var(--green2);
  letter-spacing: 1px;
  font-family: 'Share Tech Mono', monospace;
}

/* ── STATUS PILL ── */
.pill {
  display: inline-block;
  font-size: 10px;
  padding: 3px 10px;
  border: 1px solid var(--border);
  color: var(--text-dim);
  letter-spacing: 1.5px;
  font-family: 'Share Tech Mono', monospace;
  margin: 3px 3px 3px 0;
  transition: all 0.2s;
}
.pill.hot { border-color: var(--green2); color: var(--green2); }
.pill.done { border-color: #00ff41; color: #00ff41; }
.pill.queued { border-color: var(--text-dim); }

/* ── PROGRESS BAR ── */
.prog-wrap { margin-top: 10px; }
.prog-label {
  display: flex;
  justify-content: space-between;
  font-size: 11px;
  color: var(--text-dim);
  margin-bottom: 5px;
  font-family: 'Share Tech Mono', monospace;
}
.prog-track {
  height: 4px;
  background: var(--green-dark);
  overflow: hidden;
}
.prog-fill {
  height: 100%;
  background: linear-gradient(90deg, var(--green-dark), var(--green));
  width: 0;
  transition: width 1.5s cubic-bezier(0.4,0,0.2,1) 0.3s;
  box-shadow: 0 0 6px var(--green);
}

/* ── TAG ── */
.tags { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 14px; }
.tag {
  font-size: 10px;
  padding: 3px 8px;
  border: 1px solid var(--green-dark);
  color: var(--text-dim);
  font-family: 'Share Tech Mono', monospace;
  letter-spacing: 1px;
  transition: all 0.2s;
}
.card:hover .tag {
  border-color: #003d00;
  color: var(--green-dim);
}

/* ── ACHIEVEMENT ROW ── */
.ach-row {
  display: flex;
  align-items: flex-start;
  gap: 14px;
  padding: 14px 0;
  border-bottom: 1px solid var(--green-dark);
  transition: background 0.2s;
  cursor: default;
}
.ach-row:last-child { border-bottom: none; }
.ach-row:hover { background: rgba(0,255,65,0.03); }
.ach-icon { font-size: 22px; flex-shrink: 0; width: 32px; text-align: center; }
.ach-body { flex: 1; }
.ach-title { font-family: 'Orbitron', monospace; font-size: 12px; color: var(--green); letter-spacing: 1px; }
.ach-sub { font-size: 11px; color: var(--text-dim); margin-top: 3px; font-family: 'Share Tech Mono', monospace; }
.ach-date { font-size: 10px; color: var(--text-dim); letter-spacing: 1px; flex-shrink: 0; font-family: 'Share Tech Mono', monospace; }

/* ── TERMINAL HEADER ── */
.term-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 14px;
}
.term-dot {
  width: 10px; height: 10px;
  border-radius: 50%;
}
.term-dot.r { background: #ff5f57; }
.term-dot.y { background: #febc2e; }
.term-dot.g { background: var(--green); box-shadow: 0 0 6px var(--green); }
.term-title {
  font-size: 11px;
  color: var(--text-dim);
  margin-left: 6px;
  font-family: 'Share Tech Mono', monospace;
  letter-spacing: 2px;
}

/* ── TABLE ── */
.data-table { width: 100%; border-collapse: collapse; }
.data-table th {
  font-family: 'Share Tech Mono', monospace;
  font-size: 10px;
  color: var(--text-dim);
  letter-spacing: 2px;
  text-align: left;
  padding: 8px 12px;
  border-bottom: 1px solid var(--green-dark);
}
.data-table td {
  font-family: 'JetBrains Mono', monospace;
  font-size: 12px;
  color: var(--text);
  padding: 10px 12px;
  border-bottom: 1px solid #001200;
  transition: background 0.2s;
}
.data-table tr:hover td { background: rgba(0,255,65,0.03); }

/* ── DIVIDER ── */
.divider {
  border: none;
  border-top: 1px solid var(--green-dark);
  margin: 56px 0 0;
  position: relative;
}
.divider::after {
  content: '// ─────────────────────────────────────────';
  position: absolute;
  top: -9px; left: 0;
  font-size: 10px;
  color: var(--text-dim);
  background: var(--bg);
  padding-right: 10px;
  font-family: 'Share Tech Mono', monospace;
  letter-spacing: 2px;
}

/* ── FOOTER ── */
.footer {
  margin-top: 80px;
  text-align: center;
  padding: 32px 0;
  border-top: 1px solid var(--green-dark);
}
.footer p {
  font-size: 11px;
  color: var(--text-dim);
  letter-spacing: 3px;
  font-family: 'Share Tech Mono', monospace;
}

/* ── CURSOR BLINK ── */
.cursor::after {
  content: '_';
  animation: blink 1s step-end infinite;
}
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0} }

/* ── ANIMATIONS ── */
@keyframes fadeInDown {
  from { opacity:0; transform:translateY(-16px); }
  to   { opacity:1; transform:translateY(0); }
}
@keyframes fadeIn {
  from { opacity:0; }
  to   { opacity:1; }
}

/* ── RESPONSIVE ── */
@media (max-width: 768px) {
  .grid-2, .grid-3 { grid-template-columns: 1fr; }
  .skill-name { min-width: 120px; }
  .skill-tier { display: none; }
}
</style>
</head>
<body>

<canvas id="matrix-canvas"></canvas>

<div class="wrapper">

  <!-- ══ HERO ══ -->
  <div class="hero">
    <div class="hero-eyebrow">[ SYSTEM BOOT ] · AI ENGINEER PROFILE · v4.0.0</div>
    <h1 class="hero-name" data-text="MANOSAKTHI T.">MANOSAKTHI T.</h1>
    <div class="hero-sub">AI Engineer &nbsp;·&nbsp; ML Researcher &nbsp;·&nbsp; Builder of Intelligent Systems</div>
    <div class="hero-badges">
      <span class="badge">📡 POLLACHI, TN</span>
      <span class="badge">🎓 B.E. AI-DS · GPA 8.8</span>
      <span class="badge">🏆 IEEE YESIST12 FINALIST</span>
      <span class="badge">🥇 IIT GUWAHATI TOP 20</span>
      <span class="badge">⚡ OPEN TO ROLES NOW</span>
    </div>
    <div class="hero-links">
      <a class="link-btn" href="https://www.linkedin.com/in/manosakthi-thiyagarajan-5141a51b4" target="_blank">⬡ LINKEDIN</a>
      <a class="link-btn" href="https://github.com/manosakthi3112" target="_blank">⬡ GITHUB</a>
      <a class="link-btn" href="https://manosakthi3112.github.io" target="_blank">⬡ PORTFOLIO</a>
      <a class="link-btn" href="mailto:manot6114@gmail.com">⬡ EMAIL</a>
      <a class="link-btn" href="tel:+919361043465">⬡ +91 9361043465</a>
    </div>
  </div>

  <!-- ══ WHOAMI ══ -->
  <div class="section">
    <div class="section-header">> WHOAMI</div>
    <div class="section-title">root@manosakthi:~$ cat identity.py<span class="cursor"></span></div>

    <div class="grid-2">
      <!-- Python card -->
      <div class="card">
        <div class="scan-line"></div>
        <div class="term-header">
          <div class="term-dot r"></div><div class="term-dot y"></div><div class="term-dot g"></div>
          <span class="term-title">identity.py — PYTHON 3.12</span>
        </div>
        <div class="code-block">
<span class="keyword">class</span> ManosakthiThiyagarajan:<br/><br/>
&nbsp;&nbsp;<span class="comment"># ── IDENTITY ─────────────────────────</span><br/>
&nbsp;&nbsp;<span class="key">name</span>      = <span class="string">"Manosakthi Thiyagarajan"</span><br/>
&nbsp;&nbsp;<span class="key">codename</span>  = <span class="string">"MANO-7B"</span><br/>
&nbsp;&nbsp;<span class="key">degree</span>    = <span class="string">"B.E. AI &amp; Data Science — PACET"</span><br/>
&nbsp;&nbsp;<span class="key">gpa</span>       = <span class="string">"8.8 / 10  ·  2022–2025"</span><br/>
&nbsp;&nbsp;<span class="key">location</span>  = <span class="string">"Pollachi, TN  [ Remote OK ]"</span><br/>
&nbsp;&nbsp;<span class="key">email</span>     = <span class="string">"manot6114@gmail.com"</span><br/><br/>
&nbsp;&nbsp;<span class="comment"># ── ACTIVE PROCESSES ─────────────────</span><br/>
&nbsp;&nbsp;<span class="key">current</span>   = <span class="string">"Software Dev @ Mr. Intelligence Inc."</span><br/>
&nbsp;&nbsp;<span class="key">club_role</span> = <span class="string">"Secretary, AI &amp; DS Association"</span><br/><br/>
&nbsp;&nbsp;<span class="comment"># ── FLAGSHIP BUILDS ──────────────────</span><br/>
&nbsp;&nbsp;<span class="key">flagship</span>  = {<br/>
&nbsp;&nbsp;&nbsp;&nbsp;<span class="string">"EmoFormer 7B"</span>: <span class="string">"Emotional SLM ← PyTorch [65%]"</span>,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;<span class="string">"Aura Companion"</span>: <span class="string">"Tamil AI chatbot v5.6"</span>,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;<span class="string">"Tamil Pipeline"</span>: <span class="string">"200-video auto-gen ✅"</span>,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;<span class="string">"Junglans IDE"</span>: <span class="string">"Local-first AI dev env"</span>,<br/>
&nbsp;&nbsp;}<br/><br/>
&nbsp;&nbsp;<span class="key">coffee_consumed</span> = <span class="keyword">float</span>(<span class="string">"inf"</span>)<br/>
&nbsp;&nbsp;<span class="key">bugs_remaining</span>  = <span class="string">0</span>  <span class="comment"># allegedly</span>
        </div>
      </div>

      <!-- Stats card -->
      <div class="card">
        <div class="scan-line"></div>
        <div class="card-title">NEURAL LINK STATUS</div>
        <div class="card-label">// REAL-TIME SYSTEM METRICS</div>
        <div class="ach-row" style="border-bottom:1px solid var(--green-dark)">
          <div class="ach-icon">🎓</div>
          <div class="ach-body">
            <div class="ach-title">B.E. CSE · AI &amp; DATA SCIENCE</div>
            <div class="ach-sub">PACET Pollachi · 2025 Graduate · GPA 8.8/10</div>
          </div>
        </div>
        <div class="ach-row">
          <div class="ach-icon">🏆</div>
          <div class="ach-body">
            <div class="ach-title">IEEE YESIST12 — Finalist</div>
            <div class="ach-sub">Tunisia Section · Sep 2024</div>
          </div>
        </div>
        <div class="ach-row">
          <div class="ach-icon">🥇</div>
          <div class="ach-body">
            <div class="ach-title">IIT Guwahati — Top 20 / 500+</div>
            <div class="ach-sub">Convolve 3.0 · Dec 2024</div>
          </div>
        </div>
        <div class="ach-row">
          <div class="ach-icon">🏅</div>
          <div class="ach-body">
            <div class="ach-title">6 Hackathon Podiums · 10+ Papers</div>
            <div class="ach-sub">IEEE Member · ISTE Member · EDC Executive</div>
          </div>
        </div>
        <div style="margin-top:18px">
          <div class="card-label">// ACTIVE THREADS</div>
          <div class="prog-wrap">
            <div class="prog-label"><span>EmoFormer 7B (PyTorch SLM)</span><span>65%</span></div>
            <div class="prog-track"><div class="prog-fill" data-width="65"></div></div>
          </div>
          <div class="prog-wrap" style="margin-top:10px">
            <div class="prog-label"><span>Tamil Video Pipeline</span><span>100%</span></div>
            <div class="prog-track"><div class="prog-fill" data-width="100"></div></div>
          </div>
          <div class="prog-wrap" style="margin-top:10px">
            <div class="prog-label"><span>MrIntel Ops</span><span>LIVE</span></div>
            <div class="prog-track"><div class="prog-fill" data-width="100"></div></div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <hr class="divider"/>

  <!-- ══ EDUCATION ══ -->
  <div class="section">
    <div class="section-header">> EDUCATION</div>
    <div class="section-title">root@manosakthi:~$ cat education.log</div>
    <div class="card">
      <div class="scan-line"></div>
      <div class="card-title">P.A. COLLEGE OF ENGINEERING AND TECHNOLOGY</div>
      <div class="card-label">// POLLACHI, TAMIL NADU</div>
      <p style="color:var(--green);font-size:14px;margin-bottom:6px;">B.E. Computer Science and Engineering (AI &amp; Data Science)</p>
      <p style="color:var(--text-dim);font-size:12px;margin-bottom:18px;">Jun 2022 — Apr 2025 &nbsp;·&nbsp; <span style="color:var(--green)">GPA 8.8 / 10</span></p>
      <div class="prog-wrap">
        <div class="prog-label"><span>PROGRAMME COMPLETION</span><span>100% · ✅ GRADUATED</span></div>
        <div class="prog-track"><div class="prog-fill" data-width="100"></div></div>
      </div>
      <div class="tags">
        <span class="pill done">SECRETARY — AI &amp; DS ASSOCIATION</span>
        <span class="pill done">IEEE MEMBER</span>
        <span class="pill done">ISTE MEMBER</span>
        <span class="pill done">EDC EXECUTIVE</span>
      </div>
    </div>
  </div>

  <hr class="divider"/>

  <!-- ══ EXPERIENCE ══ -->
  <div class="section">
    <div class="section-header">> WORK EXPERIENCE</div>
    <div class="section-title">root@manosakthi:~$ ps aux | grep internship</div>
    <div class="grid-3">

      <div class="card">
        <div class="scan-line"></div>
        <div class="card-label">APR – MAY 2025</div>
        <div class="card-title">ROBOTICS &amp; AI INTERN</div>
        <p style="color:var(--green-dim);font-size:12px;margin-bottom:14px;">iHub School of Learning, Coimbatore</p>
        <ul>
          <li>Sensor integration for robotic control via Python + ROS</li>
          <li>Object detection &amp; obstacle avoidance with PyTorch</li>
          <li>Edge-ready CV system with OpenCV + custom CNN</li>
        </ul>
        <div class="tags">
          <span class="tag">Python</span><span class="tag">ROS</span><span class="tag">OpenCV</span><span class="tag">PyTorch</span><span class="tag">Edge AI</span>
        </div>
      </div>

      <div class="card">
        <div class="scan-line"></div>
        <div class="card-label">OCT – NOV 2024</div>
        <div class="card-title">ML INTERN</div>
        <p style="color:var(--green-dim);font-size:12px;margin-bottom:14px;">Live Stream Technologies, Coimbatore</p>
        <ul>
          <li>CNN + LSTM pipelines for classification &amp; forecasting</li>
          <li>NLP text analysis via HuggingFace Transformers</li>
          <li>Hyperparameter tuning with scikit-learn + Optuna</li>
        </ul>
        <div class="tags">
          <span class="tag">TensorFlow</span><span class="tag">PyTorch</span><span class="tag">LSTM</span><span class="tag">NLP</span><span class="tag">HuggingFace</span>
        </div>
      </div>

      <div class="card">
        <div class="scan-line"></div>
        <div class="card-label">JUN – JUL 2024</div>
        <div class="card-title">DATA SCIENCE INTERN</div>
        <p style="color:var(--green-dim);font-size:12px;margin-bottom:14px;">Neha Solutions, Pollachi</p>
        <ul>
          <li>ETL data pipelines with Pandas + NumPy</li>
          <li>Interactive dashboards with Matplotlib + Seaborn</li>
          <li>Predictive ML + SQL for business forecasting</li>
        </ul>
        <div class="tags">
          <span class="tag">Python</span><span class="tag">Pandas</span><span class="tag">MySQL</span><span class="tag">scikit-learn</span>
        </div>
      </div>

    </div>
  </div>

  <hr class="divider"/>

  <!-- ══ SKILL MATRIX ══ -->
  <div class="section">
    <div class="section-header">> SKILL MATRIX</div>
    <div class="section-title">root@manosakthi:~$ cat skill_matrix.dat</div>
    <div class="card" id="skill-card">
      <div class="scan-line"></div>
      <div class="card-title">NEURAL COMPETENCY MATRIX · v2025.06</div>
      <div class="card-label">// THROUGHPUT BENCHMARKS</div>
      <br/>
      <div class="skill-row"><span class="skill-name">Python / Flask</span><div class="skill-track"><div class="skill-fill" data-width="95"></div></div><span class="skill-pct">95%</span><span class="skill-tier">🟢 EXPERT</span></div>
      <div class="skill-row"><span class="skill-name">ML / Deep Learning</span><div class="skill-track"><div class="skill-fill" data-width="92"></div></div><span class="skill-pct">92%</span><span class="skill-tier">🟢 EXPERT</span></div>
      <div class="skill-row"><span class="skill-name">Data Analysis</span><div class="skill-track"><div class="skill-fill" data-width="90"></div></div><span class="skill-pct">90%</span><span class="skill-tier">🟢 EXPERT</span></div>
      <div class="skill-row"><span class="skill-name">PyTorch</span><div class="skill-track"><div class="skill-fill" data-width="88"></div></div><span class="skill-pct">88%</span><span class="skill-tier">🟡 ADVANCED</span></div>
      <div class="skill-row"><span class="skill-name">Computer Vision</span><div class="skill-track"><div class="skill-fill" data-width="88"></div></div><span class="skill-pct">88%</span><span class="skill-tier">🟡 ADVANCED</span></div>
      <div class="skill-row"><span class="skill-name">NLP / Transformers</span><div class="skill-track"><div class="skill-fill" data-width="85"></div></div><span class="skill-pct">85%</span><span class="skill-tier">🟡 ADVANCED</span></div>
      <div class="skill-row"><span class="skill-name">LSTM / FinTech</span><div class="skill-track"><div class="skill-fill" data-width="80"></div></div><span class="skill-pct">80%</span><span class="skill-tier">🟡 ADVANCED</span></div>
      <div class="skill-row"><span class="skill-name">React / Frontend</span><div class="skill-track"><div class="skill-fill" data-width="73"></div></div><span class="skill-pct">73%</span><span class="skill-tier">🔵 PROFICIENT</span></div>
      <div class="skill-row"><span class="skill-name">MySQL / MongoDB</span><div class="skill-track"><div class="skill-fill" data-width="78"></div></div><span class="skill-pct">78%</span><span class="skill-tier">🔵 PROFICIENT</span></div>
      <div class="skill-row"><span class="skill-name">ROS / Robotics</span><div class="skill-track"><div class="skill-fill" data-width="68"></div></div><span class="skill-pct">68%</span><span class="skill-tier">🔵 PROFICIENT</span></div>
      <div class="skill-row"><span class="skill-name">Electron / Desktop</span><div class="skill-track"><div class="skill-fill" data-width="65"></div></div><span class="skill-pct">65%</span><span class="skill-tier">🔵 PROFICIENT</span></div>
      <div class="skill-row"><span class="skill-name">AR/VR / Unity</span><div class="skill-track"><div class="skill-fill" data-width="58"></div></div><span class="skill-pct">58%</span><span class="skill-tier">🔶 TRAINING</span></div>
      <div class="skill-row"><span class="skill-name">Cloud / DevOps</span><div class="skill-track"><div class="skill-fill" data-width="55"></div></div><span class="skill-pct">55%</span><span class="skill-tier">🔶 TRAINING</span></div>
    </div>
  </div>

  <hr class="divider"/>

  <!-- ══ PROJECTS ══ -->
  <div class="section">
    <div class="section-header">> FEATURED PROJECTS</div>
    <div class="section-title">root@manosakthi:~$ ls -la projects/ --sort=impact</div>
    <div class="grid-auto">

      <div class="card">
        <div class="scan-line"></div>
        <div class="card-label">EMOTIONAL AI · PYTORCH</div>
        <div class="card-title">⚡ EMOFORMER 7B</div>
        <div style="margin-bottom:12px">
          <span class="pill hot">ACTIVE BUILD</span>
          <span class="pill hot">65% COMPLETE</span>
        </div>
        <ul>
          <li>7B-parameter transformer with emotional state encoding</li>
          <li>Mood-shifting + multi-turn memory architecture</li>
          <li>Latent emotional trajectory modelling</li>
          <li>Built from scratch in PyTorch — no base model</li>
        </ul>
        <div class="tags"><span class="tag">PyTorch</span><span class="tag">Transformers</span><span class="tag">Custom Arch</span><span class="tag">Python</span></div>
      </div>

      <div class="card">
        <div class="scan-line"></div>
        <div class="card-label">TAMIL NLP · GRAPH-RAG</div>
        <div class="card-title">🌸 AURA COMPANION v5.6</div>
        <div style="margin-bottom:12px">
          <span class="pill hot">LIVE</span>
          <span class="pill hot">v5.6</span>
        </div>
        <ul>
          <li>Tamil/Tanglish emotional support chatbot</li>
          <li>Graph-RAG + CAG pipeline over BlenderBot-400M</li>
          <li>FAISS + TF-IDF + SQLite retrieval — Kaggle GPU</li>
          <li>Zero external API dependency</li>
        </ul>
        <div class="tags"><span class="tag">BlenderBot</span><span class="tag">Graph-RAG</span><span class="tag">FAISS</span><span class="tag">SQLite</span><span class="tag">Kaggle</span></div>
      </div>

      <div class="card">
        <div class="scan-line"></div>
        <div class="card-label">AUTOMATION · GITHUB ACTIONS</div>
        <div class="card-title">🎬 TAMIL YT PIPELINE</div>
        <div style="margin-bottom:12px">
          <span class="pill done">✅ SHIPPED</span>
          <span class="pill done">200 VIDEOS</span>
        </div>
        <ul>
          <li>Dynamic LLM scripting via OpenRouter free models</li>
          <li>ta-IN-PallaviNeural Microsoft Neural TTS</li>
          <li>Ken Burns effects + FFmpeg blur-pad Shorts pipeline</li>
          <li>Daily scheduled via GitHub Actions</li>
        </ul>
        <div class="tags"><span class="tag">Python</span><span class="tag">FFmpeg</span><span class="tag">MoviePy</span><span class="tag">OpenRouter</span><span class="tag">GH Actions</span></div>
      </div>

      <div class="card">
        <div class="scan-line"></div>
        <div class="card-label">AI-NATIVE IDE · LOCAL FIRST</div>
        <div class="card-title">💻 JUNGLANS IDE</div>
        <div style="margin-bottom:12px">
          <span class="pill hot">IN PROGRESS</span>
        </div>
        <ul>
          <li>AI-native local-first IDE powered by Ollama</li>
          <li>Multi-agent pipeline architecture</li>
          <li>JunglansNS Tracker VS Code extension (TypeScript)</li>
          <li>Privacy-first competitor to VS Code</li>
        </ul>
        <div class="tags"><span class="tag">Electron</span><span class="tag">React</span><span class="tag">Ollama</span><span class="tag">TypeScript</span><span class="tag">Multi-Agent</span></div>
      </div>

      <div class="card">
        <div class="scan-line"></div>
        <div class="card-label">COMPUTER VISION · MEDICAL AI</div>
        <div class="card-title">👁️ RETINOBLASTOMA DETECTOR</div>
        <div style="margin-bottom:12px">
          <span class="pill done">PUBLISHED</span>
        </div>
        <ul>
          <li>Early-stage retinal cancer detection system</li>
          <li>3-layer preprocessing + EfficientNetV2-M backbone</li>
          <li>Grad-CAM heatmaps for explainability</li>
          <li>Flask web deployment</li>
        </ul>
        <div class="tags"><span class="tag">TensorFlow</span><span class="tag">EfficientNetV2-M</span><span class="tag">Grad-CAM</span><span class="tag">Flask</span></div>
      </div>

      <div class="card">
        <div class="scan-line"></div>
        <div class="card-label">BIOMETRICS · IEEE PAPER</div>
        <div class="card-title">🔐 ANTI-SPOOFING SYSTEM</div>
        <div style="margin-bottom:12px">
          <span class="pill done">IEEE SUBMITTED</span>
          <span class="pill done">FYP</span>
        </div>
        <ul>
          <li>3-stage liveness detection pipeline</li>
          <li>MobileNetV3 → ForensicNet → temporal motion</li>
          <li>Dual-branch architecture for anti-spoofing</li>
          <li>IEEE paper + full thesis submitted</li>
        </ul>
        <div class="tags"><span class="tag">PyTorch</span><span class="tag">CNN</span><span class="tag">OpenCV</span><span class="tag">ForensicNet</span></div>
      </div>

      <div class="card">
        <div class="scan-line"></div>
        <div class="card-label">FINTECH · TIME-SERIES</div>
        <div class="card-title">📈 STOCK PREDICTION LSTM</div>
        <div style="margin-bottom:12px">
          <span class="pill">FINTECH</span>
        </div>
        <ul>
          <li>LSTM + Transformer hybrid model</li>
          <li>FinBERT sentiment + yfinance / Google News RSS</li>
          <li>Kelly criterion position sizing</li>
          <li>Walk-forward backtesting — zero mandatory API keys</li>
        </ul>
        <div class="tags"><span class="tag">LSTM</span><span class="tag">FinBERT</span><span class="tag">yfinance</span><span class="tag">TensorFlow</span><span class="tag">Pandas</span></div>
      </div>

      <div class="card">
        <div class="scan-line"></div>
        <div class="card-label">CYBERSECURITY · SOC / VAPT / GRC</div>
        <div class="card-title">🛡️ AI SECURITY AUDIT TOOL</div>
        <div style="margin-bottom:12px">
          <span class="pill hot">BUILT</span>
        </div>
        <ul>
          <li>React + FastAPI architecture</li>
          <li>Automated SOC / VAPT / GRC analysis</li>
          <li>AI-powered threat modelling pipeline</li>
          <li>Full README + deployment docs</li>
        </ul>
        <div class="tags"><span class="tag">React</span><span class="tag">FastAPI</span><span class="tag">Python</span><span class="tag">Security AI</span></div>
      </div>

    </div>
  </div>

  <hr class="divider"/>

  <!-- ══ ACHIEVEMENTS ══ -->
  <div class="section">
    <div class="section-header">> ACHIEVEMENTS</div>
    <div class="section-title">root@manosakthi:~$ sudo cat /etc/achievements</div>
    <div class="card">
      <div class="scan-line"></div>
      <div class="card-title">COMBAT RECORD</div>
      <div class="card-label">// VERIFIED WINS · RANKED BY IMPACT</div>
      <br/>
      <div class="ach-row">
        <div class="ach-icon">🏆</div>
        <div class="ach-body">
          <div class="ach-title">IEEE YESIST12 — Finalist</div>
          <div class="ach-sub">Tunisia Section · International Competition</div>
        </div>
        <div class="ach-date">SEP 2024</div>
      </div>
      <div class="ach-row">
        <div class="ach-icon">🥇</div>
        <div class="ach-body">
          <div class="ach-title">Convolve 3.0 · IIT Guwahati — Top 20 / 500+</div>
          <div class="ach-sub">National-level Hackathon</div>
        </div>
        <div class="ach-date">DEC 2024</div>
      </div>
      <div class="ach-row">
        <div class="ach-icon">🥈</div>
        <div class="ach-body">
          <div class="ach-title">Code Fusion 2.0 — Top 16 / 500+</div>
          <div class="ach-sub">University Institute of Engineering, Chandigarh</div>
        </div>
        <div class="ach-date">JAN 2025</div>
      </div>
      <div class="ach-row">
        <div class="ach-icon">🏅</div>
        <div class="ach-body">
          <div class="ach-title">Hackfest 2.0 — Finalist</div>
          <div class="ach-sub">CMR College of Engineering</div>
        </div>
        <div class="ach-date">FEB 2025</div>
      </div>
      <div class="ach-row">
        <div class="ach-icon">🏅</div>
        <div class="ach-body">
          <div class="ach-title">H! Hacks 2.0 — Finalist · Anna University</div>
          <div class="ach-sub">Regional Hackathon</div>
        </div>
        <div class="ach-date">FEB 2025</div>
      </div>
      <div class="ach-row">
        <div class="ach-icon">🥇</div>
        <div class="ach-body">
          <div class="ach-title">1st Prize — Paper Presentation</div>
          <div class="ach-sub">KPR Institute of Engineering</div>
        </div>
        <div class="ach-date">NOV 2022</div>
      </div>
    </div>
  </div>

  <hr class="divider"/>

  <!-- ══ LEADERSHIP ══ -->
  <div class="section">
    <div class="section-header">> LEADERSHIP</div>
    <div class="section-title">root@manosakthi:~$ whoami --roles</div>
    <div class="card">
      <div class="scan-line"></div>
      <div class="card-title">COMMAND STRUCTURE</div>
      <div class="card-label">// ORGANIZATIONAL ROLES</div>
      <br/>
      <table class="data-table">
        <thead>
          <tr>
            <th>ROLE</th>
            <th>ORGANIZATION</th>
            <th>DURATION</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="color:var(--green)">Secretary</td>
            <td>Association of Artificial Intelligence and Data Science, PACET</td>
            <td>Jul 2024 – Apr 2025</td>
          </tr>
          <tr>
            <td style="color:var(--green)">Additional Secretary</td>
            <td>Association of Science and Humanities, PACET</td>
            <td>Jul 2022 – May 2023</td>
          </tr>
          <tr>
            <td style="color:var(--green)">Executive Member</td>
            <td>Association of CSE / ISTE / EDC</td>
            <td>2022 – 2024</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>

  <hr class="divider"/>

  <!-- ══ MISSION BOARD ══ -->
  <div class="section">
    <div class="section-header">> MISSION BOARD</div>
    <div class="section-title">root@manosakthi:~$ cat mission_board_2025.cfg</div>
    <div class="grid-2">

      <div class="card">
        <div class="scan-line"></div>
        <div class="card-title">COMPLETED OBJECTIVES</div>
        <div class="card-label">// EXIT CODE 0</div>
        <br/>
        <div class="ach-row"><div class="ach-icon">✅</div><div class="ach-body"><div class="ach-title">B.E. CSE Graduated · GPA 8.8</div></div><div class="ach-date">[EXIT 0]</div></div>
        <div class="ach-row"><div class="ach-icon">✅</div><div class="ach-body"><div class="ach-title">3 Internships Completed</div></div><div class="ach-date">[EXIT 0]</div></div>
        <div class="ach-row"><div class="ach-icon">✅</div><div class="ach-body"><div class="ach-title">IEEE YESIST12 Finalist</div></div><div class="ach-date">[EXIT 0]</div></div>
        <div class="ach-row"><div class="ach-icon">✅</div><div class="ach-body"><div class="ach-title">IIT Guwahati — Top 20</div></div><div class="ach-date">[EXIT 0]</div></div>
        <div class="ach-row"><div class="ach-icon">✅</div><div class="ach-body"><div class="ach-title">Anti-Spoofing FYP + IEEE Paper</div></div><div class="ach-date">[EXIT 0]</div></div>
        <div class="ach-row"><div class="ach-icon">✅</div><div class="ach-body"><div class="ach-title">Tamil Pipeline — 200 Videos</div></div><div class="ach-date">[EXIT 0]</div></div>
      </div>

      <div class="card">
        <div class="scan-line"></div>
        <div class="card-title">QUEUED OBJECTIVES</div>
        <div class="card-label">// PENDING THREADS</div>
        <br/>
        <div class="ach-row"><div class="ach-icon">🔄</div><div class="ach-body"><div class="ach-title">EmoFormer 7B (PyTorch SLM)</div><div class="ach-sub">PID 1337 · 65% done</div></div><div class="ach-date">IN PROGRESS</div></div>
        <div class="ach-row"><div class="ach-icon">🔜</div><div class="ach-body"><div class="ach-title">Deploy 3 AI Projects to Production</div></div><div class="ach-date">Q2 2025</div></div>
        <div class="ach-row"><div class="ach-icon">🔜</div><div class="ach-body"><div class="ach-title">AWS / GCP Cloud Certification</div></div><div class="ach-date">Q3 2025</div></div>
        <div class="ach-row"><div class="ach-icon">🔜</div><div class="ach-body"><div class="ach-title">Publish EmoAI Research Paper</div></div><div class="ach-date">Q3 2025</div></div>
        <div class="ach-row"><div class="ach-icon">🔜</div><div class="ach-body"><div class="ach-title">Open-Source Contributions ×3</div></div><div class="ach-date">Q4 2025</div></div>
        <div class="ach-row"><div class="ach-icon">🟢</div><div class="ach-body"><div class="ach-title">Full-Time ML / AI / Research Role</div></div><div class="ach-date" style="color:var(--green)">ACCEPTING</div></div>
      </div>

    </div>
  </div>

  <hr class="divider"/>

  <!-- ══ CONNECT ══ -->
  <div class="section">
    <div class="section-header">> CONNECT</div>
    <div class="section-title">root@manosakthi:~$ nc -l 9001 # open for collaboration</div>
    <div class="card">
      <div class="scan-line"></div>
      <div class="card-title">ACCEPTING CONNECTIONS ON</div>
      <div class="card-label">// OPEN COLLABORATION PORTS</div>
      <br/>
      <div class="grid-2" style="gap:10px;margin-bottom:24px;">
        <div><span style="color:var(--green2)">▸</span> AI / ML / Deep Learning Research</div>
        <div><span style="color:var(--green2)">▸</span> Small Language Models &amp; Emotional AI</div>
        <div><span style="color:var(--green2)">▸</span> FinTech, LSTM &amp; Stock Prediction</div>
        <div><span style="color:var(--green2)">▸</span> Robotics, ROS &amp; Computer Vision</div>
        <div><span style="color:var(--green2)">▸</span> Python APIs &amp; Full-Stack Web Apps</div>
        <div><span style="color:var(--green2)">▸</span> Research Papers &amp; IEEE Publications</div>
      </div>
      <div class="hero-links" style="justify-content:flex-start;flex-wrap:wrap;">
        <a class="link-btn" href="https://www.linkedin.com/in/manosakthi-thiyagarajan-5141a51b4" target="_blank">⬡ LINKEDIN</a>
        <a class="link-btn" href="https://manosakthi3112.github.io" target="_blank">⬡ PORTFOLIO</a>
        <a class="link-btn" href="mailto:manot6114@gmail.com">⬡ EMAIL</a>
        <a class="link-btn" href="https://github.com/manosakthi3112" target="_blank">⬡ GITHUB</a>
      </div>
    </div>
  </div>

  <!-- ══ FOOTER ══ -->
  <div class="footer">
    <p>[ SESSION TERMINATED ] &nbsp;·&nbsp; MANOSAKTHI THIYAGARAJAN &nbsp;·&nbsp; AI ENGINEER &nbsp;·&nbsp; 2025</p>
  </div>

</div><!-- /wrapper -->

<script>
/* ══ MATRIX RAIN ══ */
(function(){
  const c = document.getElementById('matrix-canvas');
  const ctx = c.getContext('2d');
  function resize(){ c.width = window.innerWidth; c.height = window.innerHeight; }
  resize();
  window.addEventListener('resize', resize);
  const chars = 'アイウエオカキクケコサシスセソタチツテトナニヌネノ01アイウエオ10ABCDEF<>[]{}|';
  const cols = Math.floor(window.innerWidth / 16);
  const drops = Array(cols).fill(1);
  setInterval(() => {
    ctx.fillStyle = 'rgba(0,0,0,0.05)';
    ctx.fillRect(0,0,c.width,c.height);
    ctx.fillStyle = '#00ff41';
    ctx.font = '14px Share Tech Mono';
    drops.forEach((y,i)=>{
      const ch = chars[Math.floor(Math.random()*chars.length)];
      ctx.fillText(ch, i*16, y*16);
      if(y*16 > c.height && Math.random()>0.975) drops[i]=0;
      drops[i]++;
    });
  }, 45);
})();

/* ══ SKILL BAR ANIMATION ON SCROLL ══ */
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if(entry.isIntersecting){
      entry.target.querySelectorAll('.skill-fill, .prog-fill').forEach(bar => {
        const w = bar.dataset.width;
        setTimeout(()=>{ bar.style.width = w + '%'; }, 100);
      });
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.2 });

document.querySelectorAll('.card, .section').forEach(el => observer.observe(el));

/* ══ CARD SCAN LINE on hover ══ */
document.querySelectorAll('.card').forEach(card => {
  card.addEventListener('mouseenter', () => {
    const sl = card.querySelector('.scan-line');
    if(sl){ sl.style.animation='none'; sl.offsetHeight; sl.style.animation=''; }
  });
});
</script>
</body>
</html>
