---
name: obsidian-knowledge-vault
description: "Query and manage the user's Obsidian vault 知识管家 at E:\知识管家\综合知识管家. Use whenever the user asks about 知识库/知识管家/Obsidian/笔记: search or read notes, list tags, add or edit notes, or rebuild the index. Always read the vault's AI入口 note first."
---

# Obsidian 知识管家 (Vault)

本机 Obsidian 知识库的连接信息：

- Vault：`E:\知识管家\综合知识管家`
- 工具目录：`D:\工作空间\obsidian知识库管理\_scan`
- Obsidian 程序：`D:\Obsidian\Obsidian.exe`
- 环境变量（给 claude-obsidian 技能用）：`CLAUDE_OBSIDIAN_VAULT` = vault 路径
- 工具用的 Python：`C:/Users/yanya/.workbuddy/binaries/python/versions/3.13.12/python.exe`

## 第 0 步：先读库的入口说明

读 `E:\知识管家\综合知识管家\📌AI入口-先读我.md`，里面是最新的库规则、主题速查和验收命令。

## 调取（vault_tool.py）

```powershell
$env:PYTHONIOENCODING='utf-8'
Set-Location 'D:\工作空间\obsidian知识库管理\_scan'
& 'C:/Users/yanya/.workbuddy/binaries/python/versions/3.13.12/python.exe' vault_tool.py --search "关键词"
# 其他模式：--tag "领域/合同" | --name "手册" | --folder "10-主题中心" | --stats | --list-tags | --orphans
```

- 也可以直接在 vault 目录里 grep / 读 Markdown 文件（UTF-8），更快。
- 找到路径后，直接读具体笔记做精读。

## 写作规范

- 新笔记先放到 `00-收件箱/`。
- 每篇笔记带三标签：`#领域/xxx` `#类型/xxx` `#状态/xxx`，并至少加 1 条 `[[wikilink]]`。
- 批量改前先备份到 `_scan/_vault_backup_YYYYMMDD/`。
- 未经用户明确授权，不要删除/移动/重命名任何个人文件。
- 改完跑 `verify_coverage.py`、`check_links.py`、`vault_tool.py --build` 验收并刷新索引。

## 说明

claude-obsidian 的 `wiki*` 技能面向 `wiki/` 结构的库；这个库用自带结构 + `vault_tool.py` 为主路径。
