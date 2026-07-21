# 함수 - 코드 써있는 영역.. 함수 호출로 코드 실행

# 함수 정의
def show():
    print('Show! 끝은 없는 거야~')
    print('여기는 함수~')

show()
show()

#-----
# 파라미터 전달 받는 함수
def output(a,b):
    print('a는', a)
    print('b는', b)

output('나', '너')
# output('하나만') #에러
# output(1, 2, 3) #에러

# 혹시 같은 이름의 함수를 또 정의하면? 이전 함수는 없어짐!(JS와는 다르게 위에 코드까지는 이전 함수 동작)
def output():
    print('이건 새로 만든 output')

output()
# output(10,20) #에러

#-----
# 파라미터에 default 값 지정 가능
def display(a=1, b=2):
    print(a, b)

display(100,200)
display(100)
display()
display(b=200)

# 리턴을 해주는 함수
def sum(a,b):
    return a+b
    print('리턴 뒤는 실행 안됨')

num= sum(5,3)
print(num)

#return은 함수 영역의 실행을 멈추고 돌아가라는 키워드... return 뒤로는 실행 X
def aaa():
    print('여기는 실행 됨')
    return
    print('리턴 뒤는 실행 안됨')

aaa()

m=aaa()
print(m) # None

# 리턴 여러개 가능.. 단, 자동으로 튜플로 묶어서 리턴함
def bbb():
    return 100, 200, 300

ns = bbb()
print(ns)
n1, n2, n3 = bbb()
print(n1,n2,n3)

#-------------------------
# 1) 간단한 함수
def eee(n):
    return n*10
# 결과
num= eee(3) #30
print(num)

# 2) 람다 함수
eee= lambda n:n*10
# 결과
num= eee(6) #60
print(num)

# 두 함수는 같은 기능인데, 줄을 줄인 것임!