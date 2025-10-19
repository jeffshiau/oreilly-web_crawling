"""
p.30
撰寫網站爬行程序
本章會開始檢視真實世界中"多網頁"與"多網站"的網站爬行
核心是"遞迴"，我們需要從一個URL中找到其他目標URL並反覆解析、爬行

本章會開始進行一個六度分離專案，目標為: 從Eric Idle的維基網頁找出連結到Kevin Bacon的維基網頁的最短路徑連結

Eric Idle的維基網頁 : https://en.wikipedia.org/wiki/Eric_Idle
Kevin Bacon的維基網頁: https://en.wikipedia.org/wiki/Kevin_Bacon
"""

"""
!!!注意!!!
書上示範(2019年)沒有加上Headers，但現在維基百科友加上一些限制，會自動阻止所有沒加上Headers的請求
"""
from urllib.request import urlopen, Request
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/Kevin_Bacon"

# 建立 Request，帶上 User-Agent
req = Request(
    url, 
    headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
    }
)

# 加上headers發送請求
with urlopen(req) as response:
    html = response.read()

bs = BeautifulSoup(html, 'html.parser')

# print(bs)

# 爬取所有該網站中的連結
for link in bs.find_all('a'): 
    if 'href' in link.attrs: 
        print(link.attrs['href'])

