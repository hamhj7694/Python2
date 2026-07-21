#키보드 조작
import pyautogui

#메모장 앱을 실행해 그 안에 글씨 쓰게 하기
window= pyautogui.getWindowsWithTitle('제목 없음')[0]
window.activate()

#메모장에 클릭하여 글씨 입력상태로 만들 시간을 확보하기 위해..
pyautogui.sleep(2)

#1. 글쓰기
# pyautogui.write('Nice')
# pyautogui.write("Jihwan-hyung failed! He's undergoing treatment!", interval=0.1) # 타자 적히듯이!

# 한글 안되는데... 꼼수 가능
pyautogui.write('rlawlghks gudsla rmadus tlfvo!', interval=0.05)

#2. enter, shift, ctrl 등 키보드 특수키를 사용하려면.. write() 대신 .press()
# pyautogui.sleep(1)
# pyautogui.write('enter') #한글로 적힘
pyautogui.sleep(1)
pyautogui.press('enter') #엔터키 눌림

pyautogui.sleep(1)
pyautogui.press('up')

#3. ctrl+c 같은 단축키 사용해보기!
pyautogui.sleep(1)
pyautogui.press('numlock')
pyautogui.hotkey('shift','end')
pyautogui.hotkey('ctrl', 'c')
print('복사 완료!')
pyautogui.press('numlock')

pyautogui.sleep(1)
pyautogui.press('down')
pyautogui.hotkey('ctrl', 'v')

#4. 한글 쓰기를 위한 우회.. 방법.. 클립복사 기법
#실습의 편의를 위해 메모장 새탭 열어 작성 (컨트롤 n)
pyautogui.sleep(2)
pyautogui.hotkey('ctrl', 'n')
pyautogui.sleep(1)

#한글 복사해 붙이는 방법... 추가 모듈 필요 pyperclip
#영어처럼 인터벌을 주어서... 타자 써지듯이 하고 싶다면? 개발자가 직접 기능을 구현해야 함.
import time
import pyperclip

def slow_type_hangul(text, interval=0.25):
    for char in text: #문자열에서 한글자 씩...
        pyperclip.copy(char)            #한글자 복사
        pyautogui.hotkey('ctrl', 'v')   #붙여넣기
        time.sleep(interval)

#사용 해보기
slow_type_hangul('금연하세요! 건강해져요~', interval=0.05)
pyautogui.press('enter')
pyautogui.press('enter')

slow_type_hangul('포기하지 않는 남자!')
pyautogui.press('enter')

#업무 내역 리스트
task_done= ['대리점 압박', '물건 강매', '매출계산', '순이익 숨기기']
for task in task_done:
    slow_type_hangul(task, interval=0.05)
    pyautogui.press('enter')

slow_type_hangul('-'*20, interval=0.01)
pyautogui.press('enter')
pyautogui.press('enter')

slow_type_hangul('내일 수행 내용')
pyautogui.press('enter')

task_done= ['금연 다짐하기', '담배 버리기']
for task in task_done:
    slow_type_hangul(task, interval=0.05)
    pyautogui.press('enter')