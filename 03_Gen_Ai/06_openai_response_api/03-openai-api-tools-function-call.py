# 함수 호출 도구 사용의 파이프라인

# 사용자 질문 -> 1차. response API -> 모델 스스로(일반 답변 or 함수 function_call 선택)
# (만약... 함수 호출이 필요하다면) : -> 내가 만든 함수 실행 -> 실행결과를 function_call_output 전송 -> 2차. response API
# (만약... 함수 호출이 필요 없다면) : -> 1차 응답 결과 출력

#             /--> 함수 필요 --> 함수 사용 필요하다는 안내
# 질문 -> LLM <
#             \--> 함수 불필요 --> 바로 답변

from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
client= OpenAI()

#1. 답변에 사용할 도구 설정 : 함수호출. 도구로 사용할 함수의 구조를 미리 설계(모델에게 알려줄 함수의 명세서 JSON Schema)
tools= [
    {
        'type':'function',
        'name':'get_weather',
        'description':'현재 날씨를 조회한다.',
        'parameters':{
            'type':'object', #파라미터가 여러개일 수 있어서 객체로
            'properties':{
                'city':{
                    'type':'string',
                    'description':'도시 이름'
                }
            },
            'required':['city']
        }
    }
]

#------------
#2. 사용자의 질문에 함수 호출이 필요한지 모델이 판단하도록 1차 responses api 요청
response= client.responses.create(
    model='gpt-4o-mini',
    #질문을 두 종류로 나눠보기
    #(1) 함수호출이 필요할만한 질문
    input='현재 서울 날씨 알려줘.',
    #(2) 함수호출이 필요 없는 질문
    # input='서울은 어떤 나라의 수도인가?',

    tools= tools, #도구 지정
    tool_choice= 'auto', #모델이 도구 사용 여부 알아서 결정 -- default
)
# 응답 결과 출력
#만약... 모델이 함수를 호출해야한다고 판단하면 JSON 구조로 응답함.
print(response)
print()
print(response.output)

#------------
#3. 모델의 args로 city를 전달 받아. 날씨 api를 이용하여 해당 지역의 날씨 정보를
# JSON으로 응답해주는 함수... 즉, 도구로 사용할 함수 정의
def get_weather(city):
    # 실제로 여기서 해당 city의 기상청 날씨를 OPEN API로 데이터 가져와서 리턴
    return {"city":city, "temperature":31, "condition":'맑음'}

#4. 최종 응답을 위해 함수호출이 필요한지 그냥 응답이 가능한지 확인하기
# 모델이 함수호출이 필요하다고 느낄 때.. 함수항목들을 저장하는 리스트(여러개 일 수도 있음)
# 리스트 컴프리헨션 문법 -- 예시 : v for v in range(1,100,10)
function_calls=[item for item in response.output if item.type == 'function_call'] # 응답도구(item) 중 함수 호출(function_call) 인 것 들만 뽑아옴

if function_calls: #함수 호출이 필요하다고 판단된 경우
    print('모델이 함수 호출로 응답 해야 한다고 판단한 케이스')
    # 여러 함수가 필요하다가 판단했을 수 있기 때문에...
    for call in function_calls:
        print('함수 이름:', call.name)
        print('함수호출 식별ID:', call.call_id)
        print('모델이 선별한 함수의 파라미터들:', call.arguments)

        # 모델이 인식하기 편하도록.. response.output[0]의 결과는 json이어서, 이를 dict로 변환하여 사용
        import json
        call= response.output[0]
        args=json.loads(call.arguments) # {} 밖에 따옴표 있는 JSON "{'city':'서울'}" --> 밖 따옴표 지운 dicst {'city':'서울'}

        # 함수를 직접 호출하여 날씨 결과 얻어오기
        weather=get_weather(args['city']) #'서울'을 파라미터로 전달하고, 함수 결과 받기
        print('함수 실행 결과 확인:', weather)

        #5. 함수 실행 결과(weather)를 2차 responses api에 전달하여 최종 응답 받기
        response=client.responses.create(
            model='gpt-4o-mini',
            previous_response_id=response.id, #이전 1차 응답을 참조하도록..

            # 사용자의 질문은 1차에서 이미 완료 되었고..
            # 함수호출의 결과를 2차에게 제공하여 최종 응답하도록 할 것
            input=[
                {
                    "type":"function_call_output",
                    "call_id":call.call_id,
                    #현재 weather는 dict 형식임 --> AI가 읽기 좋게 json으로 변경 필요 -- json.dumps()
                    "output": json.dumps(weather)
                }
            ]
        )
        # 최종 응답 결과 출력
        print()
        print(response.output_text)

else: #호출이 필요하지 않다고 판단한 경우.. 1차 응답결과로 글씨가 나옴.
    print('함수 호출 도구 없이 일반 응답으로 처리 가능하다고 판단')
    print(response.output_text)