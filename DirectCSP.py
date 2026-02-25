Path=r"C:\Work\CELSYS\CLIP STUDIO 1.5\CLIP STUDIO PAINT\CLIPStudioPaint.exe"

import os
import subprocess
import time
import win32gui
import win32con
import win32api

pwd="lai2 zi4 bbs.itzmx.com mian3 fei4 fen1 xiang3 fa1 xian4 fan4 mai4 ju3 bao4 cha4 ping2 tui4 kuan3 bbs.itzmx.com Always Free"


def find_window_by_title(title, timeout=2, interval=0.5):
    end = time.time() + timeout
    while time.time() < end:
        # exact match
        hwnd = win32gui.FindWindow(None, title)
        if hwnd:
            return hwnd
        # substring / case-insensitive match
        matches = []
        def enum_handler(h, l):
            if win32gui.IsWindowVisible(h):
                txt = win32gui.GetWindowText(h)
                if txt and title.lower() in txt.lower():
                    l.append(h)
        win32gui.EnumWindows(enum_handler, matches)
        if matches:
            return matches[0]
        time.sleep(interval)
    return None

def enum_child(h, lparam):
    try:
        if win32gui.IsWindowVisible(h):
            cls = win32gui.GetClassName(h)
            if cls and cls.lower().startswith("edit"):
                lparam.append(h)
    except Exception:
        pass

def main():
    if not os.path.exists(Path):
        print(f"Executable not found: {Path}")
        return

    try:
        if os.name == "nt":
            os.startfile(Path)
        else:
            subprocess.Popen([Path])
    except Exception as e:
        print("Failed to start application:", e)
        return
    
    target = "Application requires password to start"
    hwnd = find_window_by_title(target)
    if hwnd:
        try:
            win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
            win32gui.SetForegroundWindow(hwnd)
            edits = []
            

            win32gui.EnumChildWindows(hwnd, enum_child, edits)

            if edits:
                edit = edits[0]
                # set the text of the edit control
                win32gui.SendMessage(edit, win32con.WM_SETTEXT, 0, pwd)
                time.sleep(0.05)
                # send Enter
                win32api.PostMessage(edit, win32con.WM_KEYDOWN, win32con.VK_RETURN, 0)
                win32api.PostMessage(edit, win32con.WM_KEYUP, win32con.VK_RETURN, 0)
            else:
                # fallback: send characters to the window and press Enter
                win32gui.SetForegroundWindow(hwnd)
                for ch in pwd:
                    win32api.PostMessage(hwnd, win32con.WM_CHAR, ord(ch), 0)
                    time.sleep(0.01)
                win32api.PostMessage(hwnd, win32con.WM_KEYDOWN, win32con.VK_RETURN, 0)
                win32api.PostMessage(hwnd, win32con.WM_KEYUP, win32con.VK_RETURN, 0)
        except Exception:
            pass
        print(f"Found window: hwnd={hwnd}, title={win32gui.GetWindowText(hwnd)!r}")
    else:
        print(f"Window not found: {target!r}")
    return

if __name__ == "__main__":  
    main()