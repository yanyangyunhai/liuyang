#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""每日情报日报 —— 抓 RSS -> 写 Obsidian 日报笔记

用法:
    python daily_intel.py [--no-ai]
"""
import json, os, re, sys, gzip, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from pathlib import Path

BASE = Path(__file__).resolve().parent
CFG = json.loads((BASE / "config.json").read_text(encoding="utf-8"))
LOG = BASE / "last_run.log"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")


def log(msg):
    line = "[" + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "] " + msg
    print(line)
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass


def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml, */*",
    })
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read()
        if r.headers.get("Content-Encoding", "").lower() == "gzip":
            data = gzip.decompress(data)
        return data


def strip_html(s):
    if not s:
        return ""
    s = re.sub(r"<[^>]+>", " ", s)
    s = unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def lname(tag):
    return tag.split("}")[-1].lower()


def sanitize_xml(data):
    try:
        data = re.sub(rb"[\x00-\x08\x0b\x0c\x0e-\x1f]", b"", data)
        s = data.decode("utf-8", "replace")
        s = re.sub(r"^\s*<\?xml[^>]*\?>", "", s)
        s = re.sub(r"&(?!(?:amp|lt|gt|quot|apos|#\d+|#x[0-9a-fA-F]+);)", "&amp;", s)
        return s
    except Exception:
        return data


def child_text(el, names):
    for c in el:
        if lname(c.tag) in names:
            t = "".join(c.itertext()).strip()
            if t:
                return t
    return ""


def parse_date(s):
    s = (s or "").strip()
    if not s:
        return None
    try:
        dt = parsedate_to_datetime(s)
        if dt and dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt
    except Exception:
        pass
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt
    except Exception:
        return None


def parse_feed(data, source):
    items = []
    try:
        root = ET.fromstring(sanitize_xml(data))
    except Exception as e:
        log("XML解析失败 " + source + ": " + str(e))
        return items

    if lname(root.tag) == "feed":
        for e in root:
            if lname(e.tag) != "entry":
                continue
            link = ""
            for c in e:
                if lname(c.tag) == "link" and c.attrib.get("href"):
                    link = c.attrib["href"]
                    break
            title = strip_html(child_text(e, {"title"}))
            date = parse_date(child_text(e, {"published", "updated", "issued"}))
            summ = strip_html(child_text(e, {"summary", "content"}))[:300]
            if title:
                items.append({"title": title, "link": link, "date": date,
                              "summary": summ, "source": source})
    else:
        for e in root.iter():
            if lname(e.tag) != "item":
                continue
            title = strip_html(child_text(e, {"title"}))
            link = child_text(e, {"link"}) or child_text(e, {"guid"})
            date = parse_date(child_text(e, {"pubdate", "published", "date", "updated"}))
            summ = strip_html(child_text(e, {"description", "summary", "content"}))[:300]
            if title:
                items.append({"title": title, "link": link, "date": date,
                              "summary": summ, "source": source})
    return items


def norm_link(link):
    if not link:
        return ""
    link = link.split("#")[0]
    link = re.sub(r"[?&]utm_[^&=]+=[^&]*", "", link)
    return link.rstrip("?&")


def read_key():
    k = os.environ.get("DEEPSEEK_API_KEY")
    if k:
        return k
    p = Path.home() / ".codex" / "config.toml"
    if p.exists():
        m = re.search(r'experimental_bearer_token\s*=\s*"([^"]+)"',
                      p.read_text(encoding="utf-8"))
        if m:
            return m.group(1)
    return None


def ai_summary(items, cfg):
    key = read_key()
    if not key:
        log("未找到 DeepSeek key，跳过 AI 摘要")
        return ""
    lines = ["- " + it["title"] + "（" + it["source"] + "）" for it in items[:40]]
    prompt = "\n".join(lines)
    body = {
        "model": cfg.get("model", "deepseek-flash"),
        "messages": [
            {"role": "system",
             "content": "你是能源化工行业的情报分析师。请用简体中文输出 3-5 条要点，每条以 '- ' 开头，每条不超过 70 字。优先提取与 LNG、天然气、氦气、化工、安全生产、节能技改相关的内容；没有相关内容就概括当天科技/财经要点。不要编造，不要输出其它文字。"},
            {"role": "user", "content": prompt[:6000]},
        ],
        "temperature": 0.3,
        "max_tokens": 500,
    }
    url = cfg.get("api_base", "https://api.deepseek.com").rstrip("/") + "/chat/completions"
    req = urllib.request.Request(url, data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": "Bearer " + key})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            j = json.loads(r.read().decode("utf-8"))
        return j["choices"][0]["message"]["content"].strip()
    except Exception as e:
        log("AI 摘要失败: " + str(e))
        return ""


def main():
    no_ai = "--no-ai" in sys.argv
    now = datetime.now(timezone.utc)
    window_h = float(CFG.get("window_hours", 36))
    cutoff = now - timedelta(hours=window_h)

    all_items = []
    for f in CFG.get("feeds", []):
        try:
            its = parse_feed(fetch(f["url"]), f["name"])
            log("feed " + f["name"] + ": " + str(len(its)))
            all_items += its
        except Exception as e:
            log("feed FAIL " + f["name"] + ": " + str(e))

    seen = set()
    picked = []
    for it in all_items:
        d = it.get("date")
        if d is None or d < cutoff:
            continue
        nl = norm_link(it.get("link", "")) or it["title"]
        if nl in seen:
            continue
        seen.add(nl)
        it["_key"] = nl
        picked.append(it)

    picked.sort(key=lambda x: x.get("date") or now, reverse=True)
    picked = picked[: int(CFG.get("max_items", 80))]

    kws = CFG.get("keywords", [])
    def hits(it):
        t = (it["title"] + " " + it.get("summary", "")).lower()
        return [k for k in kws if k.lower() in t]

    hit_items = [it for it in picked if hits(it)]
    other_items = [it for it in picked if not hits(it)]

    bullets = ""
    if not no_ai and CFG.get("use_ai", True) and picked:
        bullets = ai_summary(picked, CFG)

    day = datetime.now().strftime("%Y-%m-%d")
    t = datetime.now()
    tag_hit = len(hit_items)
    summary_line = ("自动采集 " + str(len(picked)) + " 条情报（" + str(len(CFG.get("feeds", []))) +
                    " 个信源），关键词命中 " + str(tag_hit) + " 条。").replace('"', "'")

    def fmt_dt(d):
        if not d:
            return ""
        return d.astimezone().strftime("%m-%d %H:%M")

    def item_line(it):
        title = it["title"].replace("[", "(").replace("]", ")")
        link = it.get("link") or ""
        s = "- [" + title + "](" + link + ") · " + it["source"] + " · " + fmt_dt(it.get("date"))
        h = hits(it)
        if h:
            s += " · [" + "/".join(h[:3]) + "]"
        return s

    out = []
    out.append("---")
    out.append("tags: [领域/综合, 类型/情报, 状态/待处理, 领域综合]")
    out.append("类型: 情报日报")
    out.append("领域: 领域/综合")
    out.append("状态: 状态/待处理")
    out.append("日期: " + day)
    out.append("来源: 自动采集")
    out.append("条目数: " + str(len(picked)))
    out.append("摘要: \"" + summary_line + "\"")
    out.append("创建: " + day)
    out.append("更新: " + day)
    out.append("---")
    out.append("")
    out.append("# 🗞 情报日报 · " + day)
    out.append("")
    out.append("> 自动采集 " + str(len(picked)) + " 条 · " + str(len(CFG.get("feeds", []))) +
               " 个信源 · 生成于 " + t.strftime("%H:%M"))
    out.append("")
    if bullets:
        out.append("## 🔥 今日要点")
        out.append("")
        out.append(bullets)
        out.append("")
    out.append("## ⭐ 关键词命中（" + str(len(hit_items)) + "）")
    out.append("")
    if hit_items:
        for it in hit_items:
            out.append(item_line(it))
    else:
        out.append("_今日无关键词命中。_")
    out.append("")
    out.append("## 📰 其他情报（" + str(len(other_items)) + "）")
    out.append("")
    if other_items:
        for it in other_items:
            out.append(item_line(it))
    else:
        out.append("_无。_")
    out.append("")
    out.append("---")
    out.append("")
    out.append("← [[🧭 情报中心]] · [[🏠知识管家总览]]")
    out.append("")

    out_dir = Path(CFG["vault"]) / CFG.get("out_dir", "00-收件箱/情报")
    out_dir.mkdir(parents=True, exist_ok=True)
    note = out_dir / (day + ".md")
    note.write_text("\n".join(out), encoding="utf-8")
    log("wrote " + str(note) + " (" + str(len(picked)) + " items)")


if __name__ == "__main__":
    main()

