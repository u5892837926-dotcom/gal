# 第 1 章试播集（`pilot_ch01.rpy`）美术分镜与资产对接表

> **对接脚本**：Gpt 交付稿 `pilot_ch01.rpy` & `pilot_outline_01-30.md`  
> **配套代码**：[art_definitions.rpy](file:///D:/AI/Gemini/galgame-evildoer/renpy/art_definitions.rpy)  
> **红线遵守**：首章不展示系统面板、不画签约完成态、不提前出现“维嘉”字样；格温严格仅用记忆剪影。

---

## 一、第 1 章最小美术包交付状态总览

| 类别 | 需求项（对齐 Gpt 大纲） | 资源 ID（`art_definitions.rpy`） | 本地文件路径 | 当前状态 |
|---|---|---|---|---|
| 背景 | 克莱文纳宅邸·书房（日间） | `bg cravenna_study_day` | `assets/backgrounds/bg_cravenna_study_day.png` | ✅ 已落盘（1920×1080） |
| 立绘 | 莉雅 · 常态 | `lia normal` | `assets/characters/lia_normal.png` | ✅ 已落盘（680×1020 RGBA） |
| 立绘 | 格温 · 记忆剪影 | `gwen silhouette` | `assets/characters/gwen_silhouette.png` | ✅ 已落盘（680×1020 RGBA，冷蓝背光剪影） |
| 道具 | 报纸拓印（《王都晨报》头版） | `prop newspaper` | `assets/props/prop_ch01_newspaper.png` | ✅ 已落盘（含完整头条、魔导石黑白拓印与内文） |
| 道具 | 学院教授聘书（仅维克托署名+咖啡渍） | `prop contract` | `assets/props/prop_ch01_contract.png` | ✅ 已落盘（含火漆印、未签署栏、边角咖啡渍） |
| 场景层 | 书房桌角模糊黑影 | `prop crow_shadow` | `assets/props/prop_ch01_crow_shadow.png` | ✅ 已落盘（精准对齐书房右桌角） |
| 立绘 | 莉雅 · 怒（拍桌怒骂） | `lia angry` | `assets/characters/lia_angry.png` | ✅ 已落盘（680×1020 RGBA） |
| 立绘 | 莉雅 · 错愕（绕发梢微红） | `lia shock` | `assets/characters/lia_shock.png` | ✅ 已落盘（680×1020 RGBA） |
| 立绘 | 莉雅 · 冷笑（嘲讽/看戏） | `lia smirk` | `assets/characters/lia_smirk.png` | ✅ 已落盘（680×1020 RGBA） |
| 立绘 | 维克托 · 常态 / 腹黑冷笑 | `victor normal` / `victor smirk` | `assets/characters/victor_normal.png` / `victor_smirk.png` | ✅ 已落盘（680×1020 RGBA） |
| 立绘 | 独眼乌鸦（哈比卡清晰登场） | `vega normal` | `assets/characters/vega_normal.png` | ✅ 已落盘（600×600 RGBA） |
| CG | 镜面映出维克托俊脸 | `cg ch01_mirror` | `assets/cg/cg_ch01_mirror.png` | ✅ 已落盘（1920×1080） |
| CG | 莉雅拍桌（银匙弹跳） | `cg ch01_lia_desk` | `assets/cg/cg_ch01_lia_desk.png` | ✅ 已落盘（1920×1080） |
| CG | 独眼乌鸦书房桌角压轴登场 | `cg ch01_crow_reveal` | `assets/cg/cg_ch01_crow_reveal.png` | ✅ 已落盘（1920×1080，严守无契约红线） |

*(注：另有第 2–5 幕核心资产 `bg_academy_classroom_day.png`、`bg_academy_library_sunset.png`、`gwen_normal.png`、`erica_normal.png`、`henny_normal.png` 已提前落盘，Tier 1 全部 6 名核心角色常态立绘已 100% 齐备。)*

---

## 二、逐段分镜接入清单（供 DeepSeek 接入 `pilot_ch01.rpy`）

### 01A｜先闻其声 → 报纸拍脸 → 镜子认脸 → 书房全景
1. **开场黑屏先闻其声**：`scene black` → 莉雅台词「维克托，你真是出名了啊！」
2. **「啪！」报纸糊脸**：
   ```renpy
   show prop newspaper at t_prop_slap
   with vpunch
   ```
3. **「我把报纸举到桌上的镜子旁边。」**：
   ```renpy
   hide prop newspaper with dissolve
   show cg ch01_mirror with dissolve
   ```
4. **「砰！桌上的小银匙跳了一下。」→ 切莉雅拍桌 CG，再切回书房全景 + 桌角模糊黑影 + 莉雅怒颜**：
   ```renpy
   show cg ch01_lia_desk with hpunch
   # 台词过渡后切回书房对话常态
   scene bg cravenna_study_day with dissolve
   show prop crow_shadow at t_desk_shadow
   show lia angry at t_sprite_center with dissolve
   ```

### 01B｜前世回忆与反派确认
- 回忆前世代练段落：保持书房暗化或切 `scene black with fade`，不显示任何本世界系统面板；切回现实时恢复 `bg cravenna_study_day` + `prop crow_shadow` + `lia angry`。
- 「……还有妹妹。」一句可小幅拉近 `lia normal` / `lia angry`。

### 01C｜聘书落桌与双分支
1. **「莉雅从手包里抽出一份合同，甩在报纸上。」**：
   ```renpy
   show prop contract at t_prop_drop
   ```
2. **分支 1（`pilot_reply == "thanks"` 先道谢）**：
   - 切 `hide prop contract with dissolve` → `show lia shock at t_sprite_center with dissolve`（对应「她眨了一下眼……绕上了自己的发梢」与「你刚才，叫我什么？」）。
3. **分支 2（`pilot_reply == "terms"` 问效力）**：
   - 保持 `prop contract` 显示至「只有我。她替我争来了一点时间。」后 `hide prop contract with dissolve`，`lia normal` 接话。
4. **「不愧是你啊，维克托先生。」**：切 `show lia smirk at t_sprite_center with dissolve`。

### 01D｜格温结局闪回（严格仅用记忆剪影）
1. **「格温·德林……银甲，长枪。」**：
   ```renpy
   scene bg flashback_battle with fade
   show gwen silhouette at t_flashback_gwen
   ```
2. **「我低头看了看合同。」**：切回书房 `scene bg cravenna_study_day with dissolve` + `show prop crow_shadow at t_desk_shadow` + `show lia smirk at t_sprite_center`（对应「怎么，连你也有犯难的时候？」）。

### 01E｜离场与独眼乌鸦压轴登场
1. **「砰！」关门**：`hide lia with moveoutright`（同时撤去 BGM）。
2. **「书桌的一角蹲着一团墨黑……」→ 黑影清晰化 / 切压轴特写 CG**：
   ```renpy
   hide prop crow_shadow with dissolve
   show vega normal at t_crow_reveal
   # 压轴台词「你好，我是邪神——哈比卡。」切定格 CG
   show cg ch01_crow_reveal with dissolve
   ```
3. **「你好，我是邪神——哈比卡。」**：定格停顿后切黑返回主脚本。
