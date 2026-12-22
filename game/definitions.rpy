# =====================================================================
#  全局定义：角色与数值
#  《你惹他干嘛？他是邪神走狗啊！》前30章试播集
# ---------------------------------------------------------------------
#  说明：
#    - 美术/素材由 game/art_definitions.rpy（Gemini）统一注册，
#      本文件不再定义任何 image，避免同名覆盖。
#    - 数值与 flag 与 GPT 的分幕大纲 pilot_outline_01-30.md 一致：
#        pilot_lia_trust  莉雅（家人信任）
#        pilot_gwen_trust 格温（合作信任）
#        pilot_mentor     师生（教学认同）
#        pilot_tactics    战术（额外战斗信息）
#        pilot_clue       线索（额外剧情信息）
#        pilot_reply      第1章回话分支 thanks / terms
#    - 角色 id 与 Gemini art-bible 对齐：victor / lia / gwen / erica /
#      henny / vega / duke_levi / leon / prince_2 / emperor / dean /
#      guleton / beck
# =====================================================================

# ---------------------------------------------------------------- 角色
define victor = Character("维克托", color="#c9d7ff")
define lia = Character("莉雅", color="#f3b8c8")
define gwen = Character("格温", color="#bfe3ff")
define erica = Character("艾丽卡", color="#ffe08a")
define henny = Character("赫妮", color="#cfe8c8")
define vega = Character("维嘉", color="#b9a7ff")
define duke_levi = Character("里维公爵", color="#d6c2a0")
define emperor = Character("奥伯利陛下", color="#e6d8a8")
define prince_2 = Character("二皇子", color="#cfd4e6")
define beck = Character("贝克伯爵", color="#c9c2b0")
define leon = Character("莉昂", color="#b7e3c9")
define dean = Character("院长", color="#e0c9a6")
define guleton = Character("古勒顿", color="#ff8a6b")

# 第1章临时角色：女佣 / 未揭晓身份的独眼乌鸦
define maid = Character("女佣", color="#d8d2c8")
define mystery = Character("？？？", color="#c8c2ff")

# ---------------------------------------------------------------- 数值
# 与分幕大纲《数值与交接》一节一致：初始 0，选择 +1（第1章明标者除外）
default pilot_lia_trust = 0
default pilot_gwen_trust = 0
default pilot_mentor = 0
default pilot_tactics = 0
default pilot_clue = 0
default pilot_reply = ""

# 第1章演出/剧情保留标记（可选）
default pilot_ch01_saw_crow = False

# 第2章：维嘉契约成立 → 角色面板（系统）开启
default pilot_system_awake = False
