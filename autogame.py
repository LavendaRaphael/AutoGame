from winlib import get_window_title, LogOverlay, PicOverlay, is_key_pressed, check_exit
import time
from ctypes import windll
import threading
import sys
import tkinter as tk
import logging
from InfinityNikky.InfinityNikky import Nikky
from ZZZ.ZZZ import ZZZ
from StarRail.StarRail import StarRail
from PetitPlanet.PetitPlanet import PetitPlanet
#from Reverse1999.Reverse1999 import Reverse1999
#from FGO.FGO import FGO
#from EndField.EndField import EndField

# 配置日志记录
logging.basicConfig(
    filename='debug.log',
    filemode='w',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

def game_script_thread(log_overlay, pic_overlay):
    while True:
        check_exit()  # 没有匹配到游戏窗口时同样能结束程序
        hwnd, active_window = get_window_title()
        log_overlay.update(title = active_window)
        if active_window == "绝区零":
            ZZZ(hwnd, log_overlay, pic_overlay)
        elif active_window == "无限暖暖  ":
            Nikky(hwnd, log_overlay, pic_overlay)
        elif active_window == "崩坏：星穹铁道":
            StarRail(hwnd, log_overlay, pic_overlay)
        elif active_window == "星布谷地":
            PetitPlanet(hwnd, log_overlay, pic_overlay)
        elif active_window == "MuMu安卓设备":
            log_overlay.update(title = "MuMu安卓设备: 1 重返未来 2 FGO")
            if is_key_pressed("1"):
                log_overlay.update(title = "重返未来 1999")
                Reverse1999(hwnd, log_overlay, pic_overlay)
            elif is_key_pressed("2"):
                log_overlay.update(title = "Fate/Grand Order")
                FGO(hwnd, log_overlay, pic_overlay)
        elif active_window == "Endfield":
            EndField(hwnd, log_overlay, pic_overlay)
        else:
            logging.info(f'[{hwnd}] [{active_window}]')
        time.sleep(1)

def main():
    
    windll.shcore.SetProcessDpiAwareness(2)
    if not windll.shell32.IsUserAnAdmin():
        windll.shell32.ShellExecuteW(None, "runas", sys.executable, __file__, None, 1)
        return
    
    root = tk.Tk()
    root.withdraw()  # 隐藏主窗口
    
    log_overlay = LogOverlay(root)
    pic_overlay = PicOverlay(root)
    
    def poll_exit():
        # 主线程兜底监听结束热键，任何模式下都能立即退出
        check_exit()
        root.after(200, poll_exit)
    
    poll_exit()
    
    script_thread = threading.Thread(target=game_script_thread,
                                    args=(log_overlay, pic_overlay), 
                                    daemon=True)
    script_thread.start()
    
    root.mainloop()

if __name__ == "__main__":
    main()
