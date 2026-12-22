# 《你惹他干嘛？他是邪神走狗啊！》Ren'Py 美术资源定义与演出 Transform
# 作者：Gemini（美术总监）｜对齐 Gpt 交付稿 pilot_outline_01-30.md / pilot_ch01.rpy
# 使用方式：将本文件与 assets/ 目录（或将 assets/ 拷入 game/images/）一并放入 Ren'Py 工程 game/ 目录即可。
# 说明：采用 renpy.loadable 自动检测——已落盘图片直出实图，待配额补图的差分自动优雅降级，补齐同名 PNG 后零改代码生效。

init -2 python:
    def _art_pick(*candidates, fallback=None):
        """按优先级返回第一个在 Ren'Py 工程中实际存在的图片路径；若均缺失则返回 fallback。"""
        for path in candidates:
            if renpy.loadable(path):
                return path
        return fallback if fallback is not None else Solid("#141824")

    def _art_tint(base_candidates, color_hex, fallback_color="#141824"):
        base = _art_pick(*base_candidates, fallback=None)
        if isinstance(base, str):
            return Transform(base, matrixcolor=TintMatrix(color_hex))
        return Solid(fallback_color)

# =====================================================================
# 1. 背景场景（1920x1080）
# =====================================================================
image bg cravenna_study_day = _art_pick(
    "assets/backgrounds/bg_cravenna_study_day.png",
    "images/bg/bg_cravenna_study_day.png",
    fallback=Solid("#2b2018")
)
image bg academy_classroom_day = _art_pick(
    "assets/backgrounds/bg_academy_classroom_day.png",
    "images/bg/bg_academy_classroom_day.png",
    fallback=Solid("#2d2c28")
)
image bg academy_library_sunset = _art_pick(
    "assets/backgrounds/bg_academy_library_sunset.png",
    "images/bg/bg_academy_library_sunset.png",
    fallback=Solid("#3a241c")
)

# 01D 格温结局闪回底色（冷灰黑金属雾气）
image bg flashback_battle = Solid("#0d1320")

# 第2章：克莱文纳庄园后院演武场（Gpt 第2章剧本用，缺图先落暗底，补同名 PNG 即生效）
image bg cravenna_courtyard_day = _art_pick(
    "assets/backgrounds/bg_cravenna_courtyard_day.png",
    "images/bg/bg_cravenna_courtyard_day.png",
    fallback=Solid("#141824")
)

# 第3章：克莱文纳庄园地下室炼药工坊（Gpt 第3章剧本用，缺图先落暗底，补同名 PNG 即生效）
image bg cravenna_basement = _art_pick(
    "assets/backgrounds/bg_cravenna_basement.png",
    "images/bg/bg_cravenna_basement.png",
    fallback=Solid("#141824")
)

# 第2章：系统面板底板（无字，面板文字由剧本演出；缺图为空层不影响文字显示）
image ui system_panel = _art_pick(
    "assets/ui/ui_system_panel.png",
    "images/ui/ui_system_panel.png",
    fallback=Null()
)

# =====================================================================
# 2. 角色立绘（680x1020 RGBA，透明底）
# =====================================================================

# --- 莉雅（Lia Cravenna）---
image lia normal = _art_pick(
    "assets/characters/lia_normal.png",
    "images/characters/lia_normal.png"
)
# 以下 3 项为第 1 章表情差分：待生图配额恢复后落盘同名 PNG 即自动替换，当前安全降级到 lia_normal
image lia angry = _art_pick(
    "assets/characters/lia_angry.png",
    "images/characters/lia_angry.png",
    fallback=_art_pick("assets/characters/lia_normal.png", "images/characters/lia_normal.png")
)
image lia shock = _art_pick(
    "assets/characters/lia_shock.png",
    "images/characters/lia_shock.png",
    fallback=_art_pick("assets/characters/lia_normal.png", "images/characters/lia_normal.png")
)
image lia smirk = _art_pick(
    "assets/characters/lia_smirk.png",
    "images/characters/lia_smirk.png",
    fallback=_art_pick("assets/characters/lia_normal.png", "images/characters/lia_normal.png")
)

# --- 格温（Gwen Delin）---
image gwen normal = _art_pick(
    "assets/characters/gwen_normal.png",
    "images/characters/gwen_normal.png"
)
# 第 1 章限定使用记忆剪影（已落盘实图）
image gwen silhouette = _art_pick(
    "assets/characters/gwen_silhouette.png",
    "images/characters/gwen_silhouette.png",
    fallback=_art_tint(["assets/characters/gwen_normal.png"], "#1a2848")
)

