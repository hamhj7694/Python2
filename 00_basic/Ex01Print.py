# 인터렉티브 쉘과 다르게, 값만 쓰면 출력 안됨!
100

print(10)
print(3.14)
print(True)
print('hi')

print(100, end=', ')
print(200)

print(3+5)

# 변수 이름 만들고 값 출력하기
a=1000
print(a)

# 다른 자료와 덧셈
print(3+3.14)
print('aa'+'bb')
# print('aa'+3) #에러

# 숫자를 문자로 변환
print('aa'+str(3)) #형변환 연산자
print("a 변수 값 : "+ str(a)) #print("a 변수 값 : "+ a ) # a변수 안에 숫자 1000이 들어가 있어서.. 형변환 안하면 에러

#매번 형변환하면 힘들다... 문자열 format()기능으로 특정 위치 값 전달 -- 엔지니어링 때 많이 사용
print("{} 입니다".format(1000))
print("{}+{}={}".format(3,4,3+4))

# f스트링
print(f"{a}X{20}={a*20}")

# 여러개의 데이터 출력 기능
print(10,20,30,40) #띄어쓰기로 구분되어 출력됨
print("SAM",20,True)
print(10,'+',20,'=',10+20)