import requests
import openpyxl
from datetime import datetime
import os
import re
import html

client_id = "QNeS7UO7OOjmcVsVHI1k"
client_secret = "PX3B5Dpng7"

url = "https://openapi.naver.com/v1/search/news.json"

headers = {
    "X-Naver-Client-Id": client_id,
    "X-Naver-Client-Secret": client_secret
}

params = {
    "query": "AI",
    "display": 10,
    "start": 1,
    "sort": "date"
}

response = requests.get(url, headers=headers, params=params)
data = response.json()

wb = openpyxl.Workbook()
ws = wb.active

ws.append(["no", "title", "originallink", "link", "description", "pubDate"])

news_list = data["items"]

for i in range(len(news_list)):
    news = news_list[i]

    title = news["title"]
    title = html.unescape(title)
    title = re.sub("<.*?>", "", title)

    description = news["description"]
    description = html.unescape(description)
    description = re.sub("<.*?>", "", description)

    ws.append([
        i + 1,
        title,
        news["originallink"],
        news["link"],
        description,
        news["pubDate"]
    ])

if not os.path.exists("news_archive"):
    os.mkdir("news_archive")

today = datetime.now().strftime("%Y%m%d")
filename = "news_archive/" + today + ".xlsx"

count = 1

while os.path.exists(filename):
    filename = "news_archive/" + today + "(" + str(count) + ").xlsx"
    count = count + 1

wb.save(filename)

print(filename + " 저장 완료")