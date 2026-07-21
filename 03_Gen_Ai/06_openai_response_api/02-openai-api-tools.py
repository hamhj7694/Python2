# open ai tools 사용법 참고 -- response ai tools -- https://developers.openai.com/api/docs/guides/tools

# File search       -- RAG 연결
# Function calling  -- 함수 연결

from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
client= OpenAI()

response= client.responses.create(
    model='gpt-4o-mini',
    instructions='질문에 짧게 답해. 한글 기준 100글자 안으로 대답해. 현재 시점에 대한 질문에 대해서는 tools를 사용해서 답변해줘.',
    # input='대한민국의 지금 대통령이 누구야?',
    input='국제규격의 축구장 크기는 몇 cm야?' ,
    max_output_tokens=500,
    #도구 연결 - 학습된 내용 외 응답에 참고할 도구 지정
    tools=[
        #1) 웹 검색 도구
        # {'type':'web_search'},

        #2) 파일 검색 도구 (문서를 벡터 DB에 저장하고 참고 및 검색하여 답변하는 RAG 시스템)
        {'type':'file_search','vector_store_ids':['vs_6a5d7ccd8ed48191b9357e81b50f27da']},
        #openai api 플랫폼 사이트에 문서를 업로드하여 클라우드 환경의 RAG 구축 가능
        #openai api 벡터 DB는 하루단위로 돈 들어감... 0.1 달러... -- 실습 후 꼭 삭제!
    ],
    #웹검색 도구를 지정했다고 무조건 사용되지는 않음. 도구를 사용할지 여부를 llm이 판단함
    #도구 사용 판단에 대한 기준 설정
    #tool_choice='required',
    #답변 시 무조건 도구 사용 (권장하지 않음.. 웹 검색이 불필요한 상황에도 웹 검색 진행.. 토큰 더 소진함)
    tool_choice='auto' #default 권장 -- 대신, 지침으로 도구 사용을 유도.
)
print(response.output_text)
print("="*20)
print(response)