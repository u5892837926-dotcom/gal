# =====================================================================
#  游戏入口
#  《你惹他干嘛？他是邪神走狗啊！》前30章试播集
# ---------------------------------------------------------------------
#  第1章：GPT 编剧稿 pilot_ch01.rpy，DeepSeek 接入美术/工程（game/chapters/ch01.rpy）
#  第2章起：game/chapters/chNN.rpy 里出现 label pilot_chNN 就自动接上，
#  没出现就到此为止。新增章节不用再改本文件。
# =====================================================================

label start:

    # 第1章入口使用 GPT 大纲约定的 pilot_ch01
    call pilot_ch01

    # 章节自动挂接：从第 2 章起按顺序找 pilot_chNN，找到就 call，找不到就收尾
    $ _chapter_next = 2
    while renpy.has_label("pilot_ch%02d" % _chapter_next):
        call expression "pilot_ch%02d" % _chapter_next
        $ _chapter_next += 1

    return


label after_ch01:

    scene black
    centered "{size=+6}第1章　完{/size}\n\n{size=-4}第2章起待接入《分幕大纲-01-30》{/size}"
    pause 0.5
    return
