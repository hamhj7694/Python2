import streamlit as st

#사이즈 바 - 웹 앱 에서 사이드 영역을 만들 때 사용

st.sidebar.title('사이드 바 제목')
st.sidebar.markdown('여기에 **설정**을 추가할 수 있습니다.')

option=st.sidebar.radio('옵션 선택', ['옵션A','옵션B','옵션C'])
if st.sidebar.button('눌러보세요'):
    st.sidebar.button('딸깍! 버튼이 클릭 되었습니다!')
st.sidebar.divider()
#------------------------------------------------------------

#여러개의 컬룸을 나누어 화면 구성
col1, col2= st.columns(2)
col1.write('첫번째 컬룸 입니다.')
col2.write('두번째 컬룸 입니다.')

# 컬룸 너비 다르게
col1, col2, col3 = st.columns([2,6,2]) #너비 비율 2:6:2
with col1:
    st.header('col1')
    st.image('https://static.streamlit.io/examples/cat.jpg')
with col2:
    st.header('col1')
    st.image('https://static.streamlit.io/examples/dog.jpg')
with col3:
    st.header('col1')
    st.image('https://static.streamlit.io/examples/owl.jpg')

# Tab(탭) 만들기
tab1, tab2, tab3= st.tabs(['cat','dog','owl'])
with tab1:
    st.header('고양이')
    st.image('https://static.streamlit.io/examples/cat.jpg')
with tab2:
    st.header('강아지')
    st.image('https://static.streamlit.io/examples/dog.jpg')
with tab3:
    st.header('올빼미')
    st.image('https://static.streamlit.io/examples/owl.jpg')

# Expander - 아코디언 UI 
with st.expander('더보기'):
    st.write('이곳에 추가 정보를 표시할 수 있습니다.')

with st.expander('고양이 정보 보기'):
    st.write('여기는 고양이에 대한 상세 정보가 있습니다!')
    st.image('https://static.streamlit.io/examples/cat.jpg', width=200)