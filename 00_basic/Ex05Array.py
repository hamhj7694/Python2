# 파이썬 배열 [리스트, 튜플, 딕셔너리]

#1. list [] -- 값 변경/추가/삭제 가능한 리스트, 인덱스 번호 자동 부여, 중복데이터 허용
aaa=[10,20,30,40]
print(aaa) #리스트 출력하면 []로 묶어서 요소값 출력해줌

#요소값 사용
print(aaa[0])

# 요소 바꾸기
aaa[0]=100
print(aaa)

# 새로운 요소 추가하기
aaa.append(777) #가장 뒤에 삽입
aaa.insert(0, 1010) #원하는 위치에 삽입
print(aaa)

# 요소 삭제 - remove(), del, clear()
aaa.remove(100) # 가장 앞 100 삭제
#요소의 인덱스번호로 제거하고 싶으면?
del aaa[2] #3번째 요소
print(aaa)

aaa.clear() #요소 모두 삭제
print(aaa)

# 요소 개수
print(len(aaa))

#요소의 자료형이 달라도 됨.
aaa= [10, 3.14, False, 'sam']
print(aaa)

for e in aaa:
    print(e)

#리스트의 주요 기능함수들 소개 -- 실제 리스트에 영향을 줌
aaa.reverse()
print(aaa)

aaa=[4,15,7,2,16,4,10]
aaa.sort()
print(aaa)

print(aaa.index(7)) #7의 위치

print( 7 in aaa ) #aaa안에 7있나?
print( 70 in aaa )
print( 7 not in aaa )

print(aaa.count(4), "개") #aaa에 4는 몇개?

print(aaa.pop(2)) #2번방 요소를 뽑아오기(출력 결과 4)
print(aaa) #기존 리스트 aaa에서는 해당 자리 숫자가 사라짐!


aaa=[10,20,30]
bbb=[4,5,6]
aaa.extend(bbb) #aaa 배열에 bbb 요소 한방에 붙이기
print(aaa)

# + 연산자로 리스트 붙이기
ccc=[700,800,900]
print(aaa+ccc)
print(aaa) # 원본 안바뀜
aaa=aaa+ccc
print(aaa)

# 2차원 리스트
aaa= [ [10,20,30], ['a', 'b', 'c'], [400, 600, 700]]
print(aaa)
print(aaa[0])
print(aaa[2][1])

for list in aaa:
    for e in list:
        print(e, end='  ')
    print()
print()
#-------------------------------

#2. tuple () -- 값 추가/삭제/변경 불가.
bbb= (10,20,30)
print(bbb)

print(bbb[2])

# 튜플 값변경 불가
# bbb[0]=100 #에러

#-------------------------------

#3. dict {} -- index 번호 대신 식별자 key를 사용하는 배열.. 값 추가/삭제/변경 가능
ccc= {'name':'sam', 'age':20, 'address':'seoul'}
print(ccc)

# 각 요소 사용 (인덱스 번호 대신.. 키 사용)
print(ccc['name'])
print(ccc['age'])
print(ccc['address'])

ccc['age']=70
print(ccc)

ccc['email']='aa@aa.com'
print(ccc)

# remove 는 없음

# 해당 항목만 삭제
del ccc['email']
print(ccc)

# 전부 지우기
ccc.clear()
print(ccc)

ccc= {'name':'함형준', 'age':27, 'address':'부산'}
# 특정 요소 식별자가 있는지 확인하기
if 'name' in ccc:
    print('이름:', ccc['name'])

#존재하지 않는 식별자를 사용하면 에러!
#에러 방지하기 위해 위 if 사용할 수 있음

#if문으로 매번 검사하기 귀찮으면 ..get()함수 사용!
print(ccc.get('name'))
print(ccc.get('tel')) # None -- 에러 아님...

# 반복문으로 요소값들 가져오기
for key in ccc: #식별자가 전달된다.
    print(ccc[key])

print( type(aaa) )
print( type(bbb) )
print( type(ccc) )