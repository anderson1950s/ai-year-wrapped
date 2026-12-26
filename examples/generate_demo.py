#!/usr/bin/env python3
"""
Generate a 100% synthetic, reproducible demo dataset for AI Year Wrapped.
Contains ZERO real user logs, paths, prompts, or usage telemetry.
"""

import json
import random
from datetime import date, timedelta
from pathlib import Path


def build_synthetic_days():
    rng = random.Random(20260401)
    days = {}
    start = date(2026, 1, 12)
    end = date(2026, 12, 20)
    cur = start
    streak_start = date(2026, 8, 25)
    peak_day = date(2026, 11, 19)

    while cur <= end:
        ds = cur.isoformat()
        in_streak = cur >= streak_start
        # Realistic ramp across the year, zero personal data
        month_boost = 0.25 + (cur.month / 12.0) ** 1.65
        if cur == peak_day:
            days[ds] = {"t": 468_200_000, "n": 1420, "s": 29}
        elif in_streak or rng.random() < (0.58 if cur.weekday() < 5 else 0.36):
            base = int(rng.lognormvariate(16.1, 0.72) * month_boost)
            base = max(1_200_000, min(base, 290_000_000))
            turns = max(8, int(base / 420_000))
            sess = max(1, min(22, int(turns / 28) + rng.randint(1, 3)))
            days[ds] = {"t": base, "n": turns, "s": sess}
        cur += timedelta(days=1)
    return days


