##### 기본 정보 입력 #####
import re
import tempfile
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
model= ChatOpenAI(model='gpt-4o-mini', temperature=1, max_completion_tokens=1000)

from openai import OpenAI
client= OpenAI()

from langchain_core.prompts import ChatPromptTemplate

from pytubefix import YouTube

#========================
##### 기능 구현 함수 #####
# 유튜브 주소 형태를 저육 표현식(Regex)으로 체크
def youtube_url_check(url):
    youtube_pattern = re.compile(
        r"^(https?://)?"
        r"(www\.)?"
        r"(youtube\.com/watch\?v=|youtu\.be/|youtube\.com/shorts/)"
        r"[\w-]{11}"
        r"([&?].*)?$"
    )

    return bool(youtube_pattern.match(url.strip()))

# 주소를 입력받아 유튜브 동영상 음성 mp3 추출 다운로드 함수
def get_audio(url):
    youtube = YouTube(url)

    audio_stream = (
        youtube.streams
        .filter(
            only_audio=True,
            file_extension="mp4"
        )
        .order_by("abr")
        .desc()
        .first()
    )

    if audio_stream is None:
        raise RuntimeError(
            "사용 가능한 MP4 오디오 스트림을 찾지 못했습니다."
        )

    temp_dir = tempfile.mkdtemp(
        prefix="youtube_summary_"
    )

    downloaded_path = audio_stream.download(
        output_path=temp_dir
    )

    # 먼저 audio_path 생성
    audio_path = Path(downloaded_path)

    if not audio_path.exists():
        raise FileNotFoundError(
            "오디오 다운로드 파일을 찾을 수 없습니다."
        )

    if audio_path.stat().st_size == 0:
        raise RuntimeError(
            "다운로드된 오디오 파일이 비어 있습니다."
        )

    # 디버깅 출력은 audio_path 생성 이후
    st.write("다운로드 파일:", audio_path.name)
    st.write("확장자:", audio_path.suffix)
    st.write("파일 크기:", audio_path.stat().st_size)
    st.write("MIME 타입:", audio_stream.mime_type)
    st.write("오디오 코덱:", audio_stream.audio_codec)

    return str(audio_path), youtube.title

# 음성 파일 주소를 전달 받아 스크립트 추출 함수
def get_transcribe(file_path):
    audio_path = Path(file_path)

    if not audio_path.exists():
        raise FileNotFoundError(
            f"오디오 파일을 찾을 수 없어요: {audio_path}"
        )

    file_size = audio_path.stat().st_size

    if file_size == 0:
        raise ValueError(
            "오디오 파일이 비어 있습니다."
        )

    if file_size > 25 * 1024 * 1024:
        raise ValueError(
            "오디오 파일이 25MB를 초과했습니다. "
            "더 짧은 영상으로 테스트해 주세요."
        )

    with open(audio_path, "rb") as audio_file:
        transcript = client.audio.transcriptions.create(
            model="gpt-4o-mini-transcribe",
            file=audio_file
        )

    return transcript.text

# 영어 입력이 들어오면 한글로 번역, 불릿 포인트 요약
def trans(text: str) -> str:
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
너는 유튜브 콘텐츠 전문 요약가야.

사용자가 제공한 내용을 분석해 다음 형식으로 한국어로 작성해.

작성 규칙:
- 원문 언어가 영어 또는 다른 언어라면 자연스러운 한국어로 번역해.
- 이미 한국어라면 번역하지 말고 자연스럽게 다듬어.
- 핵심 주장과 내용을 빠뜨리지 마.
- 불필요한 반복과 광고성 문구는 제거해.
- 원문에 없는 사실은 추가하지 마.
- 확실하지 않은 내용은 확정적으로 말하지 마.

출력 형식:

## 한눈에 보는 요약
2~4문장

## 핵심 내용
- 핵심 내용 1
- 핵심 내용 2
- 핵심 내용 3
- 필요한 만큼 추가

## 주요 결론
2~4문장

## 이런 사람에게 유용해요
- 대상 또는 활용 상황
"""
        ),
        (
            "human",
            """
다음 내용을 한국어로 번역하고 핵심 내용을 불릿 포인트로 요약해줘.

내용:
{text}
"""
        )
    ])

    chain = prompt | model

    response = chain.invoke({
        "text": text
    })

    return response.content

#========================
##### 메인 함수 #####
def main():
    # 브라우저 탭 설정
    # main 함수 안에서 가장 먼저 실행
    st.set_page_config(
        page_title='유튜브 영상 요약·번역',
        page_icon='▶️',
        layout='wide'
    )

    # 결과 저장용 세션 상태 초기화
    if "summarize" not in st.session_state:
        st.session_state["summarize"] = ""

    if "transcript" not in st.session_state:
        st.session_state["transcript"] = ""

    if "video_title" not in st.session_state:
        st.session_state["video_title"] = ""

    if "audio_path" not in st.session_state:
        st.session_state["audio_path"] = None

    # 화면 제목
    st.title('유튜브 영상 요약·번역')

    st.write(
        '유튜브 링크를 입력하면 영상의 음성을 분석하여 '
        '한국어로 번역하고 핵심 내용을 요약합니다.'
    )

    st.markdown('---')

    # 유튜브 URL 입력
    youtube_url = st.text_input(
        '유튜브 링크를 입력하세요',
        placeholder='https://www.youtube.com/watch?v=...'
    )

    summarize_button = st.button(
        '영상 요약 시작',
        type='primary',
        use_container_width=True
    )

    # 요약 버튼 클릭
    if summarize_button:

        if not youtube_url.strip():
            st.warning('유튜브 링크를 입력해 주세요.')

        elif not youtube_url_check(youtube_url):
            st.warning('올바른 유튜브 링크 형식이 아닙니다.')

        else:
            try:
                progress = st.progress(0)
                status = st.empty()

                # 1. 오디오 다운로드
                status.write(
                    '1단계: 유튜브 영상의 오디오를 다운로드하고 있습니다.'
                )
                progress.progress(20)

                audio_path, video_title = get_audio(youtube_url)

                # 2. 음성을 텍스트로 변환
                status.write(
                    '2단계: 영상의 음성을 텍스트로 변환하고 있습니다.'
                )
                progress.progress(50)

                transcript = get_transcribe(audio_path)

                # 3. 번역 및 요약
                status.write(
                    '3단계: 내용을 한국어로 번역하고 요약하고 있습니다.'
                )
                progress.progress(80)

                summary = trans(transcript)

                # 결과 저장
                st.session_state["video_title"] = video_title
                st.session_state["audio_path"] = audio_path
                st.session_state["transcript"] = transcript
                st.session_state["summarize"] = summary

                progress.progress(100)
                status.success('영상 요약이 완료됐습니다.')

            except Exception as error:
                st.error(
                    f'영상 처리 중 오류가 발생했습니다: {error}'
                )

    # 결과 출력
    if st.session_state["summarize"]:
        st.markdown('---')

        st.subheader(
            st.session_state["video_title"]
        )

        st.markdown(
            st.session_state["summarize"]
        )

        with st.expander(
            '전체 스크립트 보기',
            expanded=False
        ):
            st.write(
                st.session_state["transcript"]
            )

        if st.session_state["audio_path"]:
            with st.expander(
                '추출한 오디오 듣기',
                expanded=False
            ):
                st.audio(
                    st.session_state["audio_path"]
                )

if __name__ == "__main__":
    main()