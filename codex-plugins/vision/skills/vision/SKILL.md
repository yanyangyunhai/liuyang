---
name: vision
description: "识图：看懂图片内容（截图、图表、照片、界面），可以做 OCR 与图片问答。用户发来图片/截图、给出图片路径或 URL，并问“这是什么 / 图上写了什么 / 帮我看看这张图”时使用。"
---

# 识图

用 `scripts/see_image.py` 调 DeepSeek 视觉模型（deepseek-flash 支持 text+image 输入）。

## 用法

```powershell
python <plugin>/scripts/see_image.py "C:/path/to/image.png"
python <plugin>/scripts/see_image.py "C:/path/to/image.png" --ask "图里的表格写了什么？"
python <plugin>/scripts/see_image.py "https://example.com/a.jpg"
```

## 说明

- 支持 png / jpg / jpeg / webp / gif / bmp
- API Key 优先读环境变量 DEEPSEEK_API_KEY，否则读 ~/.codex/config.toml
- 同时提供多张图时，可重复传路径
- 回答用简洁中文，图片文字严格按图上转写
