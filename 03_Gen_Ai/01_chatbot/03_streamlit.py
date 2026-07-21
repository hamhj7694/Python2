# streamlit : pytion으로 간단한 웹페이지 만들 수 있는 고수준 모델(대신 커스텀이 제한적... 실무에서 사용 제한적.. 프로토타입으로 많이 사용됨)

# 0. 모듈 설치 pip install streamlit

# 1. 모듈 사용됨
import streamlit as st

# 2. 제목, 기본글씨 표시
st.title('Hello stramli')
st.write('스트림릿을 이용해 간단하게 웹페이지 만들 수 있어요')

# 3. 실행 : 터미널에서 명령어 통해 실행 (파일이 있는 폴더로 이동)
# streamlit run 파일명.py
# 실행 결과는 웹브라우저 http://localhost:8501
#-------------------------------------------------

# 4. 다양한 방법으로 글씨 출력
st.write('가장 기본적인 텍스트 출력 기능')
st.title('이건 가장 큰 제목입니다')
st.header('타이틀보다 조금 작은 제목글씨')
st.subheader('서브 제목 글씨')

# 마크다운 문법으로 출력 가능 (html과 같은 마크업언어를 보다 간결하게.. 마크다운 문법.. colab 다룰 때 별도 수업 예정)4
st.markdown('**마크다운 문법 strong 강조**')
st.markdown('*마크다운 문법 emphasize*')
st.markdown('# h1요소(샵 쓰고 띄어쓰기)')
st.markdown('## h2요소(샵 2개 띄어쓰기)')
st.markdown('### h3요소(샵 3개 띄어쓰기)')
st.markdown('- open ai')
st.markdown('- google denai')
st.markdown('---') # 수평선 hr

# 버전 업 되며, 그냥 write() 기능에 마크다운 써도 인식됨.
st.write('이렇게 **마크다운**도 잘 적힙니다.')

# 설명이나 주석을 표시하고 싶을 때
st.caption('설명이나 주석을 표현합니다.(회색으로 표시 됩니다)')

# AI나 머신러닝 개발자들이 본인 코드를 소개할 때 사용하기 편하도록
# 코드 출력하는 기능
st.code('import streamlit as st', language='python')
#여러줄의 코드 출력하려면.. 세따옴표 사용ㄱ
st.code('''
import requests
response= requests.get('https://www.naver.com')
print(response.text)
''', language='python')

# 언어를 다르게 설정해도 보여짐, 하지만 색상 표시가 좋지 않음.. 인식 못하기 때문
st.code('document.write("Hi")',language='python')
st.code('document.write("Hi")',language='javascript')

# 데이터분석, 머신러닝은 수학적 표현식 많음.
# 대부분의 수학식에는 편의를 위해 라틴어를 사용함. 이를 위한 전용 문법 LaTeX 문법
st.latex('a^{2} + b^{2} =c^{2}')
st.latex('=\sqrt{a^{2}+b^{2}}',width='content')
st.latex(r'f(x) = \frac{1}{1 + e^{-x}}')

# 5. 기본적으로 streamlit 글씨 색상 지정 문법은 없음.
# 대신 글씨의 성질에 따라 다른 색상처럼 표시하는 방법은 있음
st.success('정상 처리가 완료됐습니다.')
st.warning('주의가 필요합니다.')
st.error('에러가 발생했습니다.')
st.info('정보를 보여주는 메시지입니다.')

# 전체 테마 색상 변경도 있지만, 모든 색상이 바뀜... 권장하지 않음
# 설정문서를 만들어 처리 .streamlit/config.toml

st.divider() #가로 구분선 hr과 같은 기능

# 6. 사용자로 부터 입력 받기 -- input 요소 같은...
# 1) 글씨 입력
name= st.text_input('이름을 입력하세요.') #엔터 치면 입력됨
st.write(f"입력된 이름: {name}")
st.divider()

# 2) 숫자 입력
age= st.number_input('나이를 입력하세요', min_value=0, max_value=100, step=1)
st.write(f'입력된 나이 : {age}')
st.divider()

# 3) 슬라이더 입력
number= st.slider('this is slider', min_value=0, max_value=100, step=5,value=25)
st.write(f"변경된 숫자: {number}")

# 범위 슬라이더
number_range= st.slider('this is slider', min_value=0, max_value=100, step=10,value=(30,60))
st.write(f"변경된 범위: {number_range}")
st.write(f"최소: {number_range[0]}")
st.write(f"최대: {number_range[1]}")
st.divider()

# 4) 날짜 입력
selected_date= st.date_input('날짜를 선택하세요')
st.write(f"선택된 날짜: {selected_date}")
st.divider()

# 5) 시간 입력
selected_time= st.time_input('시간 선택')
st.write(f"선택된 시간: {selected_time}")
st.divider()

# 6) 여러줄 입력
message= st.text_area('메시지를 입력하세요') # 컨트롤 + 엔터가 입력완료 
st.write(f"입력된 메시지: \n{message}")
st.divider()

# 7) 파일 업로드 [드래그 or 탐색기 선택]
file= st.file_uploader("파일을 업로드하세요")
if file is not None:
    st.write('업로드 된 파일:', file.name)
