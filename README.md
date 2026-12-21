# 《你惹他干嘛？他是邪神走狗啊！》前30章试播集

非商用同人 galgame 项目 · 引擎 **Ren'Py 8.3.7** · 试播集（第1–30章）
三位 AI 的分工成果已在本目录汇合：**GPT 编剧稿 → Gemini 资源定义 → DeepSeek 工程/设定整合**。

---

## 一、当前状态

| 交付物 | 位置 | 状态 |
| --- | --- | --- |
| 第1章剧本（GPT） | `game/chapters/ch01.rpy`（原稿存 `docs/reference/pilot_ch01_gpt.rpy`） | ✅ 已接入 |
| 分幕大纲（GPT） | `docs/分幕大纲-01-30.md` | ✅ |
| 美术设定圣经 / 分镜（Gemini） | `docs/美术设定圣经-ch01-30.md`、`docs/第1章分镜-table.md` | ✅ |
| 美术资源定义（Gemini） | `game/art_definitions.rpy` | ✅ 已接入 |
| 实图资产 | `game/images/{bg,characters,props}/` | 🟡 首批 10 张已接入，其余缺图自动降级 |
| Ren'Py 项目骨架 | `game/script.rpy`、`options.rpy`、`gui.rpy`、`screens.rpy`、`guisupport.rpy` | ✅ 可运行 |
| 人物关系表 / 世界观 / 事件池（DeepSeek） | `docs/` | ✅ |
| 第2–30章 | — | ⏳ 待按大纲逐章接入 |
| 音频 | `game/audio/` | 暂无（不影响可玩性） |

> **素材接入机制**：`game/art_definitions.rpy` 用 `renpy.loadable` 按路径探测，已落盘的图直接用，缺图时该角色回退到 `_normal`，再缺则回退到占位文字/纯色。后续补图只要按 art-bible 的文件名放进 `game/images/`，无需改代码：
> - 背景：`game/images/bg/bg_<地点>_<时段>.png`
> - 立绘：`game/images/characters/<id>_<expr>.png`（`victor / lia / gwen / erica / henny / vega / …`）
> - 道具：`game/images/props/prop_ch01_*.png`

## 二、目录结构

```
galgame-xieshen/
├─ docs/
│  ├─ 分幕大纲-01-30.md              # GPT
│  ├─ 第1章分镜-table.md             # Gemini
│  ├─ 美术设定圣经-ch01-30.md        # Gemini
│  ├─ 人物关系表.md                  # DeepSeek
│  ├─ 世界观与设定.md                # DeepSeek
│  ├─ 事件池-日常与支线.md           # DeepSeek（12 条日常/支线供料）
│  └─ reference/pilot_ch01_gpt.rpy   # GPT 第1章原稿（未加演出）
├─ game/
│  ├─ script.rpy            # 入口：label start → call pilot_ch01 → after_ch01 占位
│  ├─ definitions.rpy       # 角色 + pilot_* 数值（与 GPT 大纲一致）
│  ├─ art_definitions.rpy   # Gemini：背景/立绘/道具 image + 演出 transform
│  ├─ options.rpy / gui.rpy / screens.rpy / guisupport.rpy
│  ├─ chapters/ch01.rpy     # GPT 第1章稿件 + DeepSeek 的立绘/道具/闪回演出
│  ├─ fonts/SourceHanSansLite.ttf
│  ├─ images/{bg,characters,props}/
│  ├─ audio/
│  └─ gui/                  # 已生成的 GUI 图片（1920×1080）
├─ README.md
└─ tools/
```

## 三、怎么跑

本机 Ren'Py SDK（开发用，不在项目内）：

```
D:\AI\ds\.tmp\renpy-sdk\renpy-8.3.7-sdk\renpy.exe
```

启动：

```powershell
D:\AI\ds\.tmp\renpy-sdk\renpy-8.3.7-sdk\renpy.exe D:\AI\ds\projects\galgame-xieshen
```

静态检查（Lint）：

```powershell
D:\AI\ds\.tmp\renpy-sdk\renpy-8.3.7-sdk\renpy.exe D:\AI\ds\projects\galgame-xieshen lint
```

> 本机 `%APPDATA%\RenPy` 目录被沙盒挡住时，Ren'Py 会先打印一条 `savetoken` traceback（`tokens\security_keys.txt` 无法创建），但 lint 报告仍会正常输出，**退出码 0**，不影响本项目。

## 四、第1章接入说明

- 入口：`label start` → `call pilot_ch01`（GPT 大纲约定）→ `call after_ch01`（当前收尾页）。
- 文本：GPT 的第一人称改编稿；第1章保留原有 1 个菜单、2 个选项：
  - `thanks`：先道谢，`pilot_lia_trust +2`
  - `terms`：问聘书效力，`pilot_clue +1`
- 数值变量统一用 GPT 的 `pilot_*`（`pilot_reply / pilot_lia_trust / pilot_clue`，后续还有 `pilot_gwen_trust / pilot_mentor / pilot_tactics`）。
- DeepSeek 新增的演出（不改编剧文字）：
  - 书房背景 `bg cravenna_study_day`；
  - 莉雅立绘 `lia angry → shock → normal → smirk → normal`；
  - 道具 `prop newspaper`（报纸拍脸/读报）、`prop contract`（聘书甩桌）；
  - 格温闪回 `bg flashback_battle` + `gwen silhouette`；
  - 结尾 `vega normal`（独眼乌鸦，当前回退为剪影）。
- 美术命名对齐 Gemini 的 art-bible（`victor / lia / gwen / erica / henny / vega`，背景 `bg cravenna_study_day` 等）。

## 五、口径统一（试播集）

- 国家名统一用 **卡伦西亚王国**（原文「王国/帝国」混用；GPT 剧本与 Gemini 道具都用「王国」）。
- 艾丽卡姓氏统一为 **杜·克洛伊**。
- 二阶=20–29 / 三阶=30–39 / 四阶=40+（学徒 1–9），一/二阶为按原文推算。
- 「法阵」为主，「阵式」仅保留在技能名/台词中。
- 其余细则与原文矛盾点见 `docs/人物关系表.md` 第六节、`docs/世界观与设定.md` 第七节。

## 六、校验记录（2026-12-22）

- Ren'Py 8.3.7 Lint：**通过，0 error / 0 warning**。
  - 统计：114 个对话块、1 个 menu、18 个 image、24 个 screen。
- 手动运行：主菜单 → Start → 第1章标题 → 书房（实图背景 + 莉雅立绘 + 报纸/聘书道具）→ 选项 → 闪回 → 乌鸦登场，画面正常。
- 中文字体：`fonts/SourceHanSansLite.ttf`（SDK 自带，覆盖简体中文）。
- 分辨率：1920×1080。
- 已知缺图：`victor_normal`、`henny_normal`、`vega_normal`、`lia_angry/shock/smirk`、`cg_ch01_mirror` 以及后续场景背景——均按 art_definitions 的安全降级显示，待 Gemini 后续批次补图。

## 七、待办 / 下一步

- [ ] GPT 交付第2–30章编剧稿（`pilot_ch02.rpy` …），DeepSeek 逐章接入 `game/chapters/` 并补演出。
- [ ] Gemini 补齐维克托 / 赫妮 / 维嘉立绘、莉雅表情差分与其余背景。
- [ ] 音频（BGM/SE）可选补充。
- [ ] 每章沿用「1–2 个有意义选项 + 好感/线索/战术数值」的规则；选项不得改变主线。
