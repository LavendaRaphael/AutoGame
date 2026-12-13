from winlib import capture, capture_mode, click_mouse, find_pic, get_window_title, is_key_pressed, skipping
import time

def juqing(hwnd, log_overlay, pic_overlay):
    mode = log_overlay.mode
    log_overlay.update(mode = "剧情模式 退出 ]")
    pic_list = [
        {
            'pic':'PetitPlanet/pic/select_1922_1100_50_100.png', 
            "picxy": (1922,1100),'picwh':(50,100), 
            'actions': [
                {'sleep': 0.5},
                {'click': ('VK_LBUTTON', (100,50))},
            ],
            'spec': 0.999
        },
        {
            'pic':'PetitPlanet/pic/dialog_2032_1358_100_100.png', 
            "picxy": (2032,1358),'picwh':(100,100), 
            'actions': [
                {'press': 'VK_SPACE'}
            ],
            'spec': 0.999
        },
    ]
    skipping(log_overlay, pic_overlay, hwnd, pic_list)
    log_overlay.update(mode = mode)
def fish_mode(hwnd, log_overlay, pic_overlay):
    mode = log_overlay.mode
    log_overlay.update(mode = "钓鱼模式 退出 ]")
    pic_dict = {
        'fish': {
            'pic':'PetitPlanet/pic/fish_2700_1650_100_100.png', 
            "picxy": (2700,1650),'picwh':(100,100), 
            'spec': 0.999
        },
        'yugan': {
            'pic':'PetitPlanet/pic/yugan_2750_1400_50_50.png', 
            "picxy": (2750,1400),'picwh':(50,50), 
            'spec': 0.999
        },
    }
    while True:
        if is_key_pressed("]"):
            break
        tof = False
        while not tof:
            image = capture(hwnd)
            tof, loc = find_pic(pic_dict['fish'], image, log_overlay, pic_overlay=pic_overlay)
        log_overlay.update(text='钓鱼中...')
        while tof:
            image = capture(hwnd)
            tof, loc = find_pic(pic_dict['fish'], image, log_overlay, pic_overlay=pic_overlay)
        log_overlay.update(text='拉线...')
        click_mouse('VK_LBUTTON', downup="down")
        while not tof:
            image = capture(hwnd)
            tof, loc = find_pic(pic_dict['yugan'], image, log_overlay, pic_overlay=pic_overlay)
        log_overlay.update(text='结束...')
        click_mouse('VK_LBUTTON', downup="up")

    log_overlay.update(mode = mode)
def PetitPlanet(hwnd, log_overlay, pic_overlay):
    log_overlay.update(mode = '剧情模式 ; 钓鱼模式 ,')
    while True:
        hwnd_x, _ = get_window_title()
        if hwnd_x != hwnd:
            break
        if is_key_pressed(";"):
            juqing(hwnd, log_overlay, pic_overlay)
        elif is_key_pressed("["):
            capture_mode(hwnd, log_overlay)
        elif is_key_pressed(","):
            fish_mode(hwnd, log_overlay, pic_overlay)
        time.sleep(0.2)
