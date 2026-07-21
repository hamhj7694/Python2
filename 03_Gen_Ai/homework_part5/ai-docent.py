from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
import streamlit as st
import base64
import time

load_dotenv()
client=OpenAI()

#[기능함수 #1] 이미지 분석 및 텍스트 생성 
def docentGPT(prompt, uploaded_image):
    #AI 지침 만들기 -- 프롬프트 엔지니어링
    instructions = '''
    ## 역할
    너는 사용자가 업로드한 사진이나 미술 작품을 분석하고,
    필요할 때 웹 검색으로 관련 정보를 확인하여 설명하는 전문 도슨트야.

    ## 작업 절차
    1. 먼저 이미지에서 직접 확인할 수 있는 요소를 관찰해.
    - 인물, 사물, 배경
    - 색감, 구도, 재료와 표현 방식
    - 글자, 서명, 로고, 건축물 등 식별 단서

    2. 이미지 속 단서를 바탕으로 작품명, 작가, 장소 또는 대상의 후보를 판단해.

    3. 정확한 식별이나 최신 정보가 필요하면 웹 검색을 사용해 검증해.

    4. 검색 결과와 이미지의 특징이 충분히 일치할 때만
    작품명, 작가명, 장소 또는 대상을 확정적으로 설명해.

    5. 확실하지 않다면 억지로 단정하지 말고
    "정확한 식별은 어렵지만 ~로 보입니다"라고 밝혀.

    ## 답변 구성
    - 무엇이 보이는지
    - 무엇으로 추정되는지
    - 주요 특징과 감상 포인트
    - 필요한 경우 확인된 작품·작가·장소 정보
    - 불확실한 부분

    ## 답변 규칙
    - 반드시 한국어로 답해.
    - 10줄 이내로 간결하게 설명해.
    - 일반인이 이해하기 쉬운 자연스러운 말투를 사용해.
    - 이미지에서 보이지 않는 사실을 만들어내지 마.
    - 검색 결과만 믿고 이미지와 일치하지 않는 정보를 붙이지 마.
    - 작품명, 작가명, 제작 연도, 장소는 근거가 충분할 때만 단정해.
    - 이미지 관찰 내용과 웹 검색으로 확인한 정보를 구분해.
    - 검색으로 확인하지 못한 정보는 확인된 것처럼 말하지 마.
    '''
    
    image_file = uploaded_image.getvalue()

    base64_image = base64.b64encode(image_file).decode('utf-8')

    image_type= uploaded_image.type

    image_url= f'data:{image_type};base64,{base64_image}'

    input_data=[{
        'role':'user',
        'content':[
            {'type':'input_text', 'text': prompt},
            {'type':'input_image', 'image_url': image_url},
        ]
    }]

    response= client.responses.create(
        model='gpt-4o-mini',
        input= input_data,
        instructions=instructions,
        max_output_tokens=1000,
    )
    return response.output_text

def TTS(text):
    # 매번 다른 파일명 생성
    timestamp = int(time.time() * 1000)

    audio_file_path = (
        Path(__file__).parent
        / f'response_audio_{timestamp}.mp3'
    )

    with client.audio.speech.with_streaming_response.create(
        model='gpt-4o-mini-tts',
        voice='marin',
        input=text,
        instructions='''
        차분하고 신뢰감 있는 전문 도슨트처럼 말해줘.

        - 전체적으로 안정적이고 부드러운 톤을 유지해.
        - 말하는 속도는 보통보다 약간 느리게 해.
        - 문장을 또렷하게 읽되, 지나치게 힘주거나 과장하지 마.
        - 관람객 한 명에게 조용히 설명하듯 자연스럽게 말해.
        - 중요한 작품명이나 핵심 표현만 가볍게 강조해.
        - 문장 사이에는 짧고 자연스러운 쉼을 둬.
        - 감탄하거나 연기하듯 말하지 마.
        - 뉴스 앵커처럼 딱딱하거나 기계적으로 읽지 마.
        - 한국어 발음을 정확하게 해.
        - 작품명, 작가명, 외국어 고유명사는 천천히 분명하게 읽어.
        '''
    ) as response:
        response.stream_to_file(audio_file_path)

    # 생성된 MP3 파일 읽기
    with open(audio_file_path, 'rb') as f:
        data = f.read()

    # 파일 생성 실패 확인
    if not data:
        st.error('생성된 음성 파일이 비어 있습니다.')
        return

    # Base64 변환
    b64 = base64.b64encode(data).decode('utf-8')

    # HTML 오디오 자동재생
    md = f'''
    <audio controls autoplay preload="auto">
        <source
            src="data:audio/mpeg;base64,{b64}"
            type="audio/mpeg"
        >
        브라우저가 오디오 재생을 지원하지 않습니다.
    </audio>
    '''

    st.markdown(md, unsafe_allow_html=True)

    return data


