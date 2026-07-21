#공공데이터 외에도 많은 정보 가진 디지털 기업도 자사 정보 활용해
#사용자에게 유용한 애플리케이션 제작할 수 있게 Open API 제공 중

#kakao, naver의 apikey 방식이 달라 각각 실습으로 경험해보기

#카카오의 [로컬검색 API : 특정키워드를 주면 해당 키워드에 해당하는 장소들에 대한 정보(상호, 위도, 경도, 소개페이지 url)]을 json으로 제공해주는 api
# 카카오 개발자 사이트. https://developers.kakao.com/ -- 키 발급(REST API KEY)

import requests

# end point url
url= 'https://dapi.kakao.com/v2/local/search/keyword.json'

#인증  키는 url이 아닌.. header에 넣어 전송함
headers={'Authorization':'KakaoAK f8dac71213596a8d8f341e509ac96925'}

# 요청 파라미터들
params= {
    'query':'BBQ',
    'x':'126.9296',
    'y':'37.48422',
    'radius':'15000',
    'sort':'distance'
    }

#요청과 응답
response= requests.get(url, headers=headers, params=params)
print(response.text)

# json 형식의 응답문자열에서 원하는 정보 추출
response_dict= response.json() #json --> dict
items= response_dict['documents']

for item in items:
    print('장소명:', item['place_name'])
    print('주소:', item['address_name'])
    print('전화번호:', item['phone'])
    print('위도, 경도:', item['y'],',',item['x'])
    print('상세정보 페이지:', item['place_url'])
    print('-'*30)
print()

#-----------
# 이 정보들을 지도로 보여주기
# 파이썬 지도 모듈 folium [이쁘지 않음.. 실무에서는 웹으로 데이터를 보내고 이를 지도로 보여줌]
# 데이터분석용으로 특정지역 상점밀집도, 유동인구 분포 등을 시각적으로 간단하게 시각화 해야 할 때 사용!

#파이썬 지도 모듈 실습 [06_map_folium.py]