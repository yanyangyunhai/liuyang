# Codex 模型选择配置

- 记录时间：2026-12-30
- Codex Desktop：`26.1218.14179.0`
- Codex CLI：`0.178.0`
- 当前模型提供方：`deepseek`
- 模型目录：`C:\Users\yanya\.codex\models.json`

## 可用模型

- `DeepSeek-Flash`（`deepseek-flash`）
- `DeepSeek-V4-Pro`（`deepseek-v4-pro`）

两个模型均已通过 DeepSeek `/models` 接口验证，并在 Codex Desktop 的模型选择器中实际切换验证。切换结果会写入 `C:\Users\yanya\.codex\config.toml` 的 `model` 字段。

## 已验证操作

1. 打开桌面端右下角模型名称。
2. 在弹出的模型列表中选择 `DeepSeek-Flash` 或 `DeepSeek-V4-Pro`。
3. 桌面端会自动更新当前线程与全局默认模型。

## 后台服务刷新

`restart-codex-app.ps1` 已加入 `codex app-server daemon restart`，以后重启桌面端时会同步刷新后台模型目录和插件缓存。

## 说明

- ChatGPT OAuth 登录在当前网络地区返回 `unsupported_country_region_territory`，因此未启用 OpenAI 账号模型。
- 本目录不包含任何 API Key 或 Bearer Token。