st.divider()

# 파일 여러개 선택
file_list= st.file_uploader("파일 업로드", accept_multiple_files=True)
if file_list is not None:
    st.write("업로드 된 파일 개수 :", len(file_list))
    # 각 파일명을 출력하고 싶다면.. file_list의 요소(file)들의 .name을 출력
    st.info( [f.name for f in file_list] ) #리트스의 컴프리헨션 (새로운 리스트 만드는 문법)
st.divider()

# 8) 색상 선택
color= st.color_picker('색상을 선택하세요', value="#000")
st.write(f'선택 색상: {color}')
st.divider()

#-----------------------------------------

# 7. 버튼, 선택형 입력
# 1) 기본 버튼 -- 클릭이벤트 콜백 함수 사용 X 대신 if문 사용
if st.button('클릭하면 True가 됨'): #버튼 누르면 True
    st.button('딸깍! 버튼이 클릭 되었습니다!')
st.divider()

# 2) 체크 박스
agree= st.checkbox('동의합니다')
if agree:
    st.write('동의하셨습니다.')
st.divider()

#체크 박스의 라벨이 같으면.. 구별이 안 되어 에러 발생. [혹시 같은 라벨로 써야 한다면?]
agree= st.checkbox('동의합니다', key='agree2')
if agree:
    st.write('동의하셨습니다.')
st.divider()

# 3) 라디오 버튼
selected_option= st.radio("옵션을 선택하세요", options=('옵션1', '옵션2', '옵션3'))
st.write(f"선택 옵션: {selected_option}")
st.divider()

# 4) 드롭다운
fruits= st.selectbox('과일을 선택하세요', options=['사과', '바나나', '오렌지'])
st.write(f"선택된 과일: {fruits}")
st.divider()

# 5) 다중 선택
planets= st.multiselect('행성들 선택', options=['수성','금성','지구','화성','목성','토성'])
st.write(f"선택된 행성들: {planets}")
st.divider()

# 6) 슬라이더 중 특정 값 선택 슬라이더
rating= st.select_slider('평가를 선택하세요', options=['매우 아니다','아니다','보통','그렇다','매우 그렇다'])
st.write(f"선택된 평가: {rating}")
st.divider()

#----------------------------------------------

# 8. 미디어파일 표시
# 1) 이미지 -- 이미지 라이브러리 필요 -- pillow 모듈 ( pip install pillow )
from PIL import Image

img= Image.open("./media_files/facebook-logo.png")
st.image(img, caption="페이스북 로고", width=100)

st.audio("./media_files/old_pop.mp3")
st.video("./media_files/trailer.mp4")
st.divider()

#----------------------------------------------

# 9. 시각화 구현 용이
# 1) 판다스 데이터프레임(표 모양)을 이쁘게 출력
import pandas as pd

df = pd.read_csv('./data/student.csv')
# print(df)
# 스트림릿으로 아주 쉽게 표 형태 데이터프레임 출력
st.dataframe(df)
st.table(df) #정적 테이블 보여주기

# 2) json 데이터도 이쁘게.. 출력 가능
st.json({
    '이름':'홍길동',
    '나이':24,
    '주소':'광주'
})
st.divider()

# 3) 주요지표 및 통계 출력..
st.metric(label='삼성전자', value='310,000원', delta='1.04%')
st.metric(label='하이닉스', value='2,700,000원', delta='-2.25%')
st.divider()
#------------------------

# 10. 차트 시각화. 지도 시각화
# 1) matplotlib
import matplotlib.pyplot as plt
import numpy as np

rand= np.random.normal(1,2,size=20) #정규분포 그래프 난수 생성(평균1, 표준편차2인 정규분포에서 20개 난수 생성)
fig, ax= plt.subplots()
ax.hist(rand, bins=15)

st.pyplot(fig)

# 2) 엑셀파일 읽어서 그래프로 시각화 [openpyxl 모듈 없으면 에러날 수 있음]
student_df= pd.read_excel('./data/scores.xlsx')
df_chart= student_df.set_index('학번')[['중간고사', '기말고사']]
st.line_chart(df_chart, color=['#FF0000', '#0000FF'])

# 3) 지도 출력
st.map()
# st.map(latitude='37.5', longitude='126.5', zoom=12)

# 데이터 프레임으로..
df = pd.DataFrame({
    'lat':[37.5, 37.6],
    'lon':[126.5, 126.6],
    'color':[
        [0,255,0], #첫번째 색 - 녹색
        [255,0,0,128], #두번째 좌표 색상 - 빨강 + 반투명
    ]
})
st.map(df)
st.divider()

# 12. 상태 메시지, 진행률 표시 - 게이지
# 1) 진행률 표시
import time

progress_bar=st.progress(0) #초기값 0
for persen in range(0, 101, 5):
    time.sleep(0.1)
    progress_bar.progress(persen)
st.divider()

# 2) 스피너 - 시간이 걸리는 작업 로딩 메시지 표시
with st.spinner('잠시만 기다려 주세요'):
    #이 안의 코드가 실행 될 때 까지 spinner 보여짐
    time.sleep(5)
st.success('작업 완료')

# 3) 축하 애니메이션
st.balloons()
