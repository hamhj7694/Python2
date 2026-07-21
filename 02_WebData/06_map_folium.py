#파이썬의 지도 모듈 folium (시각화 도구)

#0. 설치
# pip install folium

#1. 모듈 사용
import folium

#2. 지도가 표시될 곳의 중심좌표(위도, 경도)
center= [37.5500,126.9900]

# 서울 남산 : 37.5500,126.9900
# 왕십리역: 37.5614, 127.0385
# 뚝섬역 : 37.54706945947954, 127.04740975332888
# 성수역 : 37.54461957910074, 127.05590699103249
# 건대입구역 : 37.54041716624373, 127.06914637466906

#3. 지도 생성(위 center 좌표 기준)
my_map= folium.Map(location=center, zoom_start=13, zoom_control=True) #zoom : 1~25 숫자
#---------------------

#6. 미니맵 추가하기
from folium.plugins import MiniMap
#미니맵 생성
mini_map= MiniMap()
#미니맵 추가
my_map.add_child(mini_map)

#7. 마커 추가
marker= folium.Marker(
    location=[37.5500,126.9900], #서울 남산
    tooltip='서울 남산(마커에 마우스를 올리면 보여짐)',
    popup='<b>클릭하면 보이는 팝업창</b>', #html로 꾸밀 수 있음..세로로 표시됨(folium.Popup() 이용하면 가로)
)
marker.add_to(my_map)

#8. 여러개의 마커 표시
#뚝섬역
folium.Marker([37.54706945947954, 127.04740975332888]).add_to(my_map)

#성수역
html_content='<div> 성수역 - 여기에 긴 내용 서도 세로로 나오지 않아요!</div>'
iframe= folium.IFrame(html_content, width=250, height=300)
popup= folium.Popup(iframe, max_width=300)

folium.Marker(
    location=[37.54461957910074, 127.05590699103249],
    popup=popup
).add_to(my_map)

#건대입구역 icon 지정
icon= folium.Icon(
    color='purple', #아이콘 배경 색
    icon_color='white', #아이콘 이미지 색
    icon='heart' #아이콘 종류 변경 가능.. 제공하는 곳 2군데 [glyphicon][fontawesome]
)
folium.Marker(
    location=[37.54041716624373, 127.06914637466906],
    tooltip='<i>건대입구역</i>',
    popup='<b>지하철</b>',
    icon=icon
).add_to(my_map)

#9. tooptip을 클릭했을 때 특정 웹사이트 열기
url= 'https://www.naver.com'
popup_content= f'<a href="{url}" target="_blank">네이버로 이동</a>'
icon2= folium.Icon(color='green', icon_color='green', icon='flag')
folium.Marker(
    location=[37.5614, 127.0385],
    tooltip='<b>왕십리역</b>',
    popup=popup_content,
    icon=icon2
).add_to(my_map)

#---------------------
#4. 지도 보여주기
my_map.show_in_browser()

#5. 지도를 나중에 쉽게 볼 수 있게 html 파일로 저장 가능
my_map.save('./saved/my_map.html')