def main():
    days = build_synthetic_days()
    active_days = len(days)

    data = {
        "meta": {
            "year": 2026,
            "timezone": "Asia/Shanghai",
            "date_min": "2026-01-12",
            "date_max": "2026-12-20",
            "scanned_files": 1842,
            "dedup_skipped_files": 314,
            "currency_rate": 7.25,
            "blind_spots": [
                "本页面使用 100% 虚构示范数据（Synthetic Demo），不含任何真实个人日志、对话或隐私轨迹"
            ],
        },
        "macro": {
            "total_tokens": 4_820_000_000,
            "input_tokens": 128_400_000,
            "output_tokens": 31_600_000,
            "cache_read_tokens": 4_578_000_000,
            "cache_write_tokens": 82_000_000,
            "total_sessions": 946,
            "total_turns": 26_480,
            "active_days": active_days,
            "est_cost_usd": 5640.50,
            "est_cost_cny": 40894,
            "reported_cost_usd": 148.20,
            "cache_hit_rate": 0.956,
            "cache_saved_usd": 31420.80,
            "cache_saved_cny": 227801,
            "equivalents": {
                "three_body_sets": 115.4,
                "code_lines_k": 184.2,
                "hours_saved": 1620,
                "workdays_saved": 202.5,
            },
        },
        "harnesses": [
            {"name": "Claude Code", "tokens": 2_180_000_000, "cost_usd": 2480.20, "sessions": 312, "active_days": 164, "first_day": "2026-03-04", "last_day": "2026-12-20"},
            {"name": "Codex CLI", "tokens": 1_240_000_000, "cost_usd": 1420.10, "sessions": 218, "active_days": 128, "first_day": "2026-01-12", "last_day": "2026-11-28"},
            {"name": "Cursor", "tokens": 780_000_000, "cost_usd": 980.40, "sessions": 194, "active_days": 142, "first_day": "2026-01-15", "last_day": "2026-12-18"},
            {"name": "Antigravity / Orca", "tokens": 490_000_000, "cost_usd": 620.80, "sessions": 116, "active_days": 62, "first_day": "2026-09-14", "last_day": "2026-12-20"},
            {"name": "OpenCode", "tokens": 92_000_000, "cost_usd": 115.00, "sessions": 64, "active_days": 38, "first_day": "2026-04-22", "last_day": "2026-10-30"},
            {"name": "Ollama (Local)", "tokens": 38_000_000, "cost_usd": 24.00, "sessions": 42, "active_days": 29, "first_day": "2026-02-08", "last_day": "2026-12-05"},
        ],
        "models": [
            {"name": "claude-opus-4-6", "provider": "Anthropic", "tokens": 1_690_000_000, "turns": 8920, "share_pct": 35.1},
            {"name": "gpt-5.2-codex", "provider": "OpenAI", "tokens": 1_060_000_000, "turns": 6240, "share_pct": 22.0},
            {"name": "claude-sonnet-4-5", "provider": "Anthropic", "tokens": 820_000_000, "turns": 4810, "share_pct": 17.0},
            {"name": "gemini-2.5-pro", "provider": "Google", "tokens": 640_000_000, "turns": 3120, "share_pct": 13.3},
            {"name": "deepseek-r1", "provider": "DeepSeek", "tokens": 380_000_000, "turns": 2140, "share_pct": 7.9},
            {"name": "qwen3-coder-32b", "provider": "Qwen (Local)", "tokens": 230_000_000, "turns": 1250, "share_pct": 4.7},
        ],
        "model_mix": {
            "total_unique_models": 16,
            "heavy_pct": 81.4,
            "fast_pct": 18.6,
        },
        "co_evolution": {
            "tools_leverage_gain": 4.6,
            "tokens_leverage_gain": 5.6,
            "total_bg_agents": 218,
            "months": [
                {"month": "2026-02", "prompts": 412, "med_chars": 54, "avg_chars": 78.2, "tools_per_prompt": 3.2, "tokens_per_prompt": 410_000, "bg_agents": 0},
                {"month": "2026-04", "prompts": 486, "med_chars": 46, "avg_chars": 64.5, "tools_per_prompt": 4.8, "tokens_per_prompt": 680_000, "bg_agents": 4},
                {"month": "2026-06", "prompts": 530, "med_chars": 38, "avg_chars": 52.1, "tools_per_prompt": 6.5, "tokens_per_prompt": 940_000, "bg_agents": 18},
                {"month": "2026-08", "prompts": 590, "med_chars": 31, "avg_chars": 44.8, "tools_per_prompt": 8.9, "tokens_per_prompt": 1_320_000, "bg_agents": 42},
                {"month": "2026-10", "prompts": 640, "med_chars": 34, "avg_chars": 49.0, "tools_per_prompt": 11.4, "tokens_per_prompt": 1_760_000, "bg_agents": 66},
                {"month": "2026-12", "prompts": 615, "med_chars": 42, "avg_chars": 58.6, "tools_per_prompt": 14.6, "tokens_per_prompt": 2_280_000, "bg_agents": 88},
            ],
            "stages": [
                {
                    "stage": "第一阶段 · 手把手带教",
                    "month": "2026-02",
                    "tools_per_prompt": 3.2,
                    "tokens_per_prompt": 410_000,
                    "samples": [
                        {"text": "帮我看下 docker-compose 启动 postgres 时端口冲突怎么排查"},
                        {"text": "这个 FastAPI 路由为什么返回 422？先别改代码，先解释原因"},
                    ],
                },
                {
                    "stage": "第二阶段 · 短指令高杠杆",
                    "month": "2026-07",
                    "tools_per_prompt": 7.4,
                    "tokens_per_prompt": 1_120_000,
                    "samples": [
                        {"text": "把单测补齐，覆盖分页边界，跑通后直接提交"},
                    ],
                },
                {
                    "stage": "第三阶段 · 异步多 Agent 调度",
                    "month": "2026-12",
                    "tools_per_prompt": 14.6,
                    "tokens_per_prompt": 2_280_000,
                    "samples": [
                        {"text": "拆成前端组件、API 层和集成测试三个并行子任务，验证通过后出 PR 总结"},
                        {"text": "重构缓存层，支持 Redis 降级到本地 LRU，自己跑基准测试对比延迟"},
                    ],
                },
            ],
        },
        "autonomy": {
            "total_runs": 1740,
            "early_avg_tools": 4.2,
            "late_avg_tools": 14.6,
            "runs_20plus": 146,
            "max_run": {
                "tools": 284,
                "steps": 284,
                "date": "2026-11-08",
                "harness": "Claude Code",
                "model": "claude-opus-4-6",
                "duration_min": 52,
            },
        },
        "sycophancy": {
            "total": 184,
            "top_provider": "Anthropic (Claude)",
            "top_provider_count": 78,
            "top_model": "claude-sonnet-4-5",
            "top_model_count": 51,
            "by_provider": [
                {"name": "Anthropic (Claude)", "count": 78},
                {"name": "OpenAI (Codex/GPT)", "count": 64},
                {"name": "Google (Gemini)", "count": 42},
            ],
            "by_phrase": [
                {"phrase": "你说得对 / 完全正确", "count": 112},
                {"phrase": "抱歉 / 不好意思", "count": 59},
                {"phrase": "确实是我疏漏 / 搞错了", "count": 13},
            ],
        },
        "friction": {
            "debug_loop_count": 12,
            "max_debug_loop": {"turns": 7, "date": "2026-08-19", "harness": "Codex CLI"},
            "rage_quit_count": 6,
            "top_rage_quit": {"gap_hours": 14.5, "datetime": "2026-10-04 23:18", "harness": "Cursor"},
        },
        "crew_assembly": {
            "three_plus_days": 58,
            "first_full_day": "2026-09-18",
            "members": [
                {"name": "Claude Code", "active_days": 164, "turns": 10240, "tokens": 2_180_000_000, "first_day": "2026-03-04", "co_day_turns": 142, "top_model": "claude-opus-4-6", "peak_window": "15:00-18:00"},
                {"name": "Codex CLI", "active_days": 128, "turns": 7180, "tokens": 1_240_000_000, "first_day": "2026-01-12", "co_day_turns": 96, "top_model": "gpt-5.2-codex", "peak_window": "10:00-13:00"},
                {"name": "Cursor", "active_days": 142, "turns": 5320, "tokens": 780_000_000, "first_day": "2026-01-15", "co_day_turns": 68, "top_model": "claude-sonnet-4-5", "peak_window": "20:00-23:00"},
                {"name": "Antigravity / Orca", "active_days": 62, "turns": 2480, "tokens": 490_000_000, "first_day": "2026-09-14", "co_day_turns": 84, "top_model": "gemini-2.5-pro", "peak_window": "21:00-01:00"},
            ],
        },
        "model_hopping": {
            "max_models_in_day": 7,
            "date": "2026-11-18",
            "models": [
                "claude-opus-4-6",
                "claude-sonnet-4-5",
                "gpt-5.2-codex",
                "o3-mini",
                "gemini-2.5-pro",
                "deepseek-r1",
                "qwen3-coder-32b",
            ],
            "days_3plus_models": 44,
        },
        "provider_dramas": [
            {
                "provider": "OpenAI (Codex/GPT)",
                "tag": "断联与破镜重圆",
                "badge": "失联 28 天后回归",
                "substitute": "DeepSeek",
                "story": "5月14日之后，OpenAI 从你的终端里人间蒸发了整整 28 天——疑似额度撞墙或订阅忘续。空窗期你转身和 DeepSeek 并肩作战 96 轮，直到 6月11日 破镜重圆，回归首周就一口气干了 88.4M Tokens。",
            },
            {
                "provider": "Anthropic (Claude)",
                "tag": "主力崛起",
                "badge": "下半年占 52.1%",
                "substitute": "",
                "story": "年初只是偶尔客串，下半年直接反客为主——靠极高的 Prompt Cache 复用和长程工具链能力，在 9–12 月独揽超过一半的工程算力，成了你最稳的主力搭档。",
            },
            {
                "provider": "Google (Gemini)",
                "tag": "年底黑马",
                "badge": "62 天冲进前四",
                "substitute": "",
                "story": "9月中旬接入多端协同编排后一路狂飙，专攻超长上下文文档检索与前端视觉原型，短短两个多月冲上年度第四大算力来源。",
            },
        ],
        "energy_footprint": {
            "kwh": 168.4,
            "macbook_charges": 2406,
            "ev_charges": 2.8,
            "water_bottles_500ml": 606,
        },
        "efficiency": {"cache_grade": "S+"},
        "heatmap": {
            "active_days": active_days,
            "longest_streak": 118,
            "streak_start": "2026-08-25",
            "streak_end": "2026-12-20",
            "peak_day": {"date": "2026-11-19", "tokens": 468_200_000, "sessions": 29, "turns": 1420, "top_project": "nebula-api"},
            "days": days,
        },
        "circadian": {
            "peak_hour": 16,
            "night_pct": 18.4,
            "weekend_pct": 21.6,
            "hourly_tokens": [
                95, 58, 28, 12, 6, 4, 8, 22, 68, 145, 240, 290,
                210, 260, 320, 385, 420, 390, 295, 265, 310, 340, 280, 175,
            ],
            "latest_midnight": {
                "date_only": "2026-11-22",
                "time_only": "03:42",
                "model": "claude-opus-4-6",
                "harness": "Claude Code",
                "project": "nebula-api",
            },
        },
        "terminal_stack": {
            "top_commands": [
                {"cmd": "git", "count": 1890},
                {"cmd": "python", "count": 1420},
                {"cmd": "npm", "count": 980},
                {"cmd": "docker", "count": 740},
                {"cmd": "rg", "count": 690},
                {"cmd": "pytest", "count": 520},
                {"cmd": "kubectl", "count": 310},
            ],
            "total_shell_cmds": 8460,
            "top_extensions": [
                {"ext": ".ts", "count": 512},
                {"ext": ".py", "count": 448},
                {"ext": ".tsx", "count": 326},
                {"ext": ".md", "count": 240},
                {"ext": ".go", "count": 165},
                {"ext": ".sql", "count": 94},
                {"ext": ".yaml", "count": 72},
            ],
            "total_file_edits": 1857,
            "keystrokes_saved_k": 98420.0,
        },
        "toolbelt": {"total_calls": 42180, "agentic_index": 9.8},
        "projects": [
            {"name": "nebula-api", "tokens": 1_840_000_000, "share_pct": 38.2},
            {"name": "aurora-web", "tokens": 1_260_000_000, "share_pct": 26.1},
            {"name": "pulse-worker", "tokens": 920_000_000, "share_pct": 19.1},
            {"name": "docs-site", "tokens": 410_000_000, "share_pct": 8.5},
        ],
        "epics": {
            "peak_concurrency_day": {"date": "2026-11-19", "sessions": 29},
            "top_by_tokens": [
                {"date": "2026-11-19", "tokens": 312_000_000, "turns": 2480, "cost_usd": 428.5, "project": "nebula-api", "harness": "Claude Code", "top_model": "claude-opus-4-6"}
            ],
            "top_by_turns": [],
        },
        "persona": {
            "title": "多核编排指挥官",
            "en": "Multi-Harness Orchestrator",
            "sub_tags": ["缓存炼金大师", "长程放手派", "跨模型换乘王"],
            "tagline": "不再逐行代写代码，而是同时调度多套 AI 编队并行交付的系统架构师。",
            "radar": [
                {"label": "吞吐", "value": 94},
                {"label": "深夜", "value": 74},
                {"label": "编排", "value": 96},
                {"label": "缓存", "value": 96},
                {"label": "广度", "value": 90},
            ],
        },
        "rpg_stats": {
            "rarity": "UR",
            "power_level": 12640,
            "attrs": [
                {"code": "DELEGATION", "label": "甩手掌柜", "val": 96},
                {"code": "CACHE-FU", "label": "缓存功力", "val": 96},
                {"code": "CHAOS", "label": "多开混乱", "val": 92},
                {"code": "DEBUGGING", "label": "排错执念", "val": 91},
                {"code": "NOCTURNAL", "label": "深夜战力", "val": 74},
            ],
        },
    }

    out = Path(__file__).resolve().parent / "demo-2026.json"
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Generated 100% synthetic demo JSON -> {out} ({active_days} active days)")


if __name__ == "__main__":
    main()
