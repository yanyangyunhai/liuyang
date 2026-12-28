---
name: task-tree
description: "任务树：把用户的目标拆成 目标 -> 任务 -> 子任务 的树形结构并跟踪进度。用户说“任务树 / 拆任务 / 任务分解 / 计划 / 子任务 / 进度”时使用。"
---

# 任务树

用 `scripts/task_tree.py` 在当前工作区的 `.codex-task-tree.json` 里维护任务树。

## 用法

```powershell
python scripts/task_tree.py init "提氦项目二期"      # 设定目标
python scripts/task_tree.py add "需求调研"             # 加一级任务
python scripts/task_tree.py add "访谈" --parent 1      # 加子任务
python scripts/task_tree.py start 1                    # 进行中
python scripts/task_tree.py done 1.1                   # 完成
python scripts/task_tree.py list                       # 看树 + 进度
python scripts/task_tree.py export-md                  # 导出 任务树.md
```

## 规则

- 建完/改完都把 `list` 的结果用简洁中文展示给用户
- 任务拆到可执行粒度（一个任务一次能做完）
- 不确定的任务先建为 todo，不擅自删除
