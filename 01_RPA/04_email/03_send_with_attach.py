from account import EMAIL_ADDRESS, EMAIL_APP_PW
import smtplib
from email.message import EmailMessage

msg= EmailMessage()

msg['Subject']='첨부파일 테스트 메일입니다'
msg['From']= EMAIL_ADDRESS
mail_list= ['hamhj7694@gmail.com', 'kimzihawn@gmail.com']
msg['To']= ", ".join(mail_list)
msg.set_content('첨부파일을 보냅니다. 확인 부탁드립니다.')

#3. 첨부파일 전송위해 파일을 binary mode로 읽어야 함. 파일타입(mime)을 명시해야함
with open('./04_email/aaa.png', 'rb') as file:
    msg.add_attachment(file.read(), maintype='image', subtype='png', filename=file.name)#(파일 데이터 bytes, MIME type(main,sub), 파일명) #마임타입 종류를 알고싶다면. 검색 mime type list

with open('./04_email/aaa.pdf', 'rb') as file:
    msg.add_attachment(file.read(), maintype='application', subtype='pdf', filename=file.name)

with open('./04_email/aaa.xlsx', 'rb') as file:
    #msg.add_attachment(file.read(), maintype='application', subtype='vnd.openxmlformats-officedocument.spreadsheetml.sheet', filename=file.name)
    #or
    msg.add_attachment(file.read(), maintype='application', subtype='octet-stream', filename= file.name)

#-------------------------------------
#4. SMTP 객체 생성, 이메일 메시지 전송
with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
    smtp.ehlo()
    smtp.starttls()
    smtp.login(EMAIL_ADDRESS, EMAIL_APP_PW)

    smtp.send_message(msg)