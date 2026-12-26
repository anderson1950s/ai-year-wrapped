#!/usr/bin/env python3
"""
AI Year Wrapped — Universal Multi-Harness Local & Export Collector
Zero third-party dependencies (Python 3.9+ stdlib only).
Read-only scanner across 20+ AI coding agents, CLI harnesses, IDEs, local LLMs,
and optional cloud/web exports (ChatGPT, Claude.ai, API billing CSVs).
"""

import argparse
import csv
import json
import math
import os
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from datetime import datetime, date, timedelta, timezone
from pathlib import Path

try:
    from zoneinfo import ZoneInfo
except ImportError:
    ZoneInfo = None

# ---------------- Security & Text Sanitization ----------------

SECRET_RE = re.compile(
    r"(?:sk-[A-Za-z0-9_\-]{12,}|gh[pousr]_[A-Za-z0-9]{12,}|xox[baprs]-[A-Za-z0-9\-]{10,}|"
    r"Bearer\s+[A-Za-z0-9._\-]{12,}|eyJ[A-Za-z0-9_\-]{12,}\.[A-Za-z0-9_\-]{10,}|"
    r"\b[0-9a-fA-F]{32,}\b|\b\d{1,3}(?:\.\d{1,3}){3}\b|"
    r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,})"
)

STOPWORDS_ZH = {
    "这个", "那个", "一下", "可以", "帮我", "帮忙", "我们", "你们", "他们", "什么", "怎么",
    "为什么", "需要", "现在", "已经", "没有", "不是", "如果", "但是", "还是", "就是",
    "然后", "因为", "所以", "或者", "以及", "一个", "一些", "所有", "自己", "这里",
    "那里", "这样", "那样", "应该", "可能", "还有", "其他", "知道", "看看", "看下",
    "不要", "不能", "直接", "继续", "一下吧", "给我", "你好", "请问", "谢谢", "好的",
    "目前", "当前", "之前", "之后", "里面", "上面", "下面", "时候", "问题", "情况",
    "方式", "内容", "东西", "地方", "感觉", "其实", "大概", "比如", "类似", "进行",
    "完成", "处理", "确认", "检查", "修改", "更新", "添加", "删除", "使用", "支持",
}

STOPWORDS_EN = {
    "the", "and", "for", "with", "that", "this", "from", "have", "are", "was", "were",
    "you", "your", "can", "will", "not", "but", "all", "into", "when", "what", "how",
    "please", "help", "make", "need", "want", "check", "use", "using", "file", "files",
    "code", "also", "just", "should", "would", "could", "there", "here", "then", "than",
    "more", "some", "only", "like", "about", "after", "before", "where", "which", "does",
    "don", "let", "see", "get", "set", "run", "add", "new", "now", "one", "two", "out",
    "true", "false", "null", "none", "user", "system", "message", "assistant", "http",
    "https", "com", "www", "users", "library", "application", "support", "orca",
    "time", "current", "local", "utc", "asia", "shanghai", "directly", "delivered",
    "final", "reply", "send", "item", "items", "tool", "tools", "call", "calls",
    "status", "session", "sessions", "context", "summary", "output", "input", "prompt",
    "response", "request", "default", "value", "string", "object", "array", "return",
    "data", "info", "meta", "json", "text", "type", "name", "path", "line", "lines",
    "note", "notes", "read", "write", "edit", "open", "close", "list", "show", "start",
    "stop", "wait", "done", "next", "last", "first", "must", "never", "always", "every",
    "each", "other", "based", "given", "following", "below", "above", "without", "within",
    "through", "between", "during", "they", "them", "their", "itself", "metadata",
    "additional", "conversation", "turn", "turns", "chat", "work", "owner", "bot", "bots",
    "agent", "agents", "task", "tasks", "worker", "workers", "command", "commands",
    "update", "updated", "rules", "rule", "memory", "soul", "mail", "thread", "threads",
    "answer", "answers", "question", "questions", "ask", "asks", "asked", "said", "says",
    "content", "body", "subject", "payload", "from", "date", "today", "still", "already",
    "image", "attachment", "uploaded", "media", "png", "jpg", "jpeg", "html", "link",
    "links", "file_path", "record", "records", "check", "verify", "keep", "stay", "silent",
    "report", "notify", "target", "automatically", "plain-text", "explicit", "subagenthandback",
    "heartbeat", "subagent", "delivery", "channel", "announce", "completed", "finished",
    "background", "notification", "instructions", "instruction", "available", "following",
    "current", "please", "thank", "thanks", "hello", "workspace", "directory", "folder",
}

# Sycophancy / Apology detection phrases (matched on assistant responses)
SYCOPHANCY_PATTERNS = [
    ("你说得对 / 完全正确", re.compile(r"(?:你说得对|你完全正确|您说得对|说得非常对|完全正确|you(?:'re| are) (?:absolutely |completely |totally )?right|spot on|good catch|fair point)", re.I)),
    ("抱歉 / 不好意思", re.compile(r"(?:非常抱歉|抱歉|不好意思|对不起|i apologize|my apologies|sorry about|my bad|my mistake)", re.I)),
    ("确实是我疏漏 / 搞错了", re.compile(r"(?:确实是我|是我漏了|我搞错了|我的疏忽|我之前.*?错了|i missed|i overlooked|i made a mistake)", re.I)),
]

FRUSTRATION_RE = re.compile(
    r"(?:不对|还是不行|怎么又|难看|太丑|不行|有问题|报错了|失败了|错了|重来|换掉|不要这样|别再|still broken|not working|wrong again|stop doing|doesn't work)",
    re.I
)

SHELL_CMD_WHITELIST = {
    "git", "python3", "python", "node", "npm", "pnpm", "yarn", "bun", "docker", "ssh", "scp",
    "curl", "gh", "orca", "make", "kubectl", "rg", "grep", "find", "sed", "awk", "go", "cargo",
    "pytest", "jest", "vitest", "make", "brew", "kubectl", "terraform", "sqlite3", "jq",
    "ego-browser", "claude", "codex", "openclaw",
}

FILE_EXT_WHITELIST = {
    ".py", ".ts", ".tsx", ".js", ".jsx", ".html", ".css", ".scss", ".md", ".json",
    ".yml", ".yaml", ".sh", ".go", ".rs", ".swift", ".kt", ".java", ".sql", ".toml",
    ".vue", ".svelte", ".php", ".c", ".cpp",
}

def extract_shell_cmd(cmd_str: str):
    if not cmd_str or not isinstance(cmd_str, str):
        return None
    # Pick first meaningful binary token after env vars / cd && / sudo
    parts = re.split(r"&&|\|\||;|\n|\|", cmd_str)
    for seg in parts[:3]:
        tokens = seg.strip().split()
        for tok in tokens:
            if "=" in tok and not tok.startswith("-"):
                continue
            if tok in ("sudo", "env", "nohup", "timeout", "cd", "set", "export", "time"):
                continue
            base = os.path.basename(tok.strip("\"'`")).lower()
            if base in SHELL_CMD_WHITELIST:
                return "python" if base == "python3" else base
            break
    return None

def extract_file_ext(path_str: str):
    if not path_str or not isinstance(path_str, str):
        return None
    p = path_str.strip().strip("\"'")
    _, ext = os.path.splitext(p.lower())
    if ext in FILE_EXT_WHITELIST:
        return ext
    return None

# Pricing per 1M tokens (USD): (input, output, cache_read, cache_write)
PRICING_RULES = [
    (("opus",), (15.0, 75.0, 1.50, 18.75)),
    (("sonnet", "fable"), (3.0, 15.0, 0.30, 3.75)),
    (("haiku",), (0.8, 4.0, 0.08, 1.0)),
    (("gpt-5-mini", "gpt-6-mini", "o4-mini", "o3-mini", "gpt-4o-mini", "gpt-4.1-mini", "mini"), (0.4, 1.6, 0.05, 0.4)),
    (("gpt-6", "gpt-5", "codex", "o3", "o1", "gpt-4"), (2.0, 10.0, 0.25, 2.0)),
    (("flash", "lite", "helium"), (0.15, 0.6, 0.04, 0.15)),
    (("gemini", "neon", "carbon", "hydrogen", "orchestrator"), (1.25, 10.0, 0.31, 1.25)),
    (("deepseek", "qwen", "mimo", "glm", "kimi", "moonshot", "doubao", "minimax"), (0.5, 2.0, 0.08, 0.5)),
    (("grok",), (3.0, 15.0, 0.75, 3.0)),
]
DEFAULT_PRICING = (1.0, 4.0, 0.10, 1.0)


def get_tz(tz_name: str):
    if ZoneInfo is not None:
        try:
            return ZoneInfo(tz_name)
        except Exception:
            pass
    return timezone(timedelta(hours=8))


def parse_ts(val, tz):
    if val is None or val == "":
        return None
    if isinstance(val, (int, float)):
        v = float(val)
        if v > 1e12:
            v /= 1000.0
        if v < 1e9 or v > 4e9:
            return None
        return datetime.fromtimestamp(v, tz=timezone.utc).astimezone(tz)
    s = str(val).strip()
    if not s:
        return None
    if s.isdigit():
        return parse_ts(int(s), tz)
    try:
        if s.endswith("Z"):
            s = s[:-1] + "+00:00"
        dt = datetime.fromisoformat(s)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=tz)
        return dt.astimezone(tz)
    except Exception:
        pass
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d", "%Y/%m/%d %H:%M:%S"):
        try:
            return datetime.strptime(s[:19], fmt).replace(tzinfo=tz)
        except Exception:
            continue
    return None


def pricing_for_model(model: str):
    m = (model or "").lower()
    for keys, prices in PRICING_RULES:
        if any(k in m for k in keys):
            return prices
    return DEFAULT_PRICING


def estimate_cost(model: str, inp: int, out: int, cread: int, cwrite: int):
    pin, pout, pcr, pcw = pricing_for_model(model)
    total = (inp * pin + out * pout + cread * pcr + cwrite * pcw) / 1_000_000.0
    saved = (cread * max(0.0, pin - pcr)) / 1_000_000.0
    return total, saved


def infer_provider(model: str, explicit_provider: str = "", harness: str = ""):
    ep = (explicit_provider or "").lower().strip()
    m = (model or "").lower().strip()
    h = (harness or "").lower().strip()

    if any(k in m for k in ("claude", "opus", "sonnet", "haiku")) or "anthropic" in ep:
        return "Anthropic (Claude)"
    if any(k in m for k in ("gpt-", "o1", "o3", "o4", "codex")) or "openai" in ep:
        return "OpenAI (Codex/GPT)"
    if any(k in m for k in ("gemini", "neon", "carbon", "helium", "hydrogen", "orchestrator")) or "google" in ep:
        return "Google (Gemini/AGY)"
    if any(k in m for k in ("grok",)) or "xai" in ep or h == "grok":
        return "xAI (Grok)"
    if any(k in m for k in ("mimo",)) or "xiaomi" in ep:
        return "Xiaomi (MiMo)"
    if any(k in m for k in ("deepseek",)) or "deepseek" in ep:
        return "DeepSeek"
    if any(k in m for k in ("qwen",)) or "qwen" in ep or "dashscope" in ep:
        return "Alibaba (Qwen)"
    if any(k in m for k in ("glm", "zhipu")) or "zhipu" in ep:
        return "Zhipu (GLM)"
    if any(k in m for k in ("kimi", "moonshot")) or "moonshot" in ep:
        return "Moonshot (Kimi)"
    if any(k in m for k in ("minimax",)) or "minimax" in ep:
        return "MiniMax"
    if any(k in m for k in ("doubao", "ark", "seed")) or "volc" in ep:
        return "ByteDance (Doubao)"
    if h == "claude_code":
        return "Anthropic (Claude)"
    if h == "codex":
        return "OpenAI (Codex/GPT)"
    if h == "antigravity" or h == "gemini_cli":
        return "Google (Gemini/AGY)"
    if h == "ollama" or h == "lmstudio":
        return "Local LLM"
    if ep:
        return ep.capitalize()
    return "Other / Multi-Model"


def normalize_model(model: str):
    m = (model or "").strip()
    if not m:
        return "unknown"
    if "/" in m:
        m = m.split("/")[-1]
    # Strip trailing long date suffix like -20250514
    m = re.sub(r"-20\d{6}$", "", m)
    return m


def normalize_project(cwd: str):
    if not cwd:
        return ""
    s = str(cwd).strip().rstrip("/")
    if not s:
        return ""
    if s in ("Orca-Antigravity", "Antigravity", "Orca / Antigravity"):
        return "AI 助手对话区"
    # Never leak raw absolute paths, usernames, or internal dot-directories
    home_str = str(Path.home())
    if s == home_str or s in ("/", "~"):
        return "主目录工作区"
    if ".orca/bots/" in s:
        parts = [p for p in s.split(".orca/bots/")[-1].split("/") if p]
        return f"bot-{parts[0]}" if parts else "bot-workspace"
    if "worktree" in s.lower() or "worktrees" in s.lower():
        segs = [p for p in s.split("/") if p]
        if len(segs) >= 2:
            cand = segs[-2] if segs[-1] in ("main", "master") else segs[-1]
            return re.sub(r"[^A-Za-z0-9_\-\u4e00-\u9fff ]+", "", cand)[:28] or "worktree"
    name = os.path.basename(s).strip()
    if not name or name in (".", ".."):
        return "主目录工作区"
    if name.startswith("-") and ("Users-" in name or "home-" in name):
        cleaned = re.sub(r"^-(?:Users|home)-[^-]+-", "", name)
        cleaned = re.sub(r"^(?:workspace|projects|code|dev|personal|Documents|Desktop)-", "", cleaned, flags=re.I)
        parts = [p for p in cleaned.split("-") if p]
        name = "-".join(parts[-2:]) if len(parts) >= 2 else (parts[0] if parts else "workspace")
    # Strip any remaining path separators or username leaks
    name = name.replace("/", "-").replace("\\", "-").strip("- ")
    home_user = Path.home().name
    if home_user and home_user.lower() in name.lower():
        name = re.sub(re.escape(home_user), "user", name, flags=re.I)
    return name[:32] or "workspace"


