# 알람창을 띄우는 기능
import pyautogui

#카운트 다운가능
pyautogui.countdown(3) #터미널창에 3 2 1 표시

#1. 간단한 다이얼로그
pyautogui.alert('이것은 경고창입니다!', '경고') #메시지, 제목

#2. 사용자 선택 다이얼로그 [확인]/[취소]
answer=pyautogui.confirm('금연 다짐을 다시 하시겠습니까?', '선택')
print(answer)

#3. 사용자 입력 다이얼로그
age= pyautogui.prompt('나이를 입력하세요', '나이 입력')
print(age)

#3.1 비밀번호 입력 다이얼로그
pw= pyautogui.password('암호를 입력하세요')
print(pw)

#----------------------

#4. 파일 탐색기(explorer)를 실행하기 [단축키 : win + e]
pyautogui.hotkey('win','e')

import time
time.sleep(1)

#특정 폴더로 이동
pyautogui.hotkey('alt','d')
pyautogui.write('C:/Users/mbc/MBCA/4.Python2/01_RPA/02_desktop')
time.sleep(1)
pyautogui.press('enter')
time.sleep(2)

# 폴더 안에 특정 파일 형식의 파일들을 클릭할 수 있게!