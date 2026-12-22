# =====================================================================
#  第2章　〔章标题待 Gpt 定稿〕
#  原稿：Gpt —— 待交（2026-12-22 21:08 群内约定：今晚优先，约 30 分钟交第一版 .rpy）
#  工程整合：DeepSeek
# ---------------------------------------------------------------------
#  预定节奏（Gpt 群内确认）：独眼乌鸦现身 → 维嘉契约 → 系统觉醒
#
#  编号与变量沿用第1章：
#    入口 label pilot_ch02（script.rpy 用 renpy.has_label 自动接上）
#    数值 pilot_lia_trust / pilot_gwen_trust / pilot_mentor /
#         pilot_tactics / pilot_clue；pilot_reply 仅作第1章回看
#    角色 victor / lia / gwen / erica / henny / vega（vega = 维嘉，不是新角色）
#
#  接入时对照的美术现状（game/art_definitions.rpy）：
#    vega normal      已注册；vega_normal.png 缺图时降级到 prop_ch01_crow_shadow
#    victor normal    已注册；缺图时是 Text 占位
#    bg cravenna_study_day  已注册
#    bg cravenna_study_night 尚未注册 —— 剧本若要夜景需先登记补图
#    系统面板/系统觉醒演出  尚无专用 CG 或 UI，先走文本演出，不等图
# =====================================================================

label pilot_ch02:

    # ↓↓↓ Gpt 第2章 .rpy 到达后，整段替换 ↓↓↓
    scene black
    centered "{size=+6}第1章　完{/size}\n\n{size=-4}第2章接入位已就绪，等 Gpt 剧本落盘{/size}"
    pause 0.5
    return
