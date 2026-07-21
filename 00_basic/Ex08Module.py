# 모듈: 특정 기능을 모아놓은 폴더/파일 라이브러리

#1. 표준 모듈: 파이썬에 내장된 모듈. 별도 다운 설치 필요 X -- 표준 함수와 다르게, 기능을 사용하려면 import 필요
#2. 외부 모듈: 별도 다운로드 설치 필요(pip install ____)

# 표준함수 중 많이 사용하는 모듈 몇가지
#1) math 모듈 : 수학적 연산 기능 가진 모듈
import math
print(math.cos(1)) #cosine 함수
print(math.floor(3.7)) #소수점 내리기 [바닥] -- 반올림 아님
print(math.ceil(3.2)) #소수점 올리기 [천장] -- 반올림 아님
# 반올림은 표준함수 round() 사용

# 모듈명을 매번 풀네임으로 쓰기 힘듬..
import math as m
print(m.pow(4,2)) # 4의 2제곱

# 모듈 안에서 자주 사용하는 함수를 더 간단히 사용하기 위해..
from math import floor, cos, pow
print(floor(3.8))
print()

#2. random 모듈 : 랜덤값을 만들어 주는 기능
import random
print( random.random() ) # 0.0 ~ 0.99999999...
print( random.randrange(10) ) # 0 ~ 9 -- 10개의 랜덤 박스 중에...
print( random.randrange(5, 16) ) # 5 ~ 15

# 리스트의 값 중 1개 랜덤하게 뽑기
aaa=[10, 20, 30, 40, 50]
print( random.choice(aaa) ) # 리스트에서 1개 초이스
print( random.sample(aaa, 3) ) # 리스트에서 3개 샘플

# 로또 번호 추천
lotto = list(range(1,46)) #range로 1~45 리스트 만들기
print(lotto)
nums= random.sample(lotto,6)
nums.sort()
print('당첨예상번호:', nums)

for i in range(5):
    nums= random.sample(lotto,6)
    nums.sort()
    print('당첨예상번호:', nums)

#3. os 모듈 : 운영체제와 관련된 기능 모듈 (파일 경로에 많이 사용)
import os
print('현재 운영체제:', os.name)
print('현재 작업 폴더:', os.getcwd())
print('현재 폴더 목록:', os.listdir())

#폴더 만들기
# os.mkdir('image') # 폴더가 이미 있으면 에러
if not os.path.isdir('image'): # 없으면
    os.mkdir('image') # 만들어라

if os.path.isdir('image'): # 있으면
    os.rmdir('image') # 삭제하라

# 4. datetime 모듈 : 날짜와 시간
import datetime

# 현재 날짜와 시간 얻어오기
now = datetime.datetime.now()
print(now)
print(now.year, now.month, now.day, now.hour, now.minute, now.second)

# 특정 날짜 변경하기
future= now.replace(year=(now.year+1))
print(future)

# 5. urllib 모듈 : 네트워크 작업 관련
from urllib import request # urllib 안에 있는 하위 모듈 request import

url= request.urlopen('https://testham.dothome.co.kr/omechu/index.html')
data= url.read()
print(data)
print('-'*30)
print(data.decode('UTF-8'))
print('+'*50)

####################################################
# 외부모듈 사용 : pip install

#1) requests - 네트워크작업을 urllib 보다 편하게 해주는 모듈
import requests
response= requests.get('https://testham.dothome.co.kr/omechu/index.html')
print(response.text)

# 2) Beautiful Soup 모듈 : HTML 문서를 분석(파싱)해주는 모듈 -- 웹 스크래핑할 때 필수
# pip install beautifulsoup4
from bs4 import BeautifulSoup
soup= BeautifulSoup(response.text, "html.parser") #파싱할 HTML 글씨

# --- 선생님 링크 기준 ---
#id가 "aa"인 요소를 선택하여 src속성값을 추출
img= soup.select_one('#aa') #css 선택자
print( img['src'] )
print()

#p 요소들 모두 선택하여 글씨 추출
for p in soup.select('p'):
    print(p.string)