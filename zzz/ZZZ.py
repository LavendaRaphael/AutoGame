from winlib import get_window_title, is_key_pressed, skipping, capture_mode, press_key
import time

def gamemode(hwnd, log_overlay):
    mode = log_overlay.mode

    log_overlay.update(mode = "游戏模式 退出 ]")
    while True:
        press_key('Q')
        press_key('VK_SPACE')
        press_key('A')
        press_key('D')
        if is_key_pressed("]"):
            log_overlay.update(mode = mode)
            break

def juqing(hwnd, log_overlay, pic_overlay, juqingmode=1):
    mode = log_overlay.mode
    if juqingmode == 1:
        log_overlay.update(mode = "剧情模式 退出 ]")
    elif juqingmode == 2:
        log_overlay.update(mode = "跳过模式 退出 ]")

    pic_list = []

    if juqingmode == 2:
        pic_list = [
            {
                'pic':'ZZZ/pic/skip_2450_60_50_50.png',
                "picxy": (2450, 60), 'picwh': (50, 68),
                'actions': [
                    {'click': ('VK_LBUTTON', (100,50))},
                ],
            },
        ]

    pic_list += [
        {
            'pic':'ZZZ/pic/1x_2330_70_50_50.png'    ,
            "picxy": (2330, 70), 'picwh': (50, 50),
            'actions': [
                {'click': ('VK_LBUTTON', (55,55))}
            ],
        },
        {
            'pic':'ZZZ/pic/skipdark_2450_80_50_50.png'    ,
            "picxy": (2450, 62), 'picwh': (50, 68),
            'actions': [
                {'press': '1'},
                {'press': 'VK_SPACE'}
            ],
        },
        {
            'pic':'ZZZ/pic/arrow_2170_1140_40_40.png'  ,
            "picxy": (2170,1140), 'picwh': (40,40+(1276-1140)),
            'actions': [
                {'click': ('VK_LBUTTON', (100,50))}
            ],
        },
        {
            'pic':'ZZZ/pic/skip_2450_60_50_50.png'    ,
            "picxy": (2450, 60), 'picwh': (50, 68),
            'actions': [
                {'press': 'VK_SPACE'}
            ],
        },
        {
            'pic':'ZZZ/pic/op1_820_780_50_50.png'      ,
            "picxy": (820 ,780 ), 'picwh': (50 ,50+(874-780)),
            'actions': [
                {'press': '1'}
            ],
        },
        {
            'pic':'ZZZ/pic/menu_2460_260_50_50.png'    ,
            "picxy": (2460,260 ), 'picwh': (50,50),
            'actions': [
                {'press': 'VK_SPACE'}
            ],
        },
        {
            'pic':'ZZZ/pic/skipyes_1480_1030_50_50.png'    ,
            "picxy": (1480,1030 ), 'picwh': (50,50 ),
            'actions': [
                {'click': ('VK_LBUTTON', (100,50))}
            ],
        },
        {
            'pic': 'black',
            'method': 'color',
            'spec': 0.8,
            "picxy": (0,0), 'picwh': (2880, 1800 ),
            'actions': [
                {'press': 'VK_SPACE'}
            ],
        },
    ]

    skipping(log_overlay, pic_overlay, hwnd, pic_list)
    log_overlay.update(mode = mode)

def ZZZ(hwnd, log_overlay, pic_overlay):
    log_overlay.update(mode = "模式 剧情 ; 跳过 , 捕获 [ 游戏 .")
    while True:
        hwnd_x, _ = get_window_title()
        if hwnd_x != hwnd:
            break
        if is_key_pressed(";"):
            juqing(hwnd, log_overlay, pic_overlay)
        elif is_key_pressed(","):
            juqing(hwnd, log_overlay, pic_overlay, juqingmode=2)
        elif is_key_pressed("["):
            capture_mode(hwnd, log_overlay)
        elif is_key_pressed("."):
            gamemode(hwnd, log_overlay)
        time.sleep(0.2)
