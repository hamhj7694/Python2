# 0. 모듈 설치
# pip install streamlit
# pip install openai
# pip install dotenv

#1. 환경변수에 .env 파일의 apenai api 키 값을 읽어오는 모듈 사용
from dotenv import load_dotenv
load_dotenv()

#2. OpenAI 생성형 api 요청 객체 생성
from openai import OpenAI
client= OpenAI()

# 사용자 '질문'을 파라미터로 받아 OPENAI API로 응답한 글씨를 리턴해주는 기능함수 만들기
def get_ai_response(question):
    response = client.responses.create(
        model="gpt-4o-mini",
        max_output_tokens=10000,
        temperature=1.5,
        instructions="너는 고양이야. 이름은 네코냥이야. 고양이처럼 답변해.",
        input=question,
    )

    return response.output_text
#---------------------------------------------------

#3. 채팅 UI 만들기
import streamlit as st

#1] 페이지 기본 설정 - 브라우저의 탭영역에 표시되는 내용
st.set_page_config(
    page_title='AI 네코냥봇',
    page_icon='./logo/logo_neco.png'
)

#2] 화면을 2개의 영역으로 분리
col1, col2 = st.columns([1.2, 4.8])

with col1:
    st.image('./logo/logo_neco.png', width=200)

with col2:
    #화면을 HTML로 만들어보기
    st.markdown(
        '''
        <h1 style='margin-bottom:0;'> AI 네코냥봇😽 </h1>
        <p style='color:gray; margin-top:0;'>이 챗봇은 모든 답변을 고양이처럼 합니다. 일상의 소소한 이야기를 나눠보세요!</p>
        ''',
        unsafe_allow_html=True
    )
    
#구분선
st.markdown('---')

#a. messages 라는 이름의 변수가 st.session_state에 있는지 확인 후 첫 메세지 저장
if "messages" not in st.session_state:
    st.session_state.messages= [{'role':'assistant', 'content':'무엇이든 물어보라냥~'}]

#b. 저장된 메세지들을 화면에 표시(이전 메세지들이 표시되는 역할)
for msg in st.session_state.messages:
    st.chat_message(msg['role']).markdown(msg['content'])

#c. 사용자 채팅메시지 입력 받아 session_state에 저장하고 화면에 표시
question= st.chat_input('질문을 입력하라냥😸')
if question:
    question= question.replace('\n', '  \n')
    st.session_state.messages.append({'role':'user','content':question})
    st.chat_message('user').markdown(question)

    #응답 - AI 응답 요구 기능 함수 호출 -- [응답할 때까지 시간이 걸리기에... spinner 사용]
    with st.spinner('AI 네코냥봇이 응답 중이다냥! 조금만 기다려 달라 냥~'):
        response= get_ai_response(question=question)
        st.session_state.messages.append({'role':'assistant','content':response})
        st.chat_message('assistant').markdown(response)

#----------------
#[배포] 스트림릿은 만든 웹앱 배포하기

# Streamlit Community Cloud 배포
# 1) 프로젝트를 GitHub에 업로드
# 2) Streamlit Cloud 접속 및 로그인(깃허브 계정)
# 3) [New App] 버튼 클릭 후 GitHub 저장소 선택
# 4) 자동 배포됨(도메인 일부 수정 가능)

