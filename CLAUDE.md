# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Auto-farming bot for multiple gacha games on Windows (2880x1800 resolution only). It captures the active game window, matches on-screen elements via OpenCV template matching, YOLO object detection, OCR, or color detection, then simulates keyboard/mouse input to automate story progression and farming.

## Architecture

```
autogame.py          → Entry point. Main loop detects active window title → dispatches to game module.
winlib.py            → Core library: window capture (PrintWindow), input simulation (SendInput),
                        image matching (cv2/yolo/ocr/color), Tkinter debug overlays.
ZZZ/ZZZ.py           ─┐
StarRail/StarRail.py  │ Each game module defines:
FGO/FGO.py            ├─ A main function (named after the game) called from autogame.py
Reverse1999/...       │   that loops, listening for keyboard hotkeys.
InfinityNikky/...     │─ A `juqing()` (剧情) function with a `pic_list`: ordered template
EndField/EndField.py ─┘   matches → actions. Some games define additional modes.
cap/clip.py           → Utility: from a folder of screenshots, diff them all to isolate a
                        stable UI element and export it as a BGRA template with alpha mask.
cap/ocr.py            → Utility: test OCR on a screenshot to find text coordinates.
yolo/train.py         → Train YOLOv11 on custom dataset to detect UI elements.
yolo/dataset/         → Labeled dataset (single class: `log`) for YOLO training.
```

## Core pattern: `skipping()` loop

Every game mode is a `pic_list` passed to `skipping(log_overlay, pic_overlay, hwnd, pic_list)`. The loop:
1. Captures the game window each tick
2. Iterates through `pic_list` entries in order — first match wins
3. For the matched entry, executes its `actions` sequentially (click/press/sleep/break)
4. `break` exits the loop entirely (e.g., to stop a farm run)
5. Pressing `]` manually exits; if the window handle changes, it also exits

Each `pic_list` entry:
```python
{
    'pic': 'path/to/template.png',  # or 'black' for color, or text for OCR
    'picxy': (x, y),                # top-left of search region
    'picwh': (w, h),                # search region size
    'spec': 0.985,                  # confidence threshold (default 0.985)
    'method': 'cv2',                # 'cv2' (default), 'yolo', 'color', 'ocr'
    'model': yolo_model,            # required if method='yolo'
    'actions': [
        {'click': ('VK_LBUTTON', (offset_x, offset_y))},
        {'press': 'VK_SPACE'},
        {'sleep': 0.5},
        {'break': 1},
    ]
}
```

## Image matching methods

| Method   | When to use                                    |
|----------|------------------------------------------------|
| `cv2`    | Static UI elements with transparent background (default) |
| `yolo`   | Variable-position elements (trained model required) |
| `color`  | Detect black/fade-to-black screens (`pic: 'black'`) |
| `ocr`    | Detect specific text in a region (uses RapidOCR) |

## Keyboard controls (in-game)

| Key | Action                             |
|-----|------------------------------------|
| `;` | Start story/剧情 mode              |
| `[` | Enter capture/screenshot mode      |
| `]` | Exit current mode                  |
| `\` | End the whole program (works in every mode; key set by `EXIT_KEY` in `winlib.py`) |
| `,` | Start rush/farm mode (FGO only)    |
| `1` | Select Reverse1999 (MuMu emulator) |
| `2` | Select FGO (MuMu emulator)         |

## Running

```bash
python autogame.py
```

Requires admin privileges (auto-elevates via `ShellExecuteW runas`). The app shows a transparent tkinter overlay at the bottom of the screen logging matched templates and current mode.

## Template image naming convention

Template files are named descriptively: `{element}_{x}_{y}_{w}_{h}.png` where the coordinates are the position on a 2880x1800 screen. This makes it easy to identify the search region without opening the file.

## Dependencies

- `opencv-python` — template matching, image processing
- `numpy` — array operations
- `ultralytics` — YOLO model inference and training
- `rapidocr-onnxruntime` — OCR text recognition
- `Pillow` — image conversion for tkinter overlays

## Adding a new game

1. Create a folder `GameName/` with a `pic/` subfolder for template images
2. Create `GameName/GameName.py` following the standard pattern:
   - Import from `winlib`
   - Define a `juqing(hwnd, log_overlay, pic_overlay)` function with its `pic_list`
   - Define the main dispatch function `GameName(hwnd, log_overlay, pic_overlay)` that listens for hotkeys
3. Import and add the game to `autogame.py`'s window title detection chain
