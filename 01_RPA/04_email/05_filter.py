#특정 조건의 메일만 필터링 하여 읽기

from imap_tools import MailBox
from account import *

#with 와 함께 하면 logout() 알아서
with MailBox('imap.gmail.com', 993).login(EMAIL_ADDRESS, EMAIL_APP_PW, initial_folder='INBOX') as mailbox:

    # #전체 메일 가져오기(메일이 너무 많으면 읽어올때 시간이 오래 걸림. limit=20로 제한)
    # for msg in mailbox.fetch(limit=20):
    #     print(f'보낸사람: {msg.from_} - 제목: {msg.subject}')
    
    # #읽지 않은 메일만 가져오기
    # for msg in mailbox.fetch('(UNSEEN)',limit=10): #정해진 글자 (UNSEEN)
    #     print(f'보낸사람: {msg.from_} - 제목: {msg.subject}')

    # # 특정인이 보낸 메일만 가져오기
    # for msg in mailbox.fetch('(FROM hamhj7694@gmail.com)'): #정해진 글자 (FROM 발신자)
    #     print(f'보낸사람: {msg.from_} - 제목: {msg.subject}')

    # # 제목이나 본문에 특정 문자열이 포함된 메일만 가져오기
    # for msg in mailbox.fetch('(TEXT "AI")', limit=10): #정해진 글자 (TEXT "문자열")
    #     print(f'보낸사람: {msg.from_} - 제목: {msg.subject}')

    # # 제목에만 특정 문자열이 포함된 메일만 가져오기
    # for msg in mailbox.fetch('(SUBJECT "AI")', reverse=True, limit=10): #정해진 글자 (SUBJECT "문자열")
    #     print(f'보낸사람: {msg.from_} - 제목: {msg.subject}')

    # # 한글로 검색되게 하려면.. 전체메일을 가져온 후 반복문으로 코드를 구현해야함
    # for msg in mailbox.fetch(reverse=True, limit=10):
    #     if "테스트" in msg.subject:
    #         print(f'보낸사람: {msg.from_} - 제목: {msg.subject}')

    # # 특정 날짜 이후에 수신된 메일만 가져오기
    # for msg in mailbox.fetch('(SENTSINCE 01-Jul-2026)', limit=10, reverse=True): #7월 1일 이후로 전송 건 받아줘
    #     print(f'보낸사람: {msg.from_} - 제목: {msg.subject}')

    # # 특정 날짜에 수신된 메일만 가져오기
    # for msg in mailbox.fetch('(ON 08-Jul-2026)', limit=10, reverse=True): #7월 8일에 전송된 건만 받아줘
    #     print(f'보낸사람: {msg.from_} - 제목: {msg.subject}')

    # # 2개 이상의 조건을 모두 만족할 때!
    # # 특정 날짜에 특정인으로부터 수신된 메일만 가져오기
    # for msg in mailbox.fetch('(ON 08-Jul-2026 FROM hamhj7694@gmail.com)', limit=10, reverse=True): #7월 8일에 전송된 건만 받아줘
    #     print(f'보낸사람: {msg.from_} - 제목: {msg.subject}')

    # 2개 중 1개 이상의 조건을 만족할 때!
    # 특정 날짜에 특정인으로부터 수신된 메일만 가져오기
    for msg in mailbox.fetch('(OR ON 08-Jul-2026 FROM hamhj7694@gmail.com)', limit=10, reverse=True): #7월 8일에 전송된 건만 받아줘
        print(f'보낸사람: {msg.from_} - 제목: {msg.subject}')

# TIME 모듈을 이용해서 특정 날짜의 미국 약어 표시 만들 수 있음
import time
print(time.strftime('%d-%b-%Y')) # %b - month의 약어 표기(Abbreviated:약어) -- 여기에서 b를 가져옴.
print(time.strftime('%a')) # %a - 요일의 약어