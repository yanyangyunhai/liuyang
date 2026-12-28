---
name: context-insight
description: "上下文洞察：分析本机 Codex 会话（~/.codex/sessions/*.jsonl）的上下文用量、token 成本、缓存命中率、工具调用统计与文件足迹。用户问“上下文用了多少 / 这个会话花了多少 token / 缓存命中 / 工具调用统计 / 读了哪些文件 / 上下文占用”时使用。"
---

# 上下文洞察

用 `scripts/context_insight.py` 读取本机 Codex 会话日志，生成上下文洞察报告。

## 用法

```powershell
python <plugin>/scripts/context_insight.py            # 最近一个会话的洞察
python <plugin>/scripts/context_insight.py --limit 10 # 最近 10 个会话一览
python <plugin>/scripts/context_insight.py --json     # 输出 JSON
```

## 看什么

- Token：input / cached / output / reasoning / total，缓存命中率
- 当前上下文占用：last input_tokens / model_context_window
- 轮次、消息数、工具调用次数（按工具名 Top）
- 文件足迹：会话里出现的路径 Top

回答时用简洁的中文要点，数字保留千分位。

