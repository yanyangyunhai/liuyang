# Obsidian 情报中心（知识管家）· 配置存档

> 存档时间：2026-12-26 · 来自 Obsidian Vault「综合知识管家」（E:\知识管家\综合知识管家）

本目录保存《🧭 情报中心》工作台的一整套配置，可随时恢复。

## 内容

| 路径 | 说明 |
|---|---|
| `snippets/intel-hub.css` | 工作台专用 CSS 片段（页面 frontmatter 里 `cssclasses: [intel-hub]` 时生效） |
| `workbench/🧭 情报中心.md` | 工作台首页（最新情报卡片 / 日历回看 / 待处理 / 主题入口） |
| `workbench/情报卡片.base` | Bases 卡片视图（筛选 `00-收件箱/情报`） |
| `daily-intel/daily_intel.py` | 每日情报脚本（RSS → 去重 → 关键词 → DeepSeek 摘要 → 写日报笔记） |
| `daily-intel/config.json` | 情报脚本配置（信源、关键词、窗口小时数…） |
| `config/appearance.json` | 外观配置：`cssTheme: Minimal`、`enabledCssSnippets: [intel-hub]` |
| `config/community-plugins.json` | 已启用插件：calendar-beta、homepage、obsidian-style-settings |
| `config/daily-notes.json` | 日记设置：文件夹 `00-收件箱/情报`、格式 `YYYY-MM-DD` |
| `config/homepage-data.json` | Homepage 插件配置：启动页 = 90-工作台/🧭 情报中心.md（阅读视图） |

## 依赖

- 主题：Minimal 9.1.4（kepano/obsidian-minimal，MIT）
- 插件：Calendar (Beta) 2.0.0、Homepage 4.6.1、Style Settings 1.0.9
- 计划任务：ObsidianDailyIntel，每天 08:00 运行 daily_intel.py

## 放回 Vault

1. `snippets/intel-hub.css` → `<vault>/.obsidian/snippets/`，并在 Settings → Appearance → CSS snippets 里启用
2. `workbench/🧭 情报中心.md`、`workbench/情报卡片.base` → `<vault>/90-工作台/`
3. 插件/主题/日记配置参考 `config/` 里的 JSON
4. 每日情报脚本放 `D:\工作空间\obsidian知识库管理\daily-intel\`，用任务计划每天 08:00 跑

