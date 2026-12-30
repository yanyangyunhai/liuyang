# Codex 插件（yanya-local 本地市场）

存档时间：2026-12-26；2026-12-30 新增 `goal-mode`。Codex 插件（`.codex-plugin/plugin.json` + `skills/` + `scripts/`）：

| 插件 | 功能 |
|---|---|
| `context-insight`（上下文洞察） | 读 `~/.codex/sessions/**/*.jsonl`：token 用量 / 缓存命中率 / 上下文占用 / 轮次 / 工具调用 / 文件足迹 |
| `task-tree`（任务树） | 目标 → 任务 → 子任务 树（`.codex-task-tree.json`），add / start / done / list / export-md |
| `vision`（识图） | 调 `deepseek-flash`（text+image）看图片：描述 / 问答 / OCR |
| `goal-mode`（目标模式） | 对标 Codex `/goal`：目标契约 `.codex-goal.json`（成果/约束/验证），set / status / checkpoint / pause / resume / edit / complete / export-md / clear |

## 文件

- `context-insight/`、`task-tree/`、`vision/`、`goal-mode/` —— 四个插件目录
- `marketplace.json` —— 个人市场（放到 `~/.agents/plugins/marketplace.json`）

## 安装

1. 把三个插件目录复制到 `~/.codex/plugins/<name>/`
2. `marketplace.json` 放到 `~/.agents/plugins/marketplace.json`（source.path 为 `./.codex/plugins/<name>`，相对用户主目录）
3. 执行：

```powershell
codex plugin marketplace list
codex plugin add context-insight@yanya-local
codex plugin add task-tree@yanya-local
codex plugin add vision@yanya-local
codex plugin list
```

4. 重启 Codex 桌面应用后生效。

## 用法

```powershell
python ~/.codex/plugins/context-insight/scripts/context_insight.py --limit 3
python ~/.codex/plugins/task-tree/scripts/task_tree.py add "需求调研"
python ~/.codex/plugins/vision/scripts/see_image.py "C:/path/img.png" --ask "图里写了什么？"
```