def normalize_tool(name: str):
    n = (name or "").lower().strip()
    if not n:
        return None
    if any(k in n for k in ("bash", "exec", "shell", "command", "terminal", "run_command")):
        return "终端执行 (Shell/Bash)"
    if any(k in n for k in ("edit", "write", "patch", "replace", "create_file", "apply_patch")):
        return "代码编写 (Edit/Write)"
    if any(k in n for k in ("read", "view", "cat", "open_file")):
        return "文件阅读 (Read/View)"
    if any(k in n for k in ("grep", "glob", "find", "search_code", "ripgrep", "ls", "list_dir")):
        return "代码检索 (Search/Grep)"
    if any(k in n for k in ("web", "fetch", "browser", "curl", "search_web")):
        return "联网与浏览器 (Web/Browser)"
    if any(k in n for k in ("agent", "subagent", "swarm", "dispatch", "orchestration", "task", "workflow")):
        return "多 Agent 编排 (Subagent)"
    if any(k in n for k in ("mcp", "lark", "feishu", "slack", "github", "linear", "notion")):
        return "外部生态集成 (MCP/SaaS)"
    return "其他工具"


def scrub_text(text: str):
    if not text:
        return ""
    text = SECRET_RE.sub(" ", text)
    # Remove XML/system wrapper tags commonly injected by harnesses
    text = re.sub(r"<[^>]{1,80}>", " ", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"/[A-Za-z0-9._/\-]{6,}", " ", text)
    return text


def extract_keywords(text: str, kw_counter: Counter, phrase_counter: Counter):
    if not text:
        return
    raw = text.strip()
    # Unwrap <USER_REQUEST>...</USER_REQUEST> if harness wrapped it
    m_ur = re.search(r"<USER_REQUEST>(.*?)</USER_REQUEST>", raw, flags=re.S)
    if m_ur:
        raw = m_ur.group(1).strip()
    # Strip <ADDITIONAL_METADATA> / <orca_context> / [Orca...] boilerplate blocks
    raw = re.sub(r"<ADDITIONAL_METADATA>.*?</ADDITIONAL_METADATA>", " ", raw, flags=re.S)
    raw = re.sub(r"<orca_context>.*?</orca_context>", " ", raw, flags=re.S)
    raw = re.sub(r"<SYSTEM_MESSAGE>.*?</SYSTEM_MESSAGE>", " ", raw, flags=re.S)
    raw = re.sub(r"\[Orca[^\]]*\](?:\n<<<.*?>>>)?", " ", raw, flags=re.S)
    raw = raw.strip()
    if not raw or len(raw) > 2500:
        return
    if raw.startswith(("──── From:", "<CONTEXT_SUMMARY>", "This session is being continued", "The current local time", "[cron:", "System:", "Read HEARTBEAT", "A background task", "[Subagent")):
        return
    if "subagenthandback" in raw.lower() or "plain-text" in raw.lower() or "heartbeat_ok" in raw.lower():
        return
    # Skip user's own macOS username in word cloud
    home_user = Path.home().name.lower()
    cleaned = scrub_text(raw)

    # Extract short natural-language opening phrases (catchphrases)
    first_line = cleaned.splitlines()[0].strip() if cleaned.splitlines() else ""
    if 2 <= len(first_line) <= 18 and not re.search(r"[{}\[\]=<>\\|]", first_line):
        norm_p = re.sub(r"[，。！？,.!?\s]+$", "", first_line)
        if 2 <= len(norm_p) <= 14:
            phrase_counter[norm_p] += 1

    # Chinese 2-4 char chunks (simple high-precision lexicon + frequent n-grams)
    for seg in re.findall(r"[\u4e00-\u9fff]{2,8}", cleaned):
        if len(seg) <= 4:
            if seg not in STOPWORDS_ZH:
                kw_counter[seg] += 1
        else:
            for i in range(0, min(len(seg) - 1, 6), 2):
                tok = seg[i:i + 2]
                if len(tok) == 2 and tok not in STOPWORDS_ZH:
                    kw_counter[tok] += 1

    # English tech terms (3-20 chars)
    for w in re.findall(r"\b[A-Za-z][A-Za-z0-9_\-]{2,19}\b", cleaned):
        wl = w.lower()
        if wl != home_user and wl not in STOPWORDS_EN and not wl.isdigit() and not wl.startswith(("rec", "msg_", "task_", "run_")):
            kw_counter[wl] += 1


