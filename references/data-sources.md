# 通用 20+ AI Harness 数据源、去重与计价规范

本参考面向**任意用户的 macOS / Linux / WSL 环境**，不包含任何个人硬编码路径。`scripts/collect_usage.py` 会按优先级自动探测本机存在的目录并安全只读扫描。

---

## 一、Tier 1：高精度 Token + 模型 + 时间戳源

| Harness | 跨平台默认路径 | 格式与核心字段 | 去重铁律 |
| :--- | :--- | :--- | :--- |
| **Claude Code** | `~/.claude/projects/**/*.jsonl`<br>`~/Library/Application Support/orca/claude-profiles/*/home/projects/**/*.jsonl`<br>`~/.config/orca/claude-profiles/*/home/projects/**/*.jsonl` | JSONL：`timestamp`, `sessionId`, `cwd`, `message.id`, `requestId`, `message.model`, `message.usage` (`input_tokens`, `output_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`) | 先按 `realpath` + `(st_dev, st_ino)` 去重文件；再按 `(session_id, message.id or requestId)` 取最大 usage（防止流式分片重复计入）。 |
| **Codex CLI & 多账号 Codex** | `~/.codex/sessions/**/*.jsonl`<br>`~/.codex/archived_sessions/**/*.jsonl`<br>`~/Library/Application Support/orca/codex-accounts/*/home/sessions/**/*.jsonl` | JSONL：`session_meta` (`id`, `cwd`, `timestamp`), `turn_context` (`model`), `event_msg(token_count).info.last_token_usage` / `total_token_usage` (`input_tokens`, `cached_input_tokens`, `cache_write_input_tokens`, `output_tokens`, `reasoning_output_tokens`) | **绝不可直接累加 `total_token_usage`！** 优先按单会话内 `total_token_usage` 做严格正差分（或逐条取未重复的 `last_token_usage`），避免一个 `token_count` 多次刷出导致翻倍。 |
| **OpenClaw** | `~/.openclaw/agents/*/sessions/*.jsonl` | JSONL：`id`, `timestamp`, `message.provider`, `message.model`, `message.usage` (`input`, `output`, `cacheRead`, `cacheWrite`, `totalTokens`), `message.cost.total` | 优先保留直报 `cost.total`；按 `(realpath, id)` 去重；`totalTokens == 0` 仅计入错误/空轮次统计。 |
| **Antigravity / Orca AGY** | `~/Library/Application Support/orca/agy-sessions/**/transcript.jsonl`<br>`~/.gemini/antigravity-cli/brain/*/.system_generated/logs/transcript.jsonl` | JSONL：`PLANNER_RESPONSE` 含 `model`, `input_tokens`, `cache_read_tokens`, `output_tokens`, `thinking`, `tool_calls`, `created_at`；`USER_INPUT` 含用户输入文本与时间 | 只读 `transcript.jsonl`，绝不与 `transcript_full.jsonl` 同时解析；按 `(conv_id, step_index)` 去重。 |
| **OpenCode** | `~/.local/share/opencode/storage/message/**/*.json`<br>`~/.local/share/opencode/opencode.db` | JSON / SQLite：`tokens` (`input`, `output`, `reasoning`, `cache.read`, `cache.write`), `cost`, `modelID`, `providerID`, `time.created` | 按消息 `id` 去重。 |
| **Gemini CLI** | `~/.gemini/tmp/**/chats/*.json` | JSON：`messages[].tokens` (`input`, `output`, `cached`, `thoughts`), `model`, `timestamp` | 按 `(sessionId, message.id)` 去重。 |
| **Cline / Roo Code** | `~/Library/Application Support/Code/User/globalStorage/saoudrizwan.claude-dev/tasks/*/ui_messages.json`<br>`.../rooveterinaryinc.roo-cline/tasks/*/ui_messages.json`<br>`~/.config/Code/User/globalStorage/...` | JSON：`say == "api_req_started"` 的 `text` JSON 含 `tokensIn`, `tokensOut`, `cacheWrites`, `cacheReads`, `cost` | 按 `(task_id, ts)` 去重。 |
| **Amp (Sourcegraph)** | `~/.local/share/amp/threads/*.json` | JSON：`messages[].usage`, `model`, `created` | 按 `(thread_id, msg_idx)` 去重。 |
| **Goose** | `~/.local/share/goose/sessions/*.jsonl` / `*.db` | JSONL / SQLite：会话消息、时间戳、工具调用、token 统计（如有） | 按会话 ID 去重。 |

---

## 二、Tier 2：会话与活跃度补充源（无完整 Token 或元数据索引）

