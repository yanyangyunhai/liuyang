# 管道标注与物料代号

本文件说明化工 PID 中管道号（Line Number）的组成规则及常见物料代号。不同设计院/项目可能在细节上略有差异，识图时应以图纸图例栏和项目规定为准。

---

## 1. 管道号一般格式

国内常见格式（HG/T 20519 体系）：

```text
PG0102-100 L1B H
│││││  │ │ │ │ │
│││││  │ │ │ │ └── 隔热/隔声代号（一位字母）
│││││  │ │ │ └──── 管道材料代号（一位字母）
│││││  │ │ └────── 材质等级序号（一位数字）
│││││  │ └──────── 压力等级代号（一位字母）
│││││  └────────── 公称直径 DN（数字）
│││└┴───────────── 管段序号（两位数字）
││└─────────────── 工段/工序号（两位数字）
│└──────────────── 物料代号（两位字母，可能含数字）
└───────────────── 物料代号首字母
```

### 1.1 各字段说明

| 字段 | 示例 | 含义 |
|------|------|------|
| 物料代号 | PG | 管道输送介质的类别 |
| 工段号 | 01 | 装置内工段/工序编号 |
| 管段号 | 02 | 同一工段内同类物料管道的顺序号 |
| 公称直径 | 100 | DN100（mm） |
| 压力等级 | L | 见下表 |
| 材质等级序号 | 1 | 项目内部分类序号 |
| 材质类型 | B | A 铸铁，B 碳钢，C 普通低合金钢，D 合金钢，E 不锈钢，F 有色金属 |
| 隔热/隔声代号 | H | 见下表 |

### 1.2 压力等级代号

| 代号 | 公称压力（MPa） |
|------|-----------------|
| L | 1.0 |
| M | 1.6 |
| N | 2.5 |
| P | 4.0 |
| Q | 6.4 |
| R | 10.0 |

### 1.3 材质类型代号

| 代号 | 材质 |
|------|------|
| A | 铸铁 |
| B | 碳钢 |
| C | 普通低合金钢 |
| D | 合金钢 |
| E | 不锈钢 |
| F | 有色金属 |

### 1.4 隔热/隔声代号

| 代号 | 含义 |
|------|------|
| H | 保温（Heat conservation） |
| C | 保冷（Cold conservation） |
| W | 热水伴热 |
| S | 蒸汽伴热 |
| E | 电伴热 |
| J / P | 人身防护（防烫/防冻） |
| N | 隔声（Noise insulation） |

---

## 2. 常见物料代号

### 2.1 工艺物料

| 代号 | 中文名称 | 英文名称 |
|------|----------|----------|
| PG | 工艺气体 | Process Gas |
| PL | 工艺液体 | Process Liquid |
| PGLG / PGL | 气液相工艺物料 | Process Gas-Liquid |
| PS | 液相工艺物料 | Process Stream (liquid) |
| PGS | 气固相工艺物料 | Process Gas-Solid |
| PLS | 液固相工艺物料 | Process Liquid-Solid |
| PW | 工艺水 | Process Water |
| AR | 空气 | Air |
| CA | 压缩空气 | Compressed Air |
| IA | 仪表空气 | Instrument Air |

### 2.2 蒸汽与冷凝水

| 代号 | 中文名称 | 英文名称 |
|------|----------|----------|
| HS | 高压蒸汽 | High Pressure Steam |
| MS | 中压蒸汽 | Medium Pressure Steam |
| LS | 低压蒸汽 | Low Pressure Steam |
| US | 高压过热蒸汽 | High Pressure Superheated Steam |
| MUS | 中压过热蒸汽 | Medium Pressure Superheated Steam |
| SC / CS | 蒸汽冷凝水 | Steam Condensate |
| BW | 锅炉给水 | Boiler Feed Water |

### 2.3 冷却水与冷冻水

| 代号 | 中文名称 | 英文名称 |
|------|----------|----------|
| CWS | 循环冷却水上水 | Cooling Water Supply |
| CWR | 循环冷却水回水 | Cooling Water Return |
| RWS | 冷冻盐水上水 | Refrigerated Water Supply |
| RWR | 冷冻盐水回水 | Refrigerated Water Return |
| RW | 原水/新鲜水 | Raw Water |
| SW | 软水 | Soft Water |
| DW | 脱盐水 | Deionized / Demineralized Water |
| WW | 生产废水 | Waste Water |
| CSW | 化学污水 | Chemical Sewage |

### 2.4 气体与燃料

| 代号 | 中文名称 | 英文名称 |
|------|----------|----------|
| AG | 氨气 | Ammonia Gas |
| N | 氮气 | Nitrogen |
| WG | 废气 | Waste Gas |
| G | 惰性气体 | Inert Gas |
| NG | 天然气 | Natural Gas |
| FG | 燃料气 | Fuel Gas |
| FL | 液体燃料 | Fuel Liquid |
| FS | 固体燃料 | Fuel Solid |

### 2.5 其他公用工程

| 代号 | 中文名称 | 英文名称 |
|------|----------|----------|
| HW | 热水上水 | Hot Water Supply |
| HWR | 热水回水 | Hot Water Return |
| LO | 润滑油 | Lube Oil |
| SO | 密封油 | Seal Oil |
| HO | 导热油 | Heat Transfer Oil |
| VE | 真空排放气 | Vacuum Exhaust |
| DR | 排液/导淋 | Drain |
| VT | 放空 | Vent |

---

## 3. 标注位置

- 水平管道：管道号注写在管道线上方，字头朝上。
- 竖向管道：管道号注写在管道线左侧，字头朝左。
- 管线交叉、分支、设备进出口处，必要时用引线引出标注。

---

## 4. 识图要点

1. 通过物料代号判断管道内介质属性（工艺物料、蒸汽、冷却水等）。
2. 公称直径反映管径大小，影响流量与压降判断。
3. 压力等级与材质代号反映设计条件，关联安全与选材。
4. 隔热/隔声代号说明管道是否伴热、保温或保冷，影响能耗与操作条件。
5. 当管道跨越多张图纸时，注意“来自/去”标注及对接的管道号/设备位号。
