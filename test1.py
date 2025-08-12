import pyautogui
import time

time.sleep(2)

pyautogui.press('win')
time.sleep(1)

pyautogui.write('blocos de notas')
time.sleep(1)

pyautogui.press('enter')
time.sleep(2)

pyautogui.write('Ola! Um bot em Python esta escrevendo isso. :)', interval=0.1)