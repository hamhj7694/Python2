#네트워크 작업을 쉽게 구현하도록 해주는 외부 모듈 request

#0.설치
#pip install requests

#1.모듈 사용
import requests


#------------------------------------------------------
#1] 일반 텍스트 데이터 읽기
response= requests.get('https://mbca2026aix.dothome.co.kr/webdata/aaa.txt')
print(response.status_code) #200(OK), 404(파일없음), 403(권한없음)
print(response.text) #인코딩 이미 되어 있음.
print('-'*30)


#------------------------------------------------------
#2] GET 방식으로 서버에 데이터를 전송하고 응답받기
data= {'title':'GET 테스트', 'msg':'이것은 get방식입니다!'}
url= 'https://mbca2026aix.dothome.co.kr/webdata/bbb.php'

response2= requests.get(url, params=data)
print(response2.text)
print('-'*30)


#------------------------------------------------------
#3] POST 방식으로..
data2= {'title':'안녕하세요', 'msg':'반가워요 POST 실습입니다'}
url2= 'https://mbca2026aix.dothome.co.kr/webdata/ccc.php'

response3= requests.post(url2, data=data2)
print(response3.text)
print('-'*30)


#------------------------------------------------------
#4] 서버의 csv 형식의 파일데이터 읽어보기
response4= requests.get('https://mbca2026aix.dothome.co.kr/webdata/student.csv')
# print(response4.text)

# csv 데이터를 , 기준으로 추출 (csv 분석 parse)
# csv는 한줄 단위로 데이터 분리
rows= response4.text.split('\n')
# print(len(rows))

# 첫번째 줄은 제목줄.. 출력 모양 만들어 보기
print('='*70)
labels=rows[0].split(',')
for label in labels:
    print(label, end='\t\t')
print()
print('-'*70)

#나머지 학생들의 값들을 같은 방식으로 출력
for idx in range(1,len(rows)): #1 ~ 마지막
    values= rows[idx].split(',')
    for v in values:
        print(v, end='\t\t')
    print()
print('='*70)
print()

#csv 말고 tsv 라는 문서형식도 존재. 꽤 사용... tab으로 구분됨. [tab seprated values]
#이 데이터도 위 방식처럼 parse 가능
#데이터의 의미를 파악하기 어려움... 그래서 등장한 xml, json 형식

#------------------------------------------------------
#5] 서버의 덷이터가 XML 데이터인 경우. parsing
response5= requests.get('https://mbca2026aix.dothome.co.kr/webdata/student.xml')
# print(response5.text)

#xml 데이터를 분석해 원하는 정보 추출
#xml 형식의 문자열 분석해주는 표준모듈
import xml.etree.ElementTree as ET

#ET 다룰 때 쓰는 구성물 용어 : 최상위.. 요소트리(ElementTree), 요소(Element), 속성(Attrubute), 글씨(Text) -- HTML 돔트리랑 유사

# xml 형식의 문자열로 부터 ElementTree 객체를 만들고 최상위 요소(student.xml)를 참조
root= ET.fromstring(response5.text)

# root 요소안에 있는 자식요소들 중 item 이라는 태그를 가진 요소를 모두 찾기(학생 정보들)
items= root.findall('item') #리스트로 반환
print(len(items)) #3

# items 리스트 안에 있는 각 item의 [이름, 나이, 전공, 주소] 요소 찾아 값 추출
for item in items:
    name= item.find('name').text
    age= item.find('age').text
    major= item.find('major').text
    address= item.find('address').text

    print(name, age, major, address)
print('='*70)
print()

# 현업에서는 BeautifulSoup 외부모듈 사용하는 사람도 많음

#-----------------------------------------------------
#6] json 데이터 parsing (AI 표준 통신 형식으로 활용됨)
response6= requests.get('https://mbca2026aix.dothome.co.kr/webdata/student.json')
# print(response6.text)

# json의 멤버값 = 프로퍼티... 여러개니까 프로퍼티스 properties (3개)
# data 안에 또 다른 json 들이 리스트처럼 있다... 

# {
#     "data_title":"student info", 
#     "total_count":3,
#     "data":[
#         {"name":"sam", "age":20, "major":"AI", "address":"seoul"},
#         {"name":"robin", "age":25, "major":"Data Science", "address":"incheon"},
#         {"name":"hong", "age":23, "major":"web development", "address":"busan"}
#     ]
# }

