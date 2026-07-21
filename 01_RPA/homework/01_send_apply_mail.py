from account import *
import smtplib
from email.message import EmailMessage

#----------------
# 신청자 리스트
class Proposer:
    def __init__(self, course, name, phone):
        self.course = course
        self.name = name
        self.phone = phone

    def send_mail(self):
        msg= EmailMessage()

        msg['From']= EMAIL_ADDRESS
        mail_list= ['hamhj7694@gmail.com', 'kimzihawn@gmail.com']
        msg['To']= ", ".join(mail_list)
        msg['Subject']='모의 면접 신청합니다.'
        msg.set_content(f'{self.course}/{self.name}/{self.phone}')

        try:
            with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
                smtp.ehlo()
                smtp.starttls()
                smtp.login(EMAIL_ADDRESS, EMAIL_APP_PW)
                smtp.send_message(msg)
        except Exception as e:
            print(f"{self.name}님 메일 발송 실패: {e}")

#----------------
proposer_data = [
    ("aix", "손흥민", "1234"),
    ("web", "김민재", "5678"),
    ("aix", "류현진", "1111"),
    ("aix", "박찬호", "2222"),
    ("web", "김연아", "3333"),
    ("design", "박세리", "4444")
]
proposers = [Proposer(course, name, phone) for course, name, phone in proposer_data]

#----------------
print("--- 메일 발송 ---")
for p in proposers:
    p.send_mail()