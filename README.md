<div align="center">

# ✨ AI Year Wrapped

**Universal, Zero-Dependency, Privacy-First Annual AI Usage Report & Agent Skill**  
**通用、零依赖、隐私优先的个人 AI 年度总结生成器 & Agent Skill（16 卡旗舰版）**

[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B%20stdlib%20only-38bdf8?style=flat-square&logo=python&logoColor=white)](scripts/collect_usage.py)
[![Offline Single HTML](https://img.shields.io/badge/Output-100%25%20Offline%20WebGL%20HTML-a855f7?style=flat-square)](#)
[![Harnesses 20+](https://img.shields.io/badge/AI%20Harnesses-20%2B%20Auto--Detected-34d399?style=flat-square)](#supported-ai-harnesses--data-sources)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](LICENSE)

</div>

---

> **Scan 20+ local AI coding agents, CLI harnesses, IDEs, local LLM runners, and optional cloud/web exports — and turn your real logs into a 16-chapter 60FPS WebGL Liquid Glass interactive annual report.**
>
> 自动扫描本机 **20+ 主流 AI 编程工具 / CLI / IDE / 本地模型引擎**（支持导入 ChatGPT / Claude.ai 导出与 API 账单），纯 Python 标准库零依赖、100% 本地离线生成一份**支持 3 套实时 WebGL 主题、3D 算力城市壁纸导出、交互式撕开盲盒揭晓 UR/SSR 角色卡**的年度总结报告。

---

## 📸 Visual Preview（100% 虚构示范数据预览 / Synthetic Demo）

> All screenshots below and `examples/demo-2026.html` are generated from **100% synthetic demo data** (`examples/generate_demo.py`) and contain **zero real personal logs or conversations**.  
> 以下预览图与仓库内置 Demo 均由 `examples/generate_demo.py` 纯虚构生成，不含任何真实个人日志与隐私信息。

<table>
  <tr>
    <td align="center" width="33%">
      <img src="assets/preview-01-cover.png" alt="01 Cover - Obsidian Prism" /><br/>
      <sub><b>01 · 启封封面</b>（曜石极光 Obsidian）</sub>
    </td>
    <td align="center" width="33%">
      <img src="assets/preview-02-evolution.png" alt="02 Human-AI Co-Evolution" /><br/>
      <sub><b>02 · 人机协同进化曲线</b>（工具杠杆跃升）</sub>
    </td>
    <td align="center" width="33%">
      <img src="assets/preview-05-sycophancy.png" alt="05 AI Sycophancy Leaderboard - Solar Ember" /><br/>
      <sub><b>05 · AI 滑跪认错榜</b>（液态炽焰 Ember）</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="33%">
      <img src="assets/preview-12-skyline.png" alt="12 3D Compute Skyline" /><br/>
      <sub><b>12 · 3D 算力城市天际线</b>（可导出 2560×1440 壁纸）</sub>
    </td>
    <td align="center" width="33%">
      <img src="assets/preview-13-calendar.png" alt="13 Monthly Calendar Heatmap - Arctic Frost" /><br/>
      <sub><b>13 · 真实周一至周日月历热力图</b>（极光冰晶 Frost）</sub>
    </td>
    <td align="center" width="33%">
      <img src="assets/preview-16-rpg-card.png" alt="16 UR RPG Collector Card" /><br/>
      <sub><b>16 · 撕盲盒揭晓 UR 全息角色卡 + RPG 五维</b></sub>
    </td>
  </tr>
</table>

---

## 🔥 16 Viral Chapters & Highlights

| # | Chapter | What It Uncovers |
| :-: | :--- | :--- |
| **01** | **Cover 启封** | Year, active days, scanned files, and all auto-detected AI Harnesses |
| **02** | **Co-Evolution 人机协同进化史** | Monthly dual-axis curve of `tools/prompt` & `tokens/prompt` leverage + background subagent surge (pure human prompts, system injections stripped) |
| **03** | **Dialogue Shift 对话方式的三次跃迁** | Real median-length representative prompts across early / mid / late year |
| **04** | **Autonomy Record 年度最长放手纪录** | Longest uninterrupted AI tool-calling chain between two human messages + 20+ step hands-off runs |
| **05** | **AI Sycophancy 滑跪认错榜** | Counts how many times models said *"You're absolutely right / 你说得对 / 抱歉"* by provider, model, and phrase |
| **06** | **Debug Loop & Rage-Quit 鬼打墙与血压飙升** | Longest consecutive frustration/correction loop + abrupt 2h+ silence "rage-quit" detector |
| **07** | **Interactive Crew & Model Hopping 多端编队与极限换乘** | Clickable 4-member Harness switcher + max distinct real models switched in a single day |
| **08** | **Provider Drama 供应商爱恨情仇** | Auto-detects vendor breakups/hiatuses, rebounds/substitutes, comebacks, and late-year breakouts |
| **09** | **Macro Scale & Energy 算力总账单与机房能耗** | Total tokens + conservative estimate of kWh, MacBook Pro charges, EV charges, and 500ml cooling water bottles |
| **10** | **Compute Receipt & Cache Alchemy 算力小票与缓存炼金** | API equivalent value (USD/CNY), Prompt Cache hit rate, and money saved by caching |
| **11** | **Top Models 年度王牌模型榜** | Quantum dual-orbit core + Top 6 model share ranking + heavy vs fast tier mix |
| **12** | **3D Compute Skyline & 2560×1440 Wallpaper** | Generative 3D isometric neon skyscraper city built from daily tokens + **1-click 2560×1440 PNG desktop wallpaper export** |
| **13** | **Activity Calendar 年度作战日历** | True Monday–Sunday aligned monthly calendar heatmap with quantile 5-step glow & hover day inspector |
| **14** | **24H Polar Radar & Midnight Companion** | Scanning 24-hour polar clock + your latest late-night coding session |
| **15** | **Terminal Mileage & Tortured Extensions** | Top shell command families (`git`, `python`, `docker`, ...), most edited file extensions (`.ts`, `.py`, ... — **zero paths**), keystrokes saved, and peak concurrency |
| **16** | **Booster Pack Rip → UR/SSR RPG Card** | Interactive sealed foil pack rip with particle burst revealing your **UR/SSR/SR** rarity, Power Level, and **RPG 5-Stat Panel** (`DELEGATION / CACHE-FU / CHAOS / DEBUGGING / NOCTURNAL`) |

---

## 🛠️ Supported AI Harnesses & Data Sources

- **CLI / Agentic Harnesses (Exact Tokens + Tool Calls + Cost)**:  
  Claude Code · OpenAI Codex CLI · Antigravity / Orca AGY · OpenClaw · OpenCode · Gemini CLI · Cline · Roo Code · Amp · Goose · Aider · Continue · Factory Droid · Pi · Qwen Code / Kilo Code
- **IDEs & Desktop Clients (Sessions / Activity)**:  
  Cursor · Windsurf / Codeium · GitHub Copilot Chat · Zed AI · Kiro / Trae · Claude Desktop · Cherry Studio · Orca AI-Vault (`Grok CLI`, `Hermes Agent`, `ZCode`, etc.)
- **Local LLM Runners**:  
  Ollama · LM Studio
- **Optional Cloud / Web Exports (`--import`)**:  
  ChatGPT `conversations.json` · Claude.ai `conversations.json` · OpenAI / Anthropic / OpenRouter / DeepSeek billing CSVs

See [`references/data-sources.md`](references/data-sources.md) for the complete path map, deduplication rules, and API pricing table.

---

## 🚀 Quick Start

### Option A: Use Directly as an Agent Skill (Recommended)

Install into Claude Code / Codex / Antigravity / Orca / OpenClaw:

```bash
# Via skills CLI
npx skills add anderson1950s/ai-year-wrapped

# Or clone directly into your skills folder
git clone https://github.com/anderson1950s/ai-year-wrapped.git ~/.agents/skills/ai-year-wrapped
```

Then simply ask your AI agent:
> **"帮我用 ai-year-wrapped 生成我的 2026 AI 年度总结"** / **"Run ai-year-wrapped for my 2026 AI usage"**

### Option B: Run Standalone via Python 3 (Zero `pip install`)

```bash
git clone https://github.com/anderson1950s/ai-year-wrapped.git
cd ai-year-wrapped

# 1. Scan & aggregate local logs (100% offline, zero network calls)
python3 scripts/collect_usage.py \
  --year 2026 \
  --tz Asia/Shanghai \
  --out ./wrapped-2026.json

# 2. Render 16-chapter interactive WebGL HTML report
python3 scripts/render_wrapped.py \
  --input ./wrapped-2026.json \
  --out ./ai-year-wrapped-2026.html \
  --title "2026 AI 年度总结"

# Optional: permanently anonymize project short names inside HTML source for public sharing
python3 scripts/render_wrapped.py \
  --input ./wrapped-2026.json \
  --out ./ai-year-wrapped-2026-public.html \
  --redact-source
```

Open `ai-year-wrapped-2026.html` in any modern browser — switch between **Obsidian Prism / Solar Ember / Arctic Frost**, export **1080×1920** card posters, or download your **2560×1440 3D Compute Skyline** desktop wallpaper!

### Try the Built-in Synthetic Demo

```bash
open examples/demo-2026.html
```

---

## 🔒 Privacy & Accuracy Guarantees

1. **100% Local & Offline**: Both scripts use Python 3 stdlib only. Generated HTML makes **zero external network/CDN requests**.
2. **Privacy Protection ON by Default**:
   - Never reads auth/credential files; automatically redacts API key patterns (`sk-*`, `ghp_*`, `Bearer *`, JWTs, emails, IPs).
   - Never writes `/Users/...`, `/home/...`, or OS usernames into JSON or HTML.
   - Project names are anonymized by default (`核心项目 #1/#2...`); terminal stats record only command verbs and file extensions (zero file paths).
   - Use `--redact-source` when publishing the HTML file publicly.
3. **Strict Deduplication**:
   - File-level `realpath` + `(st_dev, st_ino)` deduplication prevents symlink/multi-profile double counting.
   - Message-level final-usage deduplication for Claude Code & monotonic delta diffing for Codex CLI.

---

## 📄 License

[MIT](LICENSE)
