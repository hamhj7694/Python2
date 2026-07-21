# 구글 AI 스튜디오에서 제공하는 LLM 생성형 API 활용
# https://aistudio.google.com

# 가격 정책 : 무료로 사용가능한 모델 일부 존재

# 개발 가이드 항상 참고할 것!

#1. 키 발급

#2. google genai 모듈 설치
# pip install -q -U google-genai

#3. 모듈 사용
from google import genai
from dotenv import load_dotenv
load_dotenv()

#4. LLM 사용을 요청하는 client 객체 생성
client= genai.Client()
# .env 파일에 환경변수로 key 저장할 때 변수명: GEMINI_API_KEY

#8. [도구 만들기] 모델이 응답할 대 참고(사용)할 도구 중 함수..
#1) 대한민국 대통령의 정보를 리턴해주는 함수
def get_president_korea():
    #AI가 이 docstring 글씨를 읽고 답변을 할 때 사용함
    '''
    이 함수는 대한민국 대통령에 대한 질문을 답변하기 위해 사용됩니다.
    '''

    #실제로 이 데이터는 네이버 검색, 뉴스 검색 api 등 사용해서 데이터 가져와서 답변
    return '이재명'


#7. 저 모델이 답변하는 내용을 조정하는 설정 객체 생성 [5.요청하기]에 적을 config에 여러 설정값 적기
from google.genai import types
config= types.GenerateContentConfig(
    max_output_tokens=500, #생성될 응답의 최대 토큰 수 제한
    # temperature=2.0, #생성된 응답의 무작위성을 제어함. 창의력을 조절(0~2.0) 기본 1.0..온도가 놓을 수록 열정적인 모델. 창의적
    # temperature=0,
    # top_p=0.5, #모델이 다음 토큰을 선택할 때 고려하는 후보군의 확률 총합이 0.5 (50%)가 되면 후보 선정 완료 [일관성 있는 답변을 유도할 때 많이 사용]
    response_mime_type="text/plain",
    # response_json_schema='application/json',
    # seed= 42, #랜덤 시드값 --  후보군들 중 랜덤하게 선택될 때.. 랜덤값을 일관되게 생성.. 매번 같은 응답(숫자는 아무 숫자나) -- 42번 시드부터 시작..

    # 시스템에게 응답 지침을 미리 설정
    # system_instruction='너는 고양이야. 너 이름은 네코네코야',
    
    # [도구]
    # 미리 학습한 것 외에도 답변하도록 하기 위해 모델에게 추가 도구를 주기
    tools=[get_president_korea], #tools=[함수명1, 함수명2]
)

#5. 요청하기
response= client.models.generate_content(
    model='gemini-3-flash-preview', #실습은 가능한 무료 등급이 지원되는 모델 중 선택, 무료사용량 소진하면 모델 변경
    contents='대한민국 대통령은 누구야?', #사용자의 프롬프트 (질문)

    #답변 조정 설정(설정 객체를 통해서 지정)
    config=config
)

#6. 응답결과 출력
# print(response) # token 사용내역 등. 메타데이터와 응답 글씨를 가지고 있음.
print(response.text)