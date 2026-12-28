#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""任务树 —— Codex 任务树管理（默认文件 .codex-task-tree.json）"""
import argparse
import json
import sys
from pathlib import Path

ICON = {"todo": "[ ]", "doing": "[~]", "done": "[x]"}


def load(path):
    p = Path(path)
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {"title": "任务树", "roots": []}


def save(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def walk(nodes):
    for n in nodes:
        yield n
        yield from walk(n.get("children", []))


def find(data, nid):
    for n in walk(data["roots"]):
        if n["id"] == nid:
            return n
    return None


def next_id(data, parent_id):
    ids = {x["id"] for x in walk(data["roots"])}
    if parent_id is None:
        i = 1
        while str(i) in ids:
            i += 1
        return str(i)
    if find(data, parent_id) is None:
        raise SystemExit("找不到父任务: " + parent_id)
    i = 1
    while ("%s.%d" % (parent_id, i)) in ids:
        i += 1
    return "%s.%d" % (parent_id, i)


def stats(data):
    alln = list(walk(data["roots"]))
    done = sum(1 for n in alln if n.get("status") == "done")
    return done, len(alln)


def render_tree(nodes, depth=0):
    for n in nodes:
        print("  " * depth + "%s [%s] %s" % (ICON.get(n.get("status", "todo"), "[ ]"), n["id"], n["text"]))
        render_tree(n.get("children", []), depth + 1)


def md_tree(nodes, depth=0):
    lines = []
    for n in nodes:
        lines.append("  " * depth + "- %s [%s] %s" % (ICON.get(n.get("status", "todo"), "[ ]"), n["id"], n["text"]))
        lines.extend(md_tree(n.get("children", []), depth + 1))
    return lines


def main():
    ap = argparse.ArgumentParser(description="Codex 任务树")
    ap.add_argument("--file", default=".codex-task-tree.json", help="任务树 JSON 文件")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("init"); p.add_argument("title"); p.add_argument("--force", action="store_true")
    p = sub.add_parser("add"); p.add_argument("text"); p.add_argument("--parent")
    p = sub.add_parser("start"); p.add_argument("id")
    p = sub.add_parser("done"); p.add_argument("id")
    p = sub.add_parser("reopen"); p.add_argument("id")
    p = sub.add_parser("rm"); p.add_argument("id")
    sub.add_parser("list")
    p = sub.add_parser("export-md"); p.add_argument("--out", default="任务树.md")
    sub.add_parser("json")

    args = ap.parse_args()
    data = load(args.file)

    if args.cmd == "init":
        if data["roots"] and not args.force:
            raise SystemExit("任务树已存在（加 --force 覆盖）")
        data = {"title": args.title, "roots": []}
        save(args.file, data)
        print("任务树已创建:", args.title)
        return 0

    if args.cmd == "json":
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0

    if args.cmd == "list":
        alln = list(walk(data["roots"]))
        if not alln:
            print("任务树是空的（先 init + add）")
            return 0
        done, total = stats(data)
        print("# %s  (完成 %d/%d)" % (data.get("title", "任务树"), done, total))
        render_tree(data["roots"])
        return 0

    if args.cmd == "export-md":
        done, total = stats(data)
        lines = ["# 任务树 · %s" % data.get("title", ""), "", "> 完成 %d/%d" % (done, total), ""]
        lines.extend(md_tree(data["roots"]))
        Path(args.out).write_text("\n".join(lines) + "\n", encoding="utf-8")
        print("已导出:", args.out)
        return 0

    if args.cmd == "add":
        parent = None
        if args.parent:
            parent = find(data, args.parent)
            if parent is None:
                raise SystemExit("找不到父任务: " + args.parent)
        nid = next_id(data, args.parent)
        node = {"id": nid, "text": args.text, "status": "todo", "children": []}
        if parent is None:
            data["roots"].append(node)
        else:
            parent.setdefault("children", []).append(node)
        save(args.file, data)
        print("已添加:", nid, args.text)
        return 0

    if args.cmd in ("start", "done", "reopen"):
        n = find(data, args.id)
        if n is None:
            raise SystemExit("找不到任务: " + args.id)
        n["status"] = {"start": "doing", "done": "done", "reopen": "todo"}[args.cmd]
        save(args.file, data)
        print(args.id, "->", n["status"])
        return 0

    if args.cmd == "rm":
        def remove(nodes):
            out = []
            for x in nodes:
                if x["id"] == args.id:
                    continue
                x["children"] = remove(x.get("children", []))
                out.append(x)
            return out
        data["roots"] = remove(data["roots"])
        save(args.file, data)
        print("已删除:", args.id)
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())

