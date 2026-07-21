from account import *
import smtplib
from email.message import EmailMessage
import time

# 받을 사람 이메일
TO_EMAIL = "kimzihawn@gmail.com"

print("--- 메일 발송 시작 ---")

try:
    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.ehlo()
        smtp.starttls()
        smtp.login(EMAIL_ADDRESS, EMAIL_APP_PW)

        for num in range(1,10000):
            msg = EmailMessage()

            msg["From"] = EMAIL_ADDRESS
            msg["To"] = TO_EMAIL
            msg["Subject"] = f"BOOM!!!!!!!!!! - {num}"

            msg.set_content(f'''BOOM!!!!!!!!!!!!!!!!!!!!!!!!!
BOOM!!!!!!!!!!!!!!!!!!!!!!!!!
BOOM!!!!!!!!!!!!!!!!!!!!!!!!!
BOOM!!!!!!!!!!!!!!!!!!!!!!!!!''')

            smtp.send_message(msg)
            print(f"{num}번 메일 발송 완료")

except Exception as e:
    print(f"메일 발송 실패: {e}")

print("--- 메일 발송 종료 ---")