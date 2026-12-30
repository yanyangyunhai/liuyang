#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""目标模式 v1.1.1 —— 对标 Codex /goal 的目标契约 + 任务拆解 + 检查点推进（默认文件 .codex-goal.json）"""
import argparse
import json
import shutil
from datetime import datetime
from pathlib import Path

VERSION = "1.1.1"
GOAL_FILE = ".codex-goal.json"
CLEARED_FILE = ".codex-goal.cleared.json"
STATUS_CN = {"active": "执行中", "paused": "已暂停", "complete": "已完成", "cleared": "已清除"}
TASK_CN = {"todo": "待办", "doing": "进行中", "done": "已完成"}
MAX_OBJECTIVE = 4000
DEFAULT_STEPS = ["读取依据与核对验收条件", "按检查点执行实际改动", "跑验收命令逐层核对", "复盘并导出进度报告"]


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def goal_path(args):
    root = Path(args.workspace) if getattr(args, "workspace", None) else Path.cwd()
    return root / GOAL_FILE


def load(path):
    if not path.exists():
        raise SystemExit("未找到目标契约文件：" + str(path) + "；先用 set 设定目标")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise SystemExit("目标契约文件解析失败：" + str(exc))


def save(path, data):
    data["updated_at"] = now()
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def append_log(data, action, detail=""):
    data.setdefault("log", []).append({"ts": now(), "action": action, "detail": detail})
    data["log"] = data["log"][-100:]


def next_task_id(tasks):
    ids = {t["id"] for t in tasks}
    i = 1
    while str(i) in ids:
        i += 1
    return str(i)


def cmd_set(args):
    objective = args.objective.strip()
    if not objective:
        raise SystemExit("目标不能为空")
    if len(objective) > MAX_OBJECTIVE:
        raise SystemExit("目标超过 %d 字符；请写入文件后用 --reference 指向" % MAX_OBJECTIVE)
    verify = (args.verify or "").strip()
    if not verify:
        raise SystemExit("必须提供 --verify（可验证结束条件）；无验收标准不得启动目标")
    path = goal_path(args)
    data = {
        "version": VERSION,
        "objective": objective,
        "verification": verify,
        "constraints": list(args.constraint or []),
        "references": list(args.reference or []),
        "budget": args.budget,
        "status": "active",
        "tasks": [],
        "checkpoints": [],
        "log": [],
        "created_at": now(),
        "updated_at": now(),
    }
    append_log(data, "set", "设定目标与验收条件")
    save(path, data)
    print("目标已启动：" + str(path))
    print(status_text(data))
    if args.plan:
        cmd_plan(args)


def tasks_text(tasks):
    if not tasks:
        return "任务：未拆解（可用 plan 生成）"
    done = sum(1 for t in tasks if t["status"] == "done")
    lines = ["任务：%d/%d 完成" % (done, len(tasks))]
    for t in tasks:
        lines.append("  [%s] %s %s" % (TASK_CN.get(t["status"], t["status"]), t["id"], t["text"]))
    return "\n".join(lines)


def status_text(data):
    lines = [
        "状态：%s" % STATUS_CN.get(data.get("status"), data.get("status")),
        "目标：%s" % data.get("objective", ""),
        "验收：%s" % data.get("verification", ""),
    ]
    if data.get("constraints"):
        lines.append("约束：" + "；".join(data["constraints"]))
    if data.get("references"):
        lines.append("依据：" + "；".join(data["references"]))
    if data.get("budget"):
        lines.append("检查点预算：%s" % data["budget"])
    lines.append(tasks_text(data.get("tasks", [])))
    cps = data.get("checkpoints", [])
    lines.append("检查点：%d 个" % len(cps))
    for cp in cps[-5:]:
        line = "  - [%s] %s" % (cp["ts"], cp["note"])
        if cp.get("evidence"):
            line += "｜证据：" + cp["evidence"]
        lines.append(line)
    return "\n".join(lines)


def cmd_status(args):
    data = load(goal_path(args))
    print(status_text(data))


