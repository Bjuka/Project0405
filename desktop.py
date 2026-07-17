from config import APP_REGISTRY
import subprocess
import pyautogui
import pygetwindow as gw
import win32gui
import win32con
import time

GLOBAL_SHORTCUTS = {
    frozenset(("win", "r")),
    frozenset(("win", "e")),
    frozenset(("win", "d")),
    frozenset(("alt", "tab")),
}

class Desktop:

    def __init__(self):
        self.current_window = None
        self.current_application = None

    def open_application(self, application: str) -> None:

        try:
            app = APP_REGISTRY.get(application.lower(), application)

            subprocess.Popen(app)

            # Give Windows time to create the window
            time.sleep(1)

            windows = gw.getWindowsWithTitle(application)

            if windows:
                self.current_window = windows[0].title
                self.current_application = application.lower()


            print(f"Opening {application}...")

        except FileNotFoundError:
            print(f"Application '{application}' not found.")

        except Exception as e:
            print(e)

    def focus_window(self) -> bool:

        if self.current_window is None:
            print("No active application.")
            return False

        windows = gw.getWindowsWithTitle(self.current_window)

        if not windows:
            print(f"Window '{self.current_window}' not found.")
            return False

        window = windows[0]

        try:

            if window.isMinimized:
                window.restore()

            window.activate()

        except Exception:
            # Some Windows applications (Brave, Chrome, Edge)
            # throw an exception here even though the window exists.
            pass

        time.sleep(0.5)

        return True

    def type_text(self, text: str) -> None:

        if self.focus_window():
            pyautogui.write(text, interval=0.02)

    def press_keys(self, keys: list[str]) -> None:
    
        if frozenset(keys) not in GLOBAL_SHORTCUTS:
            if not self.focus_window():
                return
    
        if len(keys) == 1:
            pyautogui.press(keys[0])
        else:
            pyautogui.hotkey(*keys)

    def close_application(self, application: str) -> None:
    
        windows = gw.getWindowsWithTitle(application)
        
        if not windows:
            print(f"Application '{application}' not found.")
            return
        
        window = windows[0]
        
        win32gui.PostMessage(window._hWnd, win32con.WM_CLOSE, 0, 0)  # WM_CLOSE
        
        if application.lower() == self.current_application:
            self.current_application = None
            self.current_window = None

    def click(self, x: int, y: int) -> None:
        pyautogui.click(x, y)

    def double_click(self, x: int, y: int) -> None:
        pyautogui.doubleClick(x, y)

    def right_click(self, x: int, y: int) -> None:
        pyautogui.rightClick(x, y)

    def move_mouse(self, x: int, y: int) -> None:
        pyautogui.moveTo(x, y, duration=0.2)