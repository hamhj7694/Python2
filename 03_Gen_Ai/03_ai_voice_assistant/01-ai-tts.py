# TTS : 텍스트를 음성으로 변환 Text To Speech

# openapi에 제공하는 tts 모델의 price
#1. gpt-4o-mmini-tts [텍스트 입력 : 100만 토큰 당 $0.6원, 오디오 출력 비용 100만 토큰 당 $1.20]
#2. tts-1    : 백만 토큰당 $15.0
#3. tts-1-hd : 백만 토큰당 $30.0

#1. .env에 있는 api key 가져오기
from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
client= OpenAI()

#음성으로 변환한 음성파일을 저장할 경로와 파일명 미리 지정
from pathlib import Path
audio_file_path= Path(__file__).parent / 'speech.mp3' #__file__현재 파일의 부몽 폴더에... "speech.mp3" 파일명으로 경로 만들기
# pathlib 모듈에서 / 연산자는 나눗셈이 아니고, 경로를 결합(join) 하는 연산자.
# 장점: macos, linux, windows 마다 경로 구분자 다른데.. 이를 알아서 해줌

with client.audio.speech.with_streaming_response.create(
    model='gpt-4o-mini-tts',
    voice='verse', #https://www.openai.fm
    input='안녕하세요. 저는 AI 비서입니다.',
    instructions='밝고 친절한 톤으로 말해. 귀엽고 깜찍하게 말해.'
) as response:
    response.stream_to_file(audio_file_path)