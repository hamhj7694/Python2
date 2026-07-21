# 스트림릿 모듈을 이용하여 챗봇 UI 구성 방법 실습

# 0. 모듈
# pip install streamlit

# 1. 모듈 사용
import streamlit as st

#2. 채팅 메시지 UI 만드는 기능함수
with st.chat_message('user'):
    st.write('안녕하세요')

with st.chat_message('assistant'):
    st.write('반가워요~')

# 'role' 역할에 없는 명칭 사용하면 첫글자 표시
with st.chat_message('bot'):
    st.write('저는 봇입니다.')

with st.chat_message('홍길동'):
    st.write('아버지를 아버지라 부르지 못하고..')
    st.write('짠! 두 줄로 적어보아요~')
    st.button('꾹~ 눌러줘요')

#한줄로 간결하게
st.chat_message('ai').write('코드를 한 줄로 써도 됩니다')
st.divider()

#2) 채팅처럼 대화하는 형태가 되려면 각각의 메시지들을 리스트로 잘 보관되어 있어야 함
#단, 메시지 데이터는 {역할:'', 내용:''}구조로 만들어야 함.
messages= [
    {'role':'ai', 'content':'무엇을 도와드릴까요?'},
    {'role':'user', 'content':'대한민국의 수도는?'},
    {'role':'ai', 'content':'대한민국의 수도는 **서울**입니다!'},
    {'role':'user', 'content':'오! 고마워~'},
]

for msg in messages:
    with st.chat_message(msg['role']):
        st.markdown(msg['content'])

#3) 사용자 채팅 메시지 입력 UI

# 이전 채팅 메시지가 사라짐. streamlit의 랜더링 방식 때문..
# 새로운 메시지가 입력될 때마다... 이 프로그램을 처음부터 다시 실행.. 즉, state 화면갱신과 같음
# 이 문제 해결을 위해 -- 화면이 갱신되어도 데이터를 저장하는 변수를 streamlit에서 제공
# st.session_state 라고 부름

# a. messages 라는 이름의 변수가 st.sesstion_state에 존재하는지 부터 확인하고 첫 문장 저장
if "messages" not in st.session_state:
    st.session_state.messages=[
        {'role':'assistant', 'content':'무엇이든 물어보세요'},
    ]

# b. st.session_state에 저장된 "messages" 리스트 들을 채팅 메시지로 그리기
for msg in st.session_state.messages:
    st.chat_message(msg['role']).markdown(msg['content'])

question=st.chat_input('질문을 입력하세요!') #무조건 화면 하단 bottom에 붙어 나옴 - enter 입력, shift-enter 줄바꿈
if question:
    question= question.replace('\n', '  \n')
    st.session_state.messages.append({'role':'user','content':question})
    st.chat_message('user').write(question)
    
    #입력 메시지에 대해 ai 모델을 이용하여 응답하도록 해야 함! 지금은 Mock 데이터 사용
    response= f'{question}에 대해 알고 싶군요.  \n 어쩌구 저쩌구 ...' #마크다운에서 줄 바꿈은 \n 앞에 두칸 띄우기
    st.session_state.messages.append({'role':'assistant','content':response})
    st.chat_message('assistant').markdown(response)