html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>PhishEye &mdash; Cyber Threat Intelligence Platform</title>
<style>
:root{
--g:#00ff88;--r:#ff2255;--b:#0af;--p:#a855f7;
--bg:#03050d;--bg2:#070b18;--bg3:#0a1020;--bg4:#0d1530;
--border:#112244;--border2:#1a3060;
--text:#b0c4e0;--dim:#3a5570;--bright:#e0eeff;
}
*{margin:0;padding:0;box-sizing:border-box;}
html{scroll-behavior:smooth;}
body{font-family:'Segoe UI',system-ui,sans-serif;background:var(--bg);color:var(--text);min-height:100vh;overflow-x:hidden;}

/* ANIMATED BG */
#bg-canvas{position:fixed;top:0;left:0;width:100%;height:100%;z-index:0;opacity:0.4;}
.grid-overlay{position:fixed;top:0;left:0;width:100%;height:100%;z-index:0;
background-image:linear-gradient(rgba(0,170,255,0.03) 1px,transparent 1px),linear-gradient(90deg,rgba(0,170,255,0.03) 1px,transparent 1px);
background-size:40px 40px;pointer-events:none;}

/* NAV */
nav{position:sticky;top:0;z-index:1000;background:rgba(3,5,13,0.85);backdrop-filter:blur(20px);
border-bottom:1px solid var(--border);padding:0 40px;display:flex;align-items:center;height:60px;}
.nav-logo{display:flex;align-items:center;gap:12px;margin-right:48px;}
.nav-logo svg{filter:drop-shadow(0 0 8px rgba(0,255,136,0.5));}
.nav-brand{font-size:18px;font-weight:800;letter-spacing:2px;color:var(--g);text-shadow:0 0 20px rgba(0,255,136,0.3);}
.nav-version{font-size:9px;color:var(--dim);letter-spacing:2px;margin-top:1px;}
.nav-links{display:flex;gap:4px;flex:1;}
.nav-link{color:var(--dim);text-decoration:none;font-size:12px;letter-spacing:1px;padding:6px 14px;border-radius:4px;transition:all 0.2s;border:1px solid transparent;}
.nav-link:hover{color:var(--bright);background:rgba(255,255,255,0.03);border-color:var(--border);}
.nav-right{display:flex;align-items:center;gap:12px;margin-left:auto;}
.status-pill{display:flex;align-items:center;gap:6px;background:rgba(0,255,136,0.05);border:1px solid rgba(0,255,136,0.15);padding:5px 12px;border-radius:4px;}
.status-dot{width:6px;height:6px;border-radius:50%;background:var(--g);box-shadow:0 0 6px var(--g);animation:pulse 2s infinite;}
.status-text{font-size:11px;color:var(--g);letter-spacing:1px;font-weight:600;}
.threat-pill{display:flex;align-items:center;gap:6px;background:rgba(255,34,85,0.08);border:1px solid rgba(255,34,85,0.2);padding:5px 12px;border-radius:4px;}
.threat-dot{width:6px;height:6px;border-radius:50%;background:var(--r);animation:pulse 1s infinite;}
.threat-text{font-size:11px;color:var(--r);letter-spacing:1px;font-weight:600;}
@keyframes pulse{0%,100%{opacity:1;transform:scale(1);}50%{opacity:0.5;transform:scale(0.8);}}

/* HERO */
.hero{position:relative;z-index:1;text-align:center;padding:100px 20px 70px;}
.hero-eyebrow{display:inline-flex;align-items:center;gap:8px;background:rgba(0,170,255,0.05);border:1px solid rgba(0,170,255,0.15);padding:6px 16px;border-radius:2px;margin-bottom:32px;}
.hero-eyebrow span{font-size:10px;letter-spacing:3px;color:var(--b);text-transform:uppercase;}
.hero-eye-icon{width:8px;height:8px;border-radius:50%;background:var(--b);box-shadow:0 0 8px var(--b);}
.hero-title{font-size:72px;font-weight:900;line-height:1;letter-spacing:-2px;margin-bottom:16px;}
.hero-title .line1{color:var(--bright);display:block;}
.hero-title .line2{background:linear-gradient(135deg,var(--g),var(--b));-webkit-background-clip:text;-webkit-text-fill-color:transparent;display:block;}
.hero-sub{font-size:14px;color:var(--dim);letter-spacing:2px;max-width:480px;margin:0 auto 16px;line-height:1.8;}
.hero-stats{display:flex;justify-content:center;gap:32px;margin-top:40px;}
.hero-stat{text-align:center;}
.hero-stat-num{font-size:28px;font-weight:800;color:var(--g);}
.hero-stat-label{font-size:10px;color:var(--dim);letter-spacing:2px;margin-top:2px;}

