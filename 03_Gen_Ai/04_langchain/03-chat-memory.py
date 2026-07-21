# LLM은 이전 대화 기억 못함.. 히스토리 인식하도록 연결

#0. api key 적용
from dotenv import load_dotenv
load_dotenv()

#1. 필요한 모듈 가져오기
from langchain_openai import ChatOpenAI
model = ChatOpenAI(
    temperature=1,
    max_completion_tokens=5000,
    model='gpt-4o-mini',
)

#2. 랭체인 model에게 질문 및 응답
# question= '안드레이 카파시가 누구인지 설명해줘'
# response= model.invoke(question)
# print(response.content)

#============================
# 3. 랭체인은 프롬프트를 조금 더 자세하고 규격화하여 작성하기 편하도록
# [프롬프트 엔지니어링 탬플릿 만들어 적용 가능. import 필요]
from langchain_core.prompts import PromptTemplate
prompt_tample= "{who}가 누구인지 설명해줘."
prompt= PromptTemplate(template=prompt_tample, input_variables=['who'])
#완성 프롬프트 확인하기
# print( prompt.format(who='안드레이 카파시') )
# print( prompt.format(who='이순신') )

#-----
# .format()으로 직접 프롬프트를 완성하고, 요청하는 것도 힘들다..
# 이 프롬프트 탬플릿과 모델을 체인으로 연결하면.. 응답 요청 시 알아서 탬플릿 참고해서
# 프롬프트를 완성한 후 응답해줌.

# chatbot_chain= prompt | model #이렇게 하면 파이프라인처럼 연결됨 # | 연산자는 LCEL 언어.
# response= chatbot_chain.invoke({'who':'제프리 힌튼'})
# print(response.content)
# print('-'*20)

# 이전 대화를 기억하는지 확인하기
# response= chatbot_chain.invoke('그(그들)이 현재 어디에 살고 있어?')
# print(response.content)
# print('-'*20)

#============================
# 기억기능(메모리)
# 이전 대화를 기억하도록구현하기 -- 템플릿에 이전 그록들 표시
# (이전까지의 대화기록 history)과 (현재 사용자 질문 input)을 같이 알 수 있도록 프롬프트 탬플릿 만들기
prompt_tamplete='''
아래는 사람과 AI의 대화 기록입니다. AI 이름은 MBCA 친구봇 입니다.
대화문맥을 바탕으로 친절하고 간결한 답변을 진행하세요.

현재 대화:
{history}

사람의 질문: {input}
AI: 
'''
# 프롬프트 완성 ~ 변수명 2개 지정
prompt= PromptTemplate(template=prompt_tamplete, input_variables=['history', 'input'])

#모델과 템플릿 체인으로 연결
chatbot= prompt | model

#-----
# prompt의 {history}에 대화기록을 남기려면 메시지 단위로 관리해야함. 메시지 단위의 대화기록을 관리하는 클래스 ChatMessageHistory 임
# 이 클래스 사용을 위해서는 랭체인 하위 모듈 community 설치
# pip install langchain-community
from langchain_community.chat_message_histories import ChatMessageHistory

# [문제] 단, 이 앱을 사용하는 사용자가 여러명이면.. chotbot 이 어떤 사용자의 대화내용 기록인지 구별 안됨
# 실제 챗봇들이 대화기록을 구별하기 위해서 [세션 session]이라는 개념을 사용

# 개념을 이해해보면..
# 1. 사용자 A가 챗봇과 대화를 시작하면 세션1이 됨
# 2. 동시에 사용자 B가 챗봇과 대화를 또 시작하면 세션2가 됨
# 즉, 챗봇들은 세션 ID를 기반으로 대화기록을 구별해 답변 생성함.

# 사용자들의 세션과 ChatMessageHistory 객체를 저장할 dictionary 생성
session_messages= {} #빈 딕셔너리   {key(세션ID):value(ChatMessageHistory)}

#세션 ID를 부여하는 여러방법
#1. UUID를 생성하여 session_id를 생성 [ UUID : 범용적 고유 식별자 ]
#2. 이미 사용자 고유 ID가 존재하고 있다면 이를 사용
#3. 타임스탬프 사용.

# 실습목적으로 간단하게 미리 session_id를 고정
session_id= 'sam'

#혹시 기존에 session_messages로 등록된 id가 있는지 확인 후 등록
if session_id not in session_messages:
    session_messages[session_id]= ChatMessageHistory() #채팅메시지기록 빈상자 준비 완료

# 대화기록 session_messages를 chatbot(model + prompt)와 연동되어 응답하도록.. 메모리 챗봇 만들기
# 메모리와 chatbot을 연동해 주는 클래스 사용
from langchain_core.runnables.history import RunnableWithMessageHistory
chatbot_memory= RunnableWithMessageHistory(
    chatbot, #모델+프롬프트 템플릿 연결
    get_session_history= lambda session_id: session_messages[session_id], #기존 대화 히스토리 가져와서 연결
    input_messages_key='input', # chatbot 프롬프트 탬플릿에 들어갈 키워드 알려주기
    history_messages_key='history' # chatbot 프롬프트 탬플릿에 거기에 들어갈 키워드 알려주기
)

# 이전 대화를 기억하는 챗봇에게 질문하고 답변 받아보기
response= chatbot_memory.invoke(
    {'input':'BTS가 누구인지 설명해줘'}, #질문 프롬프트
    config={'configurable':{'session_id':session_id}}, #섹션 아이디
)
print(response.content)
print('='*30)
print()

response= chatbot_memory.invoke(
    {'input':'빌보드에서 1등한 곡들은?'}, #질문 프롬프트
    config={'configurable':{'session_id':session_id}}, #섹션 아이디
)
print(response.content)