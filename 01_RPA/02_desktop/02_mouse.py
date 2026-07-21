import pyautogui

#1. 특정 위치로 마우스 커서를 이동
# pyautogui.moveTo(100,100) # 빠르게 확! 이동함

#2. 이동하는데 시간이 걸리게 함.
# pyautogui.moveTo(100,100, duration=3) #3초 동안 해당 위치로 이동

#3. 상대좌표로 이동
# pyautogui.moveTo(200,200, duration=1)
# pyautogui.move(20,20,duration=0.25) # 현재위치 기준.. 20, 20 이동
# pyautogui.move(20,20,duration=0.25) # 현재위치 기준.. 20, 20 이동
# pyautogui.move(20,20,duration=0.25) # 현재위치 기준.. 20, 20 이동
# pyautogui.move(20,20,duration=0.25) # 현재위치 기준.. 20, 20 이동


# 현재 마우스 좌표 출력해보기
# print(pyautogui.position()) #point(x=000, y=000)
# pos= pyautogui.position()
# print('x축:', pos[0])
# print('y축:', pos[1])
# print('x축:', pos.x)
# print('y축:', pos.y)

#클릭
# pyautogui.click()

#특정 위치로 가서 클릭

# pyautogui.click(25,253, duration=2)

# 클릭 횟수 지정
# pyautogui.click(168,275, duration=2, clicks=3)

# 클릭 횟수 지정에 제한은 없음... 그림판에 점섬 그리기
# pyautogui.sleep(5) #5초 멈추게
# pyautogui.click(1272,1055,duration=1)
# pyautogui.click(100, 300, clicks=500)

# 마우스 드래그
# pyautogui.moveTo(600,500,duration=1)
# pyautogui.drag(100,10,duration=2) #상대좌표
# pyautogui.dragTo(700,550,duration=1)

# 마우스 스크롤
pyautogui.moveTo(600,500,duration=1)
pyautogui.scroll(600) #양수 위, 음수 아래