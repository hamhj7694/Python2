# 메일박스(구글 inbox = 수신함)을 접근하는 외부모듈 설치
# pip install imap-tools
from account import *
from imap_tools import MailBox

#1. 메일박스 읽어오기 위한 객체 생성
mailbox= MailBox('imap.gmail.com', 993) #imap port 번호 993 [인터넷 메일 억세스 프로토콜]
#2. 로그인, 특정 수신함 열기
mailbox.login(EMAIL_ADDRESS, EMAIL_APP_PW, initial_folder='INBOX')

#3. 메일함에서 최신순(reverse=True)로 메시지 읽어오기. 일단 1개만..!
for msg in mailbox.fetch(limit=1, reverse=True):
    print('제목:', msg.subject)
    print('발신자:', msg.from_) #변수명에 _ 적어야 함
    print('수신자:', msg.to)
    print('참조:',msg.cc)
    print('비밀참조:', msg.bcc)
    print('수신날짜:', msg.date) #시간대가 구글이라서 미국 시간일 수도 있음
    print('본문내용:', msg.text)
    print('HTML 메시지:', msg.html)
    print('-'*40)

    #혹시 첨부파일이 있다면 자동으로 다운로드 되게하기
    for file in msg.attachments:

        #원본파일명에 경로이름이 써있음... 분리 필요!
        path= file.filename.split('/')
        name= path[ len(path)-1 ]

        print('첨부파일명:', name)
        print('첨부타입:', file.content_type)
        print('파일크기:', file.size, "bytes")

        with open('./04_email/rpa_mail_download_' + name, 'wb') as f:
            f.write(file.payload)
            print('첨부파일 {} 다운로드 완료'.format(name))
        print('~'*30)

#-----------------------
#4. 메일박스에서 로그아웃
mailbox.logout()