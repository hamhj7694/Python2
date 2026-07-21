# 제어문

# 1. 조건문 if, if else, if elif - JS와 다르게 {}중괄호 사용 X : 들여쓰기로 영역 구분

age= 15
if(age<20):
    print('미성년')
print('if문 밖입니다!')

# if-else
age= 25
if(age<20):
    print('꺼져!')
else:
    print('환영합니다! 문나이트입니다!')

# if-elif
score=75
if(score>=90):
    print('A')
    print('완벽해요!')
elif(score>=80):
    print('B')
    print('잘했어요~')
elif(score>=70):
    print('C')
    print('준수하네요')
elif(score>=60):
    print('D')
    print('분발하세요')
else:
    print('F')
    print('너무하십니다...')

# 특이한 키워드 pass -- 개발 중 잠시 미완성 일때 사용
a=100
if(a<100):
    print('100보다 작네')
elif(a<200):
    pass
else:
    pass
# 먼저 구조를 만들고 세부내용을 작성할 때 유용

#if 조건식의 소괄호() 생략 가능
if a<10:
    print('10보다 작음')
elif a<20:
    print('10보다 크고 20보다 작음')

print('='*30)

#2. 분기문 match-case (새로 생긴 문법)
menu=1
match menu:
    case 1:
        print('메뉴1')
    case 2:
        print('메뉴2')
    case 3|4: #3 또는 4
        print('3 또는 4 메뉴 입니다!')
    
    case _: #_는 와일드 case -- 위 경우 말고 나머지 전부 다
        print('없는 메뉴입니다')
print()

#3. 반복문 while
a=0
while(a<5):
    print('aaa')
    a+=1

level=1
while True:
    print('level:', level)
    level+=1
    if level > 10:
        break

# 4. for문 -- 소괄호() 쓰면 에러 (대량의 데이터를 요소 개수만큼 반복 수행)
list_a=[10,20,30,40,50]
for n in list_a:
    print(n)

# 0부터 9까지 숫자 반복하고 싶으면?
for n in range(10): 
    print(n) # 0~9까지 숫자 만들어줌

for n in range(5,10): 
    print(n) # 5~9 까지

for n in range(1,51,2):
    print(n, end=' ') # 1부터 51까지 2씩 증가

print()
for n in range(10,0,-1):
    print(n, end=' ') # 10부터 0까지 -1씩

print()
# 기타 제어문 : break, continue
for n in range(1,11):
    if n==5:
        break # 현재 번호에 끝내기!
    print('n:',n)

for n in range(1,11):
    if n==5:
        print('5 대신 이 글자가 출력됩니다!')
        continue # 현재 번째 작업을 더이상 하지 않고 다음 번호로 넘어가기
    print('n:',n)

