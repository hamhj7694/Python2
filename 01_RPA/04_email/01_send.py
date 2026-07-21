# 이메일 전송 자동화 - google email로 실습
# 로그인 필요함. 단, 앱에서 로그인하는 [앱 비밀번호]를 이용 ~ 보안수준이 낮은 16자리 비밀번호 (실제 id, pw 아니고)

# 구글 계정 로그인 후 설정 필요
# [계정 관리] 버튼을 누르면.. 페이지의 좌측에 [보안 및 로그인] 메뉴 선택 ~ 2단게 인증 되어 있어야 함.
# 상단 검색창에 '앱 비밀번호' 검색 --> 생성 페이지 열림
# 이 앱만의 고유한 비밀번호 16자 나옴!

# 노출되면 안되는 민감한 계정 정보는 account.py에 따로 넣어두고, 추후에 깃이그노어로 안 보이게 할 수 있음
from account import EMAIL_ADDRESS, EMAIL_APP_PW

# 이메일 전송을 위한 규약 : smtp [simple mail transfer protocol]
# smtplib -- 이 규약을 이용해 이메일을 전송해주는 파이썬의 표준 모듈
import smtplib

# SMTP 라는 객체 생성해 메일 전송 작업 수행 (두가지 값 요구 -- 메일 서버명, 포트번호)
with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
    smtp.ehlo() #연결이 잘 되었는지 확인하기 [extended Hello 확장된 헬로우]
    smtp.starttls() #모든 내용은 암호화 해서 전송 - tls [transport layer security 전송 층 암호화]
    smtp.login(EMAIL_ADDRESS, EMAIL_APP_PW)

    # 메일의 제목, 내용 (한글 안)
    subject = "TEST RPA EMAIL"
    body = "this is rpa test mail."

    # 이메일 보내는 정해진 형식 "Subject: 제목\n내용"
    message= f"Subject: {subject}\n{body}"
    smtp.sendmail(EMAIL_ADDRESS, "hamhj7694@gmail.com", message) #발신자 메일, 수신자 메일, 메시지(제목,내용)