# json 문자열의 properties를 통해 값들 추출
# json 문자열을 파이썬의 딕셔너리로 변환해야 함! -- 이걸 해주는 표준모듈이 있음
import json
students= json.loads(response6.text) #서버에 스트리밍 된 데이터를 텍스트로 가져와서 읽을 때는 loads
# 본인 컴퓨터 파일을 경로로 열어 읽을 때는 load

# dict 타입이 되었음 .. 식별자(key) 이용해서 추출
data_title= students['data_title']
total_count= students['total_count']
print(data_title, '||', total_count)

items= students['data']
for item in items:
    print(item['name'], item['age'], item['major'], item['address'])
print('='*70)
print()

#-----------------------------------------------------
#7] 서버에 데이터와 파일 전송하기
url= 'https://mbca2026aix.dothome.co.kr/webdata/upload.php'

#보낼 데이터(문자열, 파일)를 종류별로 따로 포장해서 전송
data= {
    'title':'파일 업로드 테스트',
    'msg':'파이썬으로 데이터를 전송해 봅니다.'
}

files={
    'img': open('./우사기.jpg', 'rb') #파일의 2진수(binary - byte) 데이터 전송 -- 바이너리로 읽어주세요~ 리드바이너리 rb
}

# files={
#     ('img[]': open('./aaa.png', 'rb')),
#     ('img[]': open('./bbb.png', 'rb')),
#     ('img[]': open('./ccc.png', 'rb')),
# }

#requests 모듈로 데이터 (문자열, 파일) 전송
response7= requests.post(url, data=data, files=files) #글씨 데이터는 data, 파일 데이터는 files 로 보내야 함
print(response7.text)
print()
print('-'*30)
print()

#-----------------------------------------------------
#8] 파일 다운로드 (표준모듈 urllib를 더 많이 사용)
url= 'https://cdn.pixabay.com/photo/2026/06/26/05/28/05-28-31-5_1280.jpg'
response8= requests.get(url)
#print(response8.text) # 이렇게 읽으면 안됨.. 알 수 없는 깨진 글씨로 보여줌
#print(response8.content) # 2진수로 바이너리 코드로 출력
#파일 입출력 기능을 통해서 내 컴퓨터에 바이너리 데이터를 저장 [다운로드]
file= open('./download/도마뱀.png', 'wb')
file.write(response8.content)
file.close()
#--------------------------
# 다운로드 하다보면.. 값은 파일명이 이미 존재 하는 경우 (1),(2) 같은 접미어가 추가되는 것.
# 이런 기능은 기본적으로 없음... 개발자가 설계 및 기능을 구현해야함.
import os 
def get_numbering_filename(path:str):
    '''path파라미터로 받은 경로와 같은 이름의 파일이 있으면 (1), (2), ... 이런 방식으로 넘버링을 붙인 새 파일 경로를 반환해주는 함수'''

    #1. 전달받은 path와 같은 파일이 없다면 추가작업없이 그 경로 그대로 리턴
    if not os.path.exists(path):
        return path
    
    #2. 존재한다면.. (1) (2) .. 접미어 붙이기
    # 베이스 이름 / ext을 따로 구하는 os기능 있음
    base, ext= os.path.splitext(path) # 파일 경로를 '확장자' 기준으로 분리해주는 기능
    num=1

    while True:
        new_path= f"{base}({num}){ext}" #sample(1).txt
        if not os.path.exists(new_path):
            return new_path
        num += 1
#--------------------------

# 파일 다운로드 (용량 큰 파일 다운로드 하는 방법 추가 소개)
address='https://mbca2026aix.dothome.co.kr/webdata/scores.xlsx'
response9= requests.get(address, stream=True)
#stream=True : 서버에서 오는 데이터를 작은 조각(chunk) 단위로 읽음.. 실제 다운로드 시작은 iter_content() 호출 시 시작

path_dir= './download'
filename= 'scores.xlsx'
path= os.path.join(path_dir, filename) #경로 + 파일명
#같은 이름이 있으면 (1)(2) 붙이는 함수 호출
path= get_numbering_filename(path)

#파일 쓰기 작업
with open(path, 'wb') as file:
    #청크 단위로 반복하며 파일에 데이터를 저장
    for chunk in response9.iter_content(chunk_size=1024): #반복적으로 콘텐츠를 주세요~ 1024byte == 1KB 씩 조각내며 가져와줘~
        if chunk:
            file.write(chunk)

print('저장완료 :', path)