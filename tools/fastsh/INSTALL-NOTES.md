# fastsh 归档说明

- 官方仓库：https://github.com/QwinkleTee/fastsh
- 版本：`v2.0.3`
- 平台：Windows x86_64
- 本机安装路径：`C:\Users\yanya\AppData\Local\fastsh\fastsh.exe`
- 本机 Codex MCP 配置：`C:\Users\yanya\.codex\config.toml`
- 校验结果：`fastsh-windows-x86_64.exe` 的 SHA-256 为 `3623fb92307a8c8a8ccd74666a30551531201717bc58008f7e88824d9c90a809`，与官方 `SHA256SUMS.txt` 一致。
- 本机验证：`fastsh --version` 返回 `fastsh 2.0.3`，`fastsh doctor` 全部通过，Codex 当前会话已加载 `run`、`run_batch`、`session` 三个 MCP 工具。

## Codex 配置

```toml
[mcp_servers.fastsh]
command = 'C:\Users\yanya\AppData\Local\fastsh\fastsh.exe'
args = ['mcp']
tool_timeout_sec = 600
```

## 可恢复安装

将同目录的 `fastsh-windows-x86_64.exe` 复制到本机安装路径后，可按官方 README 运行：

```powershell
.\fastsh-windows-x86_64.exe install --dry-run
.\fastsh-windows-x86_64.exe install --with-rules
```

本归档保留官方安装包、校验清单、第三方许可证、README 和 MIT LICENSE。