# --- 艾丽卡（Erica du Chloe）---
image erica normal = _art_pick(
    "assets/characters/erica_normal.png",
    "images/characters/erica_normal.png"
)

# --- 维克托 / 赫妮 / 独眼乌鸦（待配额补齐后自动生效）---
image victor normal = _art_pick(
    "assets/characters/victor_normal.png",
    "images/characters/victor_normal.png",
    fallback=Text("【待补立绘：维克托】", size=36, color="#ffffff")
)
image victor smirk = _art_pick(
    "assets/characters/victor_smirk.png",
    "images/characters/victor_smirk.png",
    fallback=_art_pick("assets/characters/victor_normal.png", "images/characters/victor_normal.png")
)
image henny normal = _art_pick(
    "assets/characters/henny_normal.png",
    "images/characters/henny_normal.png",
    fallback=Text("【待补立绘：赫妮】", size=36, color="#ffffff")
)
image vega normal = _art_pick(
    "assets/characters/vega_normal.png",
    "images/characters/vega_normal.png",
    fallback=_art_pick("assets/props/prop_ch01_crow_shadow.png", "images/props/prop_ch01_crow_shadow.png")
)

# =====================================================================
# 3. 第 1 章道具与特写（1920x1080 RGBA 透明覆盖层）
# =====================================================================
image prop newspaper = _art_pick(
    "assets/props/prop_ch01_newspaper.png",
    "images/props/prop_ch01_newspaper.png"
)
image prop contract = _art_pick(
    "assets/props/prop_ch01_contract.png",
    "images/props/prop_ch01_contract.png"
)
image prop crow_shadow = _art_pick(
    "assets/props/prop_ch01_crow_shadow.png",
    "images/props/prop_ch01_crow_shadow.png"
)
image cg ch01_mirror = _art_pick(
    "assets/cg/cg_ch01_mirror.png",
    "images/cg/cg_ch01_mirror.png",
    fallback=_art_pick("assets/backgrounds/bg_cravenna_study_day.png", "images/bg/bg_cravenna_study_day.png")
)
image cg ch01_lia_desk = _art_pick(
    "assets/cg/cg_ch01_lia_desk.png",
    "images/cg/cg_ch01_lia_desk.png",
    fallback=_art_pick("assets/backgrounds/bg_cravenna_study_day.png", "images/bg/bg_cravenna_study_day.png")
)
image cg ch01_crow_reveal = _art_pick(
    "assets/cg/cg_ch01_crow_reveal.png",
    "images/cg/cg_ch01_crow_reveal.png",
    fallback=_art_pick("assets/backgrounds/bg_cravenna_study_day.png", "images/bg/bg_cravenna_study_day.png")
)

# =====================================================================
# 4. 演出用 Transform（对齐 pilot_ch01.rpy 01A–01E）
# =====================================================================
transform t_sprite_center:
    xalign 0.5
    yalign 1.0
    yoffset 30

transform t_sprite_left:
    xalign 0.24
    yalign 1.0
    yoffset 30

transform t_sprite_right:
    xalign 0.76
    yalign 1.0
    yoffset 30

# 01A 报纸“啪”地拍到脸上（快速放大弹入）
transform t_prop_slap:
    xalign 0.5
    yalign 0.48
    zoom 1.18
    alpha 0.0
    parallel:
        easein 0.14 zoom 1.0
    parallel:
        linear 0.10 alpha 1.0

# 01C 聘书甩在桌上（自上滑落微倾）
transform t_prop_drop:
    xalign 0.5
    yalign 0.45
    yoffset -60
    alpha 0.0
    parallel:
        easeout 0.22 yoffset 0
    parallel:
        linear 0.18 alpha 1.0

# 01A 书桌角落的模糊黑影（低透明度静置，01E 时渐显）
transform t_desk_shadow:
    xalign 0.5
    yalign 0.5
    alpha 0.72

# 01D 格温记忆剪影（冷银闪回、微推镜头）
transform t_flashback_gwen:
    xalign 0.5
    yalign 1.0
    yoffset 30
    zoom 1.04
    alpha 0.0
    parallel:
        easeout 0.45 zoom 1.0
    parallel:
        linear 0.35 alpha 0.92

# 01E 独眼乌鸦清晰登场（自暗影中拉近）
transform t_crow_reveal:
    xalign 0.5
    yalign 0.56
    zoom 0.88
    alpha 0.0
    parallel:
        easeout 0.40 zoom 1.0
    parallel:
        linear 0.35 alpha 1.0
