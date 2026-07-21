# OPENAI 제공 생성형 AI API

# api key 발급 및 유료 결제 통해 사용금액 충전(선불)

# [주의사항] API 키는 처음 발급 될 때만 확인가능! -- 별도 문서에 보관 필수

#1. openai api 사용 위한 모듈 설치
#pip install openai

#2. 모듈 사용
from openai import OpenAI

#3. openai 의 생성형 AI에게 질문하고 응답 받아주는 객체 생성
#client= OpenAI(api_key='발급 받은 key')
#키 정보, 개인정보 노출 위험..
#보통 git에서 포착 안 되는 환경변수로 저장함 [환경변수 저장 파일 .env (반드시 최상위 root 폴더에 위치!)]

#환경변수 파일을 읽어오는 외부 모듈사용 pip install dotenv
from dotenv import load_dotenv
load_dotenv()

#Open AI 객체를 만들 때 별도의 api_key를 지정하지 않으면 환경변수 파일에서 "OPENAI_API_KEY"라는 이름의 변수를 찾아 적용
client=OpenAI()

#openai의 생성형 AI를 다루는 최신 response api [교재 마지막의 assistanct api 상용버전]
response= client.responses.create(
    model='gpt-4o-mini',
    # input='AI에 대해 간단히 알려줘',
    # input='지금의 대한민국 대통령은 누구야?',
    input='신림역 가성비 맛집 추천해줘!',

    #챗봇 응답 지침 지정 가능 ~ 프롬프트 엔지니어링 기법으로 나만의 챗봇으로 개발
    # instructions='너는 AI 전문가야. 한글기준으로 100글자 이내로 모든 내용을 간단 명료하게 설명해',
    # instructions='너는 호랑이처럼 말해. 이름은 "호랑호랑"이야',
    # instructions='너는 모든 대답을 개조식으로 해. bullet 기호를 사용해.', # ~함. ~입니다.
    instructions='''
    너는 실시간 검색을 잘하는 리서처야.
    답변할 때 tools를 우선 참고해.
    한글 기준 100글자 이내로 대답해.
    ''',

    # 응답에 대한 설정
    max_output_tokens=10000, #토큰의 폭주를 막아줌. 최대 1만토큰 이상 답변에서 사용 못하게!
    temperature=0.8,         #답변의 창의성 (0.0 ~ 2.0) 온도 높을 수록 창의적! 디폴트는 1.0
    top_p=1.0,               #창의성 관련(0.0 ~ 1.0) LLM이 다음 단어(token)의 후보를 정할 때.. 후보의 확률 총합이 1.0이 되면 멈추게 설정 [후보군을 조절해서 일관된 답변 유도 가능] -- 온도설정과 같이 사용하지 않을 것을 권장!
    timeout=20,              #AI가 답변을 생성할 때 20s가 넘어가면 정지!

    # LLM이 답변 시, 미리 확습된 내용 외에 참고할 도구(웹 검색, 특정 문서 참고, 특정 함수 호출 등 작업) 를 추가할 수 있음.
    tools=[
        {"type" : "web_search"}, #웹 검색이 필요하면 검색을 수행.. 답변의 근거를 링크로 제시함
    ],
    tool_choice='required', #무조건 tools을 써서 답변하게 설정. 검색이 필요 없어도 검색함.
)

# 응답 결과 출력
print(response) # 메테데이터, 응답텍스트 모두 출력
print('-'*30)
#응답 글씨만 출력
print(response.output_text)