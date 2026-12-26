# chemical-pid-recognition

化工 PID / P&ID 工艺流程图识别与解读技能（Agent Skill）。

当用户提供化工工艺管道及仪表流程图（PID/P&ID）图像或 PDF，要求识图、读图、解释符号、列出设备/管道/仪表/控制回路，或生成工艺说明时，本技能提供一套系统化的 8 阶段识图工作流，输出结构化 Markdown 报告。

## 功能特性

- 设备识别：塔 T、反应器 R、换热器 E、泵 P、压缩机 C、容器 V、加热炉 F 等。
- 管道解析：管道号组成规则、物料代号、压力等级、材质、隔热代号（HG/T 20549）。
- 阀门与管件：隔离阀、控制阀、安全阀、疏水阀、止回阀、异径管、盲板等。
- 仪表与控制回路：ISA-5.1 / HG/T 20505 字母代号与功能编码，回路追踪。
- 标准覆盖：HG/T 20519、HG/T 20505、HG/T 20549、ISA-5.1。
- PDF 渲染：bundled `scripts/render_pdf.py` 将图纸 PDF 逐页转 PNG，便于视觉识别。

## 目录结构

```
chemical-pid-recognition/
├── SKILL.md                      # 技能说明与工作流
├── references/
│   ├── pid_symbols.md            # 图形符号速查
│   ├── instrument_letters.md     # 仪表位号字母代号
│   ├── material_codes.md         # 管道号与物料/材质代号
│   └── reading_workflow.md       # 识图流程与常见陷阱
├── scripts/
│   └── render_pdf.py             # PDF → PNG 渲染工具
└── LICENSE
```

## 安装

### Claude Code / Codex / Cursor

```bash
# 方式一：git clone 到本地技能目录
git clone https://github.com/liuxuejin0001/chemical-pid-recognition.git ~/.claude/skills/chemical-pid-recognition

# 方式二：npx 一键安装（如已配置 skills 安装器）
npx skills add liuxuejin0001/chemical-pid-recognition
```

### WorkBuddy

将本仓库作为技能目录放入用户级技能目录（`~/.workbuddy/skills/`），或在技能管理中「上传技能」选择打包后的 zip。

## 使用

直接对 Agent 说：

> 识别这张 PID 图（附上 PDF 或图片）

Agent 会按 `SKILL.md` 的 8 阶段工作流执行，并产出结构化识图报告。

PDF 输入如需先渲染：

```bash
pip install pymupdf
python scripts/render_pdf.py "diagram.pdf" -o ./pid_pages -d 220
```

## 许可证

MIT
