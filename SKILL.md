---
name: ai-year-wrapped
description: Universal, shareable annual AI usage report generator ("AI Year Wrapped"). Automatically scans 20+ local AI coding agents, CLI harnesses, IDEs, local LLM runners, and optional cloud/web exports to produce a 16-chapter 60FPS WebGL Liquid Glass interactive HTML report with 3 live themes — featuring Human-AI Co-Evolution curves, 3-stage typical dialogues, Max Uninterrupted Autonomous Run, AI Sycophancy & Apology Leaderboard, Debug Loop & Rage-Quit Detector, Interactive Crew Switcher & Model-Hopping Record, Provider Drama Chronicle, Physical Energy & Cooling Footprint, 3D Isometric Neon Compute Skyline + 2560x1440 Desktop Wallpaper PNG Export, real Mon-Sun Calendar Heatmap, Terminal Mileage & Tortured File Extensions, Interactive Booster Pack Rip UR/SSR RPG Card, privacy protection ON by default, and offline 1080x1920 PNG poster export.
---

# AI Year Wrapped（通用多平台 AI 年度总结生成器 · v5.0 16卡旗舰版）

将个人电脑上**所有主流 AI 编程 Harness、CLI、IDE 插件、桌面客户端、本地模型引擎以及可选的云端/网页导出数据**，汇聚成一份**3 套实时 WebGL 流体玻璃主题（曜石极光 / 液态炽焰 / 极光冰晶）的 16 章交互式年度报告**。

本 Skill 设计为**零个人硬编码、跨机器可分享、零第三方依赖（仅需 Python 3 标准库，100% 离线运行）**，任何开发者拿到后均可一键扫描本机并生成自己的年度 AI 报告。

## 支持的 AI Harness 与数据源（20+）

| 类别 | 自动探测的 AI 工具 / Harness |
| :--- | :--- |
| **CLI / Agentic Harnesses（精确 Token + 费用 + 工具链）** | Claude Code (`~/.claude`, Orca `claude-profiles`) · OpenAI Codex CLI (`~/.codex`, Orca `codex-accounts`) · Antigravity / Orca AGY (`agy-sessions`, `~/.gemini/antigravity-cli`) · OpenClaw (`~/.openclaw`) · OpenCode (`~/.local/share/opencode`) · Gemini CLI (`~/.gemini/tmp`) · Cline & Roo Code (VS Code globalStorage) · Amp (`~/.local/share/amp`) · Goose (`~/.local/share/goose`) · Aider (`~/.aider.chat.history.md`) · Continue (`~/.continue`) · Factory Droid (`~/.factory`) · Pi (`~/.pi`) · Qwen Code / Kilo Code |
| **IDE & 桌面客户端（会话 / 活跃度）** | Cursor (`state.vscdb` & `~/.cursor`) · Windsurf / Codeium (`~/.codeium`) · GitHub Copilot Chat (VS Code `workspaceStorage`) · Zed AI (`Zed/threads`) · Kiro / Trae · Claude Desktop · Cherry Studio · Orca AI-Vault (`session-search.sqlite`, 自动索引 Grok / Hermes / ZCode 等) |
| **本地模型引擎** | Ollama (`~/.ollama`) · LM Studio (`~/.lmstudio`) |
| **可选云端 / 网页导出（`--import`）** | ChatGPT 网页版 `conversations.json` · Claude.ai 网页版 `conversations.json` · OpenAI / Anthropic / OpenRouter / DeepSeek API 账单 CSV |

完整路径映射、去重规则与 API 计价表见 `references/data-sources.md`。

---

## 快速使用（2 条命令一键出报告）

本 Skill 内置两支零依赖 Python 3 脚本（位于本 Skill 目录的 `scripts/` 下）：

### 1. 扫描并聚合全量 AI 使用数据
```bash
python3 scripts/collect_usage.py \
  --year 2026 \
  --tz Asia/Shanghai \
  --out ./wrapped-2026.json
```

**常用可选参数：**
- `--year 2026`（默认当前年份；传 `--year all` 统计全部历史）
- `--import /path/to/chatgpt-export/conversations.json`（可多次传入，自动识别 ChatGPT / Claude.ai 导出或 API 账单 CSV）
- `--extra-home /path/to/other-machine-backup`（合并另一台电脑的 `~/.claude`、`~/.codex` 等目录）
- `--max-mb 0`（不限单文件体积；默认自动跳过 >500MB 的非对话缓存文件）
- `--currency-rate 7.25`（USD→CNY 换算汇率，默认 `7.25`）

