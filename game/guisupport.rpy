init -100 python in gui:

    # 尺寸缩放辅助函数。默认工程里的 gui.rpy 由 Ren'Py 的 GUI 生成器产出，
    # 各尺寸都写成 gui.scale(n)；这里保留同名函数，保证工程脱离 SDK 也能运行。
    # （GUI 图片已生成并随工程提交，本文件不再依赖 launcher/game/gui7。）
    def scale(n):
        return int(n)
