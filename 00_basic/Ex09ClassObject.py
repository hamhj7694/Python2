# 클래스와 객체

# 클래스 : 연관있는 변수와 기능을 묶어놓은 설계도
# 객체   : class 설계도를 기반으로 실제 메모리에 만들어진 제품

# 즉, 제품을 만들어야 기능을 사용하듯.. 클래스를 객체로 만들어야 동작.

#1. 클래서 선언
class Person:
    # 멤버 변수(생성자 함수 안에서 만들어야 함)
    def __init__(self, name='익명', age=0, address='연고지 없음'): # 객체 설정
        self.name= name
        self.age= age
        self.address=address

    # 멤버 함수(클래스 안에 모든 함수는 무조건 self가 파라미터로 있어야 함)
    def show(self):
        print('----------------')
        print('이름:',self.name)
        print('나이:',self.age)
        print('나이:',self.address)
        print('----------------')

p= Person('함형준', 27, '서울') #객체 생성.. 멤버값 전달
p.show()

p2= Person('김지환', 22, '부산')
p2.show()

p3= Person() # 파라미터 비면 에러.. -- 에러 안나게 하려면 파라미터에 디폴트 값 넣어두기!
p3.show()

#3. 상속 (다른 클래스 설계도면을 그대로 가져와서 새로운 멤버만 추가)
# [이름, 나이, 주소, 전공] -- 위 Person에 이미 [이름, 나이, 주소] 있음
class Student(Person):
    def __init__(self, name, age, address, major):
        # name, age, address는 부모 생성자 불러서 값 전달하기
        super().__init__(name,age,address)
        #[전공] 만 새로 만들기
        self.major= major

    def show(self):
        super().show()
        print('major:', self.major)

stu= Student('hong', 26, '인천', 'AI')
stu.show()