### 2. 渲染 16 章 WebGL 流体玻璃互动 HTML 报告
```bash
python3 scripts/render_wrapped.py \
  --input ./wrapped-2026.json \
  --out ./ai-year-wrapped-2026.html \
  --title "2026 AI 年度总结"
```
> 如需将 HTML 源码直接公开发布到博客/GitHub Pages，追加 `--redact-source` 参数可在写入 JSON 前永久抹除原始项目短名。

---

## 核心工程保障

1. **零重复统计（Strict Deduplication）**：
   - 文件级：`os.path.realpath()` + `(st_dev, st_ino)` 去重，彻底杜绝软链接与多 Profile 镜像目录（如 `~/.claude/projects` 与 `orca/claude-profiles`）重复计数。
   - 消息级：Claude Code 按 `(session, message.id/requestId)` 取终态最大 usage；Codex CLI 严禁累加 `total_token_usage` 累计值，统一按单调差分计入；自动过滤 `<synthetic>` 内部标记；Orca `ai-vault` 仅补齐无原生 JSONL 日志的 Harness，绝不重复计数。
2. **隐私安全默认开启（Privacy-by-Default）**：
   - 采集阶段绝不读取认证文件/密钥，自动正则过滤 `sk-*`、`ghp_*`、`Bearer *`、JWT、长随机串和邮箱/IP，底层彻底剥离 `/Users/...`、`/home/...` 与本机用户名。
   - 渲染阶段默认开启**隐私保护开关**（项目名匿名化为 `核心项目 #1/#2...`，终端统计仅记录命令头与文件后缀，绝不暴露真实路径），可直接录屏、存图 PNG 或发朋友圈/即刻/X。
3. **16 章高传播维度 + 3 套实时 WebGL 主题 + 双规格离线 PNG 导出**：
   - **3 套实时主题一键切换**：`曜石极光 (Obsidian Prism)`、`液态炽焰 (Solar Ember)`、`极光冰晶 (Arctic Frost)`，驱动 60FPS GPU WebGL 流体折射网格、流光边框、Apple Liquid Glass 毛玻璃卡片与 3D 弹簧倾角。
   - **16 张硬核有趣卡片**：人机协同进化双轴曲线、三阶段真实对话对比、**年度最长放手纪录**、**AI 滑跪认错榜**、**鬼打墙与疑似摔键盘现场**、多端编队交互切换 + **单日极限换乘纪录**、供应商「爱恨情仇」编年史、算力总账单 + **机房电费与冷却水能耗**、算力小票与缓存炼金术、王牌模型双轨光环、**3D 算力城市天际线 + 2560×1440 桌面壁纸一键导出**、周一至周日真实月历热力图、24H 极坐标扫描雷达与凌晨最晚一夜、**终端命令战绩与受虐文件后缀**、**交互式撕开盲盒揭晓 UR/SSR 全息角色卡 + RPG 五维属性**。

---

## Agent 执行清单

当用户触发本 Skill 时，按以下 4 步执行：
1. **探测与聚合**：运行 `scripts/collect_usage.py`（支持先加 `--dry-run` 仅列出发现的 Harness 和时间跨度供确认）。
2. **核验统计口径**：检查输出 JSON 的 `meta` 与新增指标（`co_evolution`、`autonomy`、`sycophancy`、`friction`、`model_hopping`、`terminal_stack`、`energy_footprint`、`rpg_stats`）是否存在异常尖峰或漏扫。
3. **生成与自动化校验**：运行 `scripts/render_wrapped.py` 生成单文件 HTML；用 `node --check` 校验内联 JS 语法，并校验产物不含本地路径、用户名、密钥样式片段，体积 <512 KB。
4. **交付与文字版**：提供可打开的 HTML 报告（如支持内联视觉则同步内联呈现），并附带一份可直接分享的纯文本年度亮点摘要。

## 参考文档

- 全量 20+ Harness 路径、Schema、去重与定价规范：`references/data-sources.md`
- 16 张卡片完整分镜、RPG 五维/稀有度算法与动效/导出规范：`references/card-storyboard.md`
