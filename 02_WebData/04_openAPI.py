#데이터 수집하는 가장 안전한 방법 - 각 기관/업체 제공 Open API 사용
#대표적 Open API : 공공데이터포털, 카카오 API, 네이버 API ... 

#[1] 공공데이터포털 : data.go.kr [제주도 심야 약국 정보 가져오기 xml 수집]
import requests

#심야약국 리스트 open api end-point url : ?뒤 파라미터 제외한 url
url='http://data.jeju.go.kr/rest/nightpharmacy/getNightPharmacyList'

#서비스키를 포함한 파라미터를 dict로 만들기
params={
    'serviceKey':'6736250c7b485acc555aebda3c62bf3a36cd70f09c6a49b8340360fe85a64e5e',
    'pageSize': 10,
    'startPage': 1
}

#url과 params를 get 방식으로 요청
response= requests.get(url, params=params)
# print(response.text) # xml 문자열 출력 테스틎

# xml 문자열을 분석하여 특정요소들의 값들만 추출
import xml.etree.ElementTree as ET
root= ET.fromstring(response.text)

#약국 정보들을 가진 요소들 찾기
pharmacy_datas= root.find('body').find('data').findall('list') #루트에서 바디 찾고 > 그 안에서 데이터 찾고 > 그 안에서 모든 list를 찾아줘!

#약국 정보들 중 원하는 데이터만 추출하기
pharmacy_list=[]
for pharmacy in pharmacy_datas:
    name= pharmacy.find('dataTitle').text
    address= pharmacy.find('adres').text
    tel= pharmacy.find('telNo').text
    lat= pharmacy.find('la').text
    lon= pharmacy.find('lo').text

    #약국 1개의 정보를 dict로 만들어서 리스트에 추가
    pharmacy_list.append({
        'name':name,
        'address':address,
        'tel':tel,
        'geolocation':[lat, lon] #위도 경도
        })
    
for pharmacy in pharmacy_list:
    print(pharmacy) #dict 데이터 출력
