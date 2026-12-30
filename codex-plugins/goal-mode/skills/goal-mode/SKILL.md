---
name: goal-mode
description: "目标模式（对标 Codex /goal）：当用户给出目标并要求「持续推进到达标 / 别中途停 / 目标模式 / /goal / 一直做到验证通过 / 自主循环完成」时使用。把目标写成可验证契约（成果、约束、验证方式），按「工作→检查→继续或完成」循环分检查点推进，凭实测证据收尾，支持暂停、恢复、修订与归档。"
agent_created: true
---

# 目标模式（对标 Codex /goal）v1.1.1

普通任务是「做下一步」，目标模式是「持续工作直到可验证的结束条件成立」。对标 Codex `/goal`：`/goal` 设定目标并附着在当前工作区，`/goal` 查状态，`pause` / `resume` / `edit` / `clear` 控制生命周期。
本技能用 `scripts/goal_mode.py` 在当前工作区的 `.codex-goal.json` 维护「目标契约 + 任务清单 + 检查点」，输出一律中文。

## 契约三要素（缺一不可）
1. **成果**：要达到什么结果。
2. **约束**：不能改什么、必须遵循的标准（默认含：中文呈现、依据事实、授权闸门、验证不打折、不擅自删除）。
3. **验证方式**：能证明完成的命令、测试、基准或产物标准。**无验证条件不得启动目标**。

## 用法（脚本路径按实际工作区绝对定位）

```bash
python scripts/goal_mode.py set "把 p95 延迟降到 120ms 以下" --verify "基准脚本 p95<120ms 且测试全绿" --constraint "不改接口契约" --reference "PLAN.md" --budget 8 --plan
python scripts/goal_mode.py status                      # 查目标、任务、检查点
python scripts/goal_mode.py next                        # 取下一个待办任务与验收标准
python scripts/goal_mode.py plan "读代码" "改热点" "跑基准"   # 自定义拆解；--reset 重置
python scripts/goal_mode.py checkpoint "定位到热点" --task 1 --evidence "profile 输出见 profile.txt"
python scripts/goal_mode.py pause --reason "等洋哥定业务口径" / resume
python scripts/goal_mode.py edit --verify "新的验收标准"
python scripts/goal_mode.py complete --evidence "p95=112ms，测试 42/42 通过"
python scripts/goal_mode.py export-md / clear
```

## 执行循环（工作 → 检查 → 继续或完成）
1. 每轮开头读 `status` 与 `next`，确认目标、约束、下一个任务与验收条件；**新会话也先读这两个命令以续跑**。
2. 完成 `next` 指向的任务，立刻跑验证；只认实测结果，不认「看起来完成」（全绿 ≠ 接上了，须拿真实数据走完全程逐层核对）。
3. `checkpoint ... --task <编号> --evidence <证据>`。未达标则取下一个任务继续，达标才 `complete --evidence`（未完成任务需 `--force` 并说明）。
4. 每个检查点用简洁中文汇报四项：当前检查点、已验证、剩余、是否受阻。
5. 会话内不等用户逐条催促，自动连环推进至达标或触发停手条件。

## 停手条件（仅限）
- 已达验收条件并附实测证据 → `complete`
- 目标 `pause` / `clear`，或检查点预算耗尽
- 不可逆删除且未授权
- 需要洋哥做业务口径决策

## 纪律
- 目标 ≤4000 字；过大则写入文件并在 `--reference` 指向。
- 目标是当前工作区的线程级契约，不写入全局记忆、不替代项目指令；不新增页面/页签/API/字段。
- `clear` 将活动契约复制到 `.codex-goal.cleared.json` 留痕，不静默删除。
- 与 `task-tree` 分工：本技能管「验收契约与推进状态」，`task-tree` 管「任务拆解与进度」。