#------------------------
def main():
    st.set_page_config(
        page_title='도슨트', page_icon='🖼️', layout='wide'
    )

    # 결과 저장용
    if 'docent_text' not in st.session_state:
        st.session_state.docent_text = None

    if 'docent_history' not in st.session_state:
        st.session_state.docent_history = []
        
    if 'current_filename' not in st.session_state:
        st.session_state.current_filename = None

    if 'current_prompt' not in st.session_state:
        st.session_state.current_prompt = None

    if 'current_image_data' not in st.session_state:
        st.session_state.current_image_data = None

    if 'current_audio_data' not in st.session_state:
        st.session_state.current_audio_data = None

    #화면 2개의 컬룸으로 구성
    col1, col2= st.columns([1,2], gap='large')
    
    with col1:
        st.header('도슨트')
        st.write(
            '사진이나 그림을 올려보세요!'
            '도슨트가 설명해 드립니다!'
        )
        st.markdown('---')
        st.image('./logo-ai-docent.png', width='stretch')

    with col2:
        uploaded_image = st.file_uploader(
            '이미지를 업로드하세요',
            type=['png', 'jpg', 'jpeg', 'webp']
        )

        prompt = st.text_area(
            '무엇이 궁금하세요? 요청 사항이 있나요?',
            value='이 이미지를 재미있고 유쾌한 도슨트처럼 설명해줘. 2줄로 짧게 설명해줘.',
            height=120
        )

        analyze_button = st.button(
            '도슨트 해설 시작',
            type='primary',
            use_container_width=True
        )
        st.markdown('---')

        if uploaded_image is None:
            st.info('해설이 궁금한 이미지를 업로드 해주세요')
        else:
            st.subheader('업로드 이미지')

            st.image(
                uploaded_image,
                caption='도슨트가 감상할 이미지',
                width='stretch'
            )

        if analyze_button:

            if uploaded_image is None:
                st.warning('이미지를 먼저 업로드해 주세요!')
                    
            elif not prompt.strip():
                st.warning('도슨트에게 요청할 내용을 입력해 주세요!')

            else:
                try:
                    with st.spinner(
                        '도슨트가 작품을 감상하고 있어요'
                    ):
                        response = docentGPT(prompt, uploaded_image)

                    # 기존에 표시 중인 해설이 있다면 이전 기록으로 이동
                    if st.session_state.docent_text is not None:
                        st.session_state.docent_history.insert(
                            0,
                            {
                                'filename': st.session_state.current_filename,
                                'prompt': st.session_state.current_prompt,
                                'response': st.session_state.docent_text,
                                'image_data': st.session_state.current_image_data,
                                'audio_data': st.session_state.current_audio_data
                            }
                        )

                    # 새 결과를 현재 결과로 저장
                    st.session_state.docent_text = response
                    st.session_state.current_filename = uploaded_image.name
                    st.session_state.current_prompt = prompt

                    # 현재 이미지의 실제 바이트 데이터 저장
                    st.session_state.current_image_data = uploaded_image.getvalue()

                    # 새 이미지에는 아직 음성이 없으므로 초기화
                    st.session_state.current_audio_data = None
                    
                except Exception as error:
                    st.error(
                        f'이미지 분석이 어렵군요.. 허허허: {error}'
                    )

        if (
            st.session_state.docent_text
            and uploaded_image is not None
            and st.session_state.current_filename == uploaded_image.name
        ):
            st.markdown('---')
            st.subheader('도슨트의 해설')

            st.success(st.session_state.docent_text)

            if st.button(
                '음성 해설 듣기',
                use_container_width=True
            ):
                try:
                    with st.spinner(
                        '도슨트가 목소리를 준비하고 있습니다...'
                    ):
                        audio_data = TTS(st.session_state.docent_text)
                        st.session_state.current_audio_data = audio_data

                except Exception as error:
                    st.error(
                        f'음성 생성 중 오류가 발생했습니다: {error}'
                    )
                        
        # 이전 작품 해설 아코디언
        if st.session_state.docent_history:
            st.markdown('---')

            with st.expander(
                f'이전 작품 해설 ({len(st.session_state.docent_history)}개)',
                expanded=False
            ):
                for index, item in enumerate(
                    st.session_state.docent_history,
                    start=1
                ):
                    st.markdown(
                        f"### {index}. {item['filename']}"
                    )

                    # 이전 이미지 출력
                    if item.get('image_data'):
                        st.image(
                            item['image_data'],
                            caption=item['filename'],
                            width='stretch'
                        )

                    st.caption(
                        f"요청 내용: {item['prompt']}"
                    )

                    st.write(
                        item['response']
                    )

                    # 이전 음성 출력
                    if item.get('audio_data'):
                        st.audio(
                            item['audio_data'],
                            format='audio/mp3'
                        )
                    else:
                        st.caption('이 해설은 음성이 생성되지 않았습니다.')

                    st.markdown('---')
if __name__ =='__main__':
    main()