class Aggregator:
    def __init__(self, target_year, tz, currency_rate: float):
        self.target_year = target_year  # int or None ("all")
        self.tz = tz
        self.currency_rate = currency_rate

        self.seen_files = set()
        self.skipped_dup_files = 0
        self.scanned_files = 0
        self.detected_harnesses = set()
        self.harness_sources = defaultdict(int)

        # Core counters
        self.total_input = 0
        self.total_output = 0
        self.total_cache_read = 0
        self.total_cache_write = 0
        self.total_reasoning = 0
        self.total_est_cost = 0.0
        self.total_reported_cost = 0.0
        self.reported_cost_events = 0
        self.total_cache_saved = 0.0
        self.total_turns = 0
        self.error_turns = 0
        self.user_prompt_count = 0
        self.user_prompt_chars = 0
        self.short_prompts = 0
        self.long_prompts = 0

        # Breakdowns
        self.by_harness = defaultdict(lambda: {
            "tokens": 0, "input": 0, "output": 0, "cache_read": 0, "cache_write": 0,
            "reasoning": 0, "cost": 0.0, "saved": 0.0, "turns": 0, "sessions": set(),
            "days": set(), "first_day": None, "last_day": None
        })
        self.by_provider = defaultdict(lambda: {
            "tokens": 0, "cost": 0.0, "saved": 0.0, "turns": 0, "sessions": set(),
            "days": set(), "daily_tokens": defaultdict(int), "daily_turns": defaultdict(int),
            "harnesses": set(), "models": Counter()
        })
        self.by_model = defaultdict(lambda: {
            "tokens": 0, "input": 0, "output": 0, "cache_read": 0, "cache_write": 0,
            "reasoning": 0, "cost": 0.0, "turns": 0, "provider": ""
        })
        self.by_day = defaultdict(lambda: {
            "tokens": 0, "cost": 0.0, "turns": 0, "sessions": set(),
            "harnesses": Counter(), "providers": Counter(), "projects": Counter()
        })
        self.by_month = defaultdict(lambda: {
            "tokens": 0, "cost": 0.0, "turns": 0, "sessions": set(),
            "harnesses": Counter(), "providers": Counter(), "models": Counter(), "projects": Counter()
        })
        self.by_hour = [0] * 24
        self.by_hour_turns = [0] * 24
        self.weekday_tokens = 0
        self.weekend_tokens = 0
        self.by_project = defaultdict(lambda: {"tokens": 0, "cost": 0.0, "turns": 0, "sessions": set(), "harnesses": set()})
        self.tool_counts = Counter()
        self.total_tool_calls = 0

        # Sessions tracking for marathon & concurrency
        self.sessions = {}  # (harness, session_id) -> dict
        self.keywords = Counter()
        self.phrases = Counter()

        # Midnight companion candidates (00:00 - 04:59)
        self.midnight_events = []  # (minutes_after_midnight, dt_iso, harness, provider, model, project, tokens)

        # Dialogue archaeology & human-AI habit tracking (all scrubbed, privacy-safe)
        self.first_prompt = None      # (dt, harness, snippet)
        self.latest_prompt = None     # (dt, harness, snippet)
        self.first_brake = None       # (dt, harness, snippet)
        self.longest_prompt_chars = 0
        self.habit_polite = 0
        self.habit_direct = 0
        self.habit_brake = 0
        self.habit_push = 0
        self.habit_question = 0
        self.harness_hourly = defaultdict(lambda: [0] * 24)
        self.harness_models = defaultdict(Counter)
        self.harness_daily_turns = defaultdict(Counter)

        # Monthly human-AI co-evolution tracking (pure human prompts only)
        self.evo_monthly = defaultdict(lambda: {
            "lens": [], "tools": 0, "tokens": 0, "bg_notifs": 0, "samples": []
        })

        # New viral dimensions: sycophancy, autonomy runs, friction/rage-quit, model hopping, terminal & file stack
        self.sycophancy_total = 0
        self.sycophancy_by_phrase = Counter()
        self.sycophancy_by_provider = Counter()
        self.sycophancy_by_model = Counter()
        self.autonomy_runs = []  # list of (tools_cnt, steps_cnt, date_s, harness, model, dur_min)
        self.debug_loops = []    # list of (consec_frust, date_s, harness, session_id)
        self.rage_quits = []     # list of (gap_hours, dt_str, harness)
        self.day_models = defaultdict(set)
        self.shell_cmds = Counter()
        self.edited_exts = Counter()

        self.min_dt = None
        self.max_dt = None

    def mark_file(self, path: Path) -> bool:
        try:
            rp = os.path.realpath(path)
            st = os.stat(rp)
            key = (st.st_dev, st.st_ino)
        except OSError:
            return False
        if key in self.seen_files:
            self.skipped_dup_files += 1
            return False
        self.seen_files.add(key)
        self.scanned_files += 1
        return True

    def in_year(self, dt: datetime) -> bool:
        if dt is None:
            return False
        if self.target_year is None:
            return True
        return dt.year == self.target_year

    def record_user_prompt(self, harness: str, session_id: str, dt: datetime, text: str, project: str = ""):
        if not self.in_year(dt):
            return
        t = (text or "").strip()
        if not t:
            return
        self.user_prompt_count += 1
        n = len(t)
        self.user_prompt_chars += n
        if n > self.longest_prompt_chars and n <= 20000:
            self.longest_prompt_chars = n
        if n <= 30:
            self.short_prompts += 1
        elif n >= 150:
            self.long_prompts += 1

        # Clean human snippet for dialogue evolution & habits (strip all harness XML / system notifications)
        raw_u = t
        if "<task-notification>" in raw_u:
            self.evo_monthly[dt.strftime("%Y-%m")]["bg_notifs"] += 1
            return
        m_ur = re.search(r"<USER_REQUEST>(.*?)</USER_REQUEST>", raw_u, flags=re.S)
        if m_ur:
            raw_u = m_ur.group(1).strip()
        raw_u = re.sub(
            r"<(ADDITIONAL_METADATA|orca_context|SYSTEM_MESSAGE|system-reminder|task-notification|"
            r"command-message|command-name|command-args|local-command-stdout|local-command-caveat|"
            r"environment_context|INSTRUCTIONS|turn_aborted)[^>]*>.*?</\1>",
            " ", raw_u, flags=re.S
        )
        raw_u = re.sub(r"\[Orca[^\]]*\](?:\n<<<.*?>>>)?", " ", raw_u, flags=re.S)
        raw_u = re.sub(r"\[Image #\d+\]|\[Bot:[^\]]+\]\([^)]+\)|<image\s+[^>]*>|</image>", " ", raw_u)
        raw_u = raw_u.strip()
        is_auto = (
            not raw_u or len(raw_u) > 2500
            or raw_u.startswith(("──── From:", "<CONTEXT_SUMMARY>", "This session is being continued",
                                 "The current local time", "[cron:", "System:", "Read HEARTBEAT",
                                 "A background task", "[Subagent", "Task id ", "# ",
                                 "The following is", "You are ", "AGENTS.md", "<environment_context>",
                                 "<INSTRUCTIONS>", "Context:", "Base directory for this skill",
                                 "Caveat:", "[Request interrupted", "<task-notification>",
                                 "<system-reminder>", "<command-"))
            or "subagenthandback" in raw_u.lower()
            or "heartbeat_ok" in raw_u.lower()
            or "plain-text" in raw_u.lower()
            or "codex agent history" in raw_u.lower()
            or "agents.md instructions" in raw_u.lower()
            or "ai-year-wrapped" in raw_u.lower()
        )
        if not is_auto:
            home_user = Path.home().name
            clean_u = scrub_text(raw_u)
            if home_user:
                clean_u = re.sub(re.escape(home_user), "", clean_u, flags=re.I)
            clean_u = re.sub(r"\s+", " ", clean_u).strip()
            low_u = clean_u.lower()

            # Track genuine human prompt evolution per month for major harnesses
            if harness in ("Claude Code", "Codex CLI", "Antigravity / Orca", "OpenCode", "Cursor", "Gemini CLI", "Cline", "Roo Code"):
                mo_key = dt.strftime("%Y-%m")
                em = self.evo_monthly[mo_key]
                em["lens"].append(len(clean_u))
                if len(em["samples"]) < 120:
                    first_ln = clean_u.split("\n")[0].strip()
                    snip_e = re.split(r"[。\n]", first_ln)[0].strip()
                    if len(snip_e) > 54:
                        snip_e = snip_e[:52].rstrip("，,、 ") + "…"
                    if (
                        10 <= len(snip_e) <= 56
                        and not re.search(r"[{}\[\]<>\\|`$]", snip_e)
                        and bool(re.search(r"[\u4e00-\u9fffA-Za-z]{4,}", snip_e))
                        and not any(k in low_u for k in ("年度总结", "网易云", "主题色", "不够炫", "光碟"))
                    ):
                        em["samples"].append((dt.strftime("%m.%d"), harness, len(clean_u), snip_e))

            if any(k in low_u for k in ("谢谢", "感谢", "请帮", "麻烦", "辛苦", "thanks", "thank you", "please")):
                self.habit_polite += 1
            if any(k in low_u for k in ("帮我", "看下", "看一下", "给我", "直接", "改成", "搞一个", "做一个")):
                self.habit_direct += 1
            if any(k in low_u for k in ("不要", "别直接", "不对", "有问题", "换掉", "重来", "不够", "难看", "错了", "不要改", "别动", "don't", "wrong", "revert")):
                self.habit_brake += 1
            if any(k in low_u for k in ("继续", "进度", "好了吗", "弄好了", "在吗", "快点", "continue")):
                self.habit_push += 1
            if any(k in clean_u for k in ("?", "？", "吗", "怎么", "为什么", "能不能", "可以吗")):
                self.habit_question += 1

            # Extract crisp quote (4..42 chars, human-readable, no code punctuation soup)
            first_line = clean_u.split("\n")[0].strip()
            # Prefer first sentence up to 44 chars
            snip = re.split(r"[。\n]", first_line)[0].strip()
            if len(snip) > 42:
                snip = snip[:40].rstrip("，,、 ") + "…"
            good_quote = (
                4 <= len(snip) <= 44
                and not re.search(r"[{}\[\]<>\\|`$]", snip)
                and bool(re.search(r"[\u4e00-\u9fffA-Za-z]{3,}", snip))
            )
            if good_quote:
                if self.first_prompt is None or dt < self.first_prompt[0]:
                    self.first_prompt = (dt, harness, snip)
                if self.latest_prompt is None or dt > self.latest_prompt[0]:
                    self.latest_prompt = (dt, harness, snip)
                if any(k in low_u for k in ("不要", "别直接", "不对", "换掉", "重来", "不要改", "有问题", "不够")):
                    if self.first_brake is None or dt < self.first_brake[0]:
                        self.first_brake = (dt, harness, snip)

        extract_keywords(t, self.keywords, self.phrases)
        if session_id:
            norm_p = normalize_project(project) if project else ""
            sk = (harness, session_id)
            s = self.sessions.setdefault(sk, {
                "harness": harness, "session_id": session_id, "project": norm_p,
                "start": dt, "end": dt, "tokens": 0, "turns": 0, "cost": 0.0, "models": Counter()
            })
            if dt < s["start"]:
                s["start"] = dt
            if dt > s["end"]:
                s["end"] = dt
            if norm_p and not s["project"]:
                s["project"] = norm_p

    def record_event(
        self,
        harness: str,
        session_id: str,
        dt: datetime,
        model: str = "",
        explicit_provider: str = "",
        project: str = "",
        inp: int = 0,
        out: int = 0,
        cread: int = 0,
        cwrite: int = 0,
        reasoning: int = 0,
        reported_cost=None,
        tools=None,
        is_error: bool = False,
        weight_turn: int = 1,
    ):
        if not self.in_year(dt):
            return
        inp = max(0, int(inp or 0))
        out = max(0, int(out or 0))
        cread = max(0, int(cread or 0))
        cwrite = max(0, int(cwrite or 0))
        reasoning = max(0, int(reasoning or 0))
        total_tok = inp + out + cread + cwrite
        if total_tok == 0 and reasoning > 0:
            total_tok = reasoning

        norm_m = normalize_model(model)
        provider = infer_provider(norm_m, explicit_provider, harness)
        proj = normalize_project(project) if project else ""

        est_cost, saved = estimate_cost(norm_m, inp, out, cread, cwrite)
        if reported_cost is not None and float(reported_cost) > 0:
            cost_val = float(reported_cost)
            self.total_reported_cost += cost_val
            self.reported_cost_events += 1
        else:
            cost_val = est_cost

        self.detected_harnesses.add(harness)
        self.harness_sources[harness] += 1

        if self.min_dt is None or dt < self.min_dt:
            self.min_dt = dt
        if self.max_dt is None or dt > self.max_dt:
            self.max_dt = dt

        self.total_input += inp
        self.total_output += out
        self.total_cache_read += cread
        self.total_cache_write += cwrite
        self.total_reasoning += reasoning
        self.total_est_cost += cost_val
        self.total_cache_saved += saved
        self.total_turns += weight_turn
        if is_error:
            self.error_turns += 1

        day_s = dt.strftime("%Y-%m-%d")
        mon_s = dt.strftime("%Y-%m")
        sid = session_id or f"{harness}:{day_s}"

        bh = self.by_harness[harness]
        bh["tokens"] += total_tok
        bh["input"] += inp
        bh["output"] += out
        bh["cache_read"] += cread
        bh["cache_write"] += cwrite
        bh["reasoning"] += reasoning
        bh["cost"] += cost_val
        bh["saved"] += saved
        bh["turns"] += weight_turn
        bh["sessions"].add(sid)
        bh["days"].add(day_s)
        if bh["first_day"] is None or day_s < bh["first_day"]:
            bh["first_day"] = day_s
        if bh["last_day"] is None or day_s > bh["last_day"]:
            bh["last_day"] = day_s

        bp = self.by_provider[provider]
        bp["tokens"] += total_tok
        bp["cost"] += cost_val
        bp["saved"] += saved
        bp["turns"] += weight_turn
        bp["sessions"].add((harness, sid))
        bp["days"].add(day_s)
        bp["daily_tokens"][day_s] += total_tok
        bp["daily_turns"][day_s] += weight_turn
        bp["harnesses"].add(harness)
        if norm_m != "unknown":
            bp["models"][norm_m] += max(total_tok, 1)

        if norm_m != "unknown":
            bm = self.by_model[norm_m]
            bm["tokens"] += total_tok
            bm["input"] += inp
            bm["output"] += out
            bm["cache_read"] += cread
            bm["cache_write"] += cwrite
            bm["reasoning"] += reasoning
            bm["cost"] += cost_val
            bm["turns"] += weight_turn
            bm["provider"] = provider

        bd = self.by_day[day_s]
        bd["tokens"] += total_tok
        bd["cost"] += cost_val
        bd["turns"] += weight_turn
        bd["sessions"].add((harness, sid))
        bd["harnesses"][harness] += max(total_tok, weight_turn)
        bd["providers"][provider] += max(total_tok, weight_turn)
        if proj:
            bd["projects"][proj] += max(total_tok, weight_turn)

        bmo = self.by_month[mon_s]
        bmo["tokens"] += total_tok
        bmo["cost"] += cost_val
        bmo["turns"] += weight_turn
        bmo["sessions"].add((harness, sid))
        bmo["harnesses"][harness] += max(total_tok, weight_turn)
        bmo["providers"][provider] += max(total_tok, weight_turn)
        if norm_m != "unknown":
            bmo["models"][norm_m] += max(total_tok, weight_turn)
        if proj:
            bmo["projects"][proj] += max(total_tok, weight_turn)

        hr = dt.hour
        self.by_hour[hr] += max(total_tok, 1 if total_tok == 0 else 0)
        self.by_hour_turns[hr] += weight_turn
        self.harness_hourly[harness][hr] += max(weight_turn, 1)
        self.harness_daily_turns[harness][day_s] += weight_turn
        if norm_m != "unknown" and not norm_m.startswith("<") and norm_m != "synthetic":
            self.harness_models[harness][norm_m] += max(total_tok, weight_turn)
            self.day_models[day_s].add(norm_m)
        if dt.weekday() >= 5:
            self.weekend_tokens += max(total_tok, 1)
        else:
            self.weekday_tokens += max(total_tok, 1)

        # Late-night companion window: 00:00 - 04:59
        if 0 <= hr < 5 and (total_tok >= 500 or weight_turn > 0):
            mins = hr * 60 + dt.minute
            if len(self.midnight_events) < 4000:
                self.midnight_events.append((mins, dt.strftime("%Y-%m-%d %H:%M"), harness, provider, norm_m, proj or "通用工作区", total_tok))

        if proj:
            bpr = self.by_project[proj]
            bpr["tokens"] += total_tok
            bpr["cost"] += cost_val
            bpr["turns"] += weight_turn
            bpr["sessions"].add((harness, sid))
            bpr["harnesses"].add(harness)

        if tools:
            for tname in tools:
                cat = normalize_tool(tname)
                if cat:
                    self.tool_counts[cat] += 1
                    self.total_tool_calls += 1
            self.evo_monthly[mon_s]["tools"] += len(tools)
        self.evo_monthly[mon_s]["tokens"] += total_tok

        sk = (harness, sid)
        s = self.sessions.setdefault(sk, {
            "harness": harness, "session_id": sid, "project": proj,
            "start": dt, "end": dt, "tokens": 0, "turns": 0, "cost": 0.0, "models": Counter()
        })
        if dt < s["start"]:
            s["start"] = dt
        if dt > s["end"]:
            s["end"] = dt
        s["tokens"] += total_tok
        s["turns"] += weight_turn
        s["cost"] += cost_val
        if norm_m != "unknown":
            s["models"][norm_m] += max(total_tok, 1)
        if proj and not s["project"]:
            s["project"] = proj


    def record_assistant_text(self, dt: datetime, harness: str, model: str, explicit_provider: str, text: str):
        if not self.in_year(dt) or not text:
            return
        sample = text[:500]
        hit_any = False
        for label, pat in SYCOPHANCY_PATTERNS:
            if pat.search(sample):
                self.sycophancy_by_phrase[label] += 1
                hit_any = True
        if hit_any:
            self.sycophancy_total += 1
            norm_m = normalize_model(model)
            prov = infer_provider(norm_m, explicit_provider, harness)
            self.sycophancy_by_provider[prov] += 1
            if norm_m != "unknown":
                self.sycophancy_by_model[norm_m] += 1

    def record_autonomy_run(self, tools_cnt: int, steps_cnt: int, dt: datetime, harness: str, model: str, dur_min: int):
        if not self.in_year(dt) or tools_cnt < 2:
            return
        self.autonomy_runs.append((tools_cnt, steps_cnt, dt.strftime("%Y-%m-%d"), harness, normalize_model(model), max(1, min(dur_min, 360))))

    def record_tool_detail(self, dt: datetime, tool_name: str, inp_obj):
        if not self.in_year(dt) or not tool_name:
            return
        tl = tool_name.lower()
        if isinstance(inp_obj, str):
            try:
                inp_obj = json.loads(inp_obj)
            except Exception:
                inp_obj = {"command": inp_obj}
        if not isinstance(inp_obj, dict):
            return
        if any(k in tl for k in ("bash", "shell", "command", "exec")):
            cmd = inp_obj.get("command") or inp_obj.get("CommandLine") or inp_obj.get("cmd") or ""
            c = extract_shell_cmd(str(cmd))
            if c:
                self.shell_cmds[c] += 1
        elif any(k in tl for k in ("edit", "write", "patch", "replace", "create_file")):
            fp = inp_obj.get("file_path") or inp_obj.get("Path") or inp_obj.get("path") or inp_obj.get("target_file") or ""
            ext = extract_file_ext(str(fp))
            if ext:
                self.edited_exts[ext] += 1

    def record_session_friction(self, harness: str, session_id: str, human_turns):
        """human_turns: list of (dt, clean_text) sorted chronologically."""
        if len(human_turns) < 2:
            return
        consec = 0
        best_consec = 0
        best_dt = None
        for idx, (dt, txt) in enumerate(human_turns):
            is_f = bool(FRUSTRATION_RE.search(txt))
            if is_f:
                consec += 1
                if consec > best_consec:
                    best_consec = consec
                    best_dt = dt
                # Check if user abruptly went silent for >= 2 hours after frustration
                if idx + 1 < len(human_turns):
                    gap_h = (human_turns[idx + 1][0] - dt).total_seconds() / 3600.0
                    if 2.0 <= gap_h <= 18.0:
                        self.rage_quits.append((round(gap_h, 1), dt.strftime("%Y-%m-%d %H:%M"), harness))
            else:
                consec = 0
        if best_consec >= 2 and best_dt:
            self.debug_loops.append((best_consec, best_dt.strftime("%Y-%m-%d"), harness, session_id))

# ---------------- Harness Parsers ----------------

