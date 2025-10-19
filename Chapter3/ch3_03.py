"""
p.31
# 承ch3_02.py
ch3_02.py將表達式寫死，實用性較低
為能活用，將程式改成以下形式之一: 
1. 包裝成getLinks函式，從 /wiki/<Article_Name>形式的URL中取得相同形式的URL並回傳
2. 以任意主題連結呼叫getLinks主函式，並用回傳結果再次呼叫getLinks函式直到手動停止或無法找到新主題為止
"""

from urllib.request import urlopen, Request
from bs4 import BeautifulSoup
import datetime
import time
import random as rd
import re # 正規表達式

# 將時間加入隨機種子以增強其隨機性
rd.seed(datetime.datetime.now().timestamp())

url = "/wiki/Kevin_Bacon"

# 定義遞迴用主函式，取得目標URL中所有主題連結
def get_links(URL):
    """
    爬取目標URL中所有主題連結，並在所有主題連結中隨機取一個子主題連結繼續進行爬取
    """
    target_URL = "https://en.wikipedia.org{}".format(URL)

    # 建立 Request，帶上 User-Agent
    req = Request(
        target_URL, 
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
        }
    )
    # 加上headers發送請求
    with urlopen(req) as response:
        html = response.read()
    bs = BeautifulSoup(html, 'html.parser')

    return bs.find('div', {'id': 'bodyContent'}).find_all('a', href = re.compile('^(/wiki/)((?!:).)*$'))


links = get_links(url)
i = 1

# 重複執行get_links
# 目前尚未設置停止條件，之後應該要設置次數或爬取目標
while len(links) > 0: 
    time.sleep(2) # 設置休息時間，避免過於頻繁爬取被維基百科鎖IP
    new_article = links[rd.randint(0, len(links) - 1)].attrs['href']
    print(f"{i}. {new_article}")

    links = get_links(new_article)
    i += 1