/* SCANNER */
.scanner-section{position:relative;z-index:1;max-width:800px;margin:0 auto;padding:0 20px 60px;}
.scanner-card{background:rgba(7,11,24,0.8);border:1px solid var(--border2);border-radius:12px;overflow:hidden;backdrop-filter:blur(20px);box-shadow:0 0 60px rgba(0,170,255,0.05),0 0 120px rgba(0,0,0,0.5);}
.scanner-header{background:linear-gradient(135deg,rgba(0,255,136,0.03),rgba(0,170,255,0.03));border-bottom:1px solid var(--border);padding:16px 24px;display:flex;align-items:center;justify-content:space-between;}
.scanner-title{font-size:11px;letter-spacing:3px;color:var(--dim);text-transform:uppercase;}
.scanner-badge{font-size:10px;color:var(--g);background:rgba(0,255,136,0.08);border:1px solid rgba(0,255,136,0.15);padding:3px 10px;border-radius:2px;letter-spacing:2px;}
.scanner-body{padding:28px;}
.input-container{display:flex;gap:0;border:1px solid var(--border2);border-radius:8px;overflow:hidden;transition:border-color 0.3s;background:rgba(0,0,0,0.3);}
.input-container:focus-within{border-color:rgba(0,255,136,0.4);box-shadow:0 0 0 1px rgba(0,255,136,0.1),0 0 20px rgba(0,255,136,0.05);}
.input-prefix{display:flex;align-items:center;padding:0 18px;border-right:1px solid var(--border);background:rgba(0,255,136,0.03);}
.input-prefix span{font-size:12px;color:var(--g);letter-spacing:1px;white-space:nowrap;font-weight:600;}
.url-input{flex:1;background:transparent;border:none;outline:none;color:var(--bright);font-size:15px;padding:16px 18px;font-family:inherit;}
.url-input::placeholder{color:var(--dim);}
.scan-btn{background:linear-gradient(135deg,var(--g),#00cc66);color:#03050d;border:none;padding:0 32px;font-size:12px;font-weight:800;letter-spacing:3px;cursor:pointer;transition:all 0.2s;text-transform:uppercase;white-space:nowrap;}
.scan-btn:hover{filter:brightness(1.1);box-shadow:0 0 20px rgba(0,255,136,0.3);}
.scan-btn:disabled{opacity:0.4;cursor:not-allowed;filter:none;}
.quick-tests{display:flex;align-items:center;gap:8px;margin-top:14px;flex-wrap:wrap;}
.qt-label{font-size:10px;color:var(--dim);letter-spacing:2px;margin-right:4px;}
.qt-chip{font-size:10px;color:var(--b);border:1px solid rgba(0,170,255,0.15);background:rgba(0,170,255,0.04);padding:4px 12px;border-radius:2px;cursor:pointer;transition:all 0.2s;letter-spacing:0.5px;}
.qt-chip:hover{border-color:var(--b);background:rgba(0,170,255,0.1);color:var(--bright);}
.qt-chip.danger{color:#ff8855;border-color:rgba(255,136,85,0.2);background:rgba(255,136,85,0.04);}
.qt-chip.danger:hover{border-color:#ff8855;background:rgba(255,136,85,0.1);}

/* SCANNING ANIMATION */
.scan-progress{height:2px;background:var(--border);margin-top:16px;border-radius:1px;overflow:hidden;display:none;}
.scan-progress-bar{height:100%;width:0;background:linear-gradient(90deg,transparent,var(--g),transparent);animation:scanAnim 1.5s infinite;}
@keyframes scanAnim{0%{transform:translateX(-100%);width:60%;}100%{transform:translateX(200%);width:60%;}}

/* RESULT */
.result-section{position:relative;z-index:1;max-width:800px;margin:0 auto 48px;padding:0 20px;display:none;}
.result-card{border-radius:12px;overflow:hidden;border:1px solid var(--border);backdrop-filter:blur(20px);}
.result-card.safe{border-color:rgba(0,255,136,0.25);background:linear-gradient(135deg,rgba(0,20,15,0.9),rgba(0,30,20,0.9));}
.result-card.phishing{border-color:rgba(255,34,85,0.25);background:linear-gradient(135deg,rgba(20,0,10,0.9),rgba(30,0,15,0.9));}

/* RESULT HEADER */
.result-header{padding:24px 28px;border-bottom:1px solid rgba(255,255,255,0.05);display:flex;align-items:center;gap:20px;}
.result-icon-wrap{width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:28px;flex-shrink:0;}
.result-card.safe .result-icon-wrap{background:rgba(0,255,136,0.1);border:1px solid rgba(0,255,136,0.2);}
.result-card.phishing .result-icon-wrap{background:rgba(255,34,85,0.1);border:1px solid rgba(255,34,85,0.2);}
.result-verdict{font-size:28px;font-weight:900;letter-spacing:2px;margin-bottom:4px;}
.result-card.safe .result-verdict{color:var(--g);text-shadow:0 0 20px rgba(0,255,136,0.3);}
.result-card.phishing .result-verdict{color:var(--r);text-shadow:0 0 20px rgba(255,34,85,0.3);}
.result-sublabel{font-size:12px;color:var(--dim);letter-spacing:1px;}
.result-url-badge{margin-left:auto;background:rgba(255,255,255,0.03);border:1px solid var(--border);border-radius:6px;padding:8px 14px;max-width:300px;}
.result-url-text{font-size:11px;color:var(--dim);word-break:break-all;line-height:1.5;}

/* METRICS */
.result-body{padding:24px 28px;}
.metrics-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:24px;}
.metric-card{background:rgba(255,255,255,0.02);border:1px solid var(--border);border-radius:8px;padding:16px;text-align:center;position:relative;overflow:hidden;}
.metric-card::before{content:'';position:absolute;top:0;left:0;right:0;height:2px;}
.result-card.safe .metric-card::before{background:linear-gradient(90deg,transparent,var(--g),transparent);}
.result-card.phishing .metric-card::before{background:linear-gradient(90deg,transparent,var(--r),transparent);}
.metric-value{font-size:22px;font-weight:800;margin-bottom:4px;}
.metric-label{font-size:9px;color:var(--dim);letter-spacing:2px;text-transform:uppercase;}
.result-card.safe .metric-value{color:var(--g);}
.result-card.phishing .metric-value{color:var(--r);}

/* RISK GAUGE */
.gauge-section{margin-bottom:24px;}
.gauge-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;}
.gauge-title{font-size:11px;color:var(--dim);letter-spacing:2px;text-transform:uppercase;}
.gauge-value{font-size:13px;font-weight:700;}
.result-card.safe .gauge-value{color:var(--g);}
.result-card.phishing .gauge-value{color:var(--r);}
.gauge-track{background:rgba(255,255,255,0.04);border:1px solid var(--border);border-radius:99px;height:12px;overflow:hidden;position:relative;}
.gauge-fill{height:100%;border-radius:99px;transition:width 1.2s cubic-bezier(0.4,0,0.2,1);position:relative;}
.gauge-fill::after{content:'';position:absolute;right:0;top:50%;transform:translateY(-50%);width:4px;height:18px;border-radius:2px;}
.result-card.safe .gauge-fill{background:linear-gradient(90deg,#003322,#006644,var(--g));box-shadow:0 0 12px rgba(0,255,136,0.4);}
.result-card.safe .gauge-fill::after{background:var(--g);box-shadow:0 0 8px var(--g);}
.result-card.phishing .gauge-fill{background:linear-gradient(90deg,#330011,#660022,var(--r));box-shadow:0 0 12px rgba(255,34,85,0.4);}
.result-card.phishing .gauge-fill::after{background:var(--r);box-shadow:0 0 8px var(--r);}
.gauge-marks{display:flex;justify-content:space-between;margin-top:4px;}
.gauge-mark{font-size:9px;color:var(--dim);letter-spacing:1px;}

/* FEATURE ANALYSIS */
.analysis-section{background:rgba(0,0,0,0.2);border:1px solid var(--border);border-radius:8px;padding:16px;}
.analysis-header{display:flex;align-items:center;gap:8px;margin-bottom:14px;padding-bottom:12px;border-bottom:1px solid var(--border);}
.analysis-title{font-size:10px;letter-spacing:3px;color:var(--dim);text-transform:uppercase;}
.analysis-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;}
.analysis-item{display:flex;align-items:center;justify-content:space-between;padding:10px 14px;background:rgba(255,255,255,0.02);border:1px solid var(--border);border-radius:6px;}
.analysis-name{font-size:11px;color:var(--dim);letter-spacing:0.5px;}
.analysis-val{font-size:11px;font-weight:700;letter-spacing:1px;}
.analysis-val.ok{color:var(--g);}
.analysis-val.bad{color:var(--r);}
.analysis-val.warn{color:#ffaa00;}
.analysis-val.neutral{color:var(--dim);}

/* DASHBOARD */
.section{position:relative;z-index:1;max-width:800px;margin:0 auto 48px;padding:0 20px;}
.section-header{display:flex;align-items:center;gap:16px;margin-bottom:6px;}
.section-tag{font-size:10px;letter-spacing:3px;color:var(--b);text-transform:uppercase;font-weight:600;}
.section-line{flex:1;height:1px;background:linear-gradient(90deg,var(--border2),transparent);}
.section-sub{font-size:11px;color:var(--dim);letter-spacing:1px;margin-bottom:20px;}

/* STAT CARDS */
.dash-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;}
.dash-card{background:rgba(7,11,24,0.8);border:1px solid var(--border);border-radius:10px;padding:24px;text-align:center;position:relative;overflow:hidden;backdrop-filter:blur(10px);}
.dash-card::after{content:'';position:absolute;bottom:0;left:0;right:0;height:80px;opacity:0.03;}
.dash-card.tc::after{background:var(--b);}
.dash-card.tp::after{background:var(--r);}
.dash-card.ts::after{background:var(--g);}
.dash-card-accent{position:absolute;top:0;left:0;right:0;height:3px;border-radius:10px 10px 0 0;}
.tc .dash-card-accent{background:linear-gradient(90deg,transparent,var(--b),transparent);}
.tp .dash-card-accent{background:linear-gradient(90deg,transparent,var(--r),transparent);}
.ts .dash-card-accent{background:linear-gradient(90deg,transparent,var(--g),transparent);}
.dash-num{font-size:48px;font-weight:900;margin-bottom:6px;line-height:1;}
.tc .dash-num{color:var(--b);text-shadow:0 0 20px rgba(0,170,255,0.3);}
.tp .dash-num{color:var(--r);text-shadow:0 0 20px rgba(255,34,85,0.3);}
.ts .dash-num{color:var(--g);text-shadow:0 0 20px rgba(0,255,136,0.3);}
.dash-label{font-size:10px;color:var(--dim);letter-spacing:3px;text-transform:uppercase;}

/* HISTORY */
.history-card{background:rgba(7,11,24,0.8);border:1px solid var(--border);border-radius:10px;overflow:hidden;backdrop-filter:blur(10px);}
.history-table-header{display:grid;grid-template-columns:80px 1fr 80px 70px;gap:12px;padding:10px 18px;background:rgba(255,255,255,0.02);border-bottom:1px solid var(--border);font-size:9px;color:var(--dim);letter-spacing:2px;text-transform:uppercase;}
.h-row{display:grid;grid-template-columns:80px 1fr 80px 70px;gap:12px;padding:12px 18px;border-bottom:1px solid var(--border);cursor:pointer;transition:background 0.15s;align-items:center;}
.h-row:hover{background:rgba(255,255,255,0.02);}
.h-row:last-child{border-bottom:none;}
.h-badge{font-size:9px;font-weight:700;padding:3px 8px;border-radius:3px;letter-spacing:1px;text-align:center;}
.h-row.safe .h-badge{background:rgba(0,255,136,0.08);color:var(--g);border:1px solid rgba(0,255,136,0.15);}
.h-row.phishing .h-badge{background:rgba(255,34,85,0.08);color:var(--r);border:1px solid rgba(255,34,85,0.15);}
.h-url{font-size:11px;color:var(--dim);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.h-conf{font-size:12px;font-weight:600;text-align:right;}
.h-row.safe .h-conf{color:var(--g);}
.h-row.phishing .h-conf{color:var(--r);}
.h-time{font-size:10px;color:var(--border2);text-align:right;}
.no-history{padding:40px;text-align:center;font-size:12px;color:var(--dim);letter-spacing:2px;}

/* RISK LEVELS */
.risk-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;}
.risk-card{background:rgba(7,11,24,0.8);border-radius:10px;padding:24px;border:1px solid;backdrop-filter:blur(10px);position:relative;overflow:hidden;}
.risk-card::before{content:'';position:absolute;top:0;left:0;bottom:0;width:3px;}
.risk-card.low{border-color:rgba(0,255,136,0.15);}
.risk-card.low::before{background:var(--g);}
.risk-card.med{border-color:rgba(255,170,0,0.15);}
.risk-card.med::before{background:#ffaa00;}
.risk-card.high{border-color:rgba(255,34,85,0.15);}
.risk-card.high::before{background:var(--r);}
.risk-icon{font-size:24px;margin-bottom:12px;}
.risk-title{font-size:13px;font-weight:700;letter-spacing:2px;margin-bottom:6px;}
.risk-card.low .risk-title{color:var(--g);}
.risk-card.med .risk-title{color:#ffaa00;}
.risk-card.high .risk-title{color:var(--r);}
.risk-range{font-size:10px;color:var(--dim);letter-spacing:1px;margin-bottom:12px;padding-bottom:12px;border-bottom:1px solid var(--border);}
.risk-desc{font-size:12px;color:var(--dim);line-height:1.7;}
.risk-meter{margin-top:14px;background:rgba(255,255,255,0.04);border-radius:99px;height:4px;overflow:hidden;}
.risk-meter-fill{height:100%;border-radius:99px;}
.risk-card.low .risk-meter-fill{width:30%;background:var(--g);}
.risk-card.med .risk-meter-fill{width:65%;background:#ffaa00;}
.risk-card.high .risk-meter-fill{width:95%;background:var(--r);}

/* TIPS */
.tips-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;}
.tip-card{background:rgba(7,11,24,0.8);border:1px solid var(--border);border-radius:10px;padding:22px;backdrop-filter:blur(10px);transition:border-color 0.2s;}
.tip-card:hover{border-color:var(--border2);}
.tip-header{display:flex;align-items:center;gap:12px;margin-bottom:12px;}
.tip-icon-wrap{width:36px;height:36px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:18px;background:rgba(0,170,255,0.08);border:1px solid rgba(0,170,255,0.15);flex-shrink:0;}
.tip-num{font-size:9px;color:var(--b);letter-spacing:3px;text-transform:uppercase;}
.tip-title{font-size:13px;font-weight:700;color:var(--bright);}
.tip-text{font-size:12px;color:var(--dim);line-height:1.7;}

/* BATCH */
.batch-card{background:rgba(7,11,24,0.8);border:1px solid var(--border);border-radius:10px;overflow:hidden;backdrop-filter:blur(10px);}
.batch-header{padding:14px 20px;background:rgba(255,255,255,0.02);border-bottom:1px solid var(--border);display:flex;align-items:center;justify-content:space-between;}
.batch-title{font-size:10px;letter-spacing:3px;color:var(--dim);text-transform:uppercase;}
.batch-textarea{width:100%;background:transparent;border:none;color:var(--g);font-size:13px;padding:18px 20px;resize:vertical;min-height:100px;outline:none;font-family:'Courier New',monospace;border-bottom:1px solid var(--border);}
.batch-textarea::placeholder{color:rgba(0,170,255,0.15);font-family:inherit;}
.batch-footer{padding:12px 20px;display:flex;justify-content:flex-end;gap:10px;}
.batch-run{background:rgba(0,255,136,0.08);border:1px solid rgba(0,255,136,0.2);color:var(--g);padding:8px 24px;font-size:11px;letter-spacing:2px;cursor:pointer;border-radius:4px;font-weight:600;transition:all 0.2s;text-transform:uppercase;}
.batch-run:hover{background:rgba(0,255,136,0.15);border-color:var(--g);}
.batch-result-row{display:flex;align-items:center;gap:12px;padding:11px 20px;border-bottom:1px solid var(--border);font-size:12px;}
.batch-result-row:last-child{border-bottom:none;}

footer{position:relative;z-index:1;text-align:center;padding:40px 20px;color:var(--dim);font-size:11px;letter-spacing:2px;border-top:1px solid var(--border);margin-top:40px;}
footer b{color:var(--g);}
footer .footer-links{display:flex;justify-content:center;gap:24px;margin-bottom:12px;}
footer .footer-links a{color:var(--dim);text-decoration:none;font-size:11px;letter-spacing:1px;transition:color 0.2s;}
footer .footer-links a:hover{color:var(--bright);}
</style>
</head>
<body>
<canvas id="bg-canvas"></canvas>
<div class="grid-overlay"></div>

<nav>
  <div class="nav-logo">
    <svg width="32" height="32" viewBox="0 0 32 32">
      <circle cx="16" cy="16" r="15" fill="none" stroke="#00ff88" stroke-width="1" opacity="0.3"/>
      <ellipse cx="16" cy="16" rx="15" ry="7" fill="none" stroke="#00ff88" stroke-width="1" opacity="0.2"/>
      <circle cx="16" cy="16" r="7" fill="none" stroke="#00ff88" stroke-width="1.5" opacity="0.7"/>
      <circle cx="16" cy="16" r="3.5" fill="#00ff88" opacity="0.9"/>
      <circle cx="17.5" cy="14.5" r="1.2" fill="white" opacity="0.7"/>
    </svg>
    <div>
      <div class="nav-brand">PHISHEYE</div>
      <div class="nav-version">THREAT INTELLIGENCE v2.0</div>
    </div>
  </div>
  <div class="nav-links">
    <a href="#scanner" class="nav-link">Scanner</a>
    <a href="#stats" class="nav-link">Statistics</a>
    <a href="#history" class="nav-link">History</a>
    <a href="#risk" class="nav-link">Risk Levels</a>
    <a href="#tips" class="nav-link">Intelligence</a>
    <a href="#batch" class="nav-link">Batch Scan</a>
  </div>
  <div class="nav-right">
    <div class="status-pill">
      <div class="status-dot"></div>
      <span class="status-text">ONLINE</span>
    </div>
    <div class="threat-pill">
      <div class="threat-dot"></div>
      <span class="threat-text">THREATS: <span id="navT">0</span></span>
    </div>
  </div>
</nav>

<div class="hero" id="scanner">
  <div class="hero-eyebrow">
    <div class="hero-eye-icon"></div>
    <span>AI-Powered Phishing Detection Engine</span>
  </div>
  <h1 class="hero-title">
    <span class="line1">DETECT THREATS</span>
    <span class="line2">BEFORE THEY STRIKE</span>
  </h1>
  <p class="hero-sub">Machine learning model trained on 50,000+ URLs. Real-time phishing detection with 95% accuracy.</p>
  <div class="hero-stats">
    <div class="hero-stat"><div class="hero-stat-num">50K+</div><div class="hero-stat-label">Training URLs</div></div>
    <div class="hero-stat"><div class="hero-stat-num" style="color:var(--b)">95%</div><div class="hero-stat-label">Accuracy</div></div>
    <div class="hero-stat"><div class="hero-stat-num" style="color:var(--p)">24</div><div class="hero-stat-label">ML Features</div></div>
    <div class="hero-stat"><div class="hero-stat-num" style="color:#ffaa00">&lt;1s</div><div class="hero-stat-label">Scan Time</div></div>
  </div>
</div>

<div class="scanner-section">
  <div class="scanner-card">
    <div class="scanner-header">
      <span class="scanner-title">// URL Threat Scanner</span>
      <span class="scanner-badge">XGBoost Model Active</span>
    </div>
    <div class="scanner-body">
      <div class="input-container">
        <div class="input-prefix"><span>TARGET ://</span></div>
        <input class="url-input" type="text" id="urlInput" placeholder="Enter any URL to analyze for threats...">
        <button class="scan-btn" id="scanBtn">SCAN</button>
      </div>
      <div class="scan-progress" id="scanProgress">
        <div class="scan-progress-bar"></div>
      </div>
      <div class="quick-tests">
        <span class="qt-label">Quick test:</span>
        <span class="qt-chip" id="c1">google.com</span>
        <span class="qt-chip" id="c2">github.com</span>
        <span class="qt-chip danger" id="c3">fake-paypal.tk</span>
        <span class="qt-chip danger" id="c4">192.168.1.1/banking</span>
      </div>
    </div>
  </div>
</div>

<div class="result-section" id="resultSection">
  <div class="result-card" id="resultCard">
    <div class="result-header">
      <div class="result-icon-wrap" id="resultIcon">🔍</div>
      <div>
        <div class="result-verdict" id="resultVerdict">ANALYZING</div>
        <div class="result-sublabel" id="resultSublabel">Processing threat analysis...</div>
      </div>
      <div class="result-url-badge">
        <div class="result-url-text" id="resultUrl"></div>
      </div>
    </div>
    <div class="result-body">
      <div class="metrics-grid" id="metricsGrid"></div>
      <div class="gauge-section">
        <div class="gauge-header">
          <span class="gauge-title">Threat Probability</span>
          <span class="gauge-value" id="gaugeVal">0%</span>
        </div>
        <div class="gauge-track">
          <div class="gauge-fill" id="gaugeFill" style="width:0%"></div>
        </div>
        <div class="gauge-marks">
          <span class="gauge-mark">0% SAFE</span>
          <span class="gauge-mark">50% MEDIUM</span>
          <span class="gauge-mark">100% CRITICAL</span>
        </div>
      </div>
      <div class="analysis-section">
        <div class="analysis-header">
          <span class="analysis-title">Feature Analysis — Signals Detected by ML Model</span>
        </div>
        <div class="analysis-grid" id="analysisGrid"></div>
      </div>
    </div>
  </div>
</div>

<div class="section" id="stats">
  <div class="section-header"><span class="section-tag">Session Statistics</span><div class="section-line"></div></div>
  <div class="section-sub">Real-time metrics for your current scanning session</div>
  <div class="dash-grid">
    <div class="dash-card tc"><div class="dash-card-accent"></div><div class="dash-num" id="statTotal">0</div><div class="dash-label">URLs Scanned</div></div>
    <div class="dash-card tp"><div class="dash-card-accent"></div><div class="dash-num" id="statPhish">0</div><div class="dash-label">Threats Detected</div></div>
    <div class="dash-card ts"><div class="dash-card-accent"></div><div class="dash-num" id="statSafe">0</div><div class="dash-label">Clean URLs</div></div>
  </div>
</div>

<div class="section" id="history">
  <div class="section-header"><span class="section-tag">Scan History</span><div class="section-line"></div></div>
  <div class="section-sub">All URLs scanned this session — click any row to re-scan</div>
  <div class="history-card">
    <div class="history-table-header">
      <span>Verdict</span><span>Target URL</span><span>Confidence</span><span>Time</span>
    </div>
    <div id="historyList"><div class="no-history">No targets scanned yet. Use the scanner above to begin.</div></div>
  </div>
</div>

<div class="section" id="batch">
  <div class="section-header"><span class="section-tag">Batch Scanner</span><div class="section-line"></div></div>
  <div class="section-sub">Scan multiple URLs simultaneously — one per line</div>
  <div class="batch-card">
    <div class="batch-header">
      <span class="batch-title">Multi-Target Scan Module</span>
    </div>
    <textarea class="batch-textarea" id="batchInput" placeholder="https://www.google.com&#10;http://login.verify.tk/paypal&#10;https://www.github.com"></textarea>
    <div class="batch-footer">
      <button class="batch-run" id="batchBtn">Run Batch Scan</button>
    </div>
  </div>
  <div id="batchResults" style="margin-top:12px;background:rgba(7,11,24,0.8);border:1px solid var(--border);border-radius:10px;overflow:hidden;"></div>
</div>

<div class="section" id="risk">
  <div class="section-header"><span class="section-tag">Threat Classification</span><div class="section-line"></div></div>
  <div class="section-sub">How PhishEye classifies and scores threat levels</div>
  <div class="risk-grid">
    <div class="risk-card low">
      <div class="risk-icon">🟢</div>
      <div class="risk-title">LOW RISK</div>
      <div class="risk-range">Confidence Score: 0% — 49%</div>
      <div class="risk-desc">No significant phishing signals detected. The domain is established, HTTPS encryption is active, and URL patterns appear normal. Safe to proceed with caution.</div>
      <div class="risk-meter"><div class="risk-meter-fill"></div></div>
    </div>
    <div class="risk-card med">
      <div class="risk-icon">🟡</div>
      <div class="risk-title">MEDIUM RISK</div>
      <div class="risk-range">Confidence Score: 50% — 79%</div>
      <div class="risk-desc">Suspicious patterns detected. Some phishing indicators present. Verify the root domain carefully and never enter credentials without thorough verification.</div>
      <div class="risk-meter"><div class="risk-meter-fill"></div></div>
    </div>
    <div class="risk-card high">
      <div class="risk-icon">🔴</div>
      <div class="risk-title">HIGH RISK</div>
      <div class="risk-range">Confidence Score: 80% — 100%</div>
      <div class="risk-desc">Strong phishing indicators detected. This URL is highly likely a malicious site designed to steal credentials. Do NOT visit. Report to your security team immediately.</div>
      <div class="risk-meter"><div class="risk-meter-fill"></div></div>
    </div>
  </div>
</div>

<div class="section" id="tips">
  <div class="section-header"><span class="section-tag">Threat Intelligence</span><div class="section-line"></div></div>
  <div class="section-sub">Key signals PhishEye's ML model uses to detect phishing attacks</div>
  <div class="tips-grid">
    <div class="tip-card">
      <div class="tip-header">
        <div class="tip-icon-wrap">🔒</div>
        <div><div class="tip-num">Signal 01</div><div class="tip-title">HTTPS Protocol Check</div></div>
      </div>
      <div class="tip-text">All legitimate sites encrypt traffic with HTTPS. HTTP-only URLs — especially for login or banking pages — indicate potential data interception risk and are a major phishing signal.</div>
    </div>
    <div class="tip-card">
      <div class="tip-header">
        <div class="tip-icon-wrap">🌐</div>
        <div><div class="tip-num">Signal 02</div><div class="tip-title">Domain Inspection</div></div>
      </div>
      <div class="tip-text">Attackers embed trusted brand names as subdomains. "paypal-secure-login.tk" is NOT PayPal — the real domain is "verify" with TLD ".tk". Always verify the root domain before the TLD.</div>
    </div>
    <div class="tip-card">
      <div class="tip-header">
        <div class="tip-icon-wrap">📏</div>
        <div><div class="tip-num">Signal 03</div><div class="tip-title">URL Length Analysis</div></div>
      </div>
      <div class="tip-text">Phishing URLs are excessively long with deep paths, random characters, and encoded parameters — all designed to confuse users and bypass simple pattern-matching security filters.</div>
    </div>
    <div class="tip-card">
      <div class="tip-header">
        <div class="tip-icon-wrap">⚡</div>
        <div><div class="tip-num">Signal 04</div><div class="tip-title">Urgency Keywords</div></div>
      </div>
      <div class="tip-text">Words like "verify", "suspended", "confirm-account", "update-password" in URLs are deliberate social engineering tactics designed to create panic and force rushed, irrational decisions.</div>
    </div>
    <div class="tip-card">
      <div class="tip-header">
        <div class="tip-icon-wrap">🔢</div>
        <div><div class="tip-num">Signal 05</div><div class="tip-title">Raw IP Addresses</div></div>
      </div>
      <div class="tip-text">No legitimate organization serves content via raw IP address like http://203.0.113.42/login. This pattern almost exclusively indicates temporary malicious infrastructure set up for attacks.</div>
    </div>
    <div class="tip-card">
      <div class="tip-header">
        <div class="tip-icon-wrap">🎯</div>
        <div><div class="tip-num">Signal 06</div><div class="tip-title">Suspicious TLD Abuse</div></div>
      </div>
      <div class="tip-text">Free TLDs like .tk, .ml, .ga, .cf, .xyz have near-zero registration cost and are disproportionately abused in phishing campaigns due to anonymity and disposability. Treat with extreme caution.</div>
    </div>
  </div>
</div>

<footer>
  <div class="footer-links">
    <a href="#scanner">Scanner</a>
    <a href="#stats">Statistics</a>
    <a href="#history">History</a>
    <a href="#risk">Risk Levels</a>
    <a href="#tips">Intelligence</a>
  </div>
  <b>PHISHEYE</b> &mdash; Cyber Threat Intelligence Platform &mdash; Built with Python, XGBoost &amp; Flask
</footer>

<script>
// Particle background
var canvas = document.getElementById('bg-canvas');
var ctx = canvas.getContext('2d');
canvas.width = window.innerWidth;
canvas.height = window.innerHeight;
var particles = [];
for(var i=0;i<60;i++){
  particles.push({
    x:Math.random()*canvas.width,
    y:Math.random()*canvas.height,
    vx:(Math.random()-0.5)*0.3,
    vy:(Math.random()-0.5)*0.3,
    r:Math.random()*1.5+0.5,
    a:Math.random()*0.4+0.1
  });
}
function drawParticles(){
  ctx.clearRect(0,0,canvas.width,canvas.height);
  for(var i=0;i<particles.length;i++){
    var p=particles[i];
    p.x+=p.vx; p.y+=p.vy;
    if(p.x<0)p.x=canvas.width;
    if(p.x>canvas.width)p.x=0;
    if(p.y<0)p.y=canvas.height;
    if(p.y>canvas.height)p.y=0;
    ctx.beginPath();
    ctx.arc(p.x,p.y,p.r,0,Math.PI*2);
    ctx.fillStyle='rgba(0,170,255,'+p.a+')';
    ctx.fill();
    for(var j=i+1;j<particles.length;j++){
      var q=particles[j];
      var dx=p.x-q.x, dy=p.y-q.y;
      var dist=Math.sqrt(dx*dx+dy*dy);
      if(dist<120){
        ctx.beginPath();
        ctx.moveTo(p.x,p.y);
        ctx.lineTo(q.x,q.y);
        ctx.strokeStyle='rgba(0,170,255,'+(0.05*(1-dist/120))+')';
        ctx.lineWidth=0.5;
        ctx.stroke();
      }
    }
  }
  requestAnimationFrame(drawParticles);
}
drawParticles();
window.addEventListener('resize',function(){canvas.width=window.innerWidth;canvas.height=window.innerHeight;});

var H=[], S={t:0,p:0,s:0};

document.getElementById('scanBtn').addEventListener('click',doScan);
document.getElementById('urlInput').addEventListener('keydown',function(e){if(e.key==='Enter')doScan();});
document.getElementById('batchBtn').addEventListener('click',doBatch);
document.getElementById('c1').addEventListener('click',function(){document.getElementById('urlInput').value='https://www.google.com';});
document.getElementById('c2').addEventListener('click',function(){document.getElementById('urlInput').value='https://www.github.com';});
document.getElementById('c3').addEventListener('click',function(){document.getElementById('urlInput').value='http://login-secure.verify-account.tk/paypal';});
document.getElementById('c4').addEventListener('click',function(){document.getElementById('urlInput').value='http://192.168.1.1/banking/confirm';});

function doScan(){
  var url=document.getElementById('urlInput').value.trim();
  if(!url){alert('Please enter a URL to scan');return;}
  var sec=document.getElementById('resultSection');
  var card=document.getElementById('resultCard');
  var btn=document.getElementById('scanBtn');
  var prog=document.getElementById('scanProgress');
  sec.style.display='block';
  btn.disabled=true;
  prog.style.display='block';
  card.className='result-card';
  document.getElementById('resultIcon').textContent='🔍';
  document.getElementById('resultVerdict').textContent='ANALYZING...';
  document.getElementById('resultVerdict').style.color='var(--b)';
  document.getElementById('resultSublabel').textContent='Running ML inference on '+url;
  document.getElementById('resultUrl').textContent=url;
  document.getElementById('metricsGrid').innerHTML='';
  document.getElementById('analysisGrid').innerHTML='';
  document.getElementById('gaugeFill').style.width='0%';
  document.getElementById('gaugeVal').textContent='0%';
  sec.scrollIntoView({behavior:'smooth',block:'nearest'});
  fetch('/predict',{
    method:'POST',
    headers:{'Content-Type':'application/json'},
    body:JSON.stringify({url:url})
  })
  .then(function(r){return r.json();})
  .then(function(data){
    prog.style.display='none';
    renderResult(data);
    pushHistory(data);
    updateStats(data);
    btn.disabled=false;
  })
  .catch(function(){
    prog.style.display='none';
    document.getElementById('resultVerdict').textContent='CONNECTION ERROR';
    document.getElementById('resultVerdict').style.color='var(--r)';
    document.getElementById('resultSublabel').textContent='Cannot reach API. Ensure Flask server is running.';
    btn.disabled=false;
  });
}

function renderResult(data){
  var p=data.label==='phishing';
  var conf=(data.confidence*100).toFixed(1);
  var url=data.url;
  var card=document.getElementById('resultCard');
  card.className='result-card '+(p?'phishing':'safe');
  document.getElementById('resultIcon').textContent=p?'🚨':'✅';
  document.getElementById('resultVerdict').textContent=p?'THREAT DETECTED':'TARGET CLEAN';
  document.getElementById('resultVerdict').style.color=p?'var(--r)':'var(--g)';
  document.getElementById('resultSublabel').textContent=p?'This URL shows strong phishing indicators — do not visit':'No phishing signals detected — this URL appears safe';
  document.getElementById('resultUrl').textContent=url;
  document.getElementById('gaugeVal').textContent=conf+'%';
  setTimeout(function(){document.getElementById('gaugeFill').style.width=conf+'%';},100);
  var https=url.indexOf('https://')===0?1:0;
  var ip=/\d{1,3}(\.\d{1,3}){3}/.test(url)?1:0;
  var kw=/login|verify|secure|account|update|banking|confirm|password|signin|suspended/.test(url.toLowerCase())?1:0;
  var lng=url.length>75?1:0;
  var tld=/\.(tk|ml|ga|cf|gq|xyz|top|pw|click)/.test(url)?1:0;
  var dots=url.split('.').length-1;
  var enc=url.indexOf('%')>=0?1:0;
  document.getElementById('metricsGrid').innerHTML=
    '<div class="metric-card"><div class="metric-value">'+conf+'%</div><div class="metric-label">Confidence</div></div>'+
    '<div class="metric-card"><div class="metric-value">'+data.risk_level.toUpperCase()+'</div><div class="metric-label">Risk Level</div></div>'+
    '<div class="metric-card"><div class="metric-value">'+(p?'BLOCK':'ALLOW')+'</div><div class="metric-label">Verdict</div></div>'+
    '<div class="metric-card"><div class="metric-value">'+(https?'TLS':'NONE')+'</div><div class="metric-label">Encryption</div></div>';
  document.getElementById('analysisGrid').innerHTML=
    '<div class="analysis-item"><span class="analysis-name">HTTPS Encryption</span><span class="analysis-val '+(https?'ok':'bad')+'">'+(https?'ACTIVE':'MISSING')+'</span></div>'+
    '<div class="analysis-item"><span class="analysis-name">IP Address</span><span class="analysis-val '+(ip?'bad':'ok')+'">'+(ip?'DETECTED':'CLEAN')+'</span></div>'+
    '<div class="analysis-item"><span class="analysis-name">Phish Keywords</span><span class="analysis-val '+(kw?'bad':'ok')+'">'+(kw?'FOUND':'NONE')+'</span></div>'+
    '<div class="analysis-item"><span class="analysis-name">Suspicious TLD</span><span class="analysis-val '+(tld?'bad':'ok')+'">'+(tld?'FLAGGED':'CLEAN')+'</span></div>'+
    '<div class="analysis-item"><span class="analysis-name">URL Length</span><span class="analysis-val '+(lng?'bad':'ok')+'">'+url.length+' chars</span></div>'+
    '<div class="analysis-item"><span class="analysis-name">Dot Count</span><span class="analysis-val '+(dots>4?'bad':dots>2?'warn':'ok')+'">'+dots+' dots</span></div>'+
    '<div class="analysis-item"><span class="analysis-name">Encoded Chars</span><span class="analysis-val '+(enc?'bad':'ok')+'">'+(enc?'FOUND':'NONE')+'</span></div>'+
    '<div class="analysis-item"><span class="analysis-name">Risk Score</span><span class="analysis-val '+(p?'bad':'ok')+'">'+conf+'%</span></div>'+
    '<div class="analysis-item"><span class="analysis-name">ML Verdict</span><span class="analysis-val '+(p?'bad':'ok')+'">'+(p?'PHISHING':'LEGITIMATE')+'</span></div>';
}

function pushHistory(data){
  var now=new Date();
  var t=now.getHours().toString().padStart(2,'0')+':'+now.getMinutes().toString().padStart(2,'0')+':'+now.getSeconds().toString().padStart(2,'0');
  H.unshift({url:data.url,label:data.label,conf:data.confidence,time:t});
  if(H.length>20)H.pop();
  renderHistory();
}

function renderHistory(){
  var el=document.getElementById('historyList');
  if(!H.length){el.innerHTML='<div class="no-history">No targets scanned yet. Use the scanner above to begin.</div>';return;}
  var out='';
  for(var i=0;i<H.length;i++){
    var h=H[i];
    var p=h.label==='phishing';
    out+='<div class="h-row '+(p?'phishing':'safe')+'" data-url="'+h.url+'">'+
      '<span class="h-badge">'+(p?'THREAT':'CLEAN')+'</span>'+
      '<span class="h-url">'+h.url+'</span>'+
      '<span class="h-conf">'+(h.conf*100).toFixed(1)+'%</span>'+
      '<span class="h-time">'+h.time+'</span>'+
    '</div>';
  }
  el.innerHTML=out;
  var rows=el.querySelectorAll('.h-row');
  for(var j=0;j<rows.length;j++){
    rows[j].addEventListener('click',function(){
      document.getElementById('urlInput').value=this.getAttribute('data-url');
      document.getElementById('scanner').scrollIntoView({behavior:'smooth'});
    });
  }
}

function updateStats(data){
  S.t++;
  if(data.label==='phishing')S.p++;else S.s++;
  document.getElementById('statTotal').textContent=S.t;
  document.getElementById('statPhish').textContent=S.p;
  document.getElementById('statSafe').textContent=S.s;
  document.getElementById('navT').textContent=S.p;
}

function doBatch(){
  var raw=document.getElementById('batchInput').value.trim();
  if(!raw){alert('Enter at least one URL');return;}
  var urls=[];
  var lines=raw.split('\\n');
  for(var i=0;i<lines.length;i++){var u=lines[i].trim();if(u)urls.push(u);}
  var c=document.getElementById('batchResults');
  c.innerHTML='<div style="padding:16px 20px;font-size:12px;color:var(--dim);letter-spacing:1px;">Scanning '+urls.length+' targets...</div>';
  fetch('/predict_batch',{
    method:'POST',
    headers:{'Content-Type':'application/json'},
    body:JSON.stringify({urls:urls})
  })
  .then(function(r){return r.json();})
  .then(function(data){
    c.innerHTML='';
    for(var i=0;i<data.results.length;i++){
      var r=data.results[i];
      var p=r.label==='phishing';
      var d=document.createElement('div');
      d.className='batch-result-row';
      d.innerHTML=
        '<span style="font-size:10px;font-weight:700;padding:3px 10px;border-radius:3px;letter-spacing:1px;white-space:nowrap;background:'+(p?'rgba(255,34,85,0.08)':'rgba(0,255,136,0.08)')+';color:'+(p?'var(--r)':'var(--g)')+';border:1px solid '+(p?'rgba(255,34,85,0.15)':'rgba(0,255,136,0.15)')+';">'+(p?'THREAT':'CLEAN')+'</span>'+
        '<span style="flex:1;font-size:11px;color:var(--dim);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">'+r.url+'</span>'+
        '<span style="font-size:12px;font-weight:600;color:'+(p?'var(--r)':'var(--g)')+';">'+(r.confidence*100).toFixed(1)+'%</span>';
      c.appendChild(d);
      pushHistory(r);
      updateStats(r);
    }
  })
  .catch(function(){
    c.innerHTML='<div style="padding:16px;color:var(--r);font-size:12px;">Connection error — API offline</div>';
  });
}
</script>
</body>
</html>"""

with open('api/index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("SUCCESS! File written cleanly.")
print("Length:", len(html))