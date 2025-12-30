import keyboard
import pyautogui
import time
import threading
import os
import pygetwindow as gw
import pyperclip

# Action Executors
def execute_copy():
    pyautogui.hotkey('ctrl', 'c')

def execute_paste():
    pyautogui.hotkey('ctrl', 'v')

def execute_screenshot():
    # Save to Pictures or similar
    pictures_dir = os.path.join(os.path.expanduser('~'), 'Pictures', 'SmartAssistant')
    if not os.path.exists(pictures_dir):
        os.makedirs(pictures_dir)
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    filename = os.path.join(pictures_dir, f"screenshot_{timestamp}.png")
    pyautogui.screenshot(filename)
    print(f"Screenshot saved to {filename}")

def execute_undo():
    pyautogui.hotkey('ctrl', 'z')

def execute_save():
    pyautogui.hotkey('ctrl', 's')

def execute_zoom_in():
    pyautogui.hotkey('ctrl', '+')

def execute_zoom_out():
    pyautogui.hotkey('ctrl', '-')

def open_notepad():
    os.system("notepad")

def get_active_window_title():
    try:
        win = gw.getActiveWindow()
        if win:
            return win.title
        return ""
    except:
        return ""

ACTION_MAP = {
    "copy": execute_copy,
    "paste": execute_paste,
    "screenshot": execute_screenshot,
    "undo": execute_undo,
    "save": execute_save,
    "zoom_in": execute_zoom_in,
    "zoom_out": execute_zoom_out,
    "open_notepad": open_notepad
}

class ShortcutManager:
    def __init__(self):
        self.active_shortcuts = {}
        self.running = False

    def register_shortcuts(self, shortcuts_list):
        """
        shortcuts_list: List of dicts with 'key' and 'action'
        """
        keyboard.unhook_all()
        self.active_shortcuts = {}

        # Default Master Shortcut - Ctrl+Space to trigger something (maybe log for now)
        keyboard.add_hotkey('ctrl+space', lambda: print("Master Shortcut Triggered!"))

        for s in shortcuts_list:
            key_combo = s['key']
            action_name = s['action']
            
            if action_name in ACTION_MAP:
                handler = ACTION_MAP[action_name]
                try:
                    keyboard.add_hotkey(key_combo, handler)
                    self.active_shortcuts[key_combo] = action_name
                    print(f"Registered {key_combo} -> {action_name}")
                except Exception as e:
                    print(f"Failed to register {key_combo}: {e}")

    def stop(self):
        keyboard.unhook_all()
        self.running = False

    def get_registered(self):
        return self.active_shortcuts

# Singleton instance
manager = ShortcutManager()

def update_shortcuts(shortcuts):
    # Convert Pydantic models to dicts
    data = [s.dict() if hasattr(s, 'dict') else s for s in shortcuts]
    manager.register_shortcuts(data)

def start_listening():
    # Keyboard library listens automatically in background
    pass
