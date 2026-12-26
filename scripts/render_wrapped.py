#!/usr/bin/env python3
"""
AI Year Wrapped v5.0 — Obsidian Prism · 16-Chapter Ultimate WebGL Edition
Zero third-party dependencies (Python 3.9+ stdlib only, 100% offline single HTML).
Features:
  - 3 Instant Live Themes: Obsidian Prism (default), Solar Ember, Arctic Frost
  - Real-time 60FPS GPU WebGL Domain-Warped Liquid Mesh + Smooth Starlight reactive to cursor
  - Rotating Luminous Conic Border Beam + Apple Liquid Glass tiles + 3D Spring Tilt
  - 16 Viral Chapters:
      01 Cover · 02 Human-AI Co-Evolution Curve · 03 3-Stage Typical Dialogue Shift
      04 Max Uninterrupted Autonomous Run · 05 AI Sycophancy & Apology Leaderboard
      06 Debug Loop & Rage-Quit Detector · 07 Interactive AI Crew & Model-Hopping Record
      08 Provider Drama Chronicle · 09 Macro Scale & Physical Energy/Water Footprint
      10 Compute Receipt & Cache Alchemy · 11 Top Models Quantum Orbital
      12 3D Isometric Neon Compute Skyline + 2560x1440 Desktop Wallpaper PNG Export
      13 True Mon-Sun Monthly Calendar Heatmap & Longest Streak
      14 24H Scanning Polar Radar & Midnight Companion
      15 Terminal Mileage, Tortured File Extensions & Peak Concurrency
      16 Interactive Booster Pack Rip -> UR/SSR 3D Holographic Card + RPG 5-Stat Panel
  - Privacy Protection ON by default (zero local directory paths anywhere in output)
  - Pure Offline 1080x1920 Retina Card Poster PNG + 2560x1440 3D Skyline Wallpaper PNG
"""

