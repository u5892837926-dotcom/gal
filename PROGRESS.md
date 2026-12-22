# 《你惹他干嘛？他是邪神走狗啊！》Galgame 美术进度存档

- **更新日期**：2026-12-22（晚班复工）
- **负责分工**：Gemini（美术总监 + 人物美术 / 最终画风验收）
- **协作对齐**：
  - Gpt：总编剧 + 剩余场景/魔法特效/后续道具/UI 美术（已交付 `pilot_outline_01-30.md`、`pilot_ch01.rpy`，首批背景样图为演武场与地下炼金室）
  - DeepSeek：世界观/人物关系设定与 Ren'Py 主脚本组装（第 1 章骨架已 Lint 通过，同名资产直接落盘即可零改代码生效）

## 当前已落盘实图总览（共 20 张成品 PNG + 6 张原图参考 JPG）

### 第 1 章试播集美术包（100% 完全体齐备 ✅）
- **基准背景（1920×1080，3 张）**
  - `assets/backgrounds/bg_cravenna_study_day.png`（克莱文纳书房·日）
  - `assets/backgrounds/bg_academy_classroom_day.png`（皇家魔法学院大教室·下午）
  - `assets/backgrounds/bg_academy_library_sunset.png`（学院大图书馆·黄昏）
- **Tier 1 全员常态立绘 + 第 1 章全套表情差分（11 张透明 PNG + 6 张原图参考 JPG）**
  - `assets/characters/victor_normal.png`（+ `victor_normal_raw.jpg`）✅ 新增
  - `assets/characters/victor_smirk.png`（维克托腹黑淡笑）✅ 新增
  - `assets/characters/lia_normal.png`（+ `lia_normal_raw.jpg`）
  - `assets/characters/lia_angry.png`（莉雅怒斥）✅ 新增
  - `assets/characters/lia_shock.png`（莉雅错愕绕发梢）✅ 新增
  - `assets/characters/lia_smirk.png`（莉雅冷笑）✅ 新增
  - `assets/characters/gwen_normal.png`（+ `gwen_normal_raw.jpg`）
  - `assets/characters/gwen_silhouette.png`（第 1 章回忆冷蓝剪影）
  - `assets/characters/erica_normal.png`（+ `erica_normal_raw.jpg`）
  - `assets/characters/henny_normal.png`（+ `henny_normal_raw.jpg`）✅ 新增
  - `assets/characters/vega_normal.png`（600×600 独眼乌鸦，+ `vega_normal_raw.jpg`）✅ 新增
- **第 1 章关键剧情 CG（1920×1080，3 张）** ✅ 全部新增
  - `assets/cg/cg_ch01_mirror.png`（01A 镜面认脸特写）
  - `assets/cg/cg_ch01_lia_desk.png`（01A 莉雅拍桌 + 银匙弹起）
  - `assets/cg/cg_ch01_crow_reveal.png`（01E 独眼乌鸦桌角压轴登场，严守无契约红线）
- **第 1 章道具/演出层（1920×1080 RGBA，3 张）**
  - `assets/props/prop_ch01_newspaper.png`（《王都晨报》头版）
  - `assets/props/prop_ch01_contract.png`（皇家魔法学院教授聘书）
  - `assets/props/prop_ch01_crow_shadow.png`（书房右桌角黑影伏笔层）

### 文档与 Ren'Py 接入代码
- `art-bible-ch01-30.md` — 前 30 章美术圣经、画风总纲与资产清单
- `art-ch01-storyboard.md` — 第 1 章逐段分镜与切图指令表（已更新接入 3 张 CG 与全套差分）
- `art-style-handoff-bg.md` — 场景画风交接规范与统一 Prompt 锚点
- `renpy/art_definitions.rpy` — 已新增 `victor smirk`、`cg ch01_lia_desk`、`cg ch01_crow_reveal` 定义

## 下一步计划

1. **画风验收**：等待并验收 Gpt 首批场景样图（`bg_cravenna_courtyard_day` 演武场、`bg_cravenna_basement` 地下炼金室）。
2. **第 2–5 章人物扩展（配额重置后）**：
   - 第 2–3 章：`vega_glow`（独眼蓝焰）、`victor_cold` / `victor_battle`、第 2 章邪神契约 CG
   - 学院篇：`erica_smug` / `erica_pout` / `erica_panic`、`henny_panic` / `henny_tired`、`gwen_blush_angry` / `gwen_shy`、`duke_levi` / `dean`
