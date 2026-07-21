#[수행과제] 위 정보들을 지도에 표시하기
#1. 위 장소들의 위도,경도 정보를 이용하여 마커 표시
#2. 마커의 툴팁에는 [상호명(장소명)]이 표시
#3. 마커의 팝업에는 [주소, 전화번호]가 표시
#4. 각 마커의 팝업을 클릭하면 장소들의 [상세정보페이지url] 을 이용하여 새탭으로 정보 보여주기
#5. 특정 기준에 따라 마커 색상을 다르게 표시하기(카테고리 별 분류, or 거리가 멀면 색이 달리지도록...)

import requests
import folium

url= 'https://dapi.kakao.com/v2/local/search/keyword.json'
headers={'Authorization':'KakaoAK f8dac71213596a8d8f341e509ac96925'}
params= {
    'query':'맛집',
    'x':'126.9296',
    'y':'37.48422',
    'radius':'5000',
    'sort':'distance',
    }

# 카테고리별 마커 색상 정하기
def get_marker_color(category_name):
    if '한식' in category_name:
        return 'red'
    elif '중식' in category_name:
        return 'orange'
    elif '일식' in category_name:
        return 'blue'
    elif '양식' in category_name:
        return 'green'
    elif '카페' in category_name:
        return 'purple'
    elif '분식' in category_name:
        return 'pink'
    elif '치킨' in category_name:
        return 'cadetblue'
    elif '패스트푸드' in category_name:
        return 'darkred'
    else:
        return 'gray'
    
#--------------------------
# 지도 만들기
center= [params['y'], params['x']]
my_map= folium.Map(location=center, zoom_start=20, zoom_control=True)

#--------------------------
# 마커 만들기 -- 내 위치
my_icon= folium.Icon(
    color='black',
    icon_color='white',
    icon='user'
)

html_content='<div><b>현재 나의 위치입니다.</b></div>'
iframe= folium.IFrame(html_content, width=250, height=100)
popup= folium.Popup(iframe, max_width=300)

# 지도 중앙 마커 찍기
marker= folium.Marker(
    location=[params['y'], params['x']],
    tooltip='내 위치',
    popup=popup,
    icon=my_icon
)
marker.add_to(my_map)

#--------------------------
# 맛집 정보 하나씩 받아와서 마커로 하나씩 찍어내기
# 1) 맛집 정보 받아오기
response= requests.get(url, headers=headers, params=params)

response_dict= response.json()
items= response_dict['documents']

for item in items:
    #1-2) 카테고리별로 색상 바꾸기
    category_name = item.get('category_name', '')
    marker_color = get_marker_color(category_name)

    #2) 각 장소(맛집) 카테고리별로 색상 다른 마커 찍기
    icon2= folium.Icon(
        color=marker_color,
        icon_color='white',
        icon='heart'
    )
    #3) #받아온 정보 넣은 팝업 만들기
    html_content2=f'''
    <div>
        <b>{item['place_name']}</b> <br>
        분류 : {str(item['category_name']).split('>')[-1]} <br>
        주소 : {item['address_name']} <br>
        전화번호 : {item['phone']} <br>
        상세페이지 : <a href='{item["place_url"]}' target='_blank'>바로가기</a>
    </div>
    '''

    iframe2= folium.IFrame(html_content2, width=270, height=130)
    popup2= folium.Popup(iframe2, max_width=300)

    #3) 마커 찍기
    folium.Marker(
        location=[item['y'], item['x']],
        tooltip=f'<b>{item['place_name']}</b>',
        popup=popup2,
        icon=icon2
    ).add_to(my_map)






#---------------------
#4. 지도 보여주기
my_map.show_in_browser()










# (지도 시각화 사례 조사)
# 구글 이미지 검색 : '데이터분석 지도 시각화'