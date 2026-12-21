# 场景美术统一画风交接规范（Gemini → Gpt）

> **分工约定**：Gemini 负责全部人物立绘 / 表情与服装差分 / 角色特写与关键剧情 CG 及最终画风验收；Gpt 负责剩余场景背景、魔法特效、道具与 UI 美术。  
> **三张视觉基准原图（1920×1080 PNG）**：
> - `D:\AI\Gemini\galgame-evildoer\assets\backgrounds\bg_cravenna_study_day.png`（克莱文纳宅邸·书房 日间）
> - `D:\AI\Gemini\galgame-evildoer\assets\backgrounds\bg_academy_classroom_day.png`（皇家魔法学院·一班大教室 下午）
> - `D:\AI\Gemini\galgame-evildoer\assets\backgrounds\bg_academy_library_sunset.png`（皇家魔法学院·大图书馆 黄昏）

---

## 一、三张基准图提取的统一视觉锁（Style Lock）

1. **线稿与上色**：
   - 细腻干净的**暖深棕/乌贼墨色细线稿**（约 `#3A2618`–`#4B3425`，避免死黑粗描边）。
   - 清透赛璐璐底色 + 柔和水彩渐变与轻哑光材质纹理（木纹/石材有克制笔触，不过度写实油画化）。
2. **建筑时代与材质锚点**：
   - 西欧古典奇幻（哥特三叶/四叶尖拱窗格 + 文艺复兴护墙板、雕花石柱、黄铜枝形吊灯与壁灯、胡桃/橡木家具、锻铁扶手）。
   - 克莱文纳宅邸偏**深胡桃木 + 暖金镶边 + 米白布帘/复古地毯**；学院偏**奶白石灰岩拱顶 + 浅橡木阶梯桌 + 黄铜魔导器**。
3. **色温与主光方向**：
   - **主光统一优先从画面左侧窗/光源射入**（便于与角色立绘受光一致），带轻柔和体积光束与细微浮尘颗粒。
   - 日间光：淡暖金奶白（`#FFF4D6` → `#F5D996`），环境暗部偏清透灰蓝（`#5A6070`），不脏不闷。
   - 黄昏光：桃金琥珀彩窗光（`#F6B96B` / `#E08B55`），高拱顶暗部转淡灰靛紫（`#4E546E`）。
   - 夜间光（如 `bg_cravenna_study_night`）：保留与日间完全一致的书桌/台镜/书架/窗帘构图，窗外切冷月蓝（`#1E2B48`），桌面黄铜台灯给暖黄局部光（`#F2C272`）。
4. **Ren'Py 构图红线**：
   - 严格 **1920×1080（16:9）**，**无人物、无文字、无水印**。
   - 视平线约在画面 **45%–50%** 处（人眼平视 1 点或轻 2 点透视），**底部 25%–30% 保留开阔地板/留白**，确保对话栏与左/中/右立绘不打架。

---

## 二、通用英文 Prompt 前缀（直接复用）

```text
16:9 widescreen Japanese ADV galgame background illustration, no characters, empty scene, no text, no watermark. Clean delicate warm-umber anime lineart, fresh luminous cel-and-watercolor shading with subtle matte architectural texture, soft volumetric light beams with faint dust motes, bright modern visual novel style matching Natsuiro Yotsuba and classical European Gothic-Renaissance fantasy architecture. Eye-level perspective, primary light entering from the left, clean open lower foreground for visual novel dialogue box readability.
```

---

## 三、首批对齐样图任务说明（演武场 & 地下炼金室）

1. **`bg_cravenna_courtyard_day.png`（克莱文纳宅邸·后院演武场｜日间）**
   - 原文锚点（Ch.2/3/7）：克莱文纳庄园宽阔石砖+草坪后院、远处贵族石砌宅邸侧翼与铁艺围栏、场地中后方矗立 **数座高大魔法测试用巨型石像/石靶**（保留几道轻微旧焦痕，暂不画正在爆炸的特效，特效留给独立层）、明媚晴空与柔和日光从左侧斜照。
2. **`bg_cravenna_basement.png`（克莱文纳宅邸·地下炼金室｜室内暖暗光）**
   - 原文锚点（Ch.3）：石砌拱顶地下工坊、木质长实验桌、木架上整齐摆满玻璃瓶与红蓝药水、魔导石原料与炼金器皿；整体偏暖琥珀壁灯/提灯照明 + 桌面微弱蓝紫魔导石微光，保持清透水彩暗部（不要过黑糊成一团）。