import argparse
import html
import json
from pathlib import Path

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>__PAGE_TITLE__</title>
<style id="wrappedMainStyle">
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    background: var(--background, #05070e);
    color: var(--foreground, #f8fafc);
    font-family: var(--font-sans, -apple-system, BlinkMacSystemFont, "SF Pro Display", "PingFang SC", "Hiragino Sans GB", "Segoe UI", sans-serif);
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
  }

  .w-app { width: 100%; padding: 8px 0 28px; position: relative; }

  /* Floating Glass Control Bar */
  .w-toolbar {
    display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px;
    padding: 9px 14px; margin-bottom: 14px;
    border-radius: var(--radius, 16px);
    background: var(--card, rgba(12, 16, 28, 0.86));
    border: 1px solid var(--border, rgba(255,255,255,0.11));
    backdrop-filter: blur(18px);
  }
  .w-brand {
    display: flex; align-items: center; gap: 9px;
    font-weight: 800; font-size: 13.5px; letter-spacing: -0.01em;
    color: var(--card-foreground, #f8fafc);
  }
  .w-prism-dot {
    width: 11px; height: 11px; border-radius: 50%;
    background: conic-gradient(from 0deg, #38bdf8, #818cf8, #e879f9, #22d3ee, #38bdf8);
    box-shadow: 0 0 14px rgba(56, 189, 248, 0.8);
    animation: spinCW 4s linear infinite;
  }
  .w-controls { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
  .w-btn {
    appearance: none;
    border: 1px solid var(--border, rgba(255,255,255,0.14));
    background: var(--secondary, rgba(255,255,255,0.06));
    color: var(--secondary-foreground, #e2e8f0);
    border-radius: 999px; padding: 5px 11px;
    font-size: 11.5px; font-weight: 600;
    cursor: pointer; transition: all .16s ease; white-space: nowrap;
  }
  .w-btn:hover {
    background: var(--accent, rgba(56,189,248,0.22));
    color: var(--accent-foreground, #fff);
    border-color: rgba(56,189,248,0.55);
    transform: translateY(-1px);
  }
  .w-btn.active {
    background: var(--primary, #38bdf8);
    color: var(--primary-foreground, #04070f);
    border-color: transparent;
    font-weight: 700;
  }

  /* Stage */
  .w-stage {
    max-width: 576px;
    margin: 0 auto;
    perspective: 1400px;
  }

  /* Luminous Rotating Conic Border Beam */
  @property --beam { syntax: "<angle>"; initial-value: 0deg; inherits: false; }
  .card-shell {
    position: relative;
    border-radius: 26px;
    padding: 1.5px;
    transform-style: preserve-3d;
    will-change: transform;
    box-shadow: 0 32px 80px rgba(0, 0, 0, 0.56), 0 0 48px var(--glow, rgba(56,189,248,0.24));
    animation: slideNext .42s cubic-bezier(.16, 1, .3, 1);
  }
  .card-shell.dir-prev { animation-name: slidePrev; }
  .card-shell::before {
    content: "";
    position: absolute; inset: -1px; border-radius: 27px; padding: 1.8px;
    background: conic-gradient(
      from var(--beam, 0deg),
      transparent 0deg, transparent 215deg,
      var(--b1, #38bdf8) 280deg,
      var(--b2, #a855f7) 325deg,
      #ffffff 348deg,
      transparent 360deg
    );
    -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
    -webkit-mask-composite: xor; mask-composite: exclude;
    pointer-events: none; z-index: 8;
    animation: beamSpin 5.5s linear infinite;
  }
  @keyframes beamSpin { to { --beam: 360deg; } }
  @keyframes spinCW { to { transform: rotate(360deg); } }
  @keyframes spinCCW { from { transform: rotate(360deg); } to { transform: rotate(0deg); } }
  @keyframes slideNext {
    from { opacity: 0; transform: translateX(30px) rotateY(-5deg) scale(0.965); filter: blur(3px); }
    to { opacity: 1; transform: translateX(0) rotateY(0) scale(1); filter: blur(0); }
  }
  @keyframes slidePrev {
    from { opacity: 0; transform: translateX(-30px) rotateY(5deg) scale(0.965); filter: blur(3px); }
    to { opacity: 1; transform: translateX(0) rotateY(0) scale(1); filter: blur(0); }
  }

  /* Main Card Surface */
  .prism-card {
    position: relative;
    border-radius: 24.5px;
    padding: 25px 23px 21px;
    min-height: 644px;
    display: flex; flex-direction: column; justify-content: space-between;
    overflow: hidden;
    isolation: isolate;
    background: #060914;
    color: #f8fafc;
  }
  .prism-card.frost {
    background: #f4f7fc;
    color: #09090b;
  }

  /* WebGL Shader + Particles + Film Grain + Specular Foil */
  .shader-bg, .fx-canvas {
    position: absolute; inset: 0; width: 100%; height: 100%;
    pointer-events: none; display: block;
  }
  .shader-bg { z-index: 0; }
  .fx-canvas { z-index: 9; }
  .grain {
    position: absolute; inset: 0; pointer-events: none; z-index: 2; opacity: 0.045;
    background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 180 180' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
    mix-blend-mode: overlay;
  }
  .holo-foil {
    position: absolute; inset: 0; pointer-events: none; z-index: 3;
    opacity: var(--foil, 0.22);
    background-image: repeating-linear-gradient(
      122deg,
      rgba(56,189,248,0.34) 0%,
      rgba(168,85,247,0.32) 14%,
      rgba(244,114,182,0.30) 28%,
      rgba(250,204,21,0.26) 42%,
      rgba(52,211,153,0.30) 56%,
      rgba(56,189,248,0.34) 70%
    );
    background-size: 240% 240%;
    background-position: var(--px, 50%) var(--py, 50%);
    mix-blend-mode: color-dodge;
  }
  .frost .holo-foil { opacity: 0.14; mix-blend-mode: multiply; }
  .specular-glare {
    position: absolute; inset: 0; pointer-events: none; z-index: 3;
    background: radial-gradient(circle 280px at var(--mx, 50%) var(--my, 35%), rgba(255,255,255,0.22), transparent 68%);
    mix-blend-mode: overlay;
  }

  /* Apple Liquid Glass Tiles */
  .glass {
    position: relative;
    background: rgba(10, 14, 26, 0.46);
    border: 1px solid rgba(255, 255, 255, 0.13);
    border-radius: 16px;
    padding: 12px 14px;
    backdrop-filter: blur(22px) saturate(160%);
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.18), 0 10px 28px rgba(0,0,0,0.22);
    overflow: hidden;
  }
  .glass::after {
    content: ""; position: absolute; inset: 0; pointer-events: none;
    background: radial-gradient(circle 190px at var(--mx, 50%) var(--my, 50%), rgba(255,255,255,0.1), transparent 70%);
  }
  .frost .glass {
    background: rgba(255, 255, 255, 0.76);
    border-color: rgba(15, 23, 42, 0.1);
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.95), 0 10px 28px rgba(15,23,42,0.06);
  }

  /* Header / Body / Footer */
  .p-head {
    position: relative; z-index: 6;
    display: flex; align-items: center; justify-content: space-between; gap: 10px;
    padding-bottom: 11px; margin-bottom: 14px;
    border-bottom: 1px solid rgba(255,255,255,0.14);
    font-family: var(--font-mono, "SF Mono", ui-monospace, monospace);
    font-size: 11px; font-weight: 700; letter-spacing: 0.08em;
  }
  .frost .p-head { border-bottom-color: rgba(15,23,42,0.12); }
  .p-badge {
    padding: 3px 10px; border-radius: 999px;
    background: rgba(255,255,255,0.09); border: 1px solid rgba(255,255,255,0.16);
  }
  .frost .p-badge { background: rgba(15,23,42,0.06); border-color: rgba(15,23,42,0.12); }

  .p-body {
    position: relative; z-index: 6;
    flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 12px;
  }
  .p-foot {
    position: relative; z-index: 6;
    margin-top: 14px; padding-top: 10px;
    border-top: 1px solid rgba(255,255,255,0.12);
    display: flex; align-items: center; justify-content: space-between; gap: 8px;
    font-family: var(--font-mono, ui-monospace, monospace);
    font-size: 10.5px; opacity: 0.76;
  }
  .frost .p-foot { border-top-color: rgba(15,23,42,0.12); }

  /* Sharp Kinetic Typography */
  .mono { font-family: var(--font-mono, "SF Mono", "JetBrains Mono", ui-monospace, monospace); font-variant-numeric: tabular-nums; }
  .hero-year {
    font-size: clamp(86px, 19vw, 132px);
    font-weight: 900; line-height: 0.86; letter-spacing: -0.065em;
    background: linear-gradient(125deg, #ffffff 0%, var(--a1, #38bdf8) 38%, var(--a2, #c084fc) 72%, #ffffff 100%);
    background-size: 220% 220%;
    -webkit-background-clip: text; background-clip: text; color: transparent;
    animation: gradFlow 6s ease infinite;
    filter: drop-shadow(0 12px 32px var(--glow, rgba(56,189,248,0.35)));
  }
  .frost .hero-year {
    background: linear-gradient(125deg, #09090b 0%, #2563eb 45%, #7c3aed 85%);
    background-size: 200% 200%;
    -webkit-background-clip: text; background-clip: text; color: transparent;
    filter: none;
  }
  @keyframes gradFlow { 0%,100% { background-position: 0% 50%; } 50% { background-position: 100% 50%; } }

  .hero-num {
    font-size: clamp(46px, 10.5vw, 68px);
    font-weight: 900; line-height: 0.96; letter-spacing: -0.045em;
    background: linear-gradient(120deg, #ffffff 20%, var(--a1, #38bdf8) 95%);
    -webkit-background-clip: text; background-clip: text; color: transparent;
  }
  .frost .hero-num {
    background: linear-gradient(120deg, #09090b 15%, #2563eb 95%);
    -webkit-background-clip: text; background-clip: text; color: transparent;
  }
  .p-title {
    font-size: clamp(22px, 4.6vw, 28px);
    font-weight: 900; line-height: 1.2; letter-spacing: -0.03em;
  }
  .p-sub { font-size: 13px; line-height: 1.62; opacity: 0.88; }
  .accent-txt { color: var(--a1, #38bdf8); }
  .frost .accent-txt { color: #2563eb; }
  .accent2-txt { color: var(--a2, #c084fc); }
  .frost .accent2-txt { color: #7c3aed; }

  .pill-row { display: flex; flex-wrap: wrap; gap: 6px; }
  .pill {
    font-size: 11px; font-weight: 700; padding: 3.5px 9.5px; border-radius: 999px;
    background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.16);
    backdrop-filter: blur(8px);
  }
  .frost .pill { background: rgba(15,23,42,0.06); border-color: rgba(15,23,42,0.12); }

  /* Co-Evolution & Narrative Cards */
  .evo-stages { display: flex; flex-direction: column; gap: 8px; }
  .evo-card {
    border-left: 3px solid var(--a1, #38bdf8);
    animation: fadeUp .42s ease both;
  }
  .evo-card:nth-child(2) { border-left-color: var(--a2, #a855f7); animation-delay: .09s; }
  .evo-card:nth-child(3) { border-left-color: #34d399; animation-delay: .18s; }
  @keyframes fadeUp { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
  .evo-quote {
    font-size: 12.5px; font-weight: 700; line-height: 1.48; margin-top: 5px;
    padding: 5.5px 9px; border-radius: 8px;
    background: rgba(255,255,255,0.07);
  }
  .frost .evo-quote { background: rgba(15,23,42,0.05); }

  /* Interactive Glowing Crew Switcher */
  .crew-tabs { display: grid; grid-template-columns: repeat(4, 1fr); gap: 7px; }
  .crew-tab {
    appearance: none; cursor: pointer;
    border: 1px solid rgba(255,255,255,0.14);
    background: rgba(255,255,255,0.05);
    color: inherit; border-radius: 13px; padding: 9px 5px 8px;
    display: flex; flex-direction: column; align-items: center; gap: 6px;
    backdrop-filter: blur(12px); transition: all .2s cubic-bezier(.16,1,.3,1);
  }
  .frost .crew-tab { border-color: rgba(15,23,42,0.12); background: rgba(255,255,255,0.6); }
  .crew-tab:hover { transform: translateY(-2px); border-color: var(--a1, #38bdf8); }
  .crew-tab.active {
    background: linear-gradient(135deg, rgba(56,189,248,0.28), rgba(168,85,247,0.28));
    border-color: var(--a1, #38bdf8);
    box-shadow: 0 0 20px rgba(56,189,248,0.32);
  }
  .frost .crew-tab.active {
    background: #0f172a; color: #fff; border-color: #0f172a; box-shadow: 0 10px 22px rgba(15,23,42,0.2);
  }
  .crew-glyph {
    width: 36px; height: 36px; border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    font-family: var(--font-mono, ui-monospace, monospace); font-weight: 900; font-size: 12px;
    background: rgba(255,255,255,0.08); border: 1.5px solid currentColor;
  }

  /* Bars & Receipt */
  .bar-list { display: flex; flex-direction: column; gap: 8px; }
  .bar-item { display: flex; flex-direction: column; gap: 3.5px; }
  .bar-meta { display: flex; justify-content: space-between; font-size: 11.8px; gap: 8px; }
  .bar-track { height: 7px; border-radius: 99px; background: rgba(255,255,255,0.11); overflow: hidden; }
  .frost .bar-track { background: rgba(15,23,42,0.09); }
  .bar-fill {
    height: 100%; border-radius: 99px;
    transform-origin: left center;
    animation: barGrow .78s cubic-bezier(.16,1,.3,1) both;
  }
  .bar-item:nth-child(2) .bar-fill { animation-delay: .06s; }
  .bar-item:nth-child(3) .bar-fill { animation-delay: .12s; }
  .bar-item:nth-child(4) .bar-fill { animation-delay: .18s; }
  .bar-item:nth-child(5) .bar-fill { animation-delay: .24s; }
  @keyframes barGrow { from { transform: scaleX(0); } to { transform: scaleX(1); } }

  .receipt-row {
    display: flex; justify-content: space-between; align-items: baseline;
    padding: 6.5px 0; border-bottom: 1px dotted rgba(255,255,255,0.18); font-size: 12.5px;
  }
  .frost .receipt-row { border-bottom-color: rgba(15,23,42,0.16); }
  .receipt-row:last-child { border-bottom: none; }
  .stamp-badge {
    position: absolute; top: 12px; right: 14px;
    border: 2px solid #34d399; color: #34d399;
    padding: 3px 9px; border-radius: 8px;
    font-weight: 900; font-size: 10.5px; letter-spacing: .06em;
    transform: rotate(-7deg);
    animation: stampDrop .52s cubic-bezier(.2,1.2,.35,1) .14s both;
  }
  .frost .stamp-badge { border-color: #059669; color: #059669; }
  @keyframes stampDrop { 0% { opacity: 0; transform: rotate(-18deg) scale(2.1); } 100% { opacity: 1; transform: rotate(-7deg) scale(1); } }

  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
  .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
  .metric-v { font-size: 20px; font-weight: 900; line-height: 1.12; }
  .metric-k { font-size: 10.8px; opacity: 0.74; margin-top: 3px; }

  /* 3D Isometric Skyline Canvas & Wallpaper Button */
  .skyline-wrap {
    position: relative; border-radius: 14px; overflow: hidden;
    background: rgba(4, 7, 18, 0.56);
    border: 1px solid rgba(255,255,255,0.14);
    padding: 4px;
  }
  .frost .skyline-wrap { background: rgba(15, 23, 42, 0.06); border-color: rgba(15,23,42,0.12); }
  .skyline-canvas { width: 100%; height: 248px; display: block; border-radius: 10px; }
  .wall-btn {
    appearance: none; width: 100%; border: none; cursor: pointer;
    border-radius: 12px; padding: 10px 14px;
    font-size: 12.5px; font-weight: 800; letter-spacing: 0.01em;
    background: linear-gradient(135deg, var(--a1, #38bdf8), var(--a2, #a855f7));
    color: #04070f;
    box-shadow: 0 8px 24px var(--glow, rgba(56,189,248,0.34));
    transition: transform .16s ease, box-shadow .16s ease;
  }
  .frost .wall-btn { color: #ffffff; }
  .wall-btn:hover { transform: translateY(-1px); box-shadow: 0 12px 28px var(--glow, rgba(56,189,248,0.45)); }

  /* Interactive Booster Pack Rip Overlay (Card 16) */
  .pack-overlay {
    position: absolute; inset: 0; z-index: 15;
    display: flex; flex-direction: column;
    cursor: pointer; user-select: none;
    transition: opacity .45s ease;
  }
  .pack-overlay.ripping { pointer-events: none; }
  .pack-half {
    position: relative; width: 100%; overflow: hidden;
    background: linear-gradient(145deg, #0b1126 0%, #172554 45%, #311048 100%);
    transition: transform .68s cubic-bezier(.16, 1, .3, 1), opacity .55s ease;
  }
  .frost .pack-half {
    background: linear-gradient(145deg, #1e293b 0%, #312e81 55%, #1e1b4b 100%);
    color: #f8fafc;
  }
  .pack-top {
    height: 29%;
    display: flex; flex-direction: column; justify-content: flex-end; align-items: center;
    padding: 18px 20px 14px;
    border-bottom: 2px dashed rgba(253, 224, 71, 0.85);
    box-shadow: 0 6px 24px rgba(0,0,0,0.45);
  }
  .pack-bot {
    height: 71%;
    display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px;
    padding: 20px 24px 28px;
    text-align: center;
  }
  .pack-overlay.ripping .pack-top { transform: translateY(-115%) rotate(-6deg); opacity: 0; }
  .pack-overlay.ripping .pack-bot { transform: translateY(110%) rotate(4deg); opacity: 0; }
  .pack-sheen {
    position: absolute; inset: 0; pointer-events: none;
    background: linear-gradient(115deg, transparent 22%, rgba(255,255,255,0.16) 44%, rgba(56,189,248,0.22) 52%, transparent 68%);
    background-size: 250% 250%;
    animation: sheenMove 3.4s ease-in-out infinite;
  }
  @keyframes sheenMove { 0%,100% { background-position: 0% 50%; } 50% { background-position: 100% 50%; } }
  .rip-cta {
    display: inline-flex; align-items: center; gap: 8px;
    padding: 9px 18px; border-radius: 999px;
    background: linear-gradient(135deg, #fde047, #f97316);
    color: #09090b; font-weight: 900; font-size: 13px;
    box-shadow: 0 0 26px rgba(253, 224, 71, 0.6);
    animation: pulseGlow 1.9s ease-in-out infinite;
  }
  @keyframes pulseGlow { 0%,100% { transform: scale(1); } 50% { transform: scale(1.05); } }

  /* RPG Rarity Crest & Stat Bars */
  .rarity-crest {
    display: inline-flex; align-items: center; gap: 8px;
    padding: 4px 12px; border-radius: 999px;
    background: linear-gradient(135deg, rgba(253,224,71,0.24), rgba(244,114,182,0.24));
    border: 1.5px solid #fde047;
    color: #fde047; font-weight: 900; font-size: 12px; letter-spacing: 0.08em;
    box-shadow: 0 0 20px rgba(253,224,71,0.3);
  }
  .frost .rarity-crest { background: linear-gradient(135deg, #fef08a, #fbcfe8); color: #854d0e; border-color: #eab308; }
  .rpg-row { display: grid; grid-template-columns: 112px 1fr 34px; align-items: center; gap: 8px; font-size: 11.5px; }
  .rpg-bar { height: 7px; border-radius: 99px; background: rgba(255,255,255,0.12); overflow: hidden; }
  .frost .rpg-bar { background: rgba(15,23,42,0.1); }
  .rpg-fill { height: 100%; border-radius: 99px; transform-origin: left; animation: barGrow .8s cubic-bezier(.16,1,.3,1) both; }

  /* SVG Motion */
  .svg-draw { stroke-dasharray: 1000; animation: drawPath 1.15s cubic-bezier(.16,1,.3,1) both; }
  @keyframes drawPath { from { stroke-dashoffset: 1000; } to { stroke-dashoffset: 0; } }
  .orbit-core { width: 108px; height: 108px; flex-shrink: 0; }
  .orbit-cw { transform-origin: 60px 60px; animation: spinCW 14s linear infinite; }
  .orbit-ccw { transform-origin: 60px 60px; animation: spinCCW 9s linear infinite; }
  .radar-sweep-g { transform-origin: 120px 120px; animation: spinCW 8s linear infinite; }

  /* Sleek Bottom Chrome */
  .p-bottom { max-width: 576px; margin: 14px auto 0; display: flex; flex-direction: column; gap: 10px; }
  .p-segs { display: grid; grid-template-columns: repeat(16, 1fr); gap: 4px; }
  .p-seg {
    height: 3.5px; border-radius: 99px;
    background: var(--muted, rgba(255,255,255,0.16));
    cursor: pointer; position: relative; overflow: hidden;
  }
  .p-seg-fill {
    position: absolute; inset: 0; width: 0%;
    background: linear-gradient(90deg, #38bdf8, #a855f7, #f472b6);
    border-radius: 99px;
  }
  .p-seg.done .p-seg-fill { width: 100%; opacity: 0.5; }
  .p-seg.active .p-seg-fill { width: 100%; box-shadow: 0 0 10px rgba(56,189,248,0.8); }
  .p-seg.playing .p-seg-fill { width: 0%; animation: segAuto 6s linear forwards; }
  @keyframes segAuto { from { width: 0%; } to { width: 100%; } }

  .p-nav-row { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
  .p-chap {
    font-family: var(--font-mono, ui-monospace, monospace);
    font-size: 12.5px; color: var(--muted-foreground, #94a3b8);
    cursor: pointer; display: inline-flex; align-items: center; gap: 7px;
  }
  .p-nav-acts { display: inline-flex; align-items: center; gap: 8px; }
  .p-ghost {
    appearance: none; background: transparent;
    border: 1px solid var(--border, rgba(255,255,255,0.18));
    color: var(--foreground, #f8fafc);
    border-radius: 999px; padding: 6px 13px;
    font-size: 12.5px; font-weight: 600; cursor: pointer; transition: all .15s;
  }
  .p-ghost:hover { border-color: #38bdf8; color: #38bdf8; }
  .p-ghost:disabled { opacity: 0.25; cursor: default; }
  .p-ghost.active { border-color: #38bdf8; background: rgba(56,189,248,0.16); color: #38bdf8; }
  .p-primary {
    appearance: none; border: none;
    background: linear-gradient(135deg, #38bdf8, #818cf8);
    color: #04070f; border-radius: 999px; padding: 7px 18px;
    font-size: 12.5px; font-weight: 800; cursor: pointer;
    box-shadow: 0 0 20px rgba(56,189,248,0.35);
    transition: transform .15s;
  }
  .p-primary:hover { transform: translateY(-1px); }
  .p-primary:disabled { opacity: 0.3; cursor: default; transform: none; box-shadow: none; }

  /* Gallery */
  .w-gallery { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 16px; }
  .w-gallery .prism-card {
    min-height: 520px; cursor: pointer;
    border: 1px solid rgba(255,255,255,0.14);
    transition: transform .2s ease;
  }
  .w-gallery .prism-card:hover { transform: translateY(-4px); }
  .hidden { display: none !important; }

  /* Audit Drawer */
  .w-drawer {
    margin-top: 18px; border-radius: var(--radius, 16px);
    background: var(--card, #0b1020); border: 1px solid var(--border, rgba(255,255,255,0.12));
    padding: 18px; color: var(--card-foreground, #e2e8f0);
  }
  .w-drawer h3 { font-size: 14px; margin: 14px 0 8px; }
  .w-drawer h3:first-child { margin-top: 0; }
  .w-table-wrap { overflow-x: auto; }
  table.w-table { width: 100%; border-collapse: collapse; font-size: 12px; }
  table.w-table th, table.w-table td {
    text-align: left; padding: 7px 10px;
    border-bottom: 1px solid var(--border, rgba(255,255,255,0.08)); white-space: nowrap;
  }
  table.w-table th { opacity: 0.68; }

  .w-toast {
    position: fixed; bottom: 18px; left: 50%; transform: translateX(-50%);
    background: rgba(10,14,26,0.94); color: #fff; border: 1px solid rgba(56,189,248,0.45);
    padding: 8px 16px; border-radius: 999px; font-size: 12.5px; font-weight: 700;
    z-index: 999; opacity: 0; pointer-events: none; transition: opacity .2s;
  }
  .w-toast.show { opacity: 1; }

  /* Export Preview Modal (works inside sandboxed iframes & browsers alike) */
  .exp-modal {
    position: fixed; inset: 0; z-index: 990;
    background: rgba(4, 7, 18, 0.82); backdrop-filter: blur(12px);
    display: flex; align-items: center; justify-content: center; padding: 16px;
  }
  .exp-box {
    max-width: 520px; width: 100%; max-height: 92%; overflow-y: auto;
    border-radius: 20px; padding: 16px;
    background: #0b1020; color: #f8fafc;
    border: 1px solid rgba(56,189,248,0.35);
    box-shadow: 0 24px 64px rgba(0,0,0,0.65);
    display: flex; flex-direction: column; gap: 11px;
  }
  .exp-head { display: flex; justify-content: space-between; align-items: center; gap: 8px; }
  .exp-img {
    width: 100%; max-height: 440px; object-fit: contain;
    border-radius: 12px; border: 1px solid rgba(255,255,255,0.14);
    background: #040712;
  }
  .exp-hint { font-size: 11.5px; opacity: 0.78; line-height: 1.5; }
  .exp-acts { display: flex; flex-wrap: wrap; gap: 8px; justify-content: flex-end; }

  .screenshot-settled .card-shell, .screenshot-settled .bar-fill, .screenshot-settled .rpg-fill,
  .screenshot-settled .svg-draw, .screenshot-settled .stamp-badge, .screenshot-settled .evo-card {
    animation: none !important; transition: none !important; filter: none !important;
  }

  @media (prefers-reduced-motion: reduce) {
    .card-shell, .card-shell::before, .hero-year, .orbit-cw, .orbit-ccw, .radar-sweep-g,
    .bar-fill, .rpg-fill, .svg-draw, .stamp-badge, .evo-card, .w-prism-dot, .rip-cta, .pack-sheen {
      animation: none !important; transition: none !important;
    }
  }
  @media (max-width: 600px) {
    .prism-card { padding: 20px 16px 18px; min-height: 590px; }
    .crew-tabs { grid-template-columns: repeat(2, 1fr); }
    .grid-3 { grid-template-columns: 1fr; }
  }
</style>
</head>
<body>
<div class="w-app" id="app">
  <div class="w-toolbar">
    <div class="w-brand">
      <span class="w-prism-dot"></span>
      <span>__PAGE_TITLE__</span>
    </div>
    <div class="w-controls">
      <button class="w-btn active" id="thObsidian" onclick="setTheme('obsidian')">曜石极光</button>
      <button class="w-btn" id="thEmber" onclick="setTheme('ember')">液态炽焰</button>
      <button class="w-btn" id="thFrost" onclick="setTheme('frost')">极光冰晶</button>
      <button class="w-btn" id="btnMode" onclick="toggleMode()">16卡全景墙</button>
      <button class="w-btn active" id="btnPrivacy" onclick="togglePrivacy()">隐私保护：开</button>
      <button class="w-btn" id="btnSound" onclick="toggleSound()">音效：关</button>
      <button class="w-btn" onclick="exportCurrentPng()">存图 PNG</button>
      <button class="w-btn" onclick="exportSkylineWallpaper()">3D壁纸</button>
      <button class="w-btn" onclick="copyShareText()">复制文字</button>
      <button class="w-btn" id="btnAudit" onclick="toggleDrawer()">明细</button>
    </div>
  </div>

  <div id="deckContainer">
    <div class="w-stage" id="deckViewport"></div>
    <div class="p-bottom">
      <div class="p-segs" id="progressBar"></div>
      <div class="p-nav-row">
        <div class="p-chap" onclick="toggleMode()" title="切换全景视图">
          <span>☰</span>
          <span id="cardCounter">01 启封</span>
        </div>
        <div class="p-nav-acts">
          <button class="p-ghost" id="btnAutoplay" onclick="toggleAutoplay()">连播</button>
          <button class="p-ghost" id="btnPrev" onclick="stepCard(-1)" aria-label="上一张">←</button>
          <button class="p-primary" id="btnNext" onclick="stepCard(1)">下一页 →</button>
        </div>
      </div>
    </div>
  </div>

  <div class="w-gallery hidden" id="galleryContainer"></div>
  <div class="w-drawer hidden" id="auditDrawer"></div>
</div>
<div class="w-toast" id="toast"></div>
<div class="exp-modal hidden" id="exportModal" onclick="if(event.target===this)closeExportModal()">
  <div class="exp-box">
    <div class="exp-head">
      <strong id="expTitle" style="font-size:13.5px;">图片导出预览</strong>
      <button class="w-btn" onclick="closeExportModal()">关闭</button>
    </div>
    <img id="expImg" class="exp-img" alt="Exported PNG Preview" />
    <div class="exp-hint" id="expHint">独立浏览器已尝试自动下载到「下载」文件夹；若在应用内嵌窗口中未弹出下载，请直接<b>右键上方图片 → 存储图像 / 拷贝图像</b>，或点击「复制图片」。</div>
    <div class="exp-acts">
      <button class="w-btn" onclick="copyExportedImage()">复制图片到剪贴板</button>
      <a class="p-primary" id="expDownloadLink" style="text-decoration:none;display:inline-flex;align-items:center;">下载 PNG</a>
    </div>
  </div>
</div>

<script>
const DATA = __DATA_JSON__;

const THEMES = {
  obsidian: {
    name: '曜石极光', frost: false,
    a1: '#38bdf8', a2: '#c084fc', b1: '#38bdf8', b2: '#a855f7', glow: 'rgba(56,189,248,0.34)',
    shader: ['#040712', '#172554', '#06b6d4', '#a855f7'],
    bgHex: ['#040712', '#172554'], fgHex: '#f8fafc', accHex: '#38bdf8',
    city: { top: '#67e8f9', left: '#0284c7', right: '#3b0764', peakTop: '#fef08a', peakL: '#f59e0b', peakR: '#b45309', grid: 'rgba(56,189,248,0.16)' }
  },
  ember: {
    name: '液态炽焰', frost: false,
    a1: '#fb923c', a2: '#f43f5e', b1: '#fbbf24', b2: '#f43f5e', glow: 'rgba(249,115,22,0.34)',
    shader: ['#0a0407', '#4c0519', '#ea580c', '#facc15'],
    bgHex: ['#0a0407', '#4c0519'], fgHex: '#fff7ed', accHex: '#fb923c',
    city: { top: '#fdba74', left: '#ea580c', right: '#4c0519', peakTop: '#fef08a', peakL: '#facc15', peakR: '#a16207', grid: 'rgba(251,146,60,0.18)' }
  },
  frost: {
    name: '极光冰晶', frost: true,
    a1: '#2563eb', a2: '#7c3aed', b1: '#38bdf8', b2: '#818cf8', glow: 'rgba(37,99,235,0.22)',
    shader: ['#eef4ff', '#e0e7ff', '#38bdf8', '#c084fc'],
    bgHex: ['#eef4ff', '#e0e7ff'], fgHex: '#09090b', accHex: '#2563eb',
    city: { top: '#60a5fa', left: '#2563eb', right: '#4338ca', peakTop: '#fde047', peakL: '#f59e0b', peakR: '#b45309', grid: 'rgba(37,99,235,0.16)' }
  }
};

let themeKey = 'obsidian';
let currentIdx = 0;
let lastDirection = 1;
let viewMode = 'deck';
let privacyMode = true;
let soundEnabled = false;
let autoPlay = false;
let autoTimer = null;
let selectedCrewIdx = 0;
let packRevealed = false;
let touchStartX = null;

let shaderRaf = null, particleRaf = null, tiltRaf = null, skylineRaf = null;
let targetTilt = { rx: 0, ry: 0, mx: 0.5, my: 0.35 };
let currentTilt = { rx: 0, ry: 0, mx: 0.5, my: 0.35 };

const PROJECT_ALIASES = ['核心项目 #1', '核心项目 #2', '核心项目 #3', '核心项目 #4', '核心项目 #5', '核心项目 #6', '核心项目 #7', '核心项目 #8'];
const projectAliasMap = {};
(DATA.projects || []).forEach((p, i) => { projectAliasMap[p.name] = PROJECT_ALIASES[i] || ('工作区 #' + (i + 1)); });

function maskProj(name) {
  if (!name) return '通用工作区';
  if (name === '暂无记录' || name === '—' || name === '通用工作区' || name === 'AI 助手对话区') return name;
  const clean = String(name).replace(/^.*[/\\]/, '').trim() || '工作区';
  if (!privacyMode) return clean;
  if (projectAliasMap[name]) return projectAliasMap[name];
  if (projectAliasMap[clean]) return projectAliasMap[clean];
  projectAliasMap[name] = '工作区 #' + (Object.keys(projectAliasMap).length + 1);
  return projectAliasMap[name];
}

function esc(s) { return String(s == null ? '' : s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
function fmtTok(n) { n = Number(n || 0); if (n >= 1e9) return (n/1e9).toFixed(2)+'B'; if (n >= 1e6) return (n/1e6).toFixed(1)+'M'; if (n >= 1e3) return (n/1e3).toFixed(1)+'K'; return String(Math.round(n)); }
function fmtKeys(k) {
  const raw = Number(k || 0) * 1000;
  if (raw >= 1e8) return (raw / 1e8).toFixed(2) + ' 亿次';
  if (raw >= 1e4) return (raw / 1e4).toFixed(1) + ' 万次';
  return fmtNum(Math.round(raw)) + ' 次';
}
function fmtNum(n) { return Number(n || 0).toLocaleString('en-US'); }
function fmtMd(iso) { if (!iso || iso.length < 10) return iso || '—'; return `${parseInt(iso.slice(5,7),10)}月${parseInt(iso.slice(8,10),10)}日`; }
function showToast(msg) { const el = document.getElementById('toast'); el.textContent = msg; el.classList.add('show'); clearTimeout(window.__t); window.__t = setTimeout(() => el.classList.remove('show'), 2400); }

// -------- Web Audio Subtle Synth --------
let audioCtx = null;
function playSfx(kind) {
  if (!soundEnabled) return;
  try {
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
    if (!audioCtx) audioCtx = new AC();
    if (audioCtx.state === 'suspended') audioCtx.resume();
    const now = audioCtx.currentTime;
    if (kind === 'rip') {
      [523.25, 659.25, 783.99, 1046.5].forEach((freq, idx) => {
        const osc = audioCtx.createOscillator(), g = audioCtx.createGain();
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(freq, now + idx * 0.065);
        g.gain.setValueAtTime(0.05, now + idx * 0.065);
        g.gain.exponentialRampToValueAtTime(0.0008, now + idx * 0.065 + 0.42);
        osc.connect(g); g.connect(audioCtx.destination);
        osc.start(now + idx * 0.065); osc.stop(now + idx * 0.065 + 0.45);
      });
      return;
    }
    const osc = audioCtx.createOscillator(), gain = audioCtx.createGain();
    osc.connect(gain); gain.connect(audioCtx.destination);
    if (kind === 'chime') {
      osc.type = 'triangle'; osc.frequency.setValueAtTime(523.25, now); osc.frequency.exponentialRampToValueAtTime(783.99, now + 0.16);
      gain.gain.setValueAtTime(0.055, now); gain.gain.exponentialRampToValueAtTime(0.0008, now + 0.36);
      osc.start(now); osc.stop(now + 0.38);
    } else {
      osc.type = 'sine'; osc.frequency.setValueAtTime(640, now); osc.frequency.exponentialRampToValueAtTime(240, now + 0.05);
      gain.gain.setValueAtTime(0.03, now); gain.gain.exponentialRampToValueAtTime(0.0008, now + 0.055);
      osc.start(now); osc.stop(now + 0.06);
    }
  } catch (_) {}
}

// -------- Live 60FPS GPU WebGL Domain-Warped Liquid Prism Shader --------
const VS = `attribute vec2 a_pos; varying vec2 v_uv; void main(){ v_uv=a_pos*0.5+0.5; gl_Position=vec4(a_pos,0.0,1.0); }`;
const FS = `
precision mediump float;
varying vec2 v_uv;
uniform float u_time;
uniform vec2 u_mouse;
uniform vec3 u_c1;
uniform vec3 u_c2;
uniform vec3 u_c3;
uniform vec3 u_c4;
uniform float u_frost;
uniform float u_seed;

float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float noise(vec2 p){
  vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f);
  return mix(mix(hash(i),hash(i+vec2(1,0)),f.x), mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x), f.y);
}
float fbm(vec2 p){
  float v=0.0, a=0.5; mat2 r=mat2(0.8,0.6,-0.6,0.8);
  for(int i=0;i<4;i++){ v+=a*noise(p); p=r*p*2.03; a*=0.5; }
  return v;
}
void main(){
  vec2 uv = v_uv;
  vec2 m = vec2(u_mouse.x, 1.0 - u_mouse.y);
  float dm = length(uv - m);
  vec2 warp = uv + (uv - m) * exp(-dm * 3.5) * 0.14;
  float t = u_time * 0.26 + u_seed;

  vec2 q = vec2(fbm(warp * 2.4 + vec2(t, -t * 0.6)), fbm(warp * 2.4 + vec2(-t * 0.5, t * 0.7) + 4.3));
  float f = fbm(warp * 2.5 + q * 1.9 + vec2(t * 0.35));
  float caustic = pow(1.0 - abs(sin((warp.y * 3.0 + f * 3.2) * 3.14159)), 4.0);

  vec3 col = mix(u_c1, u_c2, smoothstep(0.15, 0.78, f));
  col = mix(col, u_c3, smoothstep(0.42, 0.92, q.x * f * 1.5) * (u_frost > 0.5 ? 0.32 : 0.72));
  col = mix(col, u_c4, smoothstep(0.45, 0.96, q.y * (1.0 - f) * 1.7) * (u_frost > 0.5 ? 0.28 : 0.68));
  col += mix(u_c3, u_c4, 0.5) * caustic * (u_frost > 0.5 ? 0.14 : 0.28);
  col += u_c3 * exp(-dm * 4.2) * (u_frost > 0.5 ? 0.16 : 0.28);

  if (u_frost < 0.5) {
    vec2 gv = uv * 42.0;
    vec2 gid = floor(gv);
    vec2 gf = fract(gv) - 0.5;
    float rnd = hash(gid);
    float d = length(gf);
    float star = step(0.965, rnd) * smoothstep(0.18, 0.0, d) * (0.45 + 0.55 * sin(u_time * 2.6 + rnd * 40.0));
    col += vec3(0.92, 0.97, 1.0) * star * 0.85;
  }
  gl_FragColor = vec4(col, 1.0);
}`;

function hexRgb(hex) { const h = hex.replace('#',''); const n = parseInt(h, 16); return [((n>>16)&255)/255, ((n>>8)&255)/255, (n&255)/255]; }

function startShader(canvas, th, seed) {
  if (shaderRaf) { cancelAnimationFrame(shaderRaf); shaderRaf = null; }
  if (!canvas) return;
  const gl = canvas.getContext('webgl', { alpha: false, antialias: false, preserveDrawingBuffer: true });
  if (!gl) return;
  const comp = (t, s) => { const sh = gl.createShader(t); gl.shaderSource(sh, s); gl.compileShader(sh); return gl.getShaderParameter(sh, gl.COMPILE_STATUS) ? sh : null; };
  const vs = comp(gl.VERTEX_SHADER, VS), fs = comp(gl.FRAGMENT_SHADER, FS);
  if (!vs || !fs) return;
  const prog = gl.createProgram(); gl.attachShader(prog, vs); gl.attachShader(prog, fs); gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return;
  gl.useProgram(prog);
  const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1, 1,-1, -1,1, 1,1]), gl.STATIC_DRAW);
  const loc = gl.getAttribLocation(prog, 'a_pos'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);

  const uT = gl.getUniformLocation(prog,'u_time'), uM = gl.getUniformLocation(prog,'u_mouse');
  const u1 = gl.getUniformLocation(prog,'u_c1'), u2 = gl.getUniformLocation(prog,'u_c2');
  const u3 = gl.getUniformLocation(prog,'u_c3'), u4 = gl.getUniformLocation(prog,'u_c4');
  const uF = gl.getUniformLocation(prog,'u_frost'), uS = gl.getUniformLocation(prog,'u_seed');

  const cs = th.shader.map(hexRgb);
  canvas.width = Math.max(240, Math.floor(canvas.clientWidth * 0.65));
  canvas.height = Math.max(300, Math.floor(canvas.clientHeight * 0.65));
  gl.viewport(0, 0, canvas.width, canvas.height);

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches || document.body.classList.contains('screenshot-settled');
  const t0 = performance.now();
  function frame(now) {
    if (!document.body.contains(canvas)) return;
    gl.uniform1f(uT, (now - t0) / 1000.0);
    gl.uniform2f(uM, currentTilt.mx, currentTilt.my);
    gl.uniform3fv(u1, cs[0]); gl.uniform3fv(u2, cs[1]); gl.uniform3fv(u3, cs[2]); gl.uniform3fv(u4, cs[3]);
    gl.uniform1f(uF, th.frost ? 1.0 : 0.0);
    gl.uniform1f(uS, seed);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    if (!reduced) shaderRaf = requestAnimationFrame(frame);
  }
  shaderRaf = requestAnimationFrame(frame);
}

function burstSparks(canvas, c1, c2, count) {
  if (particleRaf) { cancelAnimationFrame(particleRaf); particleRaf = null; }
  if (!canvas || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const ctx = canvas.getContext('2d');
  const w = canvas.width = canvas.clientWidth || 540, h = canvas.height = canvas.clientHeight || 640;
  const cols = [c1, c2, '#ffffff', '#fde047'];
  const pts = Array.from({ length: count || 36 }, () => {
    const a = Math.random() * Math.PI * 2, sp = 1.6 + Math.random() * 5.2;
    return { x: w * (0.3 + Math.random()*0.4), y: h * (0.28 + Math.random()*0.28), vx: Math.cos(a)*sp, vy: Math.sin(a)*sp - 1.2, r: 1.5 + Math.random()*2.8, life: 1, dec: 0.013 + Math.random()*0.015, col: cols[Math.floor(Math.random()*cols.length)] };
  });
  function step() {
    if (!document.body.contains(canvas)) return;
    ctx.clearRect(0, 0, w, h);
    let alive = 0;
    for (const p of pts) {
      if (p.life <= 0) continue; alive++;
      p.x += p.vx; p.y += p.vy; p.vy += 0.055; p.vx *= 0.985; p.life -= p.dec;
      ctx.globalAlpha = Math.max(0, p.life); ctx.fillStyle = p.col;
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI*2); ctx.fill();
    }
    ctx.globalAlpha = 1;
    if (alive > 0) particleRaf = requestAnimationFrame(step);
  }
  particleRaf = requestAnimationFrame(step);
}

function attachSpringTilt(shellEl, cardEl, strong) {
  if (tiltRaf) { cancelAnimationFrame(tiltRaf); tiltRaf = null; }
  targetTilt = { rx: 0, ry: 0, mx: 0.5, my: 0.35 };
  currentTilt = { rx: 0, ry: 0, mx: 0.5, my: 0.35 };
  const mX = strong ? 10 : 6, mY = strong ? 12 : 7.5;
  shellEl.addEventListener('mousemove', (e) => {
    const r = shellEl.getBoundingClientRect();
    const x = Math.max(0, Math.min(1, (e.clientX - r.left) / r.width));
    const y = Math.max(0, Math.min(1, (e.clientY - r.top) / r.height));
    targetTilt.mx = x; targetTilt.my = y;
    targetTilt.rx = (0.5 - y) * mX; targetTilt.ry = (x - 0.5) * mY;
  });
  shellEl.addEventListener('mouseleave', () => { targetTilt.rx = 0; targetTilt.ry = 0; targetTilt.mx = 0.5; targetTilt.my = 0.35; });
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches || document.body.classList.contains('screenshot-settled');
  function loop() {
    if (!document.body.contains(shellEl)) return;
    currentTilt.rx += (targetTilt.rx - currentTilt.rx) * 0.12;
    currentTilt.ry += (targetTilt.ry - currentTilt.ry) * 0.12;
    currentTilt.mx += (targetTilt.mx - currentTilt.mx) * 0.14;
    currentTilt.my += (targetTilt.my - currentTilt.my) * 0.14;
    if (!reduced) shellEl.style.transform = `rotateX(${currentTilt.rx.toFixed(2)}deg) rotateY(${currentTilt.ry.toFixed(2)}deg)`;
    cardEl.style.setProperty('--mx', (currentTilt.mx * 100).toFixed(1) + '%');
    cardEl.style.setProperty('--my', (currentTilt.my * 100).toFixed(1) + '%');
    cardEl.style.setProperty('--px', (currentTilt.mx * 100).toFixed(1) + '%');
    cardEl.style.setProperty('--py', (currentTilt.my * 100).toFixed(1) + '%');
    tiltRaf = requestAnimationFrame(loop);
  }
  tiltRaf = requestAnimationFrame(loop);
}

function animateCounters(root) {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  root.querySelectorAll('[data-count-tok]').forEach((el) => {
    const target = Number(el.getAttribute('data-count-tok') || 0); if (!target) return;
    const t0 = performance.now(), dur = 780;
    function tick(now) {
      const p = Math.min(1, (now - t0) / dur);
      el.textContent = fmtTok(target * (1 - Math.pow(1 - p, 4)));
      if (p < 1) requestAnimationFrame(tick); else el.textContent = fmtTok(target);
    }
    requestAnimationFrame(tick);
  });
}

// -------- 3D Isometric Neon Compute City Engine (Card 12 + 2560x1440 Wallpaper) --------
function prepareSkylineGrid() {
  const daysMap = (DATA.heatmap && DATA.heatmap.days) || {};
  const peakDate = (DATA.heatmap && DATA.heatmap.peak_day && DATA.heatmap.peak_day.date) || '';
  const keys = Object.keys(daysMap).sort();
  if (!keys.length) return { cells: [], cols: 1, rows: 7, peakDate };
  const f = keys[0].split('-').map(Number), l = keys[keys.length - 1].split('-').map(Number);
  const start = new Date(f[0], f[1] - 1, f[2]);
  start.setDate(start.getDate() - ((start.getDay() + 6) % 7));
  const end = new Date(l[0], l[1] - 1, l[2]);
  const maxVal = Math.max(...Object.values(daysMap).map(v => v.t || v.n || 0), 1);

  const cells = [];
  let cur = new Date(start), col = 0;
  while (cur <= end) {
    for (let row = 0; row < 7; row++) {
      const ds = `${cur.getFullYear()}-${String(cur.getMonth()+1).padStart(2,'0')}-${String(cur.getDate()).padStart(2,'0')}`;
      const info = daysMap[ds];
      const v = info ? (info.t || info.n || 0) : 0;
      // Log-compressed height so normal busy days look like lively skyscrapers while peak still towers
      const norm = v > 0 ? Math.pow(Math.log1p(v) / Math.log1p(maxVal), 1.45) : 0;
      cells.push({ col, row, ds, v, norm, isPeak: ds === peakDate });
      cur.setDate(cur.getDate() + 1);
    }
    col++;
  }
  return { cells, cols: Math.max(col, 1), rows: 7, peakDate };
}

function drawIsometricCity(ctx, W, H, th, progress, parallaxX, parallaxY, isWallpaper) {
  const grid = prepareSkylineGrid();
  const c = th.city;
  ctx.clearRect(0, 0, W, H);

  if (isWallpaper) {
    const bg = ctx.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, th.bgHex[0]);
    bg.addColorStop(0.55, th.bgHex[1]);
    bg.addColorStop(1, th.frost ? '#dbeafe' : '#050814');
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, W, H);

    // Horizon glow
    const rad = ctx.createRadialGradient(W * 0.56, H * 0.44, 40, W * 0.56, H * 0.44, W * 0.45);
    rad.addColorStop(0, th.accHex + (th.frost ? '28' : '38'));
    rad.addColorStop(0.5, th.a2 + (th.frost ? '16' : '22'));
    rad.addColorStop(1, 'transparent');
    ctx.fillStyle = rad;
    ctx.fillRect(0, 0, W, H);

    // Subtle stars on dark themes
    if (!th.frost) {
      for (let i = 0; i < 160; i++) {
        const sx = ((Math.sin(i * 78.233) * 43758.5453) % 1 + 1) % 1 * W;
        const sy = ((Math.sin(i * 19.193) * 19283.1234) % 1 + 1) % 1 * H * 0.52;
        const sr = 0.8 + (i % 3) * 0.7;
        ctx.fillStyle = `rgba(255,255,255,${0.25 + (i % 5) * 0.12})`;
        ctx.beginPath(); ctx.arc(sx, sy, sr, 0, Math.PI * 2); ctx.fill();
      }
    }
  } else {
    const bg = ctx.createLinearGradient(0, 0, 0, H);
    bg.addColorStop(0, th.frost ? 'rgba(224,231,255,0.4)' : 'rgba(6,11,26,0.55)');
    bg.addColorStop(1, th.frost ? 'rgba(191,219,254,0.35)' : 'rgba(15,23,42,0.85)');
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, W, H);
  }

  const cols = grid.cols;
  const tileW = Math.min(W / (cols + 10) * 1.45, isWallpaper ? 44 : 18);
  const tileH = tileW * 0.52;
  const maxTowerH = isWallpaper ? H * 0.42 : H * 0.56;
  const ox = W * 0.5 + (parallaxX || 0);
  const oy = (isWallpaper ? H * 0.64 : H * 0.68) + (parallaxY || 0);

  function iso(col, row) {
    const x = ox + (col - cols / 2) * (tileW * 0.56) - (row - 3.5) * (tileW * 0.72);
    const y = oy + (col - cols / 2) * (tileH * 0.46) + (row - 3.5) * (tileH * 0.64);
    return [x, y];
  }

  // Draw isometric base grid platform
  const [p0x, p0y] = iso(-0.5, -0.5);
  const [p1x, p1y] = iso(cols - 0.5, -0.5);
  const [p2x, p2y] = iso(cols - 0.5, 6.5);
  const [p3x, p3y] = iso(-0.5, 6.5);
  ctx.beginPath();
  ctx.moveTo(p0x, p0y); ctx.lineTo(p1x, p1y); ctx.lineTo(p2x, p2y); ctx.lineTo(p3x, p3y); ctx.closePath();
  ctx.fillStyle = th.frost ? 'rgba(37,99,235,0.08)' : 'rgba(15,23,42,0.72)';
  ctx.fill();
  ctx.strokeStyle = c.grid;
  ctx.lineWidth = isWallpaper ? 2 : 1;
  ctx.stroke();

  // Painter's algorithm: sort back-to-front by (col + row)
  const ordered = grid.cells.slice().sort((a, b) => (a.col + a.row) - (b.col + b.row));
  const hw = tileW * 0.25, hh = tileH * 0.28;
  let peakTopPt = null;

  for (const cell of ordered) {
    const [bx, by] = iso(cell.col, cell.row);
    if (cell.v <= 0) {
      ctx.fillStyle = th.frost ? 'rgba(15,23,42,0.08)' : 'rgba(148,163,184,0.14)';
      ctx.beginPath();
      ctx.moveTo(bx, by - hh); ctx.lineTo(bx + hw, by); ctx.lineTo(bx, by + hh); ctx.lineTo(bx - hw, by); ctx.closePath();
      ctx.fill();
      continue;
    }

    const h = Math.max(isWallpaper ? 8 : 3.5, cell.norm * maxTowerH * progress);
    const ty = by - h;
    if (cell.isPeak) peakTopPt = [bx, ty, cell];

    // Left face
    ctx.beginPath();
    ctx.moveTo(bx - hw, by); ctx.lineTo(bx, by + hh); ctx.lineTo(bx, ty + hh); ctx.lineTo(bx - hw, ty); ctx.closePath();
    ctx.fillStyle = cell.isPeak ? c.peakL : c.left;
    ctx.globalAlpha = cell.isPeak ? 0.98 : (0.55 + cell.norm * 0.45);
    ctx.fill();

    // Right face
    ctx.beginPath();
    ctx.moveTo(bx + hw, by); ctx.lineTo(bx, by + hh); ctx.lineTo(bx, ty + hh); ctx.lineTo(bx + hw, ty); ctx.closePath();
    ctx.fillStyle = cell.isPeak ? c.peakR : c.right;
    ctx.globalAlpha = cell.isPeak ? 0.98 : (0.65 + cell.norm * 0.35);
    ctx.fill();

    // Top glowing cap
    ctx.beginPath();
    ctx.moveTo(bx, ty - hh); ctx.lineTo(bx + hw, ty); ctx.lineTo(bx, ty + hh); ctx.lineTo(bx - hw, ty); ctx.closePath();
    ctx.fillStyle = cell.isPeak ? c.peakTop : (cell.norm > 0.72 ? th.a2 : c.top);
    ctx.globalAlpha = 1;
    ctx.fill();

    // Beacon beam on peak skyscraper
    if (cell.isPeak) {
      const beamG = ctx.createLinearGradient(bx, ty, bx, ty - (isWallpaper ? 240 : 75));
      beamG.addColorStop(0, 'rgba(254, 240, 138, 0.85)');
      beamG.addColorStop(1, 'rgba(254, 240, 138, 0)');
      ctx.strokeStyle = beamG;
      ctx.lineWidth = isWallpaper ? 5 : 2.2;
      ctx.beginPath(); ctx.moveTo(bx, ty - hh); ctx.lineTo(bx, ty - (isWallpaper ? 240 : 75)); ctx.stroke();
    }
  }
  ctx.globalAlpha = 1;

  if (peakTopPt) {
    const [px, py, pcell] = peakTopPt;
    ctx.fillStyle = th.frost ? '#0f172a' : '#fef08a';
    ctx.font = (isWallpaper ? '800 24px' : '800 10.5px') + ' ui-monospace, monospace';
    ctx.textAlign = 'center';
    ctx.fillText(`★ ${pcell.ds.slice(5)} · ${fmtTok(pcell.v)}`, px, Math.max(isWallpaper ? 70 : 18, py - (isWallpaper ? 44 : 18)));
    ctx.textAlign = 'left';
  }

  if (isWallpaper) {
    const m = DATA.macro, meta = DATA.meta;
    ctx.fillStyle = th.fgHex;
    ctx.font = '900 58px -apple-system, "PingFang SC", sans-serif';
    ctx.fillText(`${meta.year} AI COMPUTE SKYLINE`, 110, 140);
    ctx.fillStyle = th.accHex;
    ctx.font = '700 28px ui-monospace, monospace';
    ctx.fillText(`${fmtTok(m.total_tokens)} TOKENS  ·  ${m.active_days} ACTIVE TOWERS  ·  PEAK ${DATA.heatmap.peak_day.date} (${fmtTok(DATA.heatmap.peak_day.tokens)})`, 110, 194);
    ctx.fillStyle = th.fgHex; ctx.globalAlpha = 0.62;
    ctx.font = '600 24px ui-monospace, monospace';
    ctx.fillText(`${DATA.persona.title}  ·  ${DATA.rpg_stats ? DATA.rpg_stats.rarity + ' POWER ' + fmtNum(DATA.rpg_stats.power_level) : ''}  ·  ai-year-wrapped (${th.name})`, 110, H - 82);
    ctx.globalAlpha = 1;
  }
}

function startSkylineAnim(canvas, th) {
  if (skylineRaf) { cancelAnimationFrame(skylineRaf); skylineRaf = null; }
  if (!canvas) return;
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  const w = canvas.clientWidth || 480, h = canvas.clientHeight || 248;
  canvas.width = w * dpr; canvas.height = h * dpr;
  const ctx = canvas.getContext('2d');
  ctx.scale(dpr, dpr);
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches || document.body.classList.contains('screenshot-settled');
  const t0 = performance.now();
  function tick(now) {
    if (!document.body.contains(canvas)) return;
    const p = reduced ? 1 : Math.min(1, (now - t0) / 850);
    const ease = 1 - Math.pow(1 - p, 3);
    const px = (currentTilt.mx - 0.5) * 18, py = (currentTilt.my - 0.5) * 10;
    drawIsometricCity(ctx, w, h, th, ease, px, py, false);
    if (!reduced) skylineRaf = requestAnimationFrame(tick);
  }
  skylineRaf = requestAnimationFrame(tick);
}

let lastExportDataUrl = '';
async function deliverExportedPng(dataUrl, filename, label) {
  lastExportDataUrl = dataUrl;
  let copied = false;
  try {
    if (navigator.clipboard && navigator.clipboard.write && window.ClipboardItem) {
      const res = await fetch(dataUrl);
      const blob = await res.blob();
      await navigator.clipboard.write([new ClipboardItem({ 'image/png': blob })]);
      copied = true;
    }
  } catch (_) {}

  const inIframe = (() => { try { return window.self !== window.top; } catch (_) { return true; } })();
  if (!inIframe) {
    try {
      const a = document.createElement('a');
      a.download = filename; a.href = dataUrl;
      document.body.appendChild(a); a.click(); a.remove();
    } catch (_) {}
  }

  if (copied) {
    showToast(inIframe ? `已复制「${label}」高清图到剪贴板！` : `已保存「${filename}」并复制高清图到剪贴板！`);
    return;
  }
  if (!inIframe) {
    showToast(`已保存高清 PNG：${filename}`);
    return;
  }
  // Fallback preview modal ONLY when inside a sandboxed iframe and clipboard write was blocked
  const img = document.getElementById('expImg');
  const dl = document.getElementById('expDownloadLink');
  const ttl = document.getElementById('expTitle');
  if (img) img.src = dataUrl;
  if (dl) { dl.href = dataUrl; dl.download = filename; }
  if (ttl) ttl.textContent = label + ' · ' + filename;
  const modal = document.getElementById('exportModal');
  if (modal) modal.classList.remove('hidden');
}
function closeExportModal() {
  const modal = document.getElementById('exportModal');
  if (modal) modal.classList.add('hidden');
}
async function copyExportedImage() {
  if (!lastExportDataUrl) return;
  try {
    const res = await fetch(lastExportDataUrl);
    const blob = await res.blob();
    await navigator.clipboard.write([new ClipboardItem({ 'image/png': blob })]);
    showToast('已复制高清 PNG 到剪贴板，可直接粘贴！');
    closeExportModal();
  } catch (_) {
    showToast('当前窗口限制剪贴板写入，请直接右键图片「拷贝图像 / 存储图像」');
  }
}

async function exportSkylineWallpaper() {
  const th = THEMES[themeKey];
  const W = 2560, H = 1440;
  const canvas = document.createElement('canvas');
  canvas.width = W; canvas.height = H;
  const ctx = canvas.getContext('2d');
  drawIsometricCity(ctx, W, H, th, 1.0, 0, 0, true);
  const fn = `ai-compute-skyline-${DATA.meta.year}-${themeKey}-2560x1440.png`;
  await deliverExportedPng(canvas.toDataURL('image/png'), fn, `3D 算力天际线壁纸 2560×1440（${th.name}）`);
}

// -------- Inline SVG Visuals --------
function buildEvolutionSvg(evoMonths, th) {
  if (!evoMonths || evoMonths.length < 2) return '<div class="p-sub">样本月份较少，暂无月度趋势曲线。</div>';
  const w = 440, h = 156, pL = 22, pR = 22, pT = 24, pB = 24;
  const maxTools = Math.max(...evoMonths.map(x => x.tools_per_prompt), 1);
  const maxTok = Math.max(...evoMonths.map(x => x.tokens_per_prompt), 1);
  const step = (w - pL - pR) / Math.max(evoMonths.length - 1, 1);
  const ptsTools = evoMonths.map((x, i) => ({ x: pL + i * step, y: pT + (1 - x.tools_per_prompt / maxTools) * (h - pT - pB), v: x.tools_per_prompt, m: x.month }));
  const ptsTok = evoMonths.map((x, i) => ({ x: pL + i * step, y: pT + (1 - x.tokens_per_prompt / maxTok) * (h - pT - pB) }));
  const dTools = ptsTools.map((p, i) => (i===0?'M':'L')+p.x.toFixed(1)+','+p.y.toFixed(1)).join(' ');
  const dArea = dTools + ` L${ptsTools[ptsTools.length-1].x.toFixed(1)},${h-pB} L${ptsTools[0].x.toFixed(1)},${h-pB} Z`;
  const dTok = ptsTok.map((p, i) => (i===0?'M':'L')+p.x.toFixed(1)+','+p.y.toFixed(1)).join(' ');
  const txtCol = th.frost ? '#334155' : 'rgba(226,232,240,0.82)';

  return `<svg viewBox="0 0 ${w} ${h}" style="width:100%;height:auto;display:block;">
    <defs><linearGradient id="evArea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="${th.a1}" stop-opacity="0.45"/><stop offset="100%" stop-color="${th.a1}" stop-opacity="0.02"/>
    </linearGradient></defs>
    <path d="${dArea}" fill="url(#evArea)"/>
    <path class="svg-draw" d="${dTok}" fill="none" stroke="${th.a2}" stroke-width="2" stroke-dasharray="5 4" opacity="0.88"/>
    <path class="svg-draw" d="${dTools}" fill="none" stroke="${th.a1}" stroke-width="3" stroke-linejoin="round"/>
    ${ptsTools.map((p, i) => `
      <circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="${i === ptsTools.length - 1 ? 5.2 : 3.4}" fill="${i === ptsTools.length - 1 ? '#fde047' : th.a1}"/>
      <text x="${p.x.toFixed(1)}" y="${(p.y - 9).toFixed(1)}" text-anchor="middle" fill="${txtCol}" font-size="10.5" font-weight="800" font-family="ui-monospace,monospace">${p.v}x</text>
      <text x="${p.x.toFixed(1)}" y="${h - 5}" text-anchor="middle" fill="${txtCol}" font-size="10">${p.m.slice(5)}月</text>`).join('')}
  </svg>`;
}

function buildAutoChainSvg(steps, th) {
  const nodes = 14;
  let dots = '';
  for (let i = 0; i < nodes; i++) {
    const x = 16 + i * 31.5;
    const isEnd = i === 0 || i === nodes - 1;
    dots += `<circle cx="${x}" cy="24" r="${isEnd ? 6.5 : 3.5}" fill="${i === 0 ? '#fde047' : (i === nodes - 1 ? '#34d399' : th.a1)}"/>`;
  }
  return `<svg viewBox="0 0 442 48" style="width:100%;height:auto;display:block;">
    <line x1="16" y1="24" x2="426" y2="24" stroke="${th.a1}" stroke-opacity="0.35" stroke-width="2.5" stroke-dasharray="4 4"/>
    <line class="svg-draw" x1="16" y1="24" x2="426" y2="24" stroke="${th.a2}" stroke-width="2.8"/>
    ${dots}
    <text x="16" y="44" fill="${th.frost ? '#334155' : '#fde047'}" font-size="9.5" font-weight="800">人类发指令</text>
    <text x="221" y="12" text-anchor="middle" fill="${th.frost ? '#2563eb' : th.a1}" font-size="10" font-weight="800" font-family="ui-monospace,monospace">← 连续自主调工具 ${fmtNum(steps)} 次，全程零打断 →</text>
    <text x="426" y="44" text-anchor="end" fill="#34d399" font-size="9.5" font-weight="800">完工交付</text>
  </svg>`;
}

function buildEcgSvg(th) {
  return `<svg viewBox="0 0 420 56" style="width:100%;height:46px;display:block;">
    <path class="svg-draw" d="M0,30 L70,30 L85,22 L95,38 L108,8 L122,50 L135,24 L152,30 L215,30 L228,16 L240,46 L252,6 L266,52 L280,26 L295,30 L420,30"
      fill="none" stroke="${th.a2}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
  </svg>`;
}

function buildOrbitalSvg(pct, th) {
  const r = 42, circ = 2 * Math.PI * r, p = Math.max(4, Math.min(100, Number(pct || 0)));
  const dash = (circ * p / 100).toFixed(1);
  const innerBg = th.frost ? 'rgba(255,255,255,0.85)' : 'rgba(6,10,24,0.75)';
  const numCol = th.frost ? '#09090b' : '#ffffff';
  return `<svg viewBox="0 0 120 120" class="orbit-core">
    <defs><linearGradient id="pOrb" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="${th.a1}"/><stop offset="60%" stop-color="${th.a2}"/><stop offset="100%" stop-color="#fde047"/>
    </linearGradient></defs>
    <g class="orbit-cw">
      <circle cx="60" cy="60" r="54" fill="none" stroke="${th.a1}" stroke-opacity="0.35" stroke-width="1.3" stroke-dasharray="6 8"/>
      <circle cx="60" cy="6" r="3.6" fill="${th.a1}"/>
    </g>
    <g class="orbit-ccw">
      <circle cx="60" cy="60" r="47" fill="none" stroke="${th.a2}" stroke-opacity="0.3" stroke-width="1" stroke-dasharray="3 9"/>
      <circle cx="60" cy="107" r="2.8" fill="${th.a2}"/>
    </g>
    <circle cx="60" cy="60" r="${r}" fill="${innerBg}" stroke="rgba(148,163,184,0.22)" stroke-width="7"/>
    <circle cx="60" cy="60" r="${r}" fill="none" stroke="url(#pOrb)" stroke-width="7" stroke-linecap="round"
      stroke-dasharray="${dash} ${circ.toFixed(1)}" transform="rotate(-90 60 60)">
      <animate attributeName="stroke-dasharray" from="0 ${circ.toFixed(1)}" to="${dash} ${circ.toFixed(1)}" dur="0.9s" fill="freeze"/>
    </circle>
    <text x="60" y="56" text-anchor="middle" fill="${numCol}" font-size="18" font-weight="900" font-family="ui-monospace,monospace">${p.toFixed(1)}%</text>
    <text x="60" y="72" text-anchor="middle" fill="${th.a1}" font-size="9" font-weight="800" letter-spacing="1">NO.1 SHARE</text>
  </svg>`;
}

function buildPolarClockSvg(hourly, th) {
  const cx = 120, cy = 120, innerR = 32, maxR = 86, maxV = Math.max(...hourly, 1);
  let spokes = '';
  for (let h = 0; h < 24; h++) {
    const ang = ((h/24)*360 - 90) * Math.PI / 180;
    const r = innerR + (hourly[h]/maxV) * (maxR - innerR);
    const isNight = (h >= 23 || h < 5);
    spokes += `<line x1="${(cx+Math.cos(ang)*innerR).toFixed(1)}" y1="${(cy+Math.sin(ang)*innerR).toFixed(1)}"
      x2="${(cx+Math.cos(ang)*r).toFixed(1)}" y2="${(cy+Math.sin(ang)*r).toFixed(1)}"
      stroke="${isNight ? th.a2 : th.a1}" stroke-width="5.5" stroke-linecap="round" opacity="${hourly[h]>0?0.94:0.16}"/>`;
  }
  const lblCol = th.frost ? '#334155' : '#cbd5e1';
  const labels = [[0,'00'],[6,'06'],[12,'12'],[18,'18']].map(([h,txt]) => {
    const ang = ((h/24)*360 - 90) * Math.PI / 180;
    return `<text x="${(cx+Math.cos(ang)*105).toFixed(1)}" y="${(cy+Math.sin(ang)*105+4).toFixed(1)}" text-anchor="middle" fill="${lblCol}" font-size="11" font-weight="800" font-family="ui-monospace,monospace">${txt}</text>`;
  }).join('');
  return `<svg viewBox="0 0 240 240" style="width:194px;height:194px;margin:0 auto;display:block;">
    <defs><linearGradient id="pSw" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="${th.a1}" stop-opacity="0.42"/><stop offset="100%" stop-color="${th.a2}" stop-opacity="0"/></linearGradient></defs>
    <g class="radar-sweep-g"><path d="M120,120 L120,28 A92,92 0 0,1 186,55 Z" fill="url(#pSw)"/></g>
    <circle cx="${cx}" cy="${cy}" r="${maxR}" fill="none" stroke="rgba(148,163,184,0.22)" stroke-dasharray="3 3"/>
    <circle cx="${cx}" cy="${cy}" r="${innerR}" fill="rgba(56,189,248,0.12)" stroke="${th.a1}" stroke-opacity="0.45"/>
    ${spokes}${labels}
    <text x="${cx}" y="${cy+4}" text-anchor="middle" fill="${th.fgHex}" font-size="11" font-weight="800" font-family="ui-monospace,monospace">24H</text>
  </svg>`;
}

function buildCalendarHeatmapSvg(daysMap, peakDate, th) {
  const keys = Object.keys(daysMap || {}).sort();
  if (!keys.length) return '<div class="p-sub">暂无日历数据</div>';
  const firstParts = keys[0].split('-').map(Number);
  const lastParts = keys[keys.length - 1].split('-').map(Number);
  const startMonthDate = new Date(firstParts[0], firstParts[1] - 1, 1);
  const startMonOffset = (startMonthDate.getDay() + 6) % 7;
  const gridStart = new Date(startMonthDate);
  gridStart.setDate(gridStart.getDate() - startMonOffset);

  const endDate = new Date(lastParts[0], lastParts[1] - 1, lastParts[2]);
  const endSunOffset = (7 - ((endDate.getDay() + 6) % 7) - 1);
  const gridEnd = new Date(endDate);
  gridEnd.setDate(gridEnd.getDate() + endSunOffset);

  const nzVals = Object.values(daysMap).map(v => v.t || v.n || 0).filter(v => v > 0).sort((a, b) => a - b);
  const q1 = nzVals[Math.floor(nzVals.length * 0.25)] || 1;
  const q2 = nzVals[Math.floor(nzVals.length * 0.52)] || 2;
  const q3 = nzVals[Math.floor(nzVals.length * 0.78)] || 3;
  const q4 = nzVals[Math.floor(nzVals.length * 0.92)] || 4;

  const ramps = {
    obsidian: ['rgba(148,163,184,0.12)', '#172e54', '#0e5a8a', '#06b6d4', '#67e8f9', '#f472b6'],
    ember:    ['rgba(148,163,184,0.12)', '#3b1518', '#7c2d12', '#ea580c', '#fb923c', '#fde047'],
    frost:    ['rgba(15,23,42,0.06)',    '#dbeafe', '#93c5fd', '#3b82f6', '#1d4ed8', '#7c3aed'],
  };
  const ramp = ramps[themeKey] || ramps.obsidian;

  const padL = 22, padT = 20, cell = 10.5, gap = 2.6, pitch = cell + gap;
  const dowNames = ['一', '', '三', '', '五', '', '日'];
  const wdFull = ['周一', '周二', '周三', '周四', '周五', '周六', '周日'];
  const lblCol = th.frost ? '#475569' : 'rgba(203,213,225,0.75)';

  let rects = '', monthLabels = '', lastMonth = -1, col = 0;
  let cur = new Date(gridStart);
  while (cur <= gridEnd) {
    for (let row = 0; row < 7; row++) {
      const y = cur.getFullYear(), mo = cur.getMonth() + 1, da = cur.getDate();
      const ds = `${y}-${String(mo).padStart(2,'0')}-${String(da).padStart(2,'0')}`;
      const cx = padL + col * pitch, cy = padT + row * pitch;
      if (row === 0 && mo !== lastMonth && cur >= startMonthDate) {
        monthLabels += `<text x="${cx.toFixed(1)}" y="12" fill="${lblCol}" font-size="9.5" font-weight="700">${mo}月</text>`;
        lastMonth = mo;
      }
      const inRange = cur >= startMonthDate && cur <= endDate;
      if (inRange) {
        const info = daysMap[ds];
        const v = info ? (info.t || info.n || 0) : 0;
        const turns = info ? (info.n || 0) : 0;
        const sess = info ? (info.s || 0) : 0;
        const lvl = v === 0 ? 0 : (v <= q1 ? 1 : (v <= q2 ? 2 : (v <= q3 ? 3 : (v <= q4 ? 4 : 5))));
        const isPeak = ds === peakDate;
        const fill = isPeak ? '#fde047' : ramp[lvl];
        rects += `<rect x="${cx.toFixed(1)}" y="${cy.toFixed(1)}" width="${cell}" height="${cell}" rx="2.4"
          fill="${fill}" style="cursor:pointer;" ${isPeak ? 'stroke="#ffffff" stroke-width="1.4"' : ''}
          onmouseenter="showStreakDay('${ds}','${wdFull[row]}',${v},${turns},${sess})"
          onclick="event.stopPropagation();showStreakDay('${ds}','${wdFull[row]}',${v},${turns},${sess})">
          <title>${ds} (${wdFull[row]}): ${fmtTok(v)} Tokens · ${sess} 会话</title></rect>`;
        if (isPeak) {
          rects += `<rect x="${(cx - 2.5).toFixed(1)}" y="${(cy - 2.5).toFixed(1)}" width="${(cell + 5).toFixed(1)}" height="${(cell + 5).toFixed(1)}" rx="4" fill="none" stroke="#fde047" stroke-width="1.2" opacity="0.75">
            <animate attributeName="opacity" values="0.9;0.2;0.9" dur="2s" repeatCount="indefinite"/>
          </rect>`;
        }
      }
      cur.setDate(cur.getDate() + 1);
    }
    col++;
  }
  let dowAxis = '';
  dowNames.forEach((lbl, r) => {
    if (!lbl) return;
    dowAxis += `<text x="2" y="${(padT + r * pitch + 8.5).toFixed(1)}" fill="${lblCol}" font-size="8.8" font-weight="600">${lbl}</text>`;
  });
  const totalW = padL + col * pitch + 6, totalH = padT + 7 * pitch + 4;
  const legendSwatches = ramp.map(c => `<span style="width:9px;height:9px;border-radius:2px;background:${c};display:inline-block;"></span>`).join('');
  return `
    <div style="overflow-x:auto;padding-bottom:2px;">
      <svg viewBox="0 0 ${totalW.toFixed(1)} ${totalH.toFixed(1)}" style="width:100%;min-width:420px;height:auto;display:block;">
        ${monthLabels}${dowAxis}${rects}
      </svg>
    </div>
    <div style="display:flex;align-items:center;justify-content:space-between;margin-top:8px;font-size:10.5px;opacity:.76;">
      <span>周一至周日真实日历 · 悬停或点击任意日期查看明细</span>
      <span style="display:inline-flex;align-items:center;gap:4px;">少 ${legendSwatches} 多</span>
    </div>`;
}

function showStreakDay(ds, wd, tok, turns, sess) {
  const el = document.getElementById('streakTip');
  if (el) el.innerHTML = `<b class="accent-txt">${ds} (${wd})</b>  ·  <b>${fmtTok(tok)}</b> Tokens  ·  ${fmtNum(sess)} 场会话  ·  ${fmtNum(turns)} 轮交互`;
}

function buildCrewDetailHtml(crew, idx) {
  const m = (crew.members || [])[idx]; if (!m) return '';
  return `
    <div class="mono accent-txt" style="font-size:12.5px;font-weight:800;">
      ${esc(m.name)}  ·  ${m.active_days} 活跃天  ·  ${fmtNum(m.turns)} 轮交互
    </div>
    <div style="font-size:12.5px;line-height:1.58;margin-top:5px;">
      加入：<b>${fmtMd(m.first_day)}</b> · 累计吞吐 <b class="mono">${fmtTok(m.tokens)}</b> Tokens · 最常搭档 <b class="mono">${esc(m.top_model)}</b>（黄金时段 ${esc(m.peak_window)}）。
    </div>`;
}
function selectCrew(idx) {
  selectedCrewIdx = idx; playSfx('tick');
  document.querySelectorAll('.crew-tab').forEach((t, i) => t.classList.toggle('active', i === idx));
  const box = document.getElementById('crewDetailBox');
  if (box) box.innerHTML = buildCrewDetailHtml(DATA.crew_assembly || {}, idx);
}

function ripBoosterPack(e) {
  if (e) e.stopPropagation();
  const ov = document.getElementById('packOverlay');
  if (!ov || ov.classList.contains('ripping')) return;
  ov.classList.add('ripping');
  packRevealed = true;
  playSfx('rip');
  const th = THEMES[themeKey];
  burstSparks(document.getElementById('fxCanvas'), '#fde047', th.a1, 72);
  setTimeout(() => { if (ov && ov.parentNode) ov.remove(); }, 680);
}
function resetBoosterPack(e) {
  if (e) e.stopPropagation();
  packRevealed = false;
  renderAll();
}

// -------- 16 Ultimate Viral Chapters --------
function getCards() {
  const th = THEMES[themeKey];
  const m = DATA.macro, meta = DATA.meta;
  const harnesses = DATA.harnesses || [], models = DATA.models || [], dramas = DATA.provider_dramas || [];
  const hm = DATA.heatmap, circ = DATA.circadian, projects = DATA.projects || [], tb = DATA.toolbelt;
  const epics = DATA.epics, persona = DATA.persona, crew = DATA.crew_assembly || { members: [] };
  const evo = DATA.co_evolution || { months: [], stages: [], tools_leverage_gain: 1, tokens_leverage_gain: 1, total_bg_agents: 0 };
  const syc = DATA.sycophancy || { total: 0, by_provider: [], by_phrase: [] };
  const auto = DATA.autonomy || { total_runs: 0, runs_20plus: 0, max_run: null };
  const fric = DATA.friction || { debug_loop_count: 0, max_debug_loop: null, rage_quit_count: 0, top_rage_quit: null };
  const hop = DATA.model_hopping || { max_models_in_day: 0, date: '—', models: [], days_3plus_models: 0 };
  const term = DATA.terminal_stack || { top_commands: [], total_shell_cmds: 0, top_extensions: [], total_file_edits: 0, keystrokes_saved_k: 0 };
  const eng = DATA.energy_footprint || { kwh: 0, macbook_charges: 0, ev_charges: 0, water_bottles_500ml: 0 };
  const rpg = DATA.rpg_stats || { rarity: 'SR', power_level: 1000, attrs: [] };

  const topModel = models[0] || { name: '—', provider: '—', tokens: 0, turns: 0, share_pct: 0 };
  const topSession = (epics.top_by_tokens || [])[0];
  const totalBar = Math.max(1, m.input_tokens + m.output_tokens + m.cache_read_tokens + m.cache_write_tokens);
  const pCr = (m.cache_read_tokens / totalBar * 100).toFixed(1);
  const pCw = (m.cache_write_tokens / totalBar * 100).toFixed(1);
  const pIn = (m.input_tokens / totalBar * 100).toFixed(1);
  const pOut = (m.output_tokens / totalBar * 100).toFixed(1);

  const crewGlyphs = ['CC', 'AG', 'CX', 'OC'];
  const evoFirst = evo.months[0], evoLast = evo.months[evo.months.length - 1];
  const sycMax = Math.max(...(syc.by_provider || []).map(x => x.count), 1);

  return [
    // 01 Cover
    {
      id: 'cover', title: '启封', burst: true, foil: 0.28, seed: 0.0,
      pngLines: [
        `${meta.year} AI 年度总结 · 16卡旗舰版`,
        `${meta.date_min} ~ ${meta.date_max} · ${m.active_days} 个活跃日`,
        `总吞吐 ${fmtTok(m.total_tokens)} Tokens · ${harnesses.length} 套 AI Harness`,
        `年度角色：[${rpg.rarity}] ${persona.title}`
      ],
      html: () => `
        <div class="p-head">
          <span class="p-badge">01 / 16 · AI YEAR WRAPPED</span>
          <span>${esc(meta.date_min)} — ${esc(meta.date_max)}</span>
        </div>
        <div class="p-body">
          <div class="hero-year">${esc(meta.year)}</div>
          <div class="p-title">这一年，你和 AI<br/><span class="accent-txt">一起进化了。</span></div>
          <div class="p-sub">从这台电脑里的 <b>${fmtNum(meta.scanned_files)}</b> 份真实日志里，还原你与 <b>${harnesses.length}</b> 套 AI 工具共同走过的 <b>${m.active_days}</b> 天。</div>
          <div class="pill-row">
            ${harnesses.slice(0, 7).map(h => `<span class="pill">${esc(h.name)}</span>`).join('')}
          </div>
        </div>
        <div class="p-foot"><span>WEBGL LIQUID PRISM · 3 套主题实时切换</span><span>向右翻开 →</span></div>`
    },

    // 02 Human-AI Co-Evolution Curve
    {
      id: 'evolution', title: '人机协同进化史', burst: true, foil: 0.22, seed: 1.4,
      pngLines: [
        `人机协同进化曲线（${evoFirst ? evoFirst.month : ''} → ${evoLast ? evoLast.month : ''}）`,
        `单句触发 AI 工具调用：${evoFirst ? evoFirst.tools_per_prompt : '—'}x → ${evoLast ? evoLast.tools_per_prompt : '—'}x（${evo.tools_leverage_gain} 倍跃升）`,
        `单句撬动算力：${evoFirst ? fmtTok(evoFirst.tokens_per_prompt) : '—'} → ${evoLast ? fmtTok(evoLast.tokens_per_prompt) : '—'}（${evo.tokens_leverage_gain} 倍）`,
        `年底爆发 ${fmtNum(evo.total_bg_agents)} 次后台异步子 Agent 协同回传`
      ],
      html: () => `
        <div class="p-head">
          <span class="p-badge">02 / 16 · CO-EVOLUTION</span>
          <span>TOOLS LEVERAGE ×${evo.tools_leverage_gain}</span>
        </div>
        <div class="p-body">
          <div class="p-title">你越说越像指挥官，<br/><span class="accent-txt">AI 越干越像团队。</span></div>
          <div class="p-sub">随着模型与 Harness 进化，每发出 1 条指令，AI 自主调工具的次数暴涨 <b class="accent-txt">${evo.tools_leverage_gain} 倍</b>（实线：工具/句 · 虚线：算力/句）：</div>
          <div class="glass" style="padding:10px 8px;">${buildEvolutionSvg(evo.months, th)}</div>
          <div class="grid-3">
            <div class="glass"><div class="metric-v mono accent-txt">${evoFirst ? evoFirst.tools_per_prompt : '—'}→${evoLast ? evoLast.tools_per_prompt : '—'}x</div><div class="metric-k">单句撬动工具调用</div></div>
            <div class="glass"><div class="metric-v mono accent2-txt">${evoFirst ? fmtTok(evoFirst.tokens_per_prompt) : '—'}→${evoLast ? fmtTok(evoLast.tokens_per_prompt) : '—'}</div><div class="metric-k">单句撬动 Token</div></div>
            <div class="glass"><div class="metric-v mono" style="color:#34d399;">0→${fmtNum(evo.total_bg_agents)}</div><div class="metric-k">后台异步子任务</div></div>
          </div>
        </div>
        <div class="p-foot"><span>已彻底剔除系统注入通知，纯人类指令统计</span><span>CO-EVOLUTION</span></div>`
    },

    // 03 Real 3-Stage Typical Dialogue Comparison
    {
      id: 'dialogue_evo', title: '对话方式的三次跃迁', burst: false, foil: 0.18, seed: 2.5,
      pngLines: [
        `从「手把手带教」到「多 Agent 调度」`,
        ...(evo.stages || []).map(st => `${st.month} ${st.stage}：${st.tools_per_prompt}x 工具/句 · ${st.samples[0] ? '“' + st.samples[0].text.slice(0, 22) + '”' : ''}`)
      ],
      html: () => `
        <div class="p-head">
          <span class="p-badge">03 / 16 · DIALOGUE SHIFT</span>
          <span>REAL MEDIAN SAMPLES</span>
        </div>
        <div class="p-body">
          <div class="p-title">三个阶段，<br/><span class="accent-txt">你的正常对话长什么样</span></div>
          <div class="evo-stages">
            ${(evo.stages || []).map((st, idx) => {
              const s0 = (st.samples || [])[0], s1 = (st.samples || [])[1];
              const desc = idx === 0
                ? '早期点对点排错、一步一确认，人守在终端旁盯每一步。'
                : (idx === 1
                  ? '指令极度精炼，一句话直指验收标准，AI 自主查错翻倍。'
                  : '不再只问单点报错——开始给架构目标、参考方案，并异步调度后台子 Agent。');
              return `<div class="glass evo-card">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
                  <strong style="font-size:12.8px;">${esc(st.stage)}</strong>
                  <span class="mono accent-txt" style="font-size:10.8px;font-weight:800;">${esc(st.month)} · ${st.tools_per_prompt}x 工具/句 · ${fmtTok(st.tokens_per_prompt)}</span>
                </div>
                <div style="font-size:11.2px;opacity:.76;margin-top:3px;">${desc}</div>
                ${s0 ? `<div class="evo-quote">“${esc(s0.text)}”</div>` : ''}
                ${s1 && idx !== 1 ? `<div class="evo-quote" style="opacity:.82;font-weight:500;">“${esc(s1.text)}”</div>` : ''}
              </div>`;
            }).join('')}
          </div>
        </div>
        <div class="p-foot"><span>抽自各阶段中位数长度的真实工作对话</span><span>EVOLUTION</span></div>`
    },

    // 04 Max Uninterrupted Autonomous Run (NEW)
    {
      id: 'autonomy', title: '年度最长放手纪录', burst: true, foil: 0.24, seed: 3.4,
      pngLines: [
        auto.max_run ? `年度最长无人值守：连续自主调用 ${fmtNum(auto.max_run.tools)} 次工具` : '全年自主放手执行纪录',
        auto.max_run ? `${auto.max_run.date} · ${auto.max_run.harness} (${auto.max_run.model}) · 持续 ${auto.max_run.duration_min} 分钟` : '',
        `全年共放手 ${fmtNum(auto.runs_20plus)} 次「20+ 步长程任务」`,
        `总自主执行链：${fmtNum(auto.total_runs)} 次`
      ].filter(Boolean),
      html: () => {
        const mr = auto.max_run;
        return `
        <div class="p-head">
          <span class="p-badge">04 / 16 · AUTONOMY RECORD</span>
          <span>HANDS-OFF TRUST</span>
        </div>
        <div class="p-body">
          <div class="p-title">发完一句话彻底撒手，<br/><span class="accent-txt">它自己狂奔了多远？</span></div>
          ${mr ? `
            <div style="display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;">
              <span class="hero-num mono">${fmtNum(mr.tools)}</span>
              <span class="p-title" style="font-size:20px;">步连续工具调用</span>
            </div>
            <div class="glass" style="padding:10px 12px;">${buildAutoChainSvg(mr.tools, th)}</div>
            <div class="glass" style="font-size:13px;line-height:1.6;">
              🏆 <b class="accent-txt">${fmtMd(mr.date)}</b>，你把任务甩给 <b>${esc(mr.harness)}</b>（<span class="mono">${esc(mr.model)}</span>）后足足 <b class="mono">${mr.duration_min} 分钟</b> 没插一句话——它自己读文件、改代码、跑验证、连调 <b>${fmtNum(mr.tools)}</b> 次工具才向你汇报。
            </div>
          ` : `<div class="glass p-sub">当前日志中工具调用记录较少，暂无长程自主执行链。</div>`}
          <div class="grid-3">
            <div class="glass"><div class="metric-v mono accent-txt">${fmtNum(auto.runs_20plus)}</div><div class="metric-k">20+ 步长程放手</div></div>
            <div class="glass"><div class="metric-v mono accent2-txt">${fmtNum(auto.total_runs)}</div><div class="metric-k">自主任务链总数</div></div>
            <div class="glass"><div class="metric-v mono" style="color:#34d399;">${mr ? mr.duration_min + 'm' : '—'}</div><div class="metric-k">最长零打断时长</div></div>
          </div>
        </div>
        <div class="p-foot"><span>统计两次人类输入之间 AI 的连续工具调用</span><span>AUTONOMY</span></div>`;
      }
    },

    // 05 AI Sycophancy & Apology Leaderboard (NEW)
    {
      id: 'sycophancy', title: 'AI 滑跪认错榜', burst: true, foil: 0.24, seed: 4.5,
      pngLines: [
        `今年，AI 一共向你「滑跪认错」${fmtNum(syc.total)} 次`,
        `最会滑跪冠军：${syc.top_provider || '—'}（${fmtNum(syc.top_provider_count || 0)} 次）`,
        `单模型认错王：${syc.top_model || '—'}（${fmtNum(syc.top_model_count || 0)} 次）`,
        ...(syc.by_phrase || []).slice(0, 2).map(p => `高频词「${p.phrase}」：${fmtNum(p.count)} 次`)
      ],
      html: () => `
        <div class="p-head">
          <span class="p-badge">05 / 16 · APOLOGY METER</span>
          <span>SYCOPHANCY LEADERBOARD</span>
        </div>
        <div class="p-body">
          <div class="p-title">这一年，AI 一共向你<br/><span class="accent-txt">滑跪认错了 ${fmtNum(syc.total)} 次</span></div>
          ${syc.total > 0 ? `
            <div class="glass" style="border-left:3px solid #fde047;">
              <div class="mono" style="font-size:10.5px;color:#fde047;font-weight:800;">🏆 年度「最会认错」冠军</div>
              <div style="font-size:16px;font-weight:900;margin-top:4px;">${esc(syc.top_provider)} · <span class="mono accent-txt">${fmtNum(syc.top_provider_count)} 次</span></div>
              <div style="font-size:12px;opacity:.82;margin-top:3px;">其中 <b class="mono">${esc(syc.top_model)}</b> 一个人就贡献了 <b>${fmtNum(syc.top_model_count)}</b> 次“您说得完全正确 / 抱歉是我疏漏”。</div>
            </div>
            <div class="glass">
              <div class="bar-list">
                ${(syc.by_provider || []).slice(0, 4).map((p, i) => `
                  <div class="bar-item">
                    <div class="bar-meta"><span><b>0${i+1}</b> ${esc(p.name)}</span><span class="mono accent-txt">${fmtNum(p.count)} 次</span></div>
                    <div class="bar-track"><div class="bar-fill" style="width:${Math.max(8, Math.round(p.count / sycMax * 100))}%;background:linear-gradient(90deg,${th.a1},${th.a2});"></div></div>
                  </div>`).join('')}
              </div>
            </div>
            <div class="pill-row">
              ${(syc.by_phrase || []).map(p => `<span class="pill">「${esc(p.phrase)}」${fmtNum(p.count)}次</span>`).join('')}
            </div>
          ` : `<div class="glass p-sub">当前模型在回复中极少道歉或附和，堪称钢铁直男型 AI。</div>`}
        </div>
        <div class="p-foot"><span>统计助手回复首段中的认错与高情商附和表达</span><span>APOLOGY INDEX</span></div>`
    },

    // 06 Debug Loop & Rage-Quit Detector (NEW)
    {
      id: 'friction', title: '鬼打墙与血压飙升现场', burst: false, foil: 0.22, seed: 5.6,
      pngLines: [
        fric.max_debug_loop ? `年度最长鬼打墙：连续 ${fric.max_debug_loop.turns} 轮反复纠错打回` : '全年排错流畅，几乎无死循环',
        `全年共遭遇 ${fmtNum(fric.debug_loop_count)} 次连续排错死循环`,
        `疑似摔键盘离线（纠错后沉默≥2h）：${fmtNum(fric.rage_quit_count)} 次`,
        fric.top_rage_quit ? `最长气到关窗：${fric.top_rage_quit.datetime} 后沉默 ${fric.top_rage_quit.gap_hours} 小时` : ''
      ].filter(Boolean),
      html: () => {
        const ml = fric.max_debug_loop, rq = fric.top_rage_quit;
        return `
        <div class="p-head">
          <span class="p-badge">06 / 16 · FRICTION & DEBUG</span>
          <span>PRESSURE SPIKE</span>
        </div>
        <div class="p-body">
          <div class="p-title">总有几个瞬间，<br/><span class="accent2-txt">血压差点拉爆。</span></div>
          <div class="glass" style="padding:6px 10px;">${buildEcgSvg(th)}</div>
          <div class="grid-2">
            <div class="glass" style="border-left:3px solid ${th.a2};">
              <div class="mono accent2-txt" style="font-size:10.5px;font-weight:800;">🌀 最长鬼打墙连击</div>
              <div class="metric-v mono" style="font-size:34px;margin:4px 0;">${ml ? ml.turns + ' 轮' : '0 轮'}</div>
              <div style="font-size:11.5px;line-height:1.5;opacity:.86;">
                ${ml ? `${fmtMd(ml.date)} · ${esc(ml.harness)}<br/>连续打回纠错，全年共经历 <b>${fric.debug_loop_count}</b> 次死循环。` : '全年没有陷入连续纠错循环，沟通丝滑。'}
              </div>
            </div>
            <div class="glass" style="border-left:3px solid #fb923c;">
              <div class="mono" style="font-size:10.5px;color:#fb923c;font-weight:800;">💥 疑似摔键盘现场</div>
              <div class="metric-v mono" style="font-size:34px;margin:4px 0;">${fric.rage_quit_count} 次</div>
              <div style="font-size:11.5px;line-height:1.5;opacity:.86;">
                ${rq ? `最狠一次在 <b>${esc(rq.datetime)}</b>（${esc(rq.harness)}）发完纠错后直接离线 <b>${rq.gap_hours} 小时</b> 冷静。` : '从未被 AI 气到中途离场，情绪极其稳定！'}
              </div>
            </div>
          </div>
          <div class="glass" style="font-size:12.2px;line-height:1.58;opacity:.9;">
            💡 哪怕是最顶级的模型，也会在某个边界条件里死倔。能在 <b>${fric.debug_loop_count}</b> 次鬼打墙里硬把 Bug 摁死，说明掌舵的人始终是你。
          </div>
        </div>
        <div class="p-foot"><span>识别连续纠错提示与纠错后的突发长时沉默</span><span>RESILIENCE</span></div>`;
      }
    },

    // 07 Interactive Crew Switcher + Single-Day Model Hopping Record (UPGRADED)
    {
      id: 'crew', title: '多端编队与极限换乘', burst: false, foil: 0.22, seed: 6.7,
      pngLines: [
        `全年集结 ${crew.members.length} 套主力 AI Harness（共驾驭 ${harnesses.length} 套）`,
        `单日极限换乘纪录：${hop.date} 一天连切 ${hop.max_models_in_day} 款模型`,
        `全年有 ${hop.days_3plus_models} 天同时混用 3 款以上模型`,
        ...(crew.members || []).slice(0, 2).map(cm => `${cm.name}：${cm.active_days}天 · ${fmtNum(cm.turns)}轮`)
      ],
      html: () => {
        const mems = crew.members || [];
        return `
        <div class="p-head">
          <span class="p-badge">07 / 16 · CREW & MODEL HOPPING</span>
          <span>MAX ${hop.max_models_in_day} MODELS/DAY</span>
        </div>
        <div class="p-body">
          <div class="p-title">不止 <span class="accent-txt">${mems.length} 端编队</span>，<br/>更是单日连切 <span class="accent2-txt">${hop.max_models_in_day} 款模型</span></div>
          <div class="crew-tabs">
            ${mems.map((cm, i) => `
              <button class="crew-tab ${i === selectedCrewIdx ? 'active' : ''}" onclick="event.stopPropagation();selectCrew(${i})">
                <div class="crew-glyph">${crewGlyphs[i % 4]}</div>
                <div style="font-size:11px;font-weight:700;text-align:center;">${esc(cm.name.replace(' / Orca',''))}</div>
              </button>`).join('')}
          </div>
          <div class="glass" id="crewDetailBox">${buildCrewDetailHtml(crew, selectedCrewIdx)}</div>
          <div class="glass" style="border-left:3px solid ${th.a2};">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;margin-bottom:6px;">
              <strong style="font-size:12.5px;">⚡ 单日极限换乘 · ${fmtMd(hop.date)}</strong>
              <span class="mono accent2-txt" style="font-size:11px;font-weight:800;">${hop.days_3plus_models} 天混用 3+ 模型</span>
            </div>
            <div class="pill-row">
              ${(hop.models || []).slice(0, 8).map(mn => `<span class="pill mono" style="font-size:10px;padding:2.5px 7px;">${esc(mn)}</span>`).join('')}
            </div>
          </div>
        </div>
        <div class="p-foot"><span>点击上方卡片实时切换各端档案</span><span>MULTI-MODEL</span></div>`;
      }
    },

    // 08 Provider Drama Chronicle
    {
      id: 'drama', title: '供应商“爱恨情仇”剧场', burst: false, foil: 0.22, seed: 7.8,
      pngLines: [
        `年度供应商「爱恨情仇」编年史`,
        ...(dramas.slice(0, 3).map(d => `[${d.badge}] ${d.provider}${d.substitute ? ' → 替身:' + d.substitute : ''}`))
      ],
      html: () => `
        <div class="p-head">
          <span class="p-badge">08 / 16 · PROVIDER CHRONICLE</span>
          <span>BREAKUPS & COMEBACKS</span>
        </div>
        <div class="p-body">
          <div class="p-title">断联、替身与<span class="accent-txt">破镜重圆</span></div>
          <div class="p-sub" style="font-size:12.2px;">铁打的需求，流水的供应商——你与各家厂商的每一次失联、补位与回归：</div>
          <div style="display:flex;flex-direction:column;gap:8px;">
            ${dramas.slice(0, 3).map(d => `
              <div class="glass evo-card">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;margin-bottom:4px;">
                  <strong style="font-size:13px;">${esc(d.provider)}</strong>
                  <span class="pill mono" style="font-size:10px;padding:2px 8px;">${esc(d.tag)} · ${esc(d.badge)}</span>
                </div>
                <div style="font-size:12.2px;line-height:1.58;opacity:.92;">${esc(d.story)}</div>
              </div>`).join('')}
          </div>
        </div>
        <div class="p-foot"><span>基于日历断档与空窗期替代行为自动挖掘</span><span>NO VENDOR LOCK-IN</span></div>`
    },

    // 09 Macro Scale & Physical Energy / Cooling Footprint (UPGRADED)
    {
      id: 'macro', title: '算力总账单与机房能耗', burst: true, foil: 0.24, seed: 8.9,
      pngLines: [
        `全年总吞吐 ${fmtTok(m.total_tokens)} Tokens（${fmtNum(m.total_sessions)} 会话）`,
        `估算机房物理耗电：${eng.kwh} kWh（≈ 充满 ${fmtNum(eng.macbook_charges)} 次 MacBook Pro）`,
        `约等于 ${eng.ev_charges} 台电车满充 · 机房冷却水 ${fmtNum(eng.water_bottles_500ml)} 瓶 (500ml)`,
        `吞吐 ≈ ${m.equivalents.three_body_sets} 套《三体》全集 · 估省 ${fmtNum(m.equivalents.hours_saved)}h 工时`
      ],
      html: () => `
        <div class="p-head">
          <span class="p-badge">09 / 16 · MACRO & ENERGY</span>
          <span>${m.active_days} ACTIVE DAYS</span>
        </div>
        <div class="p-body">
          <div class="p-sub">这一年，你与 AI 共同吞吐了</div>
          <div class="hero-num mono" data-count-tok="${m.total_tokens}">${fmtTok(m.total_tokens)}</div>
          <div class="p-sub">Tokens · <b>${fmtNum(m.total_sessions)}</b> 场会话 · <b>${fmtNum(m.total_turns)}</b> 轮交互</div>
          <div style="height:9px;border-radius:99px;overflow:hidden;display:flex;gap:2px;background:rgba(255,255,255,0.1);padding:2px;">
            <div style="width:${pCr}%;background:#38bdf8;border-radius:99px"></div>
            <div style="width:${pCw}%;background:#a855f7;border-radius:99px"></div>
            <div style="width:${pIn}%;background:#fbbf24;border-radius:99px"></div>
            <div style="width:${pOut}%;background:#34d399;border-radius:99px"></div>
          </div>
          <div class="grid-2">
            <div class="glass">
              <div class="metric-v mono accent-txt">${eng.kwh} kWh</div>
              <div class="metric-k">⚡ 估算机房耗电（≈ <b>${fmtNum(eng.macbook_charges)}</b> 次 MacBook 满充）</div>
            </div>
            <div class="glass">
              <div class="metric-v mono accent2-txt">${fmtNum(eng.water_bottles_500ml)} 瓶</div>
              <div class="metric-k">💧 机房冷却蒸发水（500ml · ≈ <b>${eng.ev_charges}</b> 台电车满充）</div>
            </div>
            <div class="glass">
              <div class="metric-v mono" style="color:#fde047;">${m.equivalents.three_body_sets} 套</div>
              <div class="metric-k">📚 等价《三体》全集吞吐量</div>
            </div>
            <div class="glass">
              <div class="metric-v mono" style="color:#34d399;">${fmtNum(m.equivalents.hours_saved)} h</div>
              <div class="metric-k">⏱️ 估算节省纯工时（≈ ${m.equivalents.workdays_saved} 工作日）</div>
            </div>
          </div>
        </div>
        <div class="p-foot"><span>能耗按保守数据中心推理系数估算，仅供趣味参考</span><span>PHYSICAL SCALE</span></div>`
    },

    // 10 Compute Receipt & Cache Alchemy
    {
      id: 'receipt', title: '算力小票与缓存炼金术', burst: false, foil: 0.2, seed: 10.1,
      pngLines: [
        `API 等价总价值：$${fmtNum(m.est_cost_usd)}（≈ ¥${fmtNum(m.est_cost_cny)}）`,
        `Prompt Cache 命中率 ${(m.cache_hit_rate * 100).toFixed(1)}%`,
        `光缓存复用替你省下 $${fmtNum(m.cache_saved_usd)}（≈ ¥${fmtNum(m.cache_saved_cny)}）`
      ],
      html: () => `
        <div class="p-head">
          <span class="p-badge">10 / 16 · CACHE ALCHEMY</span>
          <span>HIT ${(m.cache_hit_rate * 100).toFixed(1)}%</span>
        </div>
        <div class="p-body">
          <div class="p-title">如果不是订阅和缓存，<br/><span class="accent-txt">这张账单够买辆车。</span></div>
          <div class="glass mono" style="border-style:dashed;">
            <div class="stamp-badge">CACHE SAVED ${(m.cache_hit_rate * 100).toFixed(0)}%</div>
            <div style="font-size:10.5px;opacity:.6;margin-bottom:7px;">RECEIPT #${esc(meta.year)}-AI-COMPUTE</div>
            <div class="receipt-row"><span>理论 API 等价总值</span><b>$${fmtNum(m.est_cost_usd)}</b></div>
            <div class="receipt-row"><span>折合人民币 (×${meta.currency_rate})</span><b>¥${fmtNum(m.est_cost_cny)}</b></div>
            <div class="receipt-row"><span>日志直报花费</span><b>$${fmtNum(m.reported_cost_usd)}</b></div>
            <div class="receipt-row"><span>Prompt Cache 命中率</span><b>${(m.cache_hit_rate * 100).toFixed(1)}%</b></div>
            <div class="receipt-row" style="color:#34d399;font-weight:800;"><span>缓存替你省下的钱</span><b>$${fmtNum(m.cache_saved_usd)} (¥${fmtNum(m.cache_saved_cny)})</b></div>
            <div class="receipt-row"><span>日均等价算力</span><b>$${(m.est_cost_usd / Math.max(1, m.active_days)).toFixed(1)} / 活跃日</b></div>
          </div>
          <div class="p-sub" style="font-size:12.2px;">全按无缓存原价 API 实付要掏 <b>¥${fmtNum(Math.round(m.est_cost_cny + m.cache_saved_cny))}</b>——高缓存命中率把重型推理打成了白菜价。</div>
        </div>
        <div class="p-foot"><span>* 订阅制按公开 API 费率折算等价价值</span><span>CACHE GRADE ${esc(DATA.efficiency.cache_grade)}</span></div>`
    },

    // 11 Top Models Quantum Orbital
    {
      id: 'models', title: '年度王牌模型榜', burst: true, foil: 0.28, seed: 11.2,
      pngLines: [
        `年度王牌模型 NO.1：${topModel.name}`,
        `独占 ${topModel.share_pct}% 算力 · ${fmtNum(topModel.turns)} 轮交互`,
        `全年共深度实测 ${DATA.model_mix.total_unique_models} 款模型`,
        `旗舰/推理档 ${DATA.model_mix.heavy_pct}% · 极速轻量 ${DATA.model_mix.fast_pct}%`
      ],
      html: () => `
        <div class="p-head">
          <span class="p-badge">11 / 16 · TOP MODELS</span>
          <span>${DATA.model_mix.total_unique_models} MODELS</span>
        </div>
        <div class="p-body">
          <div class="glass" style="display:flex;align-items:center;gap:14px;">
            ${buildOrbitalSvg(topModel.share_pct, th)}
            <div style="min-width:0;flex:1;">
              <div class="mono accent-txt" style="font-size:10.8px;font-weight:800;">TOP MODEL NO.1</div>
              <div style="font-size:20px;font-weight:900;line-height:1.22;margin:4px 0;word-break:break-word;">${esc(topModel.name)}</div>
              <div style="font-size:11.5px;opacity:.75;margin-bottom:4px;">${esc(topModel.provider)}</div>
              <div class="mono" style="font-size:12.2px;">${fmtTok(topModel.tokens)} · ${fmtNum(topModel.turns)} 轮</div>
            </div>
          </div>
          <div class="glass">
            <div class="bar-list">
              ${models.slice(1, 6).map((md, i) => `
                <div class="bar-item">
                  <div class="bar-meta"><span class="mono" style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:65%;">0${i + 2} · ${esc(md.name)}</span><span class="mono">${fmtTok(md.tokens)} (${md.share_pct}%)</span></div>
                  <div class="bar-track"><div class="bar-fill" style="width:${Math.max(4, md.share_pct)}%;background:linear-gradient(90deg,${th.a1},${th.a2});"></div></div>
                </div>`).join('')}
            </div>
          </div>
          <div class="pill-row">
            <span class="pill">旗舰/推理档 ${DATA.model_mix.heavy_pct}%</span>
            <span class="pill">极速轻量档 ${DATA.model_mix.fast_pct}%</span>
          </div>
        </div>
        <div class="p-foot"><span>按全年 Token 吞吐实时排序</span><span>MODEL MIX</span></div>`
    },

    // 12 3D Isometric Neon Compute Skyline + 2560x1440 Wallpaper Export (BRAND NEW!)
    {
      id: 'skyline', title: '3D 算力天际线与专属壁纸', burst: true, foil: 0.28, seed: 12.4,
      pngLines: [
        `${meta.year} 3D 算力城市天际线`,
        `由 ${m.active_days} 个活跃日实时铸成的发光摩天楼群`,
        `城市最高地标：${hm.peak_day.date}（${fmtTok(hm.peak_day.tokens)} Tokens）`,
        `支持一键导出 2560×1440 超清 3D 桌面壁纸 PNG`
      ],
      html: () => `
        <div class="p-head">
          <span class="p-badge">12 / 16 · 3D COMPUTE SKYLINE</span>
          <span>${m.active_days} TOWERS</span>
        </div>
        <div class="p-body">
          <div class="p-title">你用 ${fmtTok(m.total_tokens)} 算力，<br/><span class="accent-txt">建起了一座发光城市。</span></div>
          <div class="p-sub" style="font-size:12px;">每一根立体光柱代表 1 个活跃日，高度由当日算力生成；金色冲天光柱是你的年度最高爆发地标 <b>${esc(hm.peak_day.date)}</b>：</div>
          <div class="skyline-wrap">
            <canvas class="skyline-canvas" id="skylineCanvas"></canvas>
          </div>
          <button class="wall-btn" onclick="event.stopPropagation();exportSkylineWallpaper()">
            ⬇ 导出 2560×1440 专属 3D 桌面壁纸 PNG（跟随当前主题）
          </button>
        </div>
        <div class="p-foot"><span>移动鼠标可触发轻微 3D 视差 · 纯离线渲染</span><span>GENERATIVE 3D CITY</span></div>`
    },

    // 13 Real Mon-Sun Monthly Calendar Heatmap & Longest Streak
    {
      id: 'streak', title: '年度作战日历与连击', burst: true, foil: 0.2, seed: 13.5,
      pngLines: [
        `最长连续同行：${hm.longest_streak} 天（全年活跃 ${hm.active_days} 天）`,
        `${hm.streak_start} 至 ${hm.streak_end}，一天都没断过`,
        `年度单日爆发峰值：${hm.peak_day.date}（${fmtTok(hm.peak_day.tokens)} · ${hm.peak_day.sessions} 会话）`
      ],
      html: () => `
        <div class="p-head">
          <span class="p-badge">13 / 16 · ACTIVITY CALENDAR</span>
          <span>${esc(hm.streak_start)} — ${esc(hm.streak_end)}</span>
        </div>
        <div class="p-body">
          <div style="display:flex;align-items:baseline;justify-content:space-between;gap:10px;flex-wrap:wrap;">
            <div style="display:flex;align-items:baseline;gap:10px;">
              <span class="hero-num mono" style="font-size:56px;">${hm.longest_streak}</span>
              <span class="p-title" style="font-size:19px;">天最长连击</span>
            </div>
            <span class="pill mono">活跃 ${hm.active_days} 天</span>
          </div>
          <div class="glass" style="padding:12px 13px;">
            ${buildCalendarHeatmapSvg(hm.days || {}, hm.peak_day.date, th)}
          </div>
          <div class="glass mono" id="streakTip" style="font-size:11.8px;padding:9px 13px;">
            ★ 金框脉冲峰值日：<b class="accent-txt">${esc(hm.peak_day.date)}</b> · <b>${fmtTok(hm.peak_day.tokens)}</b> Tokens · ${hm.peak_day.sessions} 会话
          </div>
          <div class="grid-2">
            <div class="glass" style="padding:9px 11px;">
              <div class="metric-v mono accent-txt" style="font-size:17px;">${esc(hm.streak_start.slice(5))} → ${esc(hm.streak_end.slice(5))}</div>
              <div class="metric-k">最长连击区间（${hm.longest_streak} 天）</div>
            </div>
            <div class="glass" style="padding:9px 11px;">
              <div class="metric-v mono accent2-txt" style="font-size:17px;">${fmtTok(hm.peak_day.tokens)}</div>
              <div class="metric-k">单日最高爆发（${esc(hm.peak_day.date)}）</div>
            </div>
          </div>
        </div>
        <div class="p-foot"><span>分位数 5 档发光着色，悬停可查任意一天</span><span>CALENDAR HEATMAP</span></div>`
    },

    // 14 24H Polar Radar & Midnight Companion
    {
      id: 'circadian', title: '24小时雷达与最晚一夜', burst: false, foil: 0.22, seed: 14.6,
      pngLines: [
        `黄金高产时刻：${String(circ.peak_hour).padStart(2, '0')}:00`,
        `深夜 (23:00-05:00) 占比 ${circ.night_pct}% · 周末占比 ${circ.weekend_pct}%`,
        circ.latest_midnight ? `最晚一夜：${circ.latest_midnight.date_only} 凌晨 ${circ.latest_midnight.time_only}（${circ.latest_midnight.model}）` : '作息规律'
      ],
      html: () => {
        const lm = circ.latest_midnight;
        return `
        <div class="p-head">
          <span class="p-badge">14 / 16 · 24H RADAR</span>
          <span>PEAK ${String(circ.peak_hour).padStart(2, '0')}:00</span>
        </div>
        <div class="p-body">
          <div class="p-title">你的 24 小时算力雷达</div>
          ${buildPolarClockSvg(circ.hourly_tokens || Array(24).fill(0), th)}
          <div class="pill-row" style="justify-content:center;">
            <span class="pill">黄金峰值 ${String(circ.peak_hour).padStart(2, '0')}:00</span>
            <span class="pill">深夜占比 ${circ.night_pct}%</span>
            <span class="pill">周末占比 ${circ.weekend_pct}%</span>
          </div>
          <div class="glass" style="font-size:12.8px;line-height:1.6;">
            ${lm
              ? `🌙 <b class="accent-txt">${fmtMd(lm.date_only)} 凌晨 ${esc(lm.time_only)}</b>，整座城市都睡去了，只有终端光标还在闪。那天陪你在 <b>${esc(maskProj(lm.project))}</b> 死磕到最后的，是 <b class="mono">${esc(lm.model)}</b>（${esc(lm.harness)}）。`
              : `☀️ 全年几乎没有凌晨熬夜记录，你的作息比绝大多数开发者都稳。`}
          </div>
        </div>
        <div class="p-foot"><span>${esc(meta.timezone)} · 实时扫描雷达</span><span>CIRCADIAN</span></div>`;
      }
    },

    // 15 Terminal Mileage, Tortured File Extensions & Peak Concurrency (UPGRADED)
    {
      id: 'epics', title: '终端战绩、受虐文件与并发', burst: false, foil: 0.2, seed: 15.7,
      pngLines: [
        `AI 共替你执行 ${fmtNum(term.total_shell_cmds)} 条终端命令 · 省下 ${fmtKeys(term.keystrokes_saved_k)} 敲击`,
        `高频命令：${(term.top_commands || []).slice(0, 4).map(c => c.cmd + '(' + c.count + ')').join(' · ')}`,
        `最受虐后缀：${(term.top_extensions || []).slice(0, 4).map(e => e.ext + '(' + e.count + ')').join(' · ')}`,
        `单日最高并发 ${epics.peak_concurrency_day.sessions} 会话 · 单会话最高 ${topSession ? fmtTok(topSession.tokens) : '—'}`
      ],
      html: () => `
        <div class="p-head">
          <span class="p-badge">15 / 16 · TERMINAL & STACK</span>
          <span>${fmtNum(term.total_shell_cmds)} SHELL CMDS</span>
        </div>
        <div class="p-body">
          <div class="p-title">省下 <span class="accent-txt">${fmtKeys(term.keystrokes_saved_k)}</span> 敲击，<br/>键盘都要谢谢你。</div>
          <div class="glass">
            <div style="font-size:11px;opacity:.74;margin-bottom:7px;">⌨️ AI 替你跑得最狠的终端命令家族（共 ${fmtNum(term.total_shell_cmds)} 次）</div>
            <div class="pill-row">
              ${(term.top_commands || []).slice(0, 7).map((c, i) => `<span class="pill mono" style="${i === 0 ? 'border-color:var(--a1);color:var(--a1);' : ''}">${esc(c.cmd)} <b>${fmtNum(c.count)}</b></span>`).join('')}
            </div>
          </div>
          <div class="glass">
            <div style="font-size:11px;opacity:.74;margin-bottom:7px;">🧬 年度最受虐代码后缀（零路径隐私安全 · 共编辑 ${fmtNum(term.total_file_edits)} 次）</div>
            <div class="pill-row">
              ${(term.top_extensions || []).slice(0, 7).map((e, i) => `<span class="pill mono" style="${i === 0 ? 'border-color:var(--a2);color:var(--a2);' : ''}">${esc(e.ext)} <b>${fmtNum(e.count)}</b></span>`).join('')}
            </div>
          </div>
          <div class="grid-2">
            <div class="glass">
              <div class="metric-v mono accent-txt">${epics.peak_concurrency_day.sessions} 场</div>
              <div class="metric-k">单日最高多开并发（${esc(epics.peak_concurrency_day.date)}）</div>
            </div>
            <div class="glass">
              <div class="metric-v mono accent2-txt">${topSession ? fmtTok(topSession.tokens) : '—'}</div>
              <div class="metric-k">单会话最高马拉松（${topSession ? fmtNum(topSession.turns) + ' 轮' : '—'}）</div>
            </div>
          </div>
        </div>
        <div class="p-foot"><span>只统计命令头与文件后缀，绝不暴露本地路径</span><span>TERMINAL MILEAGE</span></div>`
    },

    // 16 Interactive Booster Pack Rip -> UR/SSR Holographic Collector Card + RPG 5-Stat Panel (BRAND NEW!)
    {
      id: 'persona', title: '盲盒揭晓：UR/SSR 全息角色卡', burst: true, foil: 0.48, seed: 17.2, strongTilt: true,
      pngLines: [
        `[${rpg.rarity} · POWER ${fmtNum(rpg.power_level)}] ${persona.title}`,
        `“${persona.tagline}”`,
        `RPG 五维：` + (rpg.attrs || []).map(a => `${a.label}${a.val}`).join(' · '),
        `总吞吐 ${fmtTok(m.total_tokens)} · 连击 ${hm.longest_streak} 天 · 省下 $${fmtNum(m.cache_saved_usd)}`
      ],
      html: (inGallery) => {
        const showPack = !inGallery && !packRevealed;
        return `
        ${showPack ? `
          <div class="pack-overlay" id="packOverlay" onclick="ripBoosterPack(event)">
            <div class="pack-half pack-top">
              <div class="pack-sheen"></div>
              <div class="mono" style="font-size:10.5px;letter-spacing:0.18em;color:#fde047;margin-bottom:6px;">LIMITED COLLECTOR EDITION · ${esc(meta.year)}</div>
              <div style="font-size:15px;font-weight:900;color:#fff;letter-spacing:0.06em;">✂ 沿着虚线撕开封条 ✂</div>
            </div>
            <div class="pack-half pack-bot">
              <div class="pack-sheen"></div>
              <div style="font-size:52px;font-weight:900;letter-spacing:-0.05em;background:linear-gradient(135deg,#fde047,#38bdf8,#f472b6);-webkit-background-clip:text;background-clip:text;color:transparent;">${esc(meta.year)}</div>
              <div style="font-size:21px;font-weight:900;color:#fff;">AI 年度限定全息盲盒</div>
              <div style="font-size:12.5px;color:rgba(226,232,240,0.82);max-width:300px;line-height:1.55;">
                内含你的专属稀有度评级、RPG 五维战力面板与 3D 镭射角色卡
              </div>
              <div class="rip-cta">⚡ 点击撕开卡包 · RIP PACK</div>
            </div>
          </div>` : ''}
        <div class="p-head">
          <span class="p-badge">16 / 16 · COLLECTOR CARD</span>
          <span class="rarity-crest">★ ${esc(rpg.rarity)} · PWR ${fmtNum(rpg.power_level)}</span>
        </div>
        <div class="p-body" style="text-align:center;">
          <div class="p-title" style="font-size:30px;">${esc(persona.title)}</div>
          <div class="pill-row" style="justify-content:center;">
            ${(persona.sub_tags || []).map(t => `<span class="pill">${esc(t)}</span>`).join('')}
          </div>
          <div class="glass" style="text-align:left;display:flex;flex-direction:column;gap:8px;">
            <div class="mono" style="font-size:10.5px;opacity:.7;display:flex;justify-content:space-between;">
              <span>RPG 开发者五维属性</span>
              <span class="accent-txt">RANK ${esc(rpg.rarity)}</span>
            </div>
            ${(rpg.attrs || []).map((a, idx) => {
              const cols = ['#38bdf8', '#34d399', '#c084fc', '#fb923c', '#f472b6'];
              return `<div class="rpg-row">
                <span class="mono" style="font-weight:700;">${esc(a.label)}</span>
                <div class="rpg-bar"><div class="rpg-fill" style="width:${Math.max(8, a.val)}%;background:${cols[idx % cols.length]};animation-delay:${idx * 0.08}s;"></div></div>
                <span class="mono" style="text-align:right;font-weight:900;color:${cols[idx % cols.length]};">${a.val}</span>
              </div>`;
            }).join('')}
          </div>
          <div class="glass" style="font-size:12.5px;line-height:1.55;">“${esc(persona.tagline)}”</div>
          <div class="grid-3" style="text-align:left;">
            <div class="glass" style="padding:8px 10px;"><div class="metric-v mono accent-txt" style="font-size:16px;">${fmtTok(m.total_tokens)}</div><div class="metric-k">总吞吐</div></div>
            <div class="glass" style="padding:8px 10px;"><div class="metric-v mono" style="font-size:16px;">$${fmtNum(m.est_cost_usd)}</div><div class="metric-k">API 等价</div></div>
            <div class="glass" style="padding:8px 10px;"><div class="metric-v mono" style="font-size:16px;color:#34d399;">${hm.longest_streak} 天</div><div class="metric-k">最长连击</div></div>
          </div>
        </div>
        <div class="p-foot">
          <span onclick="event.stopPropagation();exportCardPng(15)" style="cursor:pointer;text-decoration:underline;">保存高清海报</span>
          <span onclick="resetBoosterPack(event)" style="cursor:pointer;text-decoration:underline;">重撕卡包</span>
          <span onclick="event.stopPropagation();toggleDrawer()" style="cursor:pointer;text-decoration:underline;">审计明细</span>
        </div>`;
      }
    }
  ];
}

// -------- Render Lifecycle --------
function renderProgress(cards) {
  document.getElementById('progressBar').innerHTML = cards.map((c, i) => {
    const cls = i === currentIdx ? (autoPlay ? 'playing' : 'active') : (i < currentIdx ? 'done' : '');
    return `<div class="p-seg ${cls}" title="${String(i+1).padStart(2,'0')} ${esc(c.title)}" onclick="goCard(${i})"><div class="p-seg-fill"></div></div>`;
  }).join('');
}

function renderAll() {
  const th = THEMES[themeKey];
  const cards = getCards();
  renderProgress(cards);

  if (viewMode === 'deck') {
    const vp = document.getElementById('deckViewport');
    const c = cards[currentIdx];
    const dirCls = lastDirection < 0 ? ' dir-prev' : '';
    vp.innerHTML = `
      <div class="card-shell${dirCls}" id="activeShell"
        style="--b1:${th.b1};--b2:${th.b2};--glow:${th.glow};">
        <div class="prism-card ${th.frost ? 'frost' : ''}" id="activeCard"
          style="--a1:${th.a1};--a2:${th.a2};--glow:${th.glow};--foil:${c.foil};">
          <canvas class="shader-bg" id="shaderCanvas"></canvas>
          <div class="grain"></div>
          <div class="holo-foil"></div>
          <div class="specular-glare"></div>
          <canvas class="fx-canvas" id="fxCanvas"></canvas>
          ${c.html(false)}
        </div>
      </div>`;

    const shellEl = document.getElementById('activeShell');
    const cardEl = document.getElementById('activeCard');
    attachSpringTilt(shellEl, cardEl, !!c.strongTilt);
    startShader(document.getElementById('shaderCanvas'), th, c.seed);
    animateCounters(cardEl);
    if (c.id === 'skyline') startSkylineAnim(document.getElementById('skylineCanvas'), th);
    else if (skylineRaf) { cancelAnimationFrame(skylineRaf); skylineRaf = null; }

    if (c.burst && !(c.id === 'persona' && !packRevealed) && !document.body.classList.contains('screenshot-settled')) {
      burstSparks(document.getElementById('fxCanvas'), th.a1, th.a2, c.id === 'persona' ? 56 : 30);
    }
    playSfx(c.id === 'persona' && packRevealed ? 'chime' : 'tick');

    document.getElementById('cardCounter').textContent = `${String(currentIdx+1).padStart(2,'0')} ${c.title}`;
    document.getElementById('btnPrev').disabled = currentIdx === 0;
    const btnNext = document.getElementById('btnNext');
    btnNext.disabled = currentIdx === cards.length - 1;
    btnNext.textContent = currentIdx === cards.length - 1 ? '已到末页' : '下一页 →';
  } else {
    if (shaderRaf) { cancelAnimationFrame(shaderRaf); shaderRaf = null; }
    if (skylineRaf) { cancelAnimationFrame(skylineRaf); skylineRaf = null; }
    document.getElementById('galleryContainer').innerHTML = cards.map((card, idx) => `
      <div class="prism-card ${th.frost ? 'frost' : ''}" onclick="jumpFromGallery(${idx})"
        style="background:linear-gradient(155deg,${th.bgHex[0]},${th.bgHex[1]});--a1:${th.a1};--a2:${th.a2};--foil:${card.foil*0.5};">
        <div class="grain"></div><div class="holo-foil"></div>${card.html(true)}
      </div>`).join('');
    // Render static skyline preview inside gallery card 12
    const galSky = document.querySelector('#galleryContainer #skylineCanvas');
    if (galSky) {
      galSky.width = 480; galSky.height = 248;
      drawIsometricCity(galSky.getContext('2d'), 480, 248, th, 1.0, 0, 0, false);
    }
  }
}

function renderDrawer() {
  const el = document.getElementById('auditDrawer'), meta = DATA.meta;
  const syc = DATA.sycophancy || {}, auto = DATA.autonomy || {}, fric = DATA.friction || {}, term = DATA.terminal_stack || {}, eng = DATA.energy_footprint || {};
  el.innerHTML = `
    <h3>数据覆盖与去重审计</h3>
    <p style="font-size:12.5px;opacity:.82;line-height:1.6;">
      周期：<b>${esc(meta.date_min)} ~ ${esc(meta.date_max)}</b>（${esc(meta.timezone)}） · 扫描 <b>${meta.scanned_files}</b> 份日志（去重跳过 ${meta.dedup_skipped_files} 份）。<br/>
      边界：${(meta.blind_spots || []).map(esc).join('；')}。
    </p>
    <h3>新增高阶维度审计摘要</h3>
    <div class="w-table-wrap"><table class="w-table">
      <thead><tr><th>维度</th><th>核心实测值</th><th>明细说明</th></tr></thead>
      <tbody>
        <tr><td>AI 滑跪认错榜</td><td class="mono"><b>${fmtNum(syc.total || 0)} 次</b></td><td>冠军 ${esc(syc.top_provider || '—')} (${fmtNum(syc.top_provider_count || 0)} 次) · 单模型 ${esc(syc.top_model || '—')}</td></tr>
        <tr><td>最长放手纪录</td><td class="mono"><b>${auto.max_run ? auto.max_run.tools + ' 步 / ' + auto.max_run.duration_min + ' 分钟' : '—'}</b></td><td>20+步放手 ${fmtNum(auto.runs_20plus || 0)} 次 · 总自主链 ${fmtNum(auto.total_runs || 0)} 次</td></tr>
        <tr><td>鬼打墙 & 摔键盘</td><td class="mono"><b>最长 ${fric.max_debug_loop ? fric.max_debug_loop.turns : 0} 轮 · 离线 ${fric.rage_quit_count || 0} 次</b></td><td>死循环 ${fric.debug_loop_count || 0} 次 · 最长突发沉默 ${fric.top_rage_quit ? fric.top_rage_quit.gap_hours + 'h' : '—'}</td></tr>
        <tr><td>终端与受虐后缀</td><td class="mono"><b>${fmtNum(term.total_shell_cmds || 0)} 命令 · ${fmtNum(term.total_file_edits || 0)} 编辑</b></td><td>省敲击 ${fmtKeys(term.keystrokes_saved_k || 0)} · Top 命令 ${(term.top_commands||[]).slice(0,3).map(x=>x.cmd).join('/')}</td></tr>
        <tr><td>机房物理能耗</td><td class="mono"><b>${eng.kwh || 0} kWh · ${fmtNum(eng.water_bottles_500ml || 0)} 瓶水</b></td><td>≈ ${fmtNum(eng.macbook_charges || 0)} 次 MacBook 满充 · ${eng.ev_charges || 0} 台电车满充</td></tr>
      </tbody>
    </table></div>
    <h3>月度人机协同进化表（纯人类指令）</h3>
    <div class="w-table-wrap"><table class="w-table">
      <thead><tr><th>月份</th><th>人类指令数</th><th>中位字数</th><th>平均字数</th><th>工具调用/指令</th><th>算力/指令</th><th>后台异步子任务</th></tr></thead>
      <tbody>${((DATA.co_evolution||{}).months||[]).map(mo => `<tr>
        <td class="mono"><b>${esc(mo.month)}</b></td><td class="mono">${fmtNum(mo.prompts)}</td>
        <td class="mono">${mo.med_chars}</td><td class="mono">${mo.avg_chars}</td>
        <td class="mono"><b>${mo.tools_per_prompt}x</b></td><td class="mono">${fmtTok(mo.tokens_per_prompt)}</td>
        <td class="mono">${fmtNum(mo.bg_agents)}</td>
      </tr>`).join('')}</tbody>
    </table></div>
    <h3>各 AI Harness 统计</h3>
    <div class="w-table-wrap"><table class="w-table">
      <thead><tr><th>Harness</th><th>总 Tokens</th><th>API 等价 ($)</th><th>会话</th><th>活跃天</th><th>跨度</th></tr></thead>
      <tbody>${(DATA.harnesses||[]).map(h => `<tr>
        <td><b>${esc(h.name)}</b></td><td class="mono">${fmtTok(h.tokens)}</td><td class="mono">$${fmtNum(h.cost_usd)}</td>
        <td class="mono">${fmtNum(h.sessions)}</td><td class="mono">${h.active_days}</td><td class="mono">${esc(h.first_day)} ~ ${esc(h.last_day)}</td>
      </tr>`).join('')}</tbody>
    </table></div>`;
}

function setTheme(k) {
  themeKey = k;
  ['obsidian', 'ember', 'frost'].forEach(t => {
    const id = 'th' + t.charAt(0).toUpperCase() + t.slice(1);
    document.getElementById(id).classList.toggle('active', t === k);
  });
  renderAll();
  showToast('已切换主题：' + THEMES[k].name);
}

function goCard(idx) {
  const maxIdx = getCards().length - 1;
  const next = Math.max(0, Math.min(maxIdx, idx));
  lastDirection = next >= currentIdx ? 1 : -1;
  currentIdx = next;
  renderAll();
  if (autoPlay) scheduleAutoNext();
}
function stepCard(d) { goCard(currentIdx + d); }

function scheduleAutoNext() {
  clearTimeout(autoTimer); if (!autoPlay) return;
  autoTimer = setTimeout(() => { if (currentIdx < getCards().length - 1) goCard(currentIdx + 1); else toggleAutoplay(); }, 6000);
}
function toggleAutoplay() {
  autoPlay = !autoPlay;
  const b = document.getElementById('btnAutoplay');
  b.textContent = autoPlay ? '暂停' : '连播'; b.classList.toggle('active', autoPlay);
  if (autoPlay) { if (viewMode !== 'deck') toggleMode(); renderProgress(getCards()); scheduleAutoNext(); }
  else { clearTimeout(autoTimer); renderProgress(getCards()); }
}
function toggleSound() {
  soundEnabled = !soundEnabled;
  const b = document.getElementById('btnSound');
  b.textContent = soundEnabled ? '音效：开' : '音效：关'; b.classList.toggle('active', soundEnabled);
  if (soundEnabled) playSfx('chime');
}
function toggleMode() {
  viewMode = viewMode === 'deck' ? 'gallery' : 'deck';
  if (viewMode !== 'deck' && autoPlay) toggleAutoplay();
  const b = document.getElementById('btnMode');
  b.textContent = viewMode === 'deck' ? '16卡全景墙' : '返回翻页';
  b.classList.toggle('active', viewMode === 'gallery');
  document.getElementById('deckContainer').classList.toggle('hidden', viewMode !== 'deck');
  document.getElementById('galleryContainer').classList.toggle('hidden', viewMode !== 'gallery');
  renderAll();
}
function jumpFromGallery(idx) { currentIdx = idx; toggleMode(); }
function togglePrivacy() {
  privacyMode = !privacyMode;
  const b = document.getElementById('btnPrivacy');
  b.textContent = privacyMode ? '隐私保护：开' : '隐私保护：关'; b.classList.toggle('active', privacyMode);
  renderAll(); showToast(privacyMode ? '已开启隐私保护' : '已切换为短名模式（不含路径）');
}
function toggleDrawer() {
  const el = document.getElementById('auditDrawer'), open = el.classList.contains('hidden');
  if (open) renderDrawer();
  el.classList.toggle('hidden'); document.getElementById('btnAudit').classList.toggle('active', open);
}

// -------- Pure Offline 1:1 Live-Card 2x Retina PNG Exporter (WebGL + DOM/SVG/Canvas) --------
async function captureLiveCardDataUrl(cardEl, th) {
  const rect = cardEl.getBoundingClientRect();
  const cw = Math.max(320, Math.round(rect.width));
  const ch = Math.max(480, Math.round(rect.height));
  const pad = 22, dpr = 2;
  const outW = (cw + pad * 2) * dpr;
  const outH = (ch + pad * 2) * dpr;

  const outCanvas = document.createElement('canvas');
  outCanvas.width = outW;
  outCanvas.height = outH;
  const ctx = outCanvas.getContext('2d');
  ctx.scale(dpr, dpr);

  // Outer backdrop + luminous card border frame
  const bg = ctx.createLinearGradient(0, 0, cw + pad * 2, ch + pad * 2);
  bg.addColorStop(0, th.frost ? '#e2e8f0' : '#05070e');
  bg.addColorStop(1, th.frost ? '#cbd5e1' : '#090d1a');
  ctx.fillStyle = bg;
  ctx.fillRect(0, 0, cw + pad * 2, ch + pad * 2);

  function roundRectPath(x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  // Luminous gradient border around card
  const borderGrad = ctx.createLinearGradient(pad, pad, pad + cw, pad + ch);
  borderGrad.addColorStop(0, th.b1);
  borderGrad.addColorStop(0.5, th.b2);
  borderGrad.addColorStop(1, th.a1);
  ctx.save();
  ctx.shadowColor = th.glow;
  ctx.shadowBlur = 28;
  roundRectPath(pad - 1.5, pad - 1.5, cw + 3, ch + 3, 26);
  ctx.fillStyle = borderGrad;
  ctx.fill();
  ctx.restore();

  // Clip inside rounded card
  ctx.save();
  roundRectPath(pad, pad, cw, ch, 24.5);
  ctx.clip();

  // Layer 1: Exact live WebGL liquid prism background (or gradient fallback)
  const liveShader = cardEl.querySelector('#shaderCanvas');
  let drewShader = false;
  if (liveShader && liveShader.width > 0 && liveShader.height > 0) {
    try {
      ctx.drawImage(liveShader, pad, pad, cw, ch);
      drewShader = true;
    } catch (_) {}
  }
  if (!drewShader) {
    const cg = ctx.createLinearGradient(pad, pad, pad + cw, pad + ch);
    cg.addColorStop(0, th.bgHex[0]); cg.addColorStop(1, th.bgHex[1]);
    ctx.fillStyle = cg;
    ctx.fillRect(pad, pad, cw, ch);
  }

  // Layer 2: Clone DOM with exact CSS & replace any live inner canvases (e.g. 3D skyline) with crisp PNG snapshots
  const clone = cardEl.cloneNode(true);
  clone.style.width = cw + 'px';
  clone.style.height = ch + 'px';
  clone.style.minHeight = ch + 'px';
  clone.style.margin = '0';
  clone.style.background = 'transparent';
  clone.style.borderRadius = '24.5px';
  clone.querySelectorAll('#shaderCanvas, .fx-canvas, .grain').forEach(el => el.remove());

  const liveCanvases = Array.from(cardEl.querySelectorAll('canvas')).filter(c => c.id !== 'shaderCanvas' && !c.classList.contains('fx-canvas'));
  const cloneCanvases = Array.from(clone.querySelectorAll('canvas'));
  liveCanvases.forEach((lc, i) => {
    const cc = cloneCanvases[i];
    if (!cc || !lc.width || !lc.height) return;
    try {
      let srcUrl = '';
      if (lc.id === 'skylineCanvas') {
        const tmp = document.createElement('canvas');
        const tw = (lc.clientWidth || 480) * 2, th2 = (lc.clientHeight || 248) * 2;
        tmp.width = tw; tmp.height = th2;
        const tctx = tmp.getContext('2d');
        tctx.scale(2, 2);
        drawIsometricCity(tctx, tw / 2, th2 / 2, th, 1.0, 0, 0, false);
        srcUrl = tmp.toDataURL('image/png');
      } else {
        srcUrl = lc.toDataURL('image/png');
      }
      const img = document.createElement('img');
      img.src = srcUrl;
      img.className = cc.className;
      img.style.width = (lc.clientWidth || cc.width) + 'px';
      img.style.height = (lc.clientHeight || cc.height) + 'px';
      img.style.display = 'block';
      img.style.borderRadius = '10px';
      cc.replaceWith(img);
    } catch (_) {}
  });

  // Collect ALL <style> sheets (so host-injected theme <style> never shadows our main stylesheet)
  const rawStyles = Array.from(document.querySelectorAll('style')).map(s => s.textContent || '').join('\n');
  const styleText = rawStyles
    .replace(/@property\s+--[^{]+\{[^}]*\}/g, '')
    .replace(/\.grain\s*\{[^}]*\}/g, '');
  const extraCss = `
    * { animation: none !important; transition: none !important; }
    body, .prism-card { font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "PingFang SC", "Hiragino Sans GB", "Segoe UI", sans-serif !important; }
    .prism-card { background: transparent !important; padding: 25px 23px 21px !important; }
    .grid-3 { grid-template-columns: repeat(3, 1fr) !important; }
    .crew-tabs { grid-template-columns: repeat(4, 1fr) !important; }
    .glass { background: ${th.frost ? 'rgba(255,255,255,0.82)' : 'rgba(10,14,26,0.58)'} !important; backdrop-filter: none !important; }
    .holo-foil { opacity: 0.14 !important; }
  `;
  const wrapper = document.createElement('div');
  wrapper.setAttribute('xmlns', 'http://www.w3.org/1999/xhtml');
  wrapper.style.width = cw + 'px';
  wrapper.style.height = ch + 'px';
  const styleEl = document.createElement('style');
  styleEl.textContent = styleText + '\n' + extraCss;
  wrapper.appendChild(styleEl);
  wrapper.appendChild(clone);

  const xhtml = new XMLSerializer().serializeToString(wrapper);
  const svgStr = `<svg xmlns="http://www.w3.org/2000/svg" width="${cw}" height="${ch}" viewBox="0 0 ${cw} ${ch}"><foreignObject width="100%" height="100%">${xhtml}</foreignObject></svg>`;
  const svgDataUrl = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svgStr);

  await new Promise((resolve, reject) => {
    const img = new Image();
    img.onload = () => {
      try {
        ctx.drawImage(img, pad, pad, cw, ch);
        resolve();
      } catch (e) { reject(e); }
    };
    img.onerror = reject;
    img.src = svgDataUrl;
  });

  ctx.restore();
  return outCanvas.toDataURL('image/png');
}

function wrapText(ctx, text, x, y, maxW, lineH) {
  let line = '', cy = y;
  for (const ch of Array.from(String(text || ''))) {
    if (ctx.measureText(line + ch).width > maxW && line) { ctx.fillText(line, x, cy); line = ch; cy += lineH; }
    else line += ch;
  }
  if (line) { ctx.fillText(line, x, cy); cy += lineH; }
  return cy;
}
function exportCardFallbackPng(idx) {
  const th = THEMES[themeKey], cards = getCards(), c = cards[idx];
  const W = 1080, H = 1920, canvas = document.createElement('canvas');
  canvas.width = W; canvas.height = H;
  const ctx = canvas.getContext('2d');
  const g = ctx.createLinearGradient(0, 0, W, H);
  g.addColorStop(0, th.bgHex[0]); g.addColorStop(1, th.bgHex[1]);
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  const gl = ctx.createRadialGradient(W*0.82, H*0.18, 40, W*0.82, H*0.18, 660);
  gl.addColorStop(0, th.accHex + '44'); gl.addColorStop(1, 'transparent');
  ctx.fillStyle = gl; ctx.fillRect(0, 0, W, H);

  ctx.strokeStyle = th.fgHex + '28'; ctx.lineWidth = 3; ctx.strokeRect(48, 48, W - 96, H - 96);
  ctx.fillStyle = th.accHex; ctx.font = '800 30px ui-monospace, sans-serif';
  ctx.fillText(`${String(idx+1).padStart(2,'0')} / ${cards.length}  ·  ${DATA.meta.year} AI YEAR WRAPPED`, 92, 148);
  ctx.fillStyle = th.fgHex; ctx.font = '900 72px -apple-system, "PingFang SC", sans-serif';
  let y = wrapText(ctx, c.title, 92, 266, W - 184, 90);
  ctx.fillStyle = th.accHex; ctx.fillRect(92, y + 18, 124, 8); y += 110;

  (c.pngLines || []).forEach((line, li) => {
    ctx.fillStyle = th.frost ? 'rgba(15,23,42,0.06)' : 'rgba(255,255,255,0.08)';
    ctx.fillRect(92, y - 46, W - 184, 166);
    ctx.fillStyle = li === 0 ? th.accHex : th.fgHex;
    ctx.font = (li === 0 ? '800 40px' : '600 32px') + ' -apple-system, "PingFang SC", sans-serif';
    wrapText(ctx, line, 128, y + 20, W - 256, 50);
    y += 196;
  });

  ctx.fillStyle = th.fgHex; ctx.globalAlpha = 0.62; ctx.font = '600 26px ui-monospace, monospace';
  ctx.fillText(`[${DATA.rpg_stats ? DATA.rpg_stats.rarity : 'SSR'}] ${DATA.persona.title}  ·  ${DATA.meta.date_min} ~ ${DATA.meta.date_max}`, 92, H - 115);
  ctx.fillText(`ai-year-wrapped · ${th.name}`, 92, H - 76);
  ctx.globalAlpha = 1;
  return canvas.toDataURL('image/png');
}

async function exportCardPng(idx) {
  const th = THEMES[themeKey], cards = getCards(), c = cards[idx];
  const fn = `ai-wrapped-${DATA.meta.year}-${String(idx+1).padStart(2,'0')}-${c.id}.png`;
  let dataUrl = '';
  try {
    // If not currently viewing this card in deck mode, switch to it briefly or find in gallery
    let targetEl = (viewMode === 'deck' && idx === currentIdx) ? document.getElementById('activeCard') : null;
    if (!targetEl && viewMode === 'gallery') {
      const galCards = document.querySelectorAll('#galleryContainer .prism-card');
      targetEl = galCards[idx] || null;
    }
    if (targetEl) {
      dataUrl = await captureLiveCardDataUrl(targetEl, th);
    }
  } catch (_) {}
  if (!dataUrl) {
    dataUrl = exportCardFallbackPng(idx);
  }
  await deliverExportedPng(dataUrl, fn, `${c.title}`);
}
function exportCurrentPng() { exportCardPng(currentIdx); }

function copyShareText() {
  const m = DATA.macro, topM = (DATA.models||[])[0], evo = DATA.co_evolution || {};
  const syc = DATA.sycophancy || {}, auto = DATA.autonomy || {}, eng = DATA.energy_footprint || {}, rpg = DATA.rpg_stats || {};
  const lines = [
    `✨ 我的 ${DATA.meta.year} AI 年度总结（${DATA.meta.date_min} ~ ${DATA.meta.date_max}）`,
    `🃏 抽中 [${rpg.rarity || 'SSR'} · 战力 ${fmtNum(rpg.power_level || 0)}] 「${DATA.persona.title}」`,
    `📈 人机进化：单句撬动 AI 工具暴涨 ${evo.tools_leverage_gain || 1}x · 最长放手连跑 ${auto.max_run ? auto.max_run.tools + ' 步/' + auto.max_run.duration_min + ' 分钟' : '—'}`,
    `🙇 AI 滑跪认错：全年共 ${fmtNum(syc.total || 0)} 次（冠军：${syc.top_provider || '—'}）`,
    `⚡ 总吞吐：${fmtTok(m.total_tokens)} Tokens · 约耗电 ${eng.kwh || 0} kWh · 最长连击 ${DATA.heatmap.longest_streak} 天`,
    `💰 API 等价：$${fmtNum(m.est_cost_usd)}（≈¥${fmtNum(m.est_cost_cny)}），Cache 命中 ${(m.cache_hit_rate*100).toFixed(1)}% 省 $${fmtNum(m.cache_saved_usd)}`,
    `🏆 王牌模型：${topM ? topM.name : '—'} | 覆盖 ${(DATA.harnesses||[]).length} 套 AI Harness`,
    `#AIYearWrapped #${DATA.meta.year}AI年度总结`
  ].join('\n');
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(lines).then(() => showToast('已复制文字版年度总结！'));
  } else showToast('请直接点击存图 PNG');
}

document.addEventListener('keydown', (e) => {
  if (viewMode !== 'deck') return;
  if (e.key === 'ArrowRight' || e.key === ' ') { e.preventDefault(); stepCard(1); }
  else if (e.key === 'ArrowLeft') { e.preventDefault(); stepCard(-1); }
});
const vpEl = document.getElementById('deckViewport');
vpEl.addEventListener('touchstart', (e) => { touchStartX = e.touches[0].clientX; }, { passive: true });
vpEl.addEventListener('touchend', (e) => {
  if (touchStartX === null) return;
  const dx = e.changedTouches[0].clientX - touchStartX; touchStartX = null;
  if (Math.abs(dx) > 45) stepCard(dx < 0 ? 1 : -1);
}, { passive: true });

(function applyUrlParams() {
  try {
    const q = new URLSearchParams(window.location.search);
    const th = q.get('theme');
    if (th && THEMES[th]) {
      themeKey = th;
      ['obsidian', 'ember', 'frost'].forEach(t => {
        const el = document.getElementById('th' + t.charAt(0).toUpperCase() + t.slice(1));
        if (el) el.classList.toggle('active', t === th);
      });
    }
    if (q.get('revealed') === '1') packRevealed = true;
    const ci = parseInt(q.get('card') || '', 10);
    if (!Number.isNaN(ci) && ci >= 0 && ci < 16) currentIdx = ci;
    if (q.get('clean') === '1') {
      document.body.classList.add('screenshot-settled');
      const tb = document.querySelector('.w-toolbar');
      const bt = document.querySelector('.p-bottom');
      if (tb) tb.style.display = 'none';
      if (bt) bt.style.display = 'none';
      const app = document.getElementById('app');
      if (app) app.style.padding = '16px';
    }
  } catch (_) {}
})();

renderAll();
</script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description="Render 16-Chapter Obsidian Prism WebGL AI Year Wrapped HTML")
    ap.add_argument("--input", required=True, help="Input summary JSON from collect_usage.py")
    ap.add_argument("--out", required=True, help="Output standalone HTML path")
    ap.add_argument("--title", default="", help="Custom page title")
    ap.add_argument("--redact-source", action="store_true", help="Permanently replace project names inside embedded JSON")
    args = ap.parse_args()

    data = json.loads(Path(args.input).expanduser().read_text(encoding="utf-8"))
    if args.redact_source:
        alias = {}
        def _anon(p):
            if not p or p in ("暂无记录", "—", "通用工作区", "AI 助手对话区"):
                return p
            if p not in alias:
                alias[p] = f"核心项目 #{len(alias) + 1}"
            return alias[p]
        for pr in data.get("projects", []): pr["name"] = _anon(pr.get("name", ""))
        for s in data.get("seasons", []): s["top_project"] = _anon(s.get("top_project", ""))
        for mo in data.get("months", []): mo["top_project"] = _anon(mo.get("top_project", ""))
        pk = data.get("heatmap", {}).get("peak_day")
        if pk and pk.get("top_project"): pk["top_project"] = _anon(pk["top_project"])
        lm = data.get("circadian", {}).get("latest_midnight")
        if lm and lm.get("project"): lm["project"] = _anon(lm["project"])
        for grp in ("top_by_tokens", "top_by_turns"):
            for ep in data.get("epics", {}).get(grp, []): ep["project"] = _anon(ep.get("project", ""))

    year = data.get("meta", {}).get("year", "2026")
    title = args.title.strip() or f"{year} AI 年度总结 · AI Year Wrapped"
    data_json = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

    out_html = HTML_TEMPLATE.replace("__PAGE_TITLE__", html.escape(title)).replace("__DATA_JSON__", data_json)
    out_path = Path(args.out).expanduser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out_html, encoding="utf-8")
    print(f"Rendered {out_path} ({out_path.stat().st_size / 1024.0:.1f} KB, 16 Obsidian Prism WebGL cards)")


if __name__ == "__main__":
    main()
