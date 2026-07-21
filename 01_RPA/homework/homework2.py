# 폴더 안에 특정 파일 형식의 파일들을 클릭할 수 있게!

import pyautogui
import time

pyautogui.hotkey('win', 'e')
time.sleep(1)

pyautogui.hotkey('alt','d')
pyautogui.write(r'C:\Users\mbc\MBCA\4.Python2\01_RPA\homework')
time.sleep(4)
pyautogui.press('enter')
time.sleep(1)

pyautogui.hotkey('ctrl', 'f')


#-----------

icons= pyautogui.locateAllOnScreen('./homework/img/icon.png')

for icon in icons:
    pyautogui.click(icon, duration=1, clicks=2)