| Harness | 跨平台默认路径 | 可提取维度 |
| :--- | :--- | :--- |
| **Cursor** | `~/Library/Application Support/Cursor/User/globalStorage/state.vscdb`<br>`~/.config/Cursor/User/globalStorage/state.vscdb`<br>`~/.cursor/projects/**/agent-transcripts/*` | 会话数、Composer/Chat 活跃日期、项目分布 |
| **GitHub Copilot Chat** | `~/Library/Application Support/Code/User/workspaceStorage/*/chatSessions/*.json`<br>`~/.config/Code/User/workspaceStorage/*/chatSessions/*.json` | 提问轮次、时间戳、模型名、代码上下文 |
| **Windsurf / Codeium** | `~/.codeium/windsurf/` · `~/Library/Application Support/Windsurf/` | 活跃日志与会话统计 |
| **Zed AI** | `~/Library/Application Support/Zed/threads/` · `~/.local/share/zed/threads/` | 线程数、活跃时间、模型 |
| **Aider** | `~/.aider.chat.history.md`（及指定工作区下 `.aider.chat.history.md`） | 会话日期、提问数、关键词 |
| **Continue.dev** | `~/.continue/sessions/*.json` | 会话数、时间、模型 |
| **Grok CLI** | `~/.grok/sessions/**/prompt_history.jsonl` | 提问数、昼夜节律、关键词 |
| **Orca AI-Vault** | `~/Library/Application Support/orca/ai-vault/session-search.sqlite` | 补齐未在 Tier 1 命中的 Harness（如 `grok`, `hermes`, `zcode`, `cursor`）的会话数、标题与活跃时间 |
| **Ollama / LM Studio** | `~/.ollama/logs/`, `~/.lmstudio/conversations/` | 本地模型清单、本地推理活跃度 |

---

## 三、Tier 3：可选云端 / 网页导出（`--import` 自动识别）

用户可通过 `--import <file_or_dir>` 传入：
1. **ChatGPT 官方导出** (`conversations.json`)：自动识别 `mapping` 结构，提取对话数、消息数、时间分布、模型 (`default_model_slug`)、昼夜节律与关键词。
2. **Claude.ai 官方导出** (`conversations.json`)：自动识别 `chat_messages` 结构，提取对话数、消息数、时间分布与关键词。
3. **API 账单 CSV**（OpenAI / Anthropic / OpenRouter / DeepSeek 等）：自动识别含 `date/timestamp` + `cost/usd` 或 `input_tokens/output_tokens` 列，并入费用与 Token 账单。

---

## 四、统一 API 等价单价表（USD / 1M Tokens）

> 订阅制 CLI（如 Claude Max / ChatGPT Plus & Pro / Cursor Pro）不会在日志中记录实际扣款；按公开 API 单价折算为**「理论算力等价价值」**，报告中明确标注“API 等价估算”，并用于计算 Prompt Cache 省钱额与订阅回本倍数。

| 匹配规则（小写模糊匹配） | Input | Output | Cache Read | Cache Write |
| :--- | :---: | :---: | :---: | :---: |
| `opus` | $15.00 | $75.00 | $1.50 | $18.75 |
| `sonnet` | $3.00 | $15.00 | $0.30 | $3.75 |
| `haiku` | $0.80 | $4.00 | $0.08 | $1.00 |
| `gpt-5-mini` / `o4-mini` / `o3-mini` / `gpt-4o-mini` | $0.40 | $1.60 | $0.05 | $0.40 |
| `gpt-5` / `codex` / `o3` / `o1` / `gpt-4` | $2.00 | $10.00 | $0.25 | $2.00 |
| `gemini` + (`flash` / `lite`) / `helium` | $0.15 | $0.60 | $0.04 | $0.15 |
| `gemini` / `neon` / `carbon` / `hydrogen` / `orchestrator` | $1.25 | $10.00 | $0.31 | $1.25 |
| `deepseek` / `qwen` / `mimo` / `glm` / `kimi` | $0.50 | $2.00 | $0.08 | $0.50 |
| `grok` | $3.00 | $15.00 | $0.75 | $3.00 |
| 其他默认 | $1.00 | $4.00 | $0.10 | $1.00 |

---

## 五、安全与隐私清洗规则

1. 扫描过程**绝对只读**，不修改任何原始日志文件或 SQLite 数据库（SQLite 一律 `file:...?mode=ro` 只读 URI 打开）。
2. 严禁打开或解析任何 `auth.json`、`credentials`、`token`、`cookie`、`key` 文件。
3. 文本/关键词提取强制经过敏感信息清洗正则：过滤 `sk-*`、`gh[pousr]_*`、`xoxb-*`、`Bearer *`、`eyJ*` JWT、IPv4 地址、邮箱、本地绝对路径前缀（统一归一化为仓库短名）以及 ≥28 位随机十六进制/Base64 字符串。
