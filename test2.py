import pyautogui
import time

time.sleep(2)

pyautogui.press('win')
time.sleep(1)

pyautogui.write('Navegador Opera GX', interval=0.1)
time.sleep(1)

pyautogui.press('enter')
time.sleep(3)

pyautogui.write('gmail.com', interval=0.1)
time.sleep(1)

pyautogui.press('enter')