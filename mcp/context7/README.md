# Context7 MCP

- 官方项目：https://github.com/upstash/context7
- 官方主页：https://context7.com
- 服务地址：`https://mcp.context7.com/mcp`
- 安装日期：2026-12-30
- Codex 配置：`C:\Users\yanya\.codex\config.toml`
- 技能文件：`C:\Users\yanya\.agents\skills\context7-mcp\SKILL.md`
- 全局使用规则：`C:\Users\yanya\.codex\AGENTS.md`

## 提供的能力

- `resolve-library-id`：把库、框架或 SDK 名称解析为 Context7 文档 ID。
- `query-docs`：按库 ID、问题和可选版本号获取最新官方文档与代码示例。

## 验证结果

- MCP 握手成功，服务端版本：`4.9.21`。
- 工具清单确认包含 `resolve-library-id` 和 `query-docs`。
- 已用 Next.js 查询完成真实调用测试。

## 认证说明

公开端点可直接匿名使用，但当前账号未登录，额度低于登录账号。需要登录提升额度时运行：

```powershell
codex mcp login context7
```

也可以从 https://context7.com/dashboard 获取 API Key 后改用 Bearer Token。