def cmd_plan(args):
    """把目标拆成可执行任务；未给步骤时用默认四阶段"""
    path = goal_path(args)
    data = load(path)
    if data.get("status") != "active":
        raise SystemExit("只有「执行中」的目标可以拆解任务；先 resume")
    steps = list(getattr(args, "steps", None) or []) or list(DEFAULT_STEPS)
    if not steps:
        raise SystemExit("任务步骤不能为空")
    tasks = data.setdefault("tasks", [])
    if getattr(args, "reset", False):
        tasks.clear()
    for step in steps:
        step = step.strip()
        if step:
            tasks.append({"id": next_task_id(tasks), "text": step, "status": "todo"})
    append_log(data, "plan", "拆解 %d 项任务" % len(steps))
    save(path, data)
    print(tasks_text(tasks))


def cmd_next(args):
    data = load(goal_path(args))
    tasks = data.get("tasks", [])
    pending = [t for t in tasks if t["status"] in ("todo", "doing")]
    if data.get("status") != "active":
        print("目标状态：%s；无需执行下一步" % STATUS_CN.get(data.get("status")))
        return
    if not pending:
        if tasks:
            print("任务全部完成；请跑验收命令核对「%s」，凭证据 complete" % data.get("verification", ""))
        else:
            print("尚未拆解任务；先执行 plan，然后按顺序推进")
        return
    t = pending[0]
    print("下一步：[%s] %s" % (t["id"], t["text"]))
    print("验收标准：%s" % data.get("verification", ""))
    if data.get("references"):
        print("依据：" + "；".join(data["references"]))


def cmd_checkpoint(args):
    path = goal_path(args)
    data = load(path)
    if data.get("status") != "active":
        raise SystemExit("当前目标状态为「%s」，不可记录检查点；先 resume" % STATUS_CN.get(data.get("status")))
    entry = {"ts": now(), "note": args.note.strip(), "evidence": (args.evidence or "").strip()}
    if args.task:
        target = next((t for t in data.get("tasks", []) if t["id"] == args.task), None)
        if target is None:
            raise SystemExit("找不到任务编号：" + args.task)
        if target["status"] == "done":
            raise SystemExit("任务 %s 已是完成状态" % args.task)
        target["status"] = "done"
        entry["task"] = args.task
    data.setdefault("checkpoints", []).append(entry)
    append_log(data, "checkpoint", args.note.strip())
    save(path, data)
    print("检查点已记录（第 %d 个）" % len(data["checkpoints"]))
    if args.task:
        print("任务 %s 已完成" % args.task)


def cmd_pause(args):
    path = goal_path(args)
    data = load(path)
    if data.get("status") != "active":
        raise SystemExit("只有「执行中」的目标可以暂停")
    data["status"] = "paused"
    append_log(data, "pause", args.reason or "")
    save(path, data)
    print("目标已暂停：" + data["objective"])


def cmd_resume(args):
    path = goal_path(args)
    data = load(path)
    if data.get("status") != "paused":
        raise SystemExit("只有「已暂停」的目标可以继续")
    data["status"] = "active"
    append_log(data, "resume", "")
    save(path, data)
    print("目标已恢复：" + data["objective"])


def cmd_complete(args):
    path = goal_path(args)
    data = load(path)
    evidence = (args.evidence or "").strip()
    if not evidence:
        raise SystemExit("必须提供 --evidence（实测证据）；无证据不得标记完成")
    pending = [t["id"] for t in data.get("tasks", []) if t["status"] != "done"]
    if pending and not args.force:
        raise SystemExit("仍有未完成任务 %s；先完成或改用 --force 并说明原因" % "、".join(pending))
    data["status"] = "complete"
    data["completion_evidence"] = evidence
    append_log(data, "complete", evidence)
    save(path, data)
    print("目标已完成，验收证据：" + evidence)


def cmd_edit(args):
    path = goal_path(args)
    data = load(path)
    if args.objective is not None:
        data["objective"] = args.objective.strip()
    if args.verify is not None:
        if not args.verify.strip():
            raise SystemExit("验收条件不能为空")
        data["verification"] = args.verify.strip()
    if args.constraint:
        data["constraints"] = list(args.constraint)
    if args.budget is not None:
        data["budget"] = args.budget
    append_log(data, "edit", "修订目标契约")
    save(path, data)
    print(status_text(data))


def cmd_clear(args):
    path = goal_path(args)
    data = load(path)
    msg = "目标已完成并归档，清除活动契约" if data.get("status") == "complete" else "清除未完成目标（保留归档留痕）"
    archived = path.parent / CLEARED_FILE
    shutil.copy2(path, archived)
    path.unlink()
    print(msg + "；归档：" + str(archived))


