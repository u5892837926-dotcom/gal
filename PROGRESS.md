# 《你惹他干嘛？他是邪神走狗啊！》Galgame 美术进度存档

- **保存日期**：2026-12-22
- **负责分工**：Gemini（美术总监 + 人物美术 / 最终画风验收）
- **协作对齐**：
  - Gpt：总编剧 + 剩余场景/魔法特效/后续道具/UI 美术（已交付 `pilot_outline_01-30.md`、`pilot_ch01.rpy`，首批背景样图为演武场与地下炼金室）
  - DeepSeek：世界观/人物关系设定与 Ren'Py 主脚本组装

## 已落盘资产（本轮提交）

### 文档与规范
- `art-bible-ch01-30.md` — 前 30 章美术圣经、画风总纲与资产总清单
- `art-ch01-storyboard.md` — 第 1 章逐段分镜与切图指令表
- `art-style-handoff-bg.md` — 场景画风交接规范与统一 Prompt 锚点

### Ren'Py 美术接入脚本
- `renpy/art_definitions.rpy` — 背景、立绘、道具定义及第 1 章 01A–01E 演出动效（含未补齐差分的降级占位）

### 实图资产
- **基准背景（1920×1080，3 张）**
  - `assets/backgrounds/bg_cravenna_study_day.png`（克莱文纳书房·日）
  - `assets/backgrounds/bg_academy_classroom_day.png`（皇家魔法学院大教室·下午）
  - `assets/backgrounds/bg_academy_library_sunset.png`（学院大图书馆·黄昏）
- **角色立绘（4 张透明 PNG + 3 张原图参考 JPG）**
  - `assets/characters/lia_normal.png`（+ `lia_normal_raw.jpg`）
  - `assets/characters/gwen_normal.png`（+ `gwen_normal_raw.jpg`）
  - `assets/characters/erica_normal.png`（+ `erica_normal_raw.jpg`）
  - `assets/characters/gwen_silhouette.png`（第 1 章回忆冷蓝剪影）
- **第 1 章道具/演出层（1920×1080 透明 PNG，3 张）**
  - `assets/props/prop_ch01_newspaper.png`（《王都晨报》头版）
  - `assets/props/prop_ch01_contract.png`（皇家魔法学院教授聘书）
  - `assets/props/prop_ch01_crow_shadow.png`（书房右桌角黑影伏笔层）

## 下次续作清单

1. **P0（第 1 章核心补图）**：`victor_normal`（维克托常态）、`vega_normal`（独眼乌鸦常态）、`lia_angry`（莉雅生气差分）
2. **P1（第 1 章关键特写/CG）**：`cg_ch01_mirror`（镜面认脸特写）、莉雅拍桌 CG、独眼乌鸦悬念/契约 CG
3. **P2（表情差分与后续人物）**：`victor_smirk`、`lia_shock`、`lia_smirk`、`henny_normal`
4. **画风验收**：验收 Gpt 首批场景样图（`bg_cravenna_courtyard_day` 演武场、`bg_cravenna_basement` 地下炼金室）
