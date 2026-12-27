import time 
from pathlib import Path
import pyautogui

def SendMessage():
    time.sleep(4)
    text = open(Path(__file__).with_name('message.txt'))
    for each_line in text:
        pyautogui.typewrite(each_line)
        pyautogui.press('enter')
SendMessage()