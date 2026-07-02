import webbrowser
import urllib.parse
import pyautogui


class Browser:

    def __init__(self, desktop):
        self.desktop = desktop

    def open_url(self, url: str) -> None:

        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        webbrowser.open(url)

    def search(self, query: str) -> None:

        encoded = urllib.parse.quote_plus(query)
        url = f"https://www.google.com/search?q={encoded}"

        webbrowser.open(url)

    def new_tab(self) -> None:

        if self.desktop.focus_window():
            pyautogui.hotkey("ctrl", "t")

    def close_tab(self) -> None:

        if self.desktop.focus_window():
            pyautogui.hotkey("ctrl", "w")

    def refresh(self) -> None:

        if self.desktop.focus_window():
            pyautogui.press("f5")

    def back(self) -> None:

        if self.desktop.focus_window():
            pyautogui.hotkey("alt", "left")

    def forward(self) -> None:

        if self.desktop.focus_window():
            pyautogui.hotkey("alt", "right")