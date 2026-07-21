from imap_tools import MailBox
from account import *
import smtplib
from email.message import EmailMessage


proposer_list = []

with MailBox('imap.gmail.com', 993).login(EMAIL_ADDRESS, EMAIL_APP_PW, initial_folder='INBOX') as mailbox:

    for msg in mailbox.fetch(('ON 08-Jul-2026'), limit=100):
        if "모의 면접" in msg.subject:
            msg_body= msg.text
            proposer_data= [item.strip() for item in msg_body.split('/')]

            if len(proposer_data) == 3:
                proposer_dict = {
                    "course": proposer_data[0],
                    "name": proposer_data[1],
                    "phone": proposer_data[2],
                    "msg_from": msg.from_
                }
                proposer_list.append(proposer_dict)

#===========================
print("\n" + "="*40 + "\n")

print("[선정 명단]")
print('순번\t|\t과정명\t|\t이름\t|\t전화번호')
for idx, p in enumerate(proposer_list[:3], start=1):
    print(f"{idx}\t|\t{p['course']}\t|\t{p['name']}\t|\t{p['phone']}")

    msg= EmailMessage()

    msg['From']= EMAIL_ADDRESS
    msg['To']= p['msg_from']
    msg['Subject']='[선정] 모의 면접 신청'
    msg.set_content(f"{p['name']}님 축하드립니다. 모의면접 대상자로 선정되셨습니다. ( 선정순번 {idx}번 )")

    try:
        with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
            smtp.ehlo()
            smtp.starttls()
            smtp.login(EMAIL_ADDRESS, EMAIL_APP_PW)
            smtp.send_message(msg)
    except Exception as e:
        print(f"{p['name']}님 메일 발송 실패: {e}")

#===========================
print("\n" + "="*40 + "\n")
print('\n[대기자 명단]')
print('순번\t|\t과정명\t|\t이름\t|\t전화번호')
for idx, p in enumerate(proposer_list[3:], start=1):
    print(f"{idx}\t|\t{p['course']}\t|\t{p['name']}\t|\t{p['phone']}")

    msg= EmailMessage()

    msg['From']= EMAIL_ADDRESS
    msg['To']= p['msg_from']
    msg['Subject']='[탈락] 모의 면접 신청 '
    msg.set_content(f" {p['name']}님 모의 면접 대상자에 아쉽게도 선정되지 못했습니다.\n취소 인원이 발생하는 경우 연락드리겠습니다. ( 대기순번 {idx}번 )")

    try:
        with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
            smtp.ehlo()
            smtp.starttls()
            smtp.login(EMAIL_ADDRESS, EMAIL_APP_PW)
            smtp.send_message(msg)
    except Exception as e:
        print(f"{p['name']}님 메일 발송 실패: {e}")