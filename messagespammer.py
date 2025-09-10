import pyautogui
import time
import pyperclip
from openai import OpenAI


time.sleep(1) 
for i in range(1,101):
    sc=str(i)+"). Hello"
    pyperclip.copy(sc)
    pyautogui.click(745,971)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(1)
    pyautogui.click(1832, 976)

