#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""识图 —— 用 DeepSeek 视觉模型看图（路径或 URL）"""
import argparse
import base64
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

DEFAULT_ASK = "请用中文详细描述这张图片的内容；如果有文字或表格，请转写出来。"
MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
        ".webp": "image/webp", ".gif": "image/gif", ".bmp": "image/bmp"}


def read_key():
    k = os.environ.get("DEEPSEEK_API_KEY")
    if k:
        return k
    p = Path.home() / ".codex" / "config.toml"
    if p.exists():
        m = re.search(r'experimental_bearer_token\s*=\s*"([^"]+)"', p.read_text(encoding="utf-8"))
        if m:
            return m.group(1)
    return None


def to_url(arg):
    if arg.startswith("http://") or arg.startswith("https://"):
        return arg
    p = Path(arg)
    if not p.exists():
        raise SystemExit("找不到图片: " + arg)
    mime = MIME.get(p.suffix.lower(), "image/png")
    return "data:%s;base64,%s" % (mime, base64.b64encode(p.read_bytes()).decode())


def main():
    ap = argparse.ArgumentParser(description="识图（DeepSeek 视觉模型）")
    ap.add_argument("images", nargs="+", help="图片路径或 URL")
    ap.add_argument("--ask", default=DEFAULT_ASK, help="问题")
    ap.add_argument("--model", default="deepseek-flash")
    ap.add_argument("--max-tokens", type=int, default=2000)
    args = ap.parse_args()

    key = read_key()
    if not key:
        print("未找到 DeepSeek API key（DEEPSEEK_API_KEY 或 ~/.codex/config.toml）", file=sys.stderr)
        return 1

    content = [{"type": "text", "text": args.ask}]
    for img in args.images:
        content.append({"type": "image_url", "image_url": {"url": to_url(img)}})

    body = {
        "model": args.model,
        "messages": [{"role": "user", "content": content}],
        "max_tokens": args.max_tokens,
    }
    req = urllib.request.Request(
        "https://api.deepseek.com/chat/completions",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": "Bearer " + key},
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            j = json.loads(r.read().decode("utf-8"))
        print(j["choices"][0]["message"]["content"])
        return 0
    except Exception as e:
        print("识图失败:", e, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

