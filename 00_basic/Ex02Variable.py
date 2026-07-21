#변수 : 데이터를 저장하는 작은 공간

#자료형 -- 변수에 담을 데이터의 종류마다 명칭 있음
#파이썬의 자료형 종류
#1. 기본 자료형 : int, float, str, bool
#2. 배열 자료형 : list, tuple, dict
#3. None : Nothing

# 자료형 별 데이터의 표기모습 확인
print(10)   #int
print(3.14) #float
print(True) #bool
print('hi') #str
print()

# 변수 선언 : 변수명 = 값
a=100
print(a)

b= 5.55
print(b)

c= False
print(c)

d= "sam"
print(d)

e= 'sam'
print(d)

f= None
print(f)

# 변수 자료형 확인
print( type(a) )
print( type(b) )
print( type(c) )
print( type(d) )
print( type(e) )
print( type(f) )
print()

# 변수이기에 가지고 있는 값을 바꿀 수 있다. 자료형이 달라도 됨.
a = 'nice'
print(a)
print(type(a))

# 변수는 한번에 1개의 값만 가질 수 있다.
# 그런데 여러개 대입해도 에러 안남.
a=100,200
print(a)
print(type(a))
print(a[0])
print(a[1])

# 여러개의 변수에 여러개의 값을 한번에 대입 가능
a, b = 100, 200 # 실제로는 튜플의 구조분해 할당
print(a, type(a))
print(b, type(b))

# 당연히 개수가 같아야 함!
# a, b = 100 #에러
# a, b = 1, 2, 3 #에러

# 문자열 타입 데이터의 연산자 + * []
print("aa"+"bb")        #산술 연산 X 결합연산
print('Hello ' * 3)     #반복 연산자
s="GOOD " *5
print(s)

# 문자열 인덱실/슬라이싱 연산자 []
print( "Hello world"[1] )   #1번 인덱스 위치 한글자 추출 : 'e'
print( "Hello world"[1:7] ) #1번 7번 전까지 위치 글자 추출 : 'ello w'
print( "Hello world"[6:] )  #6번부터 끝까지 글자 추출 : 'world'
print( "Hello world"[:6] )  #처음부터 6번까지 글자 추출 : 'Hello'
print( "Hello world"[-1] )  #뒤에서부터 1글자 추출 : 'd'
print( "Hello world"[-5] )  #뒤에서부터 5번째 글자 추출 : 'w'
print( "Hello world"[:-1] ) #마지막 빼고 모두 추출 : 'Hello worl'
# 요인 변수(요인) / 종속 변수(결과) -- 보통 데이터 끝이 결과! 결과 빼고 요인만 학습시킬 대 [:-1] 많이 사용!

# 문자열데이터는 가장 많이 사용하는 데이터 유형
# 그래서 문자열이 가진 주요 기능함수들 확인
print( "{}만원".format(5000) )
print( "Hello".upper() )
print( "Hello".lower() )
print("          HI my love         ".strip()) # 양쪽 공백만 제거
print('바나나, 원숭이, 고릴라, 킹콩, 흰수염고래'.find('흰수염고래')) # 찾은 글자의 첫번째 자리 인덱스 번호
print('바나나, 원숭이, 고릴라, 킹콩, 흰수염고래'.find('you')) # -1

# csv 데이터에서 , 기준으로 글씨 분리시키기
csv= "sam,20,seoul"
values= csv.split(',')
print(values, type(values))
print(values[0], type(values[0]))
print(values[1], type(values[1]))
print(values[2], type(values[2]))

# 특정 글자가 포함되어 있는지 여부(True/False)
print( "sam" in csv )
print( "고구마" in csv )

# 문자열 데이터를 만들 때 3따옴표.. ''', """
print('''
이 안에 쓰면
써 있는 그대로 줄 바꿈 가능!
      원래 '' 안에서는 줄 바꿈 안됨!
''')

# 위 ''' 는 함수의 doc string에 활용하는 경우가 많음!(doc string : 함수를 설명하는 글씨 -- AI가 이 글씨를 확인하여 답변 가능)
# AI에게 제공하는 프롬프트를 자세히 길게 쓸 때 많이 활용
promt_eng='''
[역할]
너는 전문 데이터 분석가야.

[제한사항]
초등학생도 이해할 수 있게 분석결과를 알려줘.
'''

# 3.5버전 이상 파이썬의 자료형 힌트
score: int = 10 #score변수가 int형을 가지게 만들었다고 표시

def aaa(message:str): # 해당 변수 값 힌트
    print(message)