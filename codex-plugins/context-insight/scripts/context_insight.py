#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""上下文洞察 —— 分析本机 Codex 会话日志（~/.codex/sessions/**/*.jsonl）"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

SESSIONS = Path.home() / ".codex" / "sessions"
PATH_RE = re.compile(r"[A-Za-z]:[\\/][^\s\"'\x60,;)\]}>]+")


def find_sessions(limit):
    files = sorted(SESSIONS.glob("**/*.jsonl"), key=lambda p: p.stat().st_mtime, reverse=True)
    return files[:limit]


def human(n):
    try:
        return f"{int(n):,}"
    except Exception:
        return str(n)


def analyze(path):
    token_info = {}
    models = Counter()
    tools = Counter()
    roles = Counter()
    paths = Counter()
    turns = 0
    first_ts = None
    last_ts = None

    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                j = json.loads(line)
            except Exception:
                continue
            ts = j.get("timestamp")
            if ts:
                first_ts = first_ts or ts
                last_ts = ts
            t = j.get("type")
            p = j.get("payload") or {}
            if t == "event_msg":
                pt = p.get("type")
                if pt == "token_count":
                    token_info = p.get("info") or {}
                elif pt == "task_started":
                    turns += 1
            elif t == "token_usage_record":
                m = p.get("model")
                if m:
                    models[m] += 1
            elif t == "turn_context":
                m = p.get("model")
                if m:
                    models[m] += 1
            elif t == "response_item":
                pt = p.get("type")
                if pt in ("function_call", "custom_tool_call"):
                    nm = p.get("name") or "?"
                    tools[nm] += 1
                    blob = (p.get("arguments") or "") + " " + (p.get("input") or "")
                    for mm in PATH_RE.findall(blob):
                        paths[mm.rstrip(".,;)")] += 1
                elif pt == "message":
                    roles[p.get("role", "?")] += 1

    total = token_info.get("total_token_usage") or {}
    last = token_info.get("last_token_usage") or {}
    ctx_win = token_info.get("model_context_window") or 0

    return {
        "file": str(path),
        "first_ts": first_ts,
        "last_ts": last_ts,
        "models": models.most_common(3),
        "turns": turns,
        "roles": dict(roles),
        "tool_calls": sum(tools.values()),
        "tools_top": tools.most_common(10),
        "paths_top": paths.most_common(12),
        "total_token_usage": total,
        "last_token_usage": last,
        "model_context_window": ctx_win,
    }


def render(a):
    out = []
    out.append("上下文洞察 · " + Path(a["file"]).name)
    out.append("时间: %s -> %s" % (a.get("first_ts") or "?", a.get("last_ts") or "?"))
    if a.get("models"):
        out.append("模型: " + ", ".join("%s (%d)" % (m, c) for m, c in a["models"]))
    t = a.get("total_token_usage") or {}
    if t:
        inp = t.get("input_tokens", 0)
        cached = t.get("cached_input_tokens", 0)
        out2 = t.get("output_tokens", 0)
        rsn = t.get("reasoning_output_tokens", 0)
        hit = (100.0 * cached / inp) if inp else 0
        out.append("Token 总量: %s" % human(t.get("total_tokens", 0)))
        out.append("  input %s | cached %s (%.1f%%) | output %s | reasoning %s"
                   % (human(inp), human(cached), hit, human(out2), human(rsn)))
    last = a.get("last_token_usage") or {}
    win = a.get("model_context_window") or 0
    if last and win:
        li = last.get("input_tokens", 0)
        out.append("当前上下文: %s / %s (%.1f%%)" % (human(li), human(win), 100.0 * li / win))
    out.append("轮次: %d | 消息: user %d / assistant %d | 工具调用: %d"
               % (a.get("turns", 0), a.get("roles", {}).get("user", 0),
                  a.get("roles", {}).get("assistant", 0), a.get("tool_calls", 0)))
    if a.get("tools_top"):
        out.append("工具 Top: " + ", ".join("%s x%d" % (n, c) for n, c in a["tools_top"][:8]))
    if a.get("paths_top"):
        out.append("文件足迹 Top:")
        for pth, c in a["paths_top"][:8]:
            out.append("  %dx %s" % (c, pth))
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Codex 上下文洞察")
    ap.add_argument("--limit", type=int, default=1, help="看最近 N 个会话（默认 1）")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    args = ap.parse_args()

    files = find_sessions(max(1, args.limit))
    if not files:
        print("没有找到会话日志:", SESSIONS)
        return 1
    results = [analyze(f) for f in files]
    if args.json:
        print(json.dumps(results if args.limit > 1 else results[0], ensure_ascii=False, indent=2))
        return 0
    for a in results:
        print(render(a))
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())