def cmd_export_md(args):
    data = load(goal_path(args))
    out = Path(args.output) if args.output else goal_path(args).parent / "目标进度.md"
    lines = [
        "# 目标进度报告",
        "",
        "- 状态：%s" % STATUS_CN.get(data.get("status"), data.get("status")),
        "- 目标：%s" % data.get("objective", ""),
        "- 验收：%s" % data.get("verification", ""),
        "- 创建：%s" % data.get("created_at", ""),
        "- 更新：%s" % data.get("updated_at", ""),
    ]
    if data.get("constraints"):
        lines.append("- 约束：" + "；".join(data["constraints"]))
    if data.get("completion_evidence"):
        lines.append("- 完成证据：" + data["completion_evidence"])
    lines += ["", "## 任务清单", ""]
    tasks = data.get("tasks", [])
    if tasks:
        for t in tasks:
            lines.append("- [%s] %s %s" % (TASK_CN.get(t["status"], t["status"]), t["id"], t["text"]))
    else:
        lines.append("暂无任务")
    lines += ["", "## 检查点", ""]
    for i, cp in enumerate(data.get("checkpoints", []), 1):
        suffix = "（任务 %s）" % cp["task"] if cp.get("task") else ""
        evidence = "（证据：" + cp["evidence"] + "）" if cp.get("evidence") else ""
        lines.append("%d. [%s] %s%s%s" % (i, cp["ts"], cp["note"], suffix, evidence))
    if not data.get("checkpoints"):
        lines.append("暂无检查点")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("已导出：" + str(out))


def build_parser():
    parser = argparse.ArgumentParser(description="目标模式：目标契约 + 任务拆解 + 检查点推进")
    parser.add_argument("--workspace", help="目标契约所在目录，默认当前目录")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("set", help="启动目标（须带可验证结束条件）")
    p.add_argument("objective", help="目标描述，不超过 4000 字")
    p.add_argument("--verify", required=True, help="可验证结束条件（命令/测试/产物标准）")
    p.add_argument("--constraint", action="append", help="约束条件，可多次指定")
    p.add_argument("--reference", action="append", help="先读的文件/文档/日志，可多次指定")
    p.add_argument("--budget", type=int, help="检查点预算上限")
    p.add_argument("--plan", action="store_true", help="启动后按默认四阶段拆解任务")
    p.set_defaults(func=cmd_set)

    sub.add_parser("status", help="查看当前目标、任务与进度").set_defaults(func=cmd_status)

    p = sub.add_parser("plan", help="把目标拆成可执行任务")
    p.add_argument("steps", nargs="*", help="任务步骤；不填则按默认四阶段生成")
    p.add_argument("--reset", action="store_true", help="先清空旧任务再拆解")
    p.set_defaults(func=cmd_plan)

    sub.add_parser("next", help="给出下一个待办任务与验收标准").set_defaults(func=cmd_next)

    p = sub.add_parser("checkpoint", help="记录检查点与证据，并可同时完成任务")
    p.add_argument("note", help="本检查点完成了什么")
    p.add_argument("--task", help="同时标记完成的任务编号，如 1")
    p.add_argument("--evidence", help="实测证据（命令输出/文件路径/测试结果）")
    p.set_defaults(func=cmd_checkpoint)

    p = sub.add_parser("pause", help="暂停目标")
    p.add_argument("--reason", help="暂停原因")
    p.set_defaults(func=cmd_pause)

    sub.add_parser("resume", help="恢复目标").set_defaults(func=cmd_resume)

    p = sub.add_parser("complete", help="凭实测证据标记完成（未完成任务须 --force）")
    p.add_argument("--evidence", required=True, help="验收证据，必填")
    p.add_argument("--force", action="store_true", help="有未完成任务时强制完成")
    p.set_defaults(func=cmd_complete)

    p = sub.add_parser("edit", help="修订目标契约")
    p.add_argument("--objective")
    p.add_argument("--verify")
    p.add_argument("--constraint", action="append")
    p.add_argument("--budget", type=int)
    p.set_defaults(func=cmd_edit)

    sub.add_parser("clear", help="清除活动目标并归档留痕").set_defaults(func=cmd_clear)

    p = sub.add_parser("export-md", help="导出目标进度报告")
    p.add_argument("--output", help="输出路径，默认当前目录 目标进度.md")
    p.set_defaults(func=cmd_export_md)
    return parser


def main():
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
