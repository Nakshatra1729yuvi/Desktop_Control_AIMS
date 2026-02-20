import pyautogui
import screen_brightness_control as sbc

def execute_action(action):
    if action == "volume_up":
        pyautogui.press("volumeup")

    elif action == "volume_down":
        pyautogui.press("volumedown")

    elif action == "brightness_up":
        current = sbc.get_brightness()[0]
        sbc.set_brightness(min(current + 10, 100))

    elif action == "brightness_down":
        current = sbc.get_brightness()[0]
        sbc.set_brightness(max(current - 10, 0))