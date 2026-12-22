# =====================================================================
#  游戏入口
#  《你惹他干嘛？他是邪神走狗啊！》前30章试播集
# ---------------------------------------------------------------------
#  第1章：GPT 编剧稿 pilot_ch01.rpy，DeepSeek 接入美术/工程（game/chapters/ch01.rpy）
#  第2–30章：待逐章接入；暂由 after_ch01 的占位收尾
# =====================================================================

label start:

    # 第1章入口使用 GPT 大纲约定的 pilot_ch01
    call pilot_ch01

    # 章节自动挂接：game/chapters/chNN.rpy 里出现 label pilot_chNN 就接上，
    # 没出现就落到占位收尾。新增章节不用再改本文件。
    if renpy.has_label("pilot_ch02"):
        call pilot_ch02
    else:
        call after_ch01

    return


# 试播集当前：第1章已接入，第2章接入位已建（game/chapters/ch02.rpy）。
# 后续章节同样放 game/chapters/chNN.rpy + label pilot_chNN 即可。
#
label after_ch01:

    scene black
    centered "{size=+6}第1章　完{/size}\n\n{size=-4}第2章起待接入《分幕大纲-01-30》{/size}"
    pause 0.5
    return