def parse_claude_code(agg: Aggregator, roots, max_mb: int):
    candidates = []
    for home in roots:
        candidates.extend([
            home / ".claude/projects",
            home / "Library/Application Support/orca/claude-profiles",
            home / ".config/orca/claude-profiles",
        ])
    for base in candidates:
        if not base.exists():
            continue
        for f in base.glob("**/*.jsonl"):
            if max_mb and f.stat().st_size > max_mb * 1024 * 1024:
                continue
            if not agg.mark_file(f):
                continue
            # Deduplicate streaming chunks per (message.id or requestId) within file
            best_usage = {}
            user_msgs = []
            human_turns = []
            seen_asst_txt = set()
            run_tools = 0
            run_steps = 0
            run_start_dt = None
            run_last_dt = None
            run_model = ""
            fallback_proj = normalize_project(f.parent.name)
            try:
                with open(f, "r", encoding="utf-8", errors="ignore") as fp:
                    for line in fp:
                        if not line or line[0] != "{":
                            continue
                        try:
                            obj = json.loads(line)
                        except Exception:
                            continue
                        dt = parse_ts(obj.get("timestamp"), agg.tz)
                        if not agg.in_year(dt):
                            continue
                        sid = obj.get("sessionId") or f.stem
                        proj = obj.get("cwd") or fallback_proj
                        typ = obj.get("type")
                        msg = obj.get("message")

                        if typ == "user" and isinstance(msg, dict):
                            content = msg.get("content")
                            txt = ""
                            if isinstance(content, str):
                                txt = content
                            elif isinstance(content, list):
                                txt_parts = [c.get("text", "") for c in content if isinstance(c, dict) and c.get("type") == "text"]
                                txt = " ".join(txt_parts)
                            if txt and "<task-notification>" not in txt:
                                # Flush previous autonomous run before this new human input
                                if run_tools >= 2 and run_start_dt and run_last_dt:
                                    dur_m = int((run_last_dt - run_start_dt).total_seconds() // 60)
                                    agg.record_autonomy_run(run_tools, run_steps, run_start_dt, "Claude Code", run_model, dur_m)
                                run_tools = 0
                                run_steps = 0
                                run_start_dt = dt
                                run_last_dt = dt
                                user_msgs.append((sid, dt, txt, proj))
                                if not txt.strip().startswith(("<system-reminder>", "<command-", "<local-command")):
                                    human_turns.append((dt, txt[:300]))
                            elif txt:
                                user_msgs.append((sid, dt, txt, proj))
                            continue

                        if isinstance(msg, dict) and isinstance(msg.get("usage"), dict):
                            u = msg["usage"]
                            mid = msg.get("id") or obj.get("requestId") or obj.get("uuid")
                            if not mid:
                                continue
                            inp = int(u.get("input_tokens") or 0)
                            out = int(u.get("output_tokens") or 0)
                            cread = int(u.get("cache_read_input_tokens") or 0)
                            cwrite = int(u.get("cache_creation_input_tokens") or 0)
                            model = msg.get("model") or obj.get("requestedModel") or ""
                            tools = []
                            content = msg.get("content")
                            if isinstance(content, list):
                                asst_txts = []
                                for blk in content:
                                    if isinstance(blk, dict):
                                        if blk.get("type") == "tool_use" and blk.get("name"):
                                            tools.append(blk["name"])
                                            if mid not in best_usage:
                                                agg.record_tool_detail(dt, blk["name"], blk.get("input"))
                                        elif blk.get("type") == "text" and blk.get("text"):
                                            asst_txts.append(blk["text"])
                                if asst_txts and mid not in seen_asst_txt:
                                    seen_asst_txt.add(mid)
                                    agg.record_assistant_text(dt, "Claude Code", model, "anthropic", " ".join(asst_txts))
                            prev = best_usage.get(mid)
                            tot = inp + out + cread + cwrite
                            if prev is None:
                                run_steps += 1
                                run_tools += len(tools)
                                run_last_dt = dt
                                if model:
                                    run_model = model
                            if prev is None or tot >= prev["tot"]:
                                merged_tools = list(set((prev["tools"] if prev else []) + tools))
                                best_usage[mid] = {
                                    "sid": sid, "dt": dt, "model": model, "proj": proj,
                                    "inp": inp, "out": out, "cread": cread, "cwrite": cwrite,
                                    "tot": tot, "tools": merged_tools,
                                    "err": bool(obj.get("isApiErrorMessage"))
                                }
            except OSError:
                continue

            if run_tools >= 2 and run_start_dt and run_last_dt:
                dur_m = int((run_last_dt - run_start_dt).total_seconds() // 60)
                agg.record_autonomy_run(run_tools, run_steps, run_start_dt, "Claude Code", run_model, dur_m)
            agg.record_session_friction("Claude Code", f.stem, human_turns)

            for sid, dt, content, proj in user_msgs:
                agg.record_user_prompt("Claude Code", sid, dt, content, proj)
            for rec in best_usage.values():
                agg.record_event(
                    harness="Claude Code",
                    session_id=rec["sid"],
                    dt=rec["dt"],
                    model=rec["model"],
                    explicit_provider="anthropic",
                    project=rec["proj"],
                    inp=rec["inp"],
                    out=rec["out"],
                    cread=rec["cread"],
                    cwrite=rec["cwrite"],
                    tools=rec["tools"],
                    is_error=rec["err"],
                )


def parse_codex(agg: Aggregator, roots, max_mb: int):
    candidates = []
    for home in roots:
        candidates.extend([
            home / ".codex/sessions",
            home / ".codex/archived_sessions",
            home / "Library/Application Support/orca/codex-accounts",
            home / ".config/orca/codex-accounts",
        ])
    seen_codex_sessions = set()
    for base in candidates:
        if not base.exists():
            continue
        for f in base.glob("**/*.jsonl"):
            if max_mb and f.stat().st_size > max_mb * 1024 * 1024:
                continue
            if not agg.mark_file(f):
                continue
            sid = f.stem
            proj = ""
            cur_model = "codex"
            cur_provider = "openai"
            prev_totals = None  # monotonic diff on total_token_usage to prevent double counting
            cx_run_tools = 0
            cx_run_steps = 0
            cx_run_start = None
            cx_run_last = None
            cx_human_turns = []
            try:
                with open(f, "r", encoding="utf-8", errors="ignore") as fp:
                    for line in fp:
                        if not line or line[0] != "{":
                            continue
                        try:
                            obj = json.loads(line)
                        except Exception:
                            continue
                        t = obj.get("type")
                        p = obj.get("payload")
                        if not isinstance(p, dict):
                            continue
                        dt = parse_ts(obj.get("timestamp") or p.get("timestamp"), agg.tz)

                        if t == "session_meta":
                            if p.get("session_id") or p.get("id"):
                                sid = str(p.get("session_id") or p.get("id"))
                                if sid in seen_codex_sessions:
                                    break
                                seen_codex_sessions.add(sid)
                            if p.get("cwd"):
                                proj = p["cwd"]
                            if p.get("model_provider"):
                                cur_provider = str(p["model_provider"])
                            continue

                        if t == "turn_context":
                            if p.get("model"):
                                cur_model = str(p["model"])
                            if p.get("cwd") and not proj:
                                proj = p["cwd"]
                            continue

                        if t == "response_item":
                            pt = p.get("type")
                            if pt == "message" and p.get("role") == "user":
                                content = p.get("content")
                                if isinstance(content, list):
                                    txts = [c.get("text", "") for c in content if isinstance(c, dict) and c.get("type") in ("input_text", "text")]
                                    joined = " ".join(txts)
                                    if joined and agg.in_year(dt):
                                        if cx_run_tools >= 2 and cx_run_start and cx_run_last:
                                            agg.record_autonomy_run(cx_run_tools, cx_run_steps, cx_run_start, "Codex CLI", cur_model, int((cx_run_last - cx_run_start).total_seconds() // 60))
                                        cx_run_tools = 0
                                        cx_run_steps = 0
                                        cx_run_start = dt
                                        cx_run_last = dt
                                        agg.record_user_prompt("Codex CLI", sid, dt, joined, proj)
                                        if not joined.strip().startswith(("<environment_context>", "# AGENTS.md", "The following is")):
                                            cx_human_turns.append((dt, joined[:300]))
                            elif pt == "message" and p.get("role") == "assistant":
                                content = p.get("content")
                                if isinstance(content, list) and agg.in_year(dt):
                                    txts = [c.get("text", "") for c in content if isinstance(c, dict) and c.get("text")]
                                    if txts:
                                        agg.record_assistant_text(dt, "Codex CLI", cur_model, cur_provider, " ".join(txts))
                            elif pt in ("function_call", "custom_tool_call") and p.get("name"):
                                if agg.in_year(dt):
                                    cat = normalize_tool(p["name"])
                                    if cat:
                                        agg.tool_counts[cat] += 1
                                        agg.total_tool_calls += 1
                                    agg.evo_monthly[dt.strftime("%Y-%m")]["tools"] += 1
                                    agg.record_tool_detail(dt, p["name"], p.get("arguments") or p.get("input"))
                                    cx_run_tools += 1
                                    cx_run_steps += 1
                                    cx_run_last = dt
                            continue

                        if t == "event_msg" and p.get("type") == "token_count":
                            if not agg.in_year(dt):
                                continue
                            info = p.get("info")
                            if not isinstance(info, dict):
                                continue
                            tot = info.get("total_token_usage")
                            if isinstance(tot, dict):
                                cur_in = int(tot.get("input_tokens") or 0)
                                cur_cr = int(tot.get("cached_input_tokens") or 0)
                                cur_cw = int(tot.get("cache_write_input_tokens") or 0)
                                cur_out = int(tot.get("output_tokens") or 0)
                                cur_rs = int(tot.get("reasoning_output_tokens") or 0)
                                # Note: in OpenAI API, input_tokens includes cached_input_tokens
                                uncached_in = max(0, cur_in - cur_cr)
                                cur_tuple = (uncached_in, cur_out, cur_cr, cur_cw, cur_rs)
                                if prev_totals is None:
                                    d_in, d_out, d_cr, d_cw, d_rs = cur_tuple
                                else:
                                    d_in = max(0, cur_tuple[0] - prev_totals[0])
                                    d_out = max(0, cur_tuple[1] - prev_totals[1])
                                    d_cr = max(0, cur_tuple[2] - prev_totals[2])
                                    d_cw = max(0, cur_tuple[3] - prev_totals[3])
                                    d_rs = max(0, cur_tuple[4] - prev_totals[4])
                                # Only advance if strictly increased (skips repeated status emissions)
                                if (d_in + d_out + d_cr + d_cw + d_rs) > 0:
                                    prev_totals = tuple(max(a, b) for a, b in zip(prev_totals or (0, 0, 0, 0, 0), cur_tuple))
                                    agg.record_event(
                                        harness="Codex CLI",
                                        session_id=sid,
                                        dt=dt,
                                        model=cur_model,
                                        explicit_provider=cur_provider,
                                        project=proj,
                                        inp=d_in,
                                        out=d_out,
                                        cread=d_cr,
                                        cwrite=d_cw,
                                        reasoning=d_rs,
                                    )
            except OSError:
                continue
            if cx_run_tools >= 2 and cx_run_start and cx_run_last:
                agg.record_autonomy_run(cx_run_tools, cx_run_steps, cx_run_start, "Codex CLI", cur_model, int((cx_run_last - cx_run_start).total_seconds() // 60))
            agg.record_session_friction("Codex CLI", sid, cx_human_turns)


def parse_openclaw(agg: Aggregator, roots, max_mb: int):
    for home in roots:
        base = home / ".openclaw"
        if not base.exists():
            continue
        for f in base.glob("**/sessions/*.jsonl"):
            if max_mb and f.stat().st_size > max_mb * 1024 * 1024:
                continue
            if not agg.mark_file(f):
                continue
            sid = f.stem
            proj = f.parent.parent.name if f.parent.parent else "openclaw"
            seen_ids = set()
            try:
                with open(f, "r", encoding="utf-8", errors="ignore") as fp:
                    for line in fp:
                        if not line or line[0] != "{":
                            continue
                        try:
                            obj = json.loads(line)
                        except Exception:
                            continue
                        mid = obj.get("id")
                        if mid and mid in seen_ids:
                            continue
                        if mid:
                            seen_ids.add(mid)
                        msg = obj.get("message")
                        if not isinstance(msg, dict):
                            continue
                        dt = parse_ts(obj.get("timestamp") or msg.get("timestamp"), agg.tz)
                        if not agg.in_year(dt):
                            continue
                        role = msg.get("role")
                        if role == "user":
                            c = msg.get("content")
                            if isinstance(c, str):
                                agg.record_user_prompt("OpenClaw", sid, dt, c, proj)
                            elif isinstance(c, list):
                                txts = [x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text"]
                                if txts:
                                    agg.record_user_prompt("OpenClaw", sid, dt, " ".join(txts), proj)
                            continue
                        if role == "assistant":
                            u = msg.get("usage") if isinstance(msg.get("usage"), dict) else {}
                            inp = int(u.get("input") or 0)
                            out = int(u.get("output") or 0)
                            cread = int(u.get("cacheRead") or 0)
                            cwrite = int(u.get("cacheWrite") or 0)
                            cost_obj = u.get("cost") if isinstance(u.get("cost"), dict) else {}
                            rep_cost = cost_obj.get("total")
                            tools = []
                            c = msg.get("content")
                            if isinstance(c, list):
                                for blk in c:
                                    if isinstance(blk, dict) and blk.get("type") in ("toolCall", "tool_use") and blk.get("name"):
                                        tools.append(blk["name"])
                            is_err = bool(msg.get("errorMessage")) or (msg.get("stopReason") == "error")
                            if (inp + out + cread + cwrite) > 0 or is_err or tools:
                                agg.record_event(
                                    harness="OpenClaw",
                                    session_id=sid,
                                    dt=dt,
                                    model=msg.get("model") or "",
                                    explicit_provider=msg.get("provider") or "",
                                    project=f"openclaw/{proj}",
                                    inp=inp,
                                    out=out,
                                    cread=cread,
                                    cwrite=cwrite,
                                    reported_cost=rep_cost,
                                    tools=tools,
                                    is_error=is_err,
                                )
            except OSError:
                continue


def parse_antigravity(agg: Aggregator, roots, max_mb: int):
    candidates = []
    for home in roots:
        candidates.extend([
            home / "Library/Application Support/orca/agy-sessions",
            home / ".config/orca/agy-sessions",
            home / ".gemini/antigravity-cli/brain",
            home / ".gemini/antigravity/brain",
        ])
    seen_steps = set()
    for base in candidates:
        if not base.exists():
            continue
        for f in base.glob("**/transcript.jsonl"):
            if max_mb and f.stat().st_size > max_mb * 1024 * 1024:
                continue
            if not agg.mark_file(f):
                continue
            # Conversation id is parent of .system_generated
            parts = f.parts
            conv_id = f.parent.parent.parent.name if len(parts) >= 4 else f.stem
            proj = "Orca-Antigravity"
            try:
                with open(f, "r", encoding="utf-8", errors="ignore") as fp:
                    for line in fp:
                        if not line or line[0] != "{":
                            continue
                        try:
                            obj = json.loads(line)
                        except Exception:
                            continue
                        dt = parse_ts(obj.get("created_at"), agg.tz)
                        if not agg.in_year(dt):
                            continue
                        step = obj.get("step_index")
                        sk = (conv_id, step)
                        if step is not None and sk in seen_steps:
                            continue
                        if step is not None:
                            seen_steps.add(sk)
                        typ = obj.get("type")
                        if typ == "USER_INPUT":
                            c = obj.get("content")
                            if isinstance(c, str):
                                agg.record_user_prompt("Antigravity / Orca", conv_id, dt, c, proj)
                        elif typ == "PLANNER_RESPONSE":
                            inp = int(obj.get("input_tokens") or 0)
                            cread = int(obj.get("cache_read_tokens") or 0)
                            out = int(obj.get("output_tokens") or 0)
                            uncached_in = max(0, inp - cread) if inp >= cread else inp
                            tcalls = []
                            tc = obj.get("tool_calls")
                            if isinstance(tc, list):
                                for item in tc:
                                    if isinstance(item, dict) and item.get("name"):
                                        tcalls.append(item["name"])
                                        agg.record_tool_detail(dt, item["name"], item.get("args") or item.get("arguments"))
                                    elif isinstance(item, str):
                                        tcalls.append(item)
                            if isinstance(obj.get("content"), str) and obj.get("content"):
                                agg.record_assistant_text(dt, "Antigravity / Orca", obj.get("model") or "gemini-antigravity", "google", obj["content"])
                            if (uncached_in + cread + out) > 0 or tcalls:
                                agg.record_event(
                                    harness="Antigravity / Orca",
                                    session_id=conv_id,
                                    dt=dt,
                                    model=obj.get("model") or "gemini-antigravity",
                                    explicit_provider="google",
                                    project=proj,
                                    inp=uncached_in,
                                    out=out,
                                    cread=cread,
                                    tools=tcalls,
                                    is_error=(obj.get("status") == "ERROR"),
                                )
            except OSError:
                continue


def parse_opencode(agg: Aggregator, roots):
    for home in roots:
        msg_dir = home / ".local/share/opencode/storage/message"
        if not msg_dir.exists():
            continue
        for f in msg_dir.glob("**/*.json"):
            if not agg.mark_file(f):
                continue
            try:
                obj = json.loads(f.read_text(encoding="utf-8", errors="ignore"))
            except Exception:
                continue
            if not isinstance(obj, dict):
                continue
            tinfo = obj.get("time") or {}
            dt = parse_ts(tinfo.get("created") if isinstance(tinfo, dict) else obj.get("createdAt"), agg.tz)
            if not agg.in_year(dt):
                continue
            toks = obj.get("tokens")
            if isinstance(toks, dict):
                cache = toks.get("cache") if isinstance(toks.get("cache"), dict) else {}
                agg.record_event(
                    harness="OpenCode",
                    session_id=str(obj.get("sessionID") or f.parent.name),
                    dt=dt,
                    model=str(obj.get("modelID") or ""),
                    explicit_provider=str(obj.get("providerID") or ""),
                    project=str(obj.get("path", {}).get("root", "") if isinstance(obj.get("path"), dict) else ""),
                    inp=int(toks.get("input") or 0),
                    out=int(toks.get("output") or 0),
                    cread=int(cache.get("read") or 0),
                    cwrite=int(cache.get("write") or 0),
                    reasoning=int(toks.get("reasoning") or 0),
                    reported_cost=obj.get("cost"),
                )


def parse_gemini_cli(agg: Aggregator, roots):
    for home in roots:
        base = home / ".gemini/tmp"
        if not base.exists():
            continue
        for f in base.glob("**/chats/*.json"):
            if not agg.mark_file(f):
                continue
            try:
                obj = json.loads(f.read_text(encoding="utf-8", errors="ignore"))
            except Exception:
                continue
            msgs = obj.get("messages") if isinstance(obj, dict) else None
            if not isinstance(msgs, list):
                continue
            sid = str(obj.get("sessionId") or f.stem)
            for m in msgs:
                if not isinstance(m, dict):
                    continue
                dt = parse_ts(m.get("timestamp"), agg.tz)
                if not agg.in_year(dt):
                    continue
                if m.get("type") == "user":
                    agg.record_user_prompt("Gemini CLI", sid, dt, str(m.get("content") or ""))
                elif isinstance(m.get("tokens"), dict):
                    tk = m["tokens"]
                    agg.record_event(
                        harness="Gemini CLI",
                        session_id=sid,
                        dt=dt,
                        model=str(m.get("model") or "gemini"),
                        explicit_provider="google",
                        inp=int(tk.get("input") or 0),
                        out=int(tk.get("output") or 0),
                        cread=int(tk.get("cached") or 0),
                        reasoning=int(tk.get("thoughts") or 0),
                    )


def parse_cline_roo(agg: Aggregator, roots):
    ext_dirs = [
        ("Cline", "saoudrizwan.claude-dev/tasks"),
        ("Roo Code", "rooveterinaryinc.roo-cline/tasks"),
        ("Kilo Code", "kilocode.kilo-code/tasks"),
    ]
    for home in roots:
        gs_bases = [
            home / "Library/Application Support/Code/User/globalStorage",
            home / ".config/Code/User/globalStorage",
            home / "Library/Application Support/Cursor/User/globalStorage",
            home / ".config/Cursor/User/globalStorage",
        ]
        for gs in gs_bases:
            if not gs.exists():
                continue
            for label, sub in ext_dirs:
                tdir = gs / sub
                if not tdir.exists():
                    continue
                for f in tdir.glob("*/ui_messages.json"):
                    if not agg.mark_file(f):
                        continue
                    try:
                        msgs = json.loads(f.read_text(encoding="utf-8", errors="ignore"))
                    except Exception:
                        continue
                    if not isinstance(msgs, list):
                        continue
                    sid = f.parent.name
                    for m in msgs:
                        if not isinstance(m, dict):
                            continue
                        dt = parse_ts(m.get("ts"), agg.tz)
                        if not agg.in_year(dt):
                            continue
                        if m.get("say") == "api_req_started" and isinstance(m.get("text"), str):
                            try:
                                info = json.loads(m["text"])
                            except Exception:
                                continue
                            agg.record_event(
                                harness=label,
                                session_id=sid,
                                dt=dt,
                                model=str(info.get("model") or ""),
                                inp=int(info.get("tokensIn") or 0),
                                out=int(info.get("tokensOut") or 0),
                                cread=int(info.get("cacheReads") or 0),
                                cwrite=int(info.get("cacheWrites") or 0),
                                reported_cost=info.get("cost"),
                            )
                        elif m.get("say") == "user_feedback" and isinstance(m.get("text"), str):
                            agg.record_user_prompt(label, sid, dt, m["text"])


def parse_copilot_and_cursor_meta(agg: Aggregator, roots):
    # VS Code Copilot Chat sessions
    for home in roots:
        for base in [
            home / "Library/Application Support/Code/User/workspaceStorage",
            home / ".config/Code/User/workspaceStorage",
        ]:
            if not base.exists():
                continue
            for f in base.glob("*/chatSessions/*.json"):
                if not agg.mark_file(f):
                    continue
                try:
                    obj = json.loads(f.read_text(encoding="utf-8", errors="ignore"))
                except Exception:
                    continue
                reqs = obj.get("requests") if isinstance(obj, dict) else None
                if not isinstance(reqs, list):
                    continue
                sid = str(obj.get("sessionId") or f.stem)
                for r in reqs:
                    if not isinstance(r, dict):
                        continue
                    dt = parse_ts(r.get("timestamp") or obj.get("creationDate"), agg.tz)
                    if not agg.in_year(dt):
                        continue
                    msg = r.get("message")
                    txt = msg.get("text", "") if isinstance(msg, dict) else ""
                    if txt:
                        agg.record_user_prompt("GitHub Copilot", sid, dt, txt)
                    agg.record_event(
                        harness="GitHub Copilot",
                        session_id=sid,
                        dt=dt,
                        model=str(r.get("modelId") or "copilot"),
                        explicit_provider="openai",
                    )


def parse_aider(agg: Aggregator, roots):
    for home in roots:
        f = home / ".aider.chat.history.md"
        if not f.exists() or not agg.mark_file(f):
            continue
        cur_dt = None
        sid = "aider-global"
        try:
            with open(f, "r", encoding="utf-8", errors="ignore") as fp:
                for line in fp:
                    m = re.match(r"^#\s+aider chat started at\s+(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})", line)
                    if m:
                        cur_dt = parse_ts(m.group(1), agg.tz)
                        sid = f"aider-{m.group(1)}"
                    elif line.startswith("#### ") and cur_dt and agg.in_year(cur_dt):
                        txt = line[5:].strip()
                        agg.record_user_prompt("Aider", sid, cur_dt, txt)
                        agg.record_event("Aider", sid, cur_dt, model="aider")
        except OSError:
            continue


def parse_orca_ai_vault_supplement(agg: Aggregator, roots):
    """Supplement session counts & dates for harnesses without Tier-1 token logs (e.g. grok, hermes, zcode, cursor)."""
    tier1_agents = {"claude", "codex", "openclaw", "antigravity"}
    label_map = {
        "grok": ("Grok CLI", "xai"),
        "hermes": ("Hermes Agent", ""),
        "zcode": ("ZCode", ""),
        "cursor": ("Cursor", ""),
        "windsurf": ("Windsurf", ""),
        "opencode": ("OpenCode", ""),
        "gemini": ("Gemini CLI", "google"),
    }
    for home in roots:
        for sv in [
            home / "Library/Application Support/orca/ai-vault/session-search.sqlite",
            home / ".config/orca/ai-vault/session-search.sqlite",
        ]:
            if not sv.exists() or not agg.mark_file(sv):
                continue
            try:
                con = sqlite3.connect(f"file:{sv}?mode=ro", uri=True)
                rows = con.execute(
                    "SELECT agent, session_id, title, cwd, created_at, updated_at, message_count FROM sessions"
                ).fetchall()
                con.close()
            except Exception:
                continue
            for agent, sid, title, cwd, created_at, updated_at, msg_cnt in rows:
                ag = (agent or "").lower().strip()
                if ag in tier1_agents:
                    continue
                if ag == "opencode" and "OpenCode" in agg.detected_harnesses:
                    continue
                dt = parse_ts(created_at or updated_at, agg.tz)
                if not agg.in_year(dt):
                    continue
                hname, prov = label_map.get(ag, (ag.capitalize() or "Other CLI", ""))
                turns = max(1, int(msg_cnt or 1) // 2)
                if title:
                    agg.record_user_prompt(hname, str(sid or ""), dt, str(title), str(cwd or ""))
                agg.record_event(
                    harness=hname,
                    session_id=str(sid or ""),
                    dt=dt,
                    model=ag,
                    explicit_provider=prov,
                    project=str(cwd or ""),
                    weight_turn=turns,
                )


def parse_imports(agg: Aggregator, import_paths):
    for ip in import_paths:
        p = Path(ip).expanduser()
        if not p.exists():
            continue
        files = [p] if p.is_file() else list(p.glob("**/*.json")) + list(p.glob("**/*.csv"))
        for f in files:
            if not agg.mark_file(f):
                continue
            if f.suffix.lower() == ".json":
                try:
                    data = json.loads(f.read_text(encoding="utf-8", errors="ignore"))
                except Exception:
                    continue
                if not isinstance(data, list) or not data:
                    continue
                sample = data[0] if isinstance(data[0], dict) else {}
                # ChatGPT official export
                if "mapping" in sample:
                    for conv in data:
                        if not isinstance(conv, dict):
                            continue
                        sid = str(conv.get("id") or conv.get("conversation_id") or "")
                        model = str(conv.get("default_model_slug") or "gpt-4o")
                        for node in (conv.get("mapping") or {}).values():
                            msg = (node or {}).get("message") if isinstance(node, dict) else None
                            if not isinstance(msg, dict):
                                continue
                            dt = parse_ts(msg.get("create_time") or conv.get("create_time"), agg.tz)
                            if not agg.in_year(dt):
                                continue
                            role = (msg.get("author") or {}).get("role")
                            parts = (msg.get("content") or {}).get("parts") or []
                            txt = " ".join(str(x) for x in parts if isinstance(x, str))
                            if role == "user":
                                agg.record_user_prompt("ChatGPT Web", sid, dt, txt)
                            elif role == "assistant":
                                est_out = max(1, len(txt) // 3)
                                agg.record_event("ChatGPT Web", sid, dt, model=model, explicit_provider="openai", out=est_out)
                # Claude.ai official export
                elif "chat_messages" in sample:
                    for conv in data:
                        if not isinstance(conv, dict):
                            continue
                        sid = str(conv.get("uuid") or "")
                        for m in conv.get("chat_messages") or []:
                            if not isinstance(m, dict):
                                continue
                            dt = parse_ts(m.get("created_at") or conv.get("created_at"), agg.tz)
                            if not agg.in_year(dt):
                                continue
                            txt = str(m.get("text") or "")
                            if m.get("sender") == "human":
                                agg.record_user_prompt("Claude Web", sid, dt, txt)
                            elif m.get("sender") == "assistant":
                                est_out = max(1, len(txt) // 3)
                                agg.record_event("Claude Web", sid, dt, model="claude-sonnet", explicit_provider="anthropic", out=est_out)
            elif f.suffix.lower() == ".csv":
                try:
                    with open(f, "r", encoding="utf-8", errors="ignore") as fp:
                        reader = csv.DictReader(fp)
                        for i, row in enumerate(reader):
                            low = {k.lower().strip(): v for k, v in row.items() if k}
                            dt = parse_ts(low.get("date") or low.get("timestamp") or low.get("created_at") or low.get("day"), agg.tz)
                            if not agg.in_year(dt):
                                continue
                            model = low.get("model") or low.get("model_id") or "api"
                            inp = int(float(low.get("input_tokens") or low.get("prompt_tokens") or 0))
                            out = int(float(low.get("output_tokens") or low.get("completion_tokens") or 0))
                            cost = low.get("cost") or low.get("cost_usd") or low.get("spend") or low.get("amount")
                            rep_cost = float(str(cost).replace("$", "").strip()) if cost else None
                            agg.record_event("API Billing CSV", f"csv-{f.stem}-{i}", dt, model=model, inp=inp, out=out, reported_cost=rep_cost)
                except Exception:
                    continue


# ---------------- Analytics & Storytelling Synthesis ----------------

def fmt_tok(n: int) -> str:
    if n >= 1_000_000_000:
        return f"{n / 1_000_000_000:.2f}B"
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}K"
    return str(n)


def detect_provider_dramas(agg: Aggregator):
    """
    Detect witty, authentic provider hiatuses, rebound substitutes, comebacks,
    faded flames (possible account ban / unrenewed sub / switch), and late breakouts.
    """
    if not agg.min_dt or not agg.max_dt:
        return []
    global_end = agg.max_dt.date()
    global_start = agg.min_dt.date()
    all_active_days = sorted(agg.by_day.keys())
    if len(all_active_days) < 5:
        return []

    episodes = []

    def sub_during_window(exclude_prov: str, d1: date, d2: date):
        tok_c = Counter()
        turn_c = Counter()
        days_seen = defaultdict(set)
        for pr, pinfo in agg.by_provider.items():
            if pr == exclude_prov or pr == "Other / Multi-Model":
                continue
            for ds, tval in pinfo["daily_tokens"].items():
                dd = date.fromisoformat(ds)
                if d1 <= dd <= d2:
                    tok_c[pr] += tval
                    turn_c[pr] += pinfo["daily_turns"].get(ds, 0)
                    days_seen[pr].add(ds)
        if not days_seen:
            return None, 0, 0, 0
        # Rank by tokens first, falling back to turns if token log was unavailable
        top_p = max(days_seen.keys(), key=lambda p: (tok_c[p], turn_c[p], len(days_seen[p])))
        return top_p, len(days_seen[top_p]), tok_c[top_p], turn_c[top_p]

    for prov, info in sorted(agg.by_provider.items(), key=lambda x: -x[1]["tokens"]):
        if prov == "Other / Multi-Model":
            continue
        pdays = sorted(date.fromisoformat(d) for d in info["days"])
        if len(pdays) < 3:
            continue
        first_d, last_d = pdays[0], pdays[-1]
        active_cnt = len(pdays)
        total_tok = info["tokens"]

        # 1. Check longest internal hiatus (>= 10 days) followed by a comeback!
        best_gap = None
        for a, b in zip(pdays, pdays[1:]):
            gap_days = (b - a).days - 1
            if gap_days >= 10:
                if best_gap is None or gap_days > best_gap[0]:
                    best_gap = (gap_days, a, b)

        if best_gap:
            gap_days, before_d, comeback_d = best_gap
            sub_p, sub_days, sub_tok, sub_turns = sub_during_window(prov, before_d + timedelta(days=1), comeback_d - timedelta(days=1))
            # Comeback 3-day burst
            cb_tok = sum(
                info["daily_tokens"].get((comeback_d + timedelta(days=k)).isoformat(), 0)
                for k in range(3)
            )
            cb_turns = sum(
                info["daily_turns"].get((comeback_d + timedelta(days=k)).isoformat(), 0)
                for k in range(3)
            )
            if sub_p:
                sub_detail = f"顺手烧掉 {fmt_tok(sub_tok)} Tokens" if sub_tok >= 5000 else f"聊了 {sub_turns} 轮"
                story = (
                    f"{before_d.month}月{before_d.day}日之后，{prov} 从你的终端里人间蒸发了整整 {gap_days} 天——"
                    f"是订阅到期忘续、额度撞墙，还是惨遭风控发配边疆？空窗期你也没闲着，转身和 {sub_p} 黏了 {sub_days} 天"
                    f"（{sub_detail}）。直到 {comeback_d.month}月{comeback_d.day}日破镜重圆，"
                    f"回归前三天就怒干 {fmt_tok(cb_tok)}（{cb_turns} 轮）——果然，嘴上说着换家，身体还是很诚实。"
                )
            else:
                story = (
                    f"{before_d.month}月{before_d.day}日后，{prov} 悄然沉寂了 {gap_days} 天，仿佛在赛博江湖里断了联系。"
                    f"直到 {comeback_d.month}月{comeback_d.day}日强势回归，三天内一口气吞下 {fmt_tok(cb_tok)} Tokens，上演年度「王者归来」。"
                )
            episodes.append({
                "kind": "comeback",
                "tag": "断联与破镜重圆",
                "badge": f"失联 {gap_days} 天后回归",
                "provider": prov,
                "start": before_d.isoformat(),
                "end": comeback_d.isoformat(),
                "gap_days": gap_days,
                "substitute": sub_p or "",
                "comeback_tokens": cb_tok,
                "story": story,
                "score": gap_days * 2 + math.log10(max(total_tok, 10)),
            })

        # 2. Check faded flame / abrupt departure (silent >= 14 days at end of period, while user kept using AI!)
        silent_days = (global_end - last_d).days
        if silent_days >= 14 and active_cnt >= 5:
            sub_p, sub_days, sub_tok, sub_turns = sub_during_window(prov, last_d + timedelta(days=1), global_end)
            if sub_p and sub_days >= 3:
                sub_detail = f"狂飙 {fmt_tok(sub_tok)} Tokens" if sub_tok >= 5000 else f"并肩作战 {sub_turns} 轮"
                story = (
                    f"曾几何时，{prov} 陪你熬过 {active_cnt} 个日夜、吞下 {fmt_tok(total_tok)} Tokens。"
                    f"可自 {last_d.month}月{last_d.day}日那次告别后，它已在你的硬盘里冷宫独守 {silent_days} 天——"
                    f"江湖传言不是没续费就是惨遭封号。而你早已无缝牵起 {sub_p} 的手，在之后的 {sub_days} 天里{sub_detail}，头也不回。"
                )
                episodes.append({
                    "kind": "faded",
                    "tag": "疑似断供 / 移情别恋",
                    "badge": f"已沉寂 {silent_days} 天",
                    "provider": prov,
                    "start": first_d.isoformat(),
                    "end": last_d.isoformat(),
                    "gap_days": silent_days,
                    "substitute": sub_p,
                    "comeback_tokens": 0,
                    "story": story,
                    "score": silent_days * 1.8 + math.log10(max(total_tok, 10)),
                })

        # 3. Late-season breakout (entered late in the year yet took massive share)
        days_since_global_start = (first_d - global_start).days
        total_span = max(1, (global_end - global_start).days)
        if days_since_global_start >= max(30, int(total_span * 0.45)) and total_tok >= agg.total_input * 0.15 and active_cnt >= 5:
            span = max(1, (last_d - first_d).days + 1)
            share_pct = round(total_tok / max(1, agg.total_input + agg.total_output + agg.total_cache_read + agg.total_cache_write) * 100, 1)
            story = (
                f"{first_d.month}月{first_d.day}日才姗姗来迟的 {prov}，堪称今年最猛「空降新欢」——"
                f"仅仅登场 {span} 天（活跃 {active_cnt} 天），就一口气卷走 {fmt_tok(total_tok)} Tokens（占全年 {share_pct}%），"
                f"直接把前辈们拍在沙滩上。什么叫后来者居上，这就叫后来者居上。"
            )
            episodes.append({
                "kind": "breakout",
                "tag": "空降新欢 · 后来居上",
                "badge": f"仅用 {span} 天占 {share_pct}%",
                "provider": prov,
                "start": first_d.isoformat(),
                "end": last_d.isoformat(),
                "gap_days": span,
                "substitute": "",
                "comeback_tokens": total_tok,
                "story": story,
                "score": share_pct * 2.2 + 20,
            })

    # Sort by dramatic score and keep top 4 distinct episodes
    episodes.sort(key=lambda x: -x["score"])
    selected = []
    seen_pairs = set()
    for ep in episodes:
        key = (ep["provider"], ep["kind"])
        if key not in seen_pairs:
            seen_pairs.add(key)
            selected.append(ep)
        if len(selected) >= 4:
            break

    # Fallback if user stayed super loyal to 1 provider all year
    if not selected and agg.by_provider:
        top_p, top_i = max(agg.by_provider.items(), key=lambda x: x[1]["tokens"])
        selected.append({
            "kind": "loyal",
            "tag": "赛博纯爱战神",
            "badge": "全年零出轨",
            "provider": top_p,
            "start": global_start.isoformat(),
            "end": global_end.isoformat(),
            "gap_days": 0,
            "substitute": "",
            "comeback_tokens": top_i["tokens"],
            "story": (
                f"在这一年风云变幻的 AI 江湖里，别人天天在各家模型之间反复横跳，你却对 {top_p} 不离不弃、"
                f"稳稳相伴 {len(top_i['days'])} 天、交付 {fmt_tok(top_i['tokens'])} Tokens。纯爱战神，名不虚传。"
            ),
            "score": 100,
        })

    return selected


def compute_persona(summary: dict):
    s = summary["macro"]
    total_tok = s["total_tokens"]
    cache_rate = s["cache_hit_rate"]
    night_pct = summary["circadian"]["night_pct"]
    harness_cnt = len(summary["harnesses"])
    model_cnt = len(summary["models"])
    avg_prompt = summary["prompt_dna"]["avg_chars"]
    streak = summary["heatmap"]["longest_streak"]
    agentic_idx = summary["toolbelt"]["agentic_index"]

    # 5D Radar Scores (0 - 100)
    d_scale = min(100, int(round(math.log10(max(total_tok, 1000)) * 11.2)))
    d_night = min(100, int(round(night_pct * 2.8 + 18)))
    d_multi = min(100, int(round(min(harness_cnt, 6) * 14 + min(agentic_idx, 5) * 4)))
    d_cache = min(100, int(round(cache_rate * 100)))
    d_breadth = min(100, int(round(min(model_cnt, 10) * 9 + min(len(summary["projects"]), 10) * 1)))

    # Choose archetype deterministically from real behavior
    if harness_cnt >= 4 and (agentic_idx >= 1.2 or total_tok >= 500_000_000):
        persona = {
            "title": "多核编排指挥官",
            "en": "Multi-Harness Orchestrator",
            "color": "#6366f1",
            "accent": "#22d3ee",
            "tagline": "别人在用一个 AI 写代码，你在给一整个 AI 军团当技术总监。",
            "sub_tags": ["跨平台调度大师", "Agent 群控玩家", "全栈算力捕手"],
        }
    elif cache_rate >= 0.78 and total_tok >= 200_000_000:
        persona = {
            "title": "缓存炼金术士",
            "en": "Prompt Cache Alchemist",
            "color": "#10b981",
            "accent": "#fde047",
            "tagline": "把长上下文榨出黄金比例，靠 Prompt Cache 硬生生省出一台顶配机。",
            "sub_tags": ["长上下文深潜者", "极致性价比大师", "Token 精算师"],
        }
    elif night_pct >= 24:
        persona = {
            "title": "深夜代码守夜人",
            "en": "Midnight Code Watchman",
            "color": "#3b82f6",
            "accent": "#c084fc",
            "tagline": "万籁俱寂才是你的黄金编译时间，月亮不睡你和 AI 都不睡。",
            "sub_tags": ["凌晨高产体质", "星夜键盘侠", "夜间架构师"],
        }
    elif total_tok >= 1_000_000_000:
        persona = {
            "title": "算力巨兽驯兽师",
            "en": "Billion-Token Tamer",
            "color": "#f97316",
            "accent": "#facc15",
            "tagline": "十亿级 Token 只是热身，显卡在机房尖叫，你在终端运筹帷幄。",
            "sub_tags": ["十亿俱乐部", "高吞吐战神", "算力永动机"],
        }
    elif model_cnt >= 6:
        persona = {
            "title": "全栈模型收藏家",
            "en": "Frontier Model Connoisseur",
            "color": "#ec4899",
            "accent": "#38bdf8",
            "tagline": "哪家新模型刚发布，你的终端里就已经跑通了第一行代码。",
            "sub_tags": ["前沿尝鲜派", "模型品鉴师", "零供应商锁定"],
        }
    elif avg_prompt <= 35:
        persona = {
            "title": "极速指令狙击手",
            "en": "Precision Prompt Sniper",
            "color": "#ef4444",
            "accent": "#fb923c",
            "tagline": "能用十个字讲清的需求绝不废话，指哪打哪，快准狠。",
            "sub_tags": ["言简意赅派", "高频微操手", "效率极客"],
        }
    else:
        persona = {
            "title": "全天候 AI 原住民",
            "en": "Always-On AI Native",
            "color": "#8b5cf6",
            "accent": "#34d399",
            "tagline": f"最长连续 {streak} 天并肩作战，AI 早已不是工具，而是你的第二大脑。",
            "sub_tags": ["长跑型选手", "深度协同者", "未来工作流先行者"],
        }

    persona["radar"] = [
        {"label": "算力吞吐", "value": d_scale},
        {"label": "深夜续航", "value": d_night},
        {"label": "多核编排", "value": d_multi},
        {"label": "缓存炼金", "value": d_cache},
        {"label": "模型广度", "value": d_breadth},
    ]
    return persona


def build_summary(agg: Aggregator, year_label: str):
    total_tok = agg.total_input + agg.total_output + agg.total_cache_read + agg.total_cache_write
    if total_tok == 0:
        total_tok = agg.total_reasoning
    total_sessions = len(agg.sessions)
    active_days = len(agg.by_day)

    # Streak & peak day
    sorted_days = sorted(agg.by_day.keys())
    longest_streak = 0
    streak_range = ("", "")
    cur_streak = 0
    cur_start = None
    prev_d = None
    for ds in sorted_days:
        d = date.fromisoformat(ds)
        if prev_d and (d - prev_d).days == 1:
            cur_streak += 1
        else:
            cur_streak = 1
            cur_start = d
        if cur_streak > longest_streak:
            longest_streak = cur_streak
            streak_range = (cur_start.isoformat(), d.isoformat())
        prev_d = d

    peak_day_s, peak_day_info = ("", {"tokens": 0, "turns": 0, "cost": 0.0, "sessions": set(), "harnesses": Counter(), "projects": Counter()})
    if agg.by_day:
        peak_day_s, peak_day_info = max(agg.by_day.items(), key=lambda x: x[1]["tokens"])

    # Cache hit rate
    prompt_side = agg.total_input + agg.total_cache_read + agg.total_cache_write
    cache_hit_rate = (agg.total_cache_read / prompt_side) if prompt_side > 0 else 0.0

    # Fun real-world equivalents
    three_body_books = round(total_tok / 1_200_000.0, 1)  # ~1.2M tokens for The Three-Body Problem trilogy
    harry_potter_sets = round(total_tok / 1_450_000.0, 1)
    code_lines_k = round((agg.total_output / 12.0) / 1000.0, 1)  # ~12 tokens per line of code
    hours_saved = round(max(1.0, (agg.total_output / 6500.0) + (agg.total_tool_calls / 45.0)), 1)

    # Harnesses list
    harnesses = []
    for h, info in sorted(agg.by_harness.items(), key=lambda x: (-x[1]["tokens"], -len(x[1]["sessions"]))):
        harnesses.append({
            "name": h,
            "tokens": info["tokens"],
            "input": info["input"],
            "output": info["output"],
            "cache_read": info["cache_read"],
            "cache_write": info["cache_write"],
            "reasoning": info["reasoning"],
            "cost_usd": round(info["cost"], 2),
            "saved_usd": round(info["saved"], 2),
            "turns": info["turns"],
            "sessions": len(info["sessions"]),
            "active_days": len(info["days"]),
            "first_day": info["first_day"],
            "last_day": info["last_day"],
            "share_pct": round(info["tokens"] / max(1, total_tok) * 100, 1),
        })

    # Providers list
    providers = []
    for pr, info in sorted(agg.by_provider.items(), key=lambda x: -x[1]["tokens"]):
        pdays = sorted(info["days"])
        providers.append({
            "name": pr,
            "tokens": info["tokens"],
            "cost_usd": round(info["cost"], 2),
            "saved_usd": round(info["saved"], 2),
            "turns": info["turns"],
            "sessions": len(info["sessions"]),
            "active_days": len(pdays),
            "first_day": pdays[0] if pdays else "",
            "last_day": pdays[-1] if pdays else "",
            "share_pct": round(info["tokens"] / max(1, total_tok) * 100, 1),
            "harnesses": sorted(info["harnesses"]),
            "top_model": info["models"].most_common(1)[0][0] if info["models"] else "",
        })

    # Models list
    models = []
    reasoning_models_tok = 0
    fast_models_tok = 0
    for m, info in sorted(agg.by_model.items(), key=lambda x: -x[1]["tokens"]):
        ml = m.lower()
        if any(k in ml for k in ("opus", "o1", "o3", "r1", "pro", "codex", "gpt-5", "sonnet", "neon", "carbon", "thinking")):
            reasoning_models_tok += info["tokens"]
        elif any(k in ml for k in ("haiku", "flash", "mini", "lite", "helium")):
            fast_models_tok += info["tokens"]
        models.append({
            "name": m,
            "provider": info["provider"],
            "tokens": info["tokens"],
            "input": info["input"],
            "output": info["output"],
            "cache_read": info["cache_read"],
            "reasoning": info["reasoning"],
            "cost_usd": round(info["cost"], 2),
            "turns": info["turns"],
            "share_pct": round(info["tokens"] / max(1, total_tok) * 100, 1),
        })

    # Monthly series (all months in target year or observed range)
    months = []
    if agg.target_year:
        month_keys = [f"{agg.target_year}-{m:02d}" for m in range(1, 13)]
    else:
        month_keys = sorted(agg.by_month.keys())
    for mk in month_keys:
        mi = agg.by_month.get(mk)
        if mi:
            months.append({
                "month": mk,
                "tokens": mi["tokens"],
                "cost_usd": round(mi["cost"], 2),
                "turns": mi["turns"],
                "sessions": len(mi["sessions"]),
                "harnesses": dict(mi["harnesses"].most_common(6)),
                "providers": dict(mi["providers"].most_common(6)),
                "top_harness": mi["harnesses"].most_common(1)[0][0] if mi["harnesses"] else "",
                "top_model": mi["models"].most_common(1)[0][0] if mi["models"] else "",
                "top_project": mi["projects"].most_common(1)[0][0] if mi["projects"] else "",
            })
        else:
            months.append({
                "month": mk, "tokens": 0, "cost_usd": 0.0, "turns": 0, "sessions": 0,
                "harnesses": {}, "providers": {}, "top_harness": "", "top_model": "", "top_project": ""
            })

    # Four seasons
    seasons_def = [
        ("春 · Q1", "1月 – 3月", ("01", "02", "03")),
        ("夏 · Q2", "4月 – 6月", ("04", "05", "06")),
        ("秋 · Q3", "7月 – 9月", ("07", "08", "09")),
        ("冬 · Q4", "10月 – 12月", ("10", "11", "12")),
    ]
    seasons = []
    for title, sub, mnums in seasons_def:
        s_tok = 0
        s_sess = 0
        hc, mc, pc = Counter(), Counter(), Counter()
        for mo in months:
            if mo["month"][-2:] in mnums:
                s_tok += mo["tokens"]
                s_sess += mo["sessions"]
                for k, v in mo["harnesses"].items():
                    hc[k] += v
                if mo["top_model"]:
                    mc[mo["top_model"]] += mo["tokens"]
                if mo["top_project"]:
                    pc[mo["top_project"]] += mo["tokens"]
        seasons.append({
            "name": title,
            "span": sub,
            "tokens": s_tok,
            "sessions": s_sess,
            "top_harness": hc.most_common(1)[0][0] if hc else "暂无记录",
            "top_model": mc.most_common(1)[0][0] if mc else "—",
            "top_project": pc.most_common(1)[0][0] if pc else "—",
        })

    # Circadian & midnight companion
    total_hr = sum(agg.by_hour) or 1
    night_tok = sum(agg.by_hour[h] for h in (23, 0, 1, 2, 3, 4))
    night_pct = round(night_tok / total_hr * 100, 1)
    peak_hour = max(range(24), key=lambda h: agg.by_hour[h])
    wk_tot = (agg.weekday_tokens + agg.weekend_tokens) or 1
    weekend_pct = round(agg.weekend_tokens / wk_tot * 100, 1)

    latest_midnight = None
    if agg.midnight_events:
        # Pick the latest minute after midnight (up to 04:59) with real token volume
        top_m = max(agg.midnight_events, key=lambda x: (x[0], x[6]))
        latest_midnight = {
            "datetime": top_m[1],
            "time_only": top_m[1].split(" ")[1],
            "date_only": top_m[1].split(" ")[0],
            "harness": top_m[2],
            "provider": top_m[3],
            "model": top_m[4],
            "project": top_m[5],
            "tokens": top_m[6],
        }

    # Projects
    projects = []
    for p, info in sorted(agg.by_project.items(), key=lambda x: -x[1]["tokens"])[:12]:
        projects.append({
            "name": p,
            "tokens": info["tokens"],
            "cost_usd": round(info["cost"], 2),
            "turns": info["turns"],
            "sessions": len(info["sessions"]),
            "harnesses": sorted(info["harnesses"]),
            "share_pct": round(info["tokens"] / max(1, total_tok) * 100, 1),
        })

    # Marathon sessions & peak concurrency day
    sess_list = []
    for s in agg.sessions.values():
        dur_min = max(1, int((s["end"] - s["start"]).total_seconds() // 60))
        # Cap bogus multi-day resumed idle durations for "marathon" display
        eff_dur_min = min(dur_min, 24 * 60)
        sess_list.append({
            "harness": s["harness"],
            "project": normalize_project(s["project"]) or "通用工作区",
            "date": s["start"].strftime("%Y-%m-%d"),
            "duration_min": eff_dur_min,
            "raw_duration_hours": round(dur_min / 60.0, 1),
            "tokens": s["tokens"],
            "turns": s["turns"],
            "cost_usd": round(s["cost"], 2),
            "top_model": s["models"].most_common(1)[0][0] if s["models"] else "",
        })
    top_by_tokens = sorted(sess_list, key=lambda x: -x["tokens"])[:5]
    top_by_turns = sorted(sess_list, key=lambda x: -x["turns"])[:3]
    peak_concurrency_day = ("", 0)
    if agg.by_day:
        d_s, d_i = max(agg.by_day.items(), key=lambda x: len(x[1]["sessions"]))
        peak_concurrency_day = (d_s, len(d_i["sessions"]))

    # Toolbelt & Agentic index
    agentic_index = round(agg.total_tool_calls / max(1, agg.user_prompt_count or agg.total_turns), 2)
    tool_top = [{"name": k, "count": v} for k, v in agg.tool_counts.most_common(8)]

    # Prompt DNA & Word Cloud
    avg_chars = round(agg.user_prompt_chars / max(1, agg.user_prompt_count), 1)
    if avg_chars <= 30:
        prompt_style = "极简指令派（能用十个字绝不写一段）"
    elif avg_chars <= 90:
        prompt_style = "精准敏捷派（目标清晰、高频迭代）"
    else:
        prompt_style = "详尽架构师派（上下文拉满、一步到位）"

    word_cloud = [{"word": w, "count": c} for w, c in agg.keywords.most_common(24)]
    catchphrases = [{"phrase": p, "count": c} for p, c in agg.phrases.most_common(8) if c >= 2][:5]

    # 8 Viral Dimensions Aggregation
    # 1) Sycophancy & Apology Meter
    top_syc_prov = agg.sycophancy_by_provider.most_common(1)[0] if agg.sycophancy_by_provider else ("—", 0)
    top_syc_model = agg.sycophancy_by_model.most_common(1)[0] if agg.sycophancy_by_model else ("—", 0)
    sycophancy = {
        "total": agg.sycophancy_total,
        "top_provider": top_syc_prov[0],
        "top_provider_count": top_syc_prov[1],
        "top_model": top_syc_model[0],
        "top_model_count": top_syc_model[1],
        "by_provider": [{"name": k, "count": v} for k, v in agg.sycophancy_by_provider.most_common(5)],
        "by_phrase": [{"phrase": k, "count": v} for k, v in agg.sycophancy_by_phrase.most_common(4)],
    }

    # 2) Longest Uninterrupted Autonomous Runs (Trust Evolution)
    runs_sorted = sorted(agg.autonomy_runs, key=lambda x: (-x[0], -x[1]))
    top_run = runs_sorted[0] if runs_sorted else None
    early_runs = [r[0] for r in agg.autonomy_runs if r[2] < "2026-11-01"]
    late_runs = [r[0] for r in agg.autonomy_runs if r[2] >= "2026-11-01"]
    if not early_runs and len(agg.autonomy_runs) >= 4:
        by_d = sorted(agg.autonomy_runs, key=lambda x: x[2])
        mid = len(by_d) // 2
        early_runs = [r[0] for r in by_d[:mid]]
        late_runs = [r[0] for r in by_d[mid:]]
    autonomy = {
        "total_runs": len(agg.autonomy_runs),
        "early_avg_tools": round(sum(early_runs) / max(1, len(early_runs)), 1) if early_runs else 0.0,
        "late_avg_tools": round(sum(late_runs) / max(1, len(late_runs)), 1) if late_runs else 0.0,
        "runs_20plus": sum(1 for r in agg.autonomy_runs if r[0] >= 20),
        "max_run": {
            "tools": top_run[0], "steps": top_run[1], "date": top_run[2],
            "harness": top_run[3], "model": top_run[4], "duration_min": top_run[5]
        } if top_run else None,
    }

    # 3) Debug Loop & Rage-Quit Detector
    loops_sorted = sorted(agg.debug_loops, key=lambda x: -x[0])
    top_loop = loops_sorted[0] if loops_sorted else None
    rqs_sorted = sorted(agg.rage_quits, key=lambda x: -x[0])
    top_rq = rqs_sorted[0] if rqs_sorted else None
    friction = {
        "debug_loop_count": len(agg.debug_loops),
        "max_debug_loop": {"turns": top_loop[0], "date": top_loop[1], "harness": top_loop[2]} if top_loop else None,
        "rage_quit_count": len(agg.rage_quits),
        "top_rage_quit": {"gap_hours": top_rq[0], "datetime": top_rq[1], "harness": top_rq[2]} if top_rq else None,
    }

    # 4) Single-Day Model Hopping Velocity
    hop_day = ("", [])
    days_3plus_models = 0
    for ds, mset in agg.day_models.items():
        if len(mset) >= 3:
            days_3plus_models += 1
        if len(mset) > len(hop_day[1]):
            hop_day = (ds, sorted(mset))
    model_hopping = {
        "max_models_in_day": len(hop_day[1]),
        "date": hop_day[0],
        "models": hop_day[1][:8],
        "days_3plus_models": days_3plus_models,
    }

    # 5) Terminal Mileage & Most Tortured File Extensions (zero paths!)
    keystrokes_saved_k = round((agg.total_output * 3.2 + sum(agg.shell_cmds.values()) * 38) / 1000.0, 1)
    terminal_stack = {
        "top_commands": [{"cmd": k, "count": v} for k, v in agg.shell_cmds.most_common(8)],
        "total_shell_cmds": sum(agg.shell_cmds.values()),
        "top_extensions": [{"ext": k, "count": v} for k, v in agg.edited_exts.most_common(8)],
        "total_file_edits": sum(agg.edited_exts.values()),
        "keystrokes_saved_k": keystrokes_saved_k,
    }

    # 6) Physical Energy & Cooling Footprint (transparent conservative midpoint estimate)
    eff_tok = agg.total_input + agg.total_output * 3 + agg.total_cache_write + agg.total_cache_read * 0.15
    kwh = round(eff_tok / 1_000_000.0 * 0.18, 1)
    energy_footprint = {
        "kwh": kwh,
        "macbook_charges": int(round(kwh / 0.07)),
        "ev_charges": round(kwh / 60.0, 1),
        "water_bottles_500ml": int(round(kwh * 1.8 / 0.5)),
    }

    # 7) RPG 5-Stat Panel (0-99)
    rpg_stats = {
        "rarity": "UR" if total_tok >= 5_000_000_000 else ("SSR" if total_tok >= 500_000_000 else "SR"),
        "power_level": int(round(math.log10(max(total_tok, 1000)) * 980 + active_days * 12 + len(harnesses) * 240)),
        "attrs": [
            {"code": "DELEGATION", "label": "甩手掌柜", "val": min(99, int(round(55 + (autonomy["max_run"]["tools"] if autonomy["max_run"] else 10) * 0.55)))},
            {"code": "CACHE-FU", "label": "缓存功力", "val": min(99, int(round(cache_hit_rate * 100)))},
            {"code": "CHAOS", "label": "多开混乱", "val": min(99, int(round(min(peak_concurrency_day[1], 50) * 1.6 + len(harnesses) * 2.5)))},
            {"code": "DEBUGGING", "label": "排错执念", "val": min(99, int(round(48 + min(agg.habit_brake, 400) * 0.12)))},
            {"code": "NOCTURNAL", "label": "深夜战力", "val": min(99, int(round(min(night_pct * 3.0 + 20, 99))))},
        ],
    }

    # Efficiency & Roast
    io_ratio = round(agg.total_output / max(1, agg.total_input), 2)
    err_rate = round(agg.error_turns / max(1, agg.total_turns) * 100, 2)
    cache_grade = "S+" if cache_hit_rate >= 0.85 else ("S" if cache_hit_rate >= 0.72 else ("A" if cache_hit_rate >= 0.50 else "B"))
    roasts = []
    if len(harnesses) >= 4:
        roasts.append(f"今年同时驾驭了 {len(harnesses)} 套 AI Harness——别人还在纠结用哪个模型，你已经在终端里开起了「联合国安理会」。")
    if cache_hit_rate >= 0.75:
        roasts.append(f"高达 {cache_hit_rate*100:.1f}% 的缓存命中率，相当于把长上下文反复盘出了包浆，光 Cache 就替你省下 ${agg.total_cache_saved:,.0f}。")
    if night_pct >= 20:
        roasts.append(f"全年 {night_pct}% 的算力烧在深夜 23:00–05:00，AI 资本家的 GPU 还没下班，你倒是先陪它加班到天亮。")
    if avg_chars <= 35:
        roasts.append(f"平均每条指令只有 {avg_chars:.0f} 个字，主打一个「你猜我想要啥，不对再改」的甲方松弛感。")
    if len(roasts) < 2:
        roasts.append(f"全年产出约 {code_lines_k} 万行量级的代码与文本，粗略估算相当于替你省下了 {hours_saved:,.0f} 小时纯搬砖时间。")

    # Provider soap opera (hiatus, rebound, comeback, faded, breakout)
    dramas = detect_provider_dramas(agg)

    # Heatmap compact map + longest streak daily mosaic
    heatmap_days = {ds: {"t": info["tokens"], "n": info["turns"], "s": len(info["sessions"])} for ds, info in sorted(agg.by_day.items())}
    streak_tiles = []
    if streak_range[0] and streak_range[1]:
        sd = date.fromisoformat(streak_range[0])
        ed = date.fromisoformat(streak_range[1])
        cur_d = sd
        while cur_d <= ed:
            ds = cur_d.isoformat()
            info = agg.by_day.get(ds)
            streak_tiles.append({
                "date": ds,
                "tokens": info["tokens"] if info else 0,
                "turns": info["turns"] if info else 0,
                "sessions": len(info["sessions"]) if info else 0,
            })
            cur_d += timedelta(days=1)

    # Crew Assembly (Interactive Harness Lineup — zero music metaphors!)
    top_crew = harnesses[:4]
    top_crew_names = [h["name"] for h in top_crew]
    all_together_days = []
    three_plus_days = []
    for ds, bd in sorted(agg.by_day.items()):
        present = [hn for hn in top_crew_names if bd["harnesses"].get(hn, 0) > 0]
        if len(present) == len(top_crew_names) and len(top_crew_names) >= 2:
            all_together_days.append(ds)
        if len(present) >= 3:
            three_plus_days.append(ds)
    first_full_day = all_together_days[0] if all_together_days else (three_plus_days[0] if three_plus_days else "")

    crew_cards = []
    for h in top_crew:
        hn = h["name"]
        h_hrs = agg.harness_hourly.get(hn) or [0] * 24
        pk_h = max(range(24), key=lambda x: h_hrs[x])
        top_m_h = agg.harness_models[hn].most_common(1)[0][0] if agg.harness_models.get(hn) else "—"
        co_turns = agg.harness_daily_turns[hn].get(first_full_day, 0) if first_full_day else 0
        crew_cards.append({
            "name": hn,
            "first_day": h["first_day"] or "",
            "last_day": h["last_day"] or "",
            "active_days": h["active_days"],
            "turns": h["turns"],
            "sessions": h["sessions"],
            "tokens": h["tokens"],
            "top_model": top_m_h,
            "peak_window": f"{pk_h:02d}:00 至 {(pk_h + 1) % 24:02d}:00",
            "co_day_turns": co_turns,
        })

    # Human-AI Co-Evolution Curve (month-by-month + 3-stage typical dialogue comparison)
    evo_months = []
    for mk in sorted(agg.evo_monthly.keys()):
        em = agg.evo_monthly[mk]
        lens = sorted(em["lens"])
        cnt = len(lens)
        if cnt < 15:
            continue
        avg_l = round(sum(lens) / cnt, 1)
        med_l = lens[cnt // 2]
        short_r = round(sum(1 for x in lens if x <= 30) / cnt * 100, 1)
        long_r = round(sum(1 for x in lens if x >= 120) / cnt * 100, 1)
        tools_p = round(em["tools"] / cnt, 1)
        toks_p = int(round(em["tokens"] / cnt))
        # Pick 2 representative human prompts close to median length (unique texts)
        seen_snips = set()
        reps = []
        for s_item in sorted(em["samples"], key=lambda x: abs(x[2] - med_l)):
            if s_item[3] not in seen_snips:
                seen_snips.add(s_item[3])
                reps.append({"date": s_item[0], "harness": s_item[1], "chars": s_item[2], "text": s_item[3]})
            if len(reps) >= 3:
                break
        evo_months.append({
            "month": mk,
            "prompts": cnt,
            "avg_chars": avg_l,
            "med_chars": med_l,
            "short_pct": short_r,
            "long_pct": long_r,
            "tools_per_prompt": tools_p,
            "tokens_per_prompt": toks_p,
            "bg_agents": em["bg_notifs"],
            "samples": reps,
        })

    # Build 3-stage narrative arc (Early / Mid / Late) automatically from observed months
    evo_stages = []
    if len(evo_months) >= 3:
        picks = [
            ("第一阶段 · 手把手带教", evo_months[0]),
            ("第二阶段 · 短指令高杠杆", evo_months[len(evo_months) // 2]),
            ("第三阶段 · 异步多 Agent 调度", evo_months[-1]),
        ]
    elif evo_months:
        picks = [(f"阶段 {i+1}", m_item) for i, m_item in enumerate(evo_months)]
    else:
        picks = []

    for label, mo_data in picks:
        evo_stages.append({
            "stage": label,
            "month": mo_data["month"],
            "prompts": mo_data["prompts"],
            "avg_chars": mo_data["avg_chars"],
            "med_chars": mo_data["med_chars"],
            "tools_per_prompt": mo_data["tools_per_prompt"],
            "tokens_per_prompt": mo_data["tokens_per_prompt"],
            "bg_agents": mo_data["bg_agents"],
            "samples": mo_data["samples"][:2],
        })

    leverage_gain = 1.0
    if len(evo_months) >= 2 and evo_months[0]["tools_per_prompt"] > 0:
        leverage_gain = round(evo_months[-1]["tools_per_prompt"] / evo_months[0]["tools_per_prompt"], 1)
    tok_gain = 1.0
    if len(evo_months) >= 2 and evo_months[0]["tokens_per_prompt"] > 0:
        tok_gain = round(evo_months[-1]["tokens_per_prompt"] / evo_months[0]["tokens_per_prompt"], 1)

    co_evolution = {
        "months": evo_months,
        "stages": evo_stages,
        "tools_leverage_gain": leverage_gain,
        "tokens_leverage_gain": tok_gain,
        "total_bg_agents": sum(x["bg_agents"] for x in evo_months),
    }

    # Dialogue archaeology & habits
    p_total = max(1, agg.user_prompt_count)
    dialogue_arc = {
        "first_prompt": {
            "date": agg.first_prompt[0].strftime("%m.%d"),
            "time": agg.first_prompt[0].strftime("%H:%M"),
            "full_date": agg.first_prompt[0].strftime("%Y-%m-%d"),
            "month": agg.first_prompt[0].month,
            "harness": agg.first_prompt[1],
            "text": agg.first_prompt[2],
        } if agg.first_prompt else None,
        "latest_prompt": {
            "date": agg.latest_prompt[0].strftime("%m.%d"),
            "time": agg.latest_prompt[0].strftime("%H:%M"),
            "full_date": agg.latest_prompt[0].strftime("%Y-%m-%d"),
            "month": agg.latest_prompt[0].month,
            "harness": agg.latest_prompt[1],
            "text": agg.latest_prompt[2],
        } if agg.latest_prompt else None,
        "first_brake": {
            "date": agg.first_brake[0].strftime("%m.%d"),
            "time": agg.first_brake[0].strftime("%H:%M"),
            "harness": agg.first_brake[1],
            "text": agg.first_brake[2],
        } if agg.first_brake else None,
        "habits": {
            "polite_count": agg.habit_polite,
            "polite_pct": round(agg.habit_polite / p_total * 100, 1),
            "direct_count": agg.habit_direct,
            "direct_pct": round(agg.habit_direct / p_total * 100, 1),
            "brake_count": agg.habit_brake,
            "brake_pct": round(agg.habit_brake / p_total * 100, 1),
            "push_count": agg.habit_push,
            "question_pct": round(agg.habit_question / p_total * 100, 1),
            "longest_prompt_chars": agg.longest_prompt_chars,
        },
    }

    summary = {
        "meta": {
            "year": year_label,
            "generated_at": datetime.now(agg.tz).strftime("%Y-%m-%d %H:%M:%S"),
            "timezone": str(agg.tz),
            "date_min": agg.min_dt.strftime("%Y-%m-%d") if agg.min_dt else "",
            "date_max": agg.max_dt.strftime("%Y-%m-%d") if agg.max_dt else "",
            "scanned_files": agg.scanned_files,
            "dedup_skipped_files": agg.skipped_dup_files,
            "currency_rate": agg.currency_rate,
            "blind_spots": [
                "未导入的纯网页端对话（ChatGPT Web / Claude.ai / Gemini Web 等）",
                "远端服务器直连 API 账单与手机端 App 消费",
                "本机最早日志之前的历史记录或其他未合并电脑上的日志",
            ],
        },
        "macro": {
            "total_tokens": total_tok,
            "input_tokens": agg.total_input,
            "output_tokens": agg.total_output,
            "cache_read_tokens": agg.total_cache_read,
            "cache_write_tokens": agg.total_cache_write,
            "reasoning_tokens": agg.total_reasoning,
            "total_sessions": total_sessions,
            "total_turns": agg.total_turns,
            "active_days": active_days,
            "est_cost_usd": round(agg.total_est_cost, 2),
            "est_cost_cny": round(agg.total_est_cost * agg.currency_rate, 0),
            "reported_cost_usd": round(agg.total_reported_cost, 2),
            "cache_hit_rate": round(cache_hit_rate, 4),
            "cache_saved_usd": round(agg.total_cache_saved, 2),
            "cache_saved_cny": round(agg.total_cache_saved * agg.currency_rate, 0),
            "equivalents": {
                "three_body_sets": three_body_books,
                "harry_potter_sets": harry_potter_sets,
                "code_lines_k": code_lines_k,
                "hours_saved": hours_saved,
                "workdays_saved": round(hours_saved / 8.0, 1),
            },
        },
        "harnesses": harnesses,
        "providers": providers,
        "provider_dramas": dramas,
        "models": models[:15],
        "model_mix": {
            "total_unique_models": len(models),
            "heavy_pct": round(reasoning_models_tok / max(1, reasoning_models_tok + fast_models_tok) * 100, 1),
            "fast_pct": round(fast_models_tok / max(1, reasoning_models_tok + fast_models_tok) * 100, 1),
        },
        "months": months,
        "seasons": seasons,
        "heatmap": {
            "days": heatmap_days,
            "active_days": active_days,
            "longest_streak": longest_streak,
            "streak_start": streak_range[0],
            "streak_end": streak_range[1],
            "streak_tiles": streak_tiles[-84:],
            "peak_day": {
                "date": peak_day_s,
                "tokens": peak_day_info["tokens"],
                "turns": peak_day_info["turns"],
                "cost_usd": round(peak_day_info["cost"], 2),
                "sessions": len(peak_day_info["sessions"]),
                "top_harness": peak_day_info["harnesses"].most_common(1)[0][0] if peak_day_info["harnesses"] else "",
                "top_project": peak_day_info["projects"].most_common(1)[0][0] if peak_day_info["projects"] else "",
            },
        },
        "crew_assembly": {
            "members": crew_cards,
            "first_full_day": first_full_day,
            "all_together_days": len(all_together_days),
            "three_plus_days": len(three_plus_days),
        },
        "co_evolution": co_evolution,
        "dialogue_arc": dialogue_arc,
        "sycophancy": sycophancy,
        "autonomy": autonomy,
        "friction": friction,
        "model_hopping": model_hopping,
        "terminal_stack": terminal_stack,
        "energy_footprint": energy_footprint,
        "rpg_stats": rpg_stats,
        "circadian": {
            "hourly_tokens": agg.by_hour,
            "hourly_turns": agg.by_hour_turns,
            "peak_hour": peak_hour,
            "night_pct": night_pct,
            "weekend_pct": weekend_pct,
            "weekday_pct": round(100.0 - weekend_pct, 1),
            "latest_midnight": latest_midnight,
        },
        "projects": projects,
        "toolbelt": {
            "total_calls": agg.total_tool_calls,
            "agentic_index": agentic_index,
            "top_tools": tool_top,
        },
        "epics": {
            "top_by_tokens": top_by_tokens,
            "top_by_turns": top_by_turns,
            "peak_concurrency_day": {"date": peak_concurrency_day[0], "sessions": peak_concurrency_day[1]},
        },
        "prompt_dna": {
            "prompt_count": agg.user_prompt_count,
            "avg_chars": avg_chars,
            "short_pct": round(agg.short_prompts / max(1, agg.user_prompt_count) * 100, 1),
            "long_pct": round(agg.long_prompts / max(1, agg.user_prompt_count) * 100, 1),
            "style_label": prompt_style,
            "word_cloud": word_cloud,
            "catchphrases": catchphrases,
        },
        "efficiency": {
            "io_ratio": io_ratio,
            "cache_grade": cache_grade,
            "error_turns": agg.error_turns,
            "error_rate_pct": err_rate,
            "roasts": roasts[:3],
        },
    }
    summary["persona"] = compute_persona(summary)
    return summary


def main():
    ap = argparse.ArgumentParser(description="Universal Multi-Harness AI Year Wrapped Collector")
    ap.add_argument("--year", default=str(datetime.now().year), help="Target year (e.g. 2026) or 'all'")
    ap.add_argument("--tz", default="Asia/Shanghai", help="Local timezone (default: Asia/Shanghai)")
    ap.add_argument("--out", required=True, help="Output summary JSON path")
    ap.add_argument("--extra-home", action="append", default=[], help="Additional home directory backup to include")
    ap.add_argument("--import", dest="imports", action="append", default=[], help="Optional ChatGPT/Claude JSON export or API CSV")
    ap.add_argument("--max-mb", type=int, default=500, help="Skip single log files larger than N MB (0=unlimited)")
    ap.add_argument("--currency-rate", type=float, default=7.25, help="USD to CNY exchange rate")
    ap.add_argument("--dry-run", action="store_true", help="Only print discovered summary without writing full detail")
    args = ap.parse_args()

    tz = get_tz(args.tz)
    target_year = None if str(args.year).lower() == "all" else int(args.year)
    roots = [Path.home()] + [Path(p).expanduser() for p in args.extra_home]

    agg = Aggregator(target_year=target_year, tz=tz, currency_rate=args.currency_rate)

    # Tier 1 parsers (exact tokens & timestamps)
    parse_claude_code(agg, roots, args.max_mb)
    parse_codex(agg, roots, args.max_mb)
    parse_openclaw(agg, roots, args.max_mb)
    parse_antigravity(agg, roots, args.max_mb)
    parse_opencode(agg, roots)
    parse_gemini_cli(agg, roots)
    parse_cline_roo(agg, roots)

    # Tier 2 parsers (IDE/CLI session supplements)
    parse_copilot_and_cursor_meta(agg, roots)
    parse_aider(agg, roots)
    parse_orca_ai_vault_supplement(agg, roots)

    # Tier 3 optional user imports
    if args.imports:
        parse_imports(agg, args.imports)

    summary = build_summary(agg, "ALL" if target_year is None else str(target_year))

    if not args.dry_run:
        out_p = Path(args.out).expanduser()
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    # Print crisp audit summary to stdout
    m = summary["macro"]
    print(f"Scanned {summary['meta']['scanned_files']} files (dedup skipped {summary['meta']['dedup_skipped_files']})")
    print(f"Date range: {summary['meta']['date_min']} ~ {summary['meta']['date_max']} ({m['active_days']} active days)")
    print(f"Total Tokens: {fmt_tok(m['total_tokens'])} (In {fmt_tok(m['input_tokens'])} / Out {fmt_tok(m['output_tokens'])} / CacheRead {fmt_tok(m['cache_read_tokens'])} / CacheWrite {fmt_tok(m['cache_write_tokens'])})")
    print(f"Est API Value: ${m['est_cost_usd']:,.2f} (¥{m['est_cost_cny']:,.0f}) | Cache Hit: {m['cache_hit_rate']*100:.1f}% | Saved: ${m['cache_saved_usd']:,.2f}")
    print(f"Harnesses ({len(summary['harnesses'])}): " + ", ".join(f"{h['name']}={fmt_tok(h['tokens'])}({h['sessions']}s)" for h in summary["harnesses"]))
    print(f"Provider Dramas ({len(summary['provider_dramas'])}): " + ", ".join(f"{d['provider']}:{d['badge']}" for d in summary["provider_dramas"]))
    print(f"Persona: {summary['persona']['title']} ({summary['persona']['en']})")


if __name__ == "__main__":
    main()
