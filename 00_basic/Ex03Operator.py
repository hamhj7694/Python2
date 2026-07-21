# 연산자
# 1. 산술 연산자
a=10
b=4
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b) #나머지
print(a//b) #몫

#몫, 나머지 한번에 구하는 함수
x,y= divmod(10,3)
print(x) #몫 3
print(y) #나머지 1

print( b**2 )
print( b**3 )
print( b**(1/2) ) #10의 2분에 1 승 : 제곱근 -- 루트4
print('-'*20)

#2. 비교 연산자
print( a > b )
print( a < b )
print( a >= b )
print( a <= b )
print( a == b )
print( a != b)

#파이썬은 사람의 계산처럼 비교연산자를 연결하여 사용 가능!(범위 비교 가능)
age=25
print(20 < age < 30)
print('-'*20)

#3. 논리 연산자 (비교연산에 사용할 변수가 여러개 일 때... 즉, 조건이 여러개)
age=9
height=130
print( age > 10 and height > 120) #두 조건 모두 맞아야 True
print( age > 10 or height > 120) #둘 중 하나만 맞으면 True

# 성인이 아닌가?
print( not age>=20 )
print('-'*20)

#4. 비트 연산자 (숫자를 2진수로 만들고 각 진수의 자리끼리 논리연산 수행)
print(7 & 4)
#   111
# & 100
# --------
#   100 --> 4

print(5 | 2)
#   101
# | 010
# --------
#   111 --> 7
print('-'*20)

#5. JS에 있던 증감 연산자 ++, -- 는 없음!

#6. 복합대입 연산자 : = 와 산술연산자를 같이 사용하는 축약연산자
a=10
#3의 값에 3을 추가하기
a=a+3
print(a) #13

# 변수명을 2번 쓰기 싫다
a += 3
print(a) #16

a -= 2
print(a) #14

a *= 2
print(a) #28

a /= 7
print(a) #4

#7. 삼항연산자 - JS의 ?:가 아니고, if else 사용
b= '10보다 큽니다' if(a>10) else '10보다 작습니다'
print(b)

#8. 형변환 연산자
a='10'
# print(a+20) #에러
print( int(a) + 20 )

a= '3.14'
print( float(a) + 5.12)

print(3+5) #산술연산
print(str(3) + str(5)) #결합연산