from account import EMAIL_ADDRESS, EMAIL_APP_PW
import smtplib
#한글과 첨부파일 등을 함께 보낼 수 있는 EmailMessage 클래스 사용 
from email.message import EmailMessage

#1. 이메일 객체 생성
msg= EmailMessage()

#2. 제목/발신자 주소/수신자 주소 를 설정
msg['Subject']='테스트 메일입니다'  #제목
msg['From']= EMAIL_ADDRESS       #발신자 메일주소
# msg['To']= 'hamhj7694@gmail.com' #수신자 메일주소

#5. 여러명에게 전송하려면.. 리스트 이용
mail_list= ['hamhj7694@gmail.com', 'kimzihawn@gmail.com']
msg['To']= ", ".join(mail_list) #리스트를 특정 문자기준으로 합친 문자열 만들기 join

#6. 참조
msg['Cc']= 'kimzihawn@gmail.com'
#7. 비밀참조
msg['Bcc']= 'kimzihawn@gmail.com'

#3. 메일의 본문 내용
msg.set_content('이 메일은 테스트 메일입니다. 자동화 된 메일 시스템을 구축할 수 있어요!\n한글도 잘 보내집니다!')

#4. SMTP 객체를 생성하여 메일 메시지 전송
with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
    smtp.ehlo()
    smtp.starttls()
    smtp.login(EMAIL_ADDRESS, EMAIL_APP_PW)

    smtp.send_message(msg)