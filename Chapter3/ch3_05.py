"""
p.36
為增強其實用性，我們會對網頁進行一些操作
首先，我們需要先觀察目標網站的幾個連結，整理出最佳做法或爬取模式

檢視維基百科中的幾個分頁，觀察後發現: 
1. 所有標頭都被包在h1/span下，這是網頁中唯一的h1標籤
2. 所有內容都在div #bodyContent 標籤內，但若我們只需要第一段文字，最好使用 div #mw-content-text/p(只取第一段)
3. 編輯連結僅出現在主題網頁中的 li #ca-edit/span/a 中的 li #ca-edit
根據以上觀察修改ch3_04.py
"""

from urllib.request import urlopen, Request
from bs4 import BeautifulSoup
import time
import re # 正規表達式

pages = set()

def get_links(URL):
    global pages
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

    try: 
        print(bs.h1.get_text())
        print(bs.find(id = 'mw-content-text').find_all('p'))
        print(bs.find(id = 'mw-content-text').find_all('p')[0])
        print(bs.find(id = 'ca-edit').find('span').find('a').attrs['href'])

    except (AttributeError, IndexError): 
        print("This page is missing something! Continue...")

    for link in bs.find_all('a', href = re.compile('^(/wiki/)')): 
        if 'href' in link.attrs: 
            if link.attrs['href'] not in pages: 
                # 抓到新頁面
                new_page = link.attrs['href']
                print(new_page)

                pages.add(new_page)
                print(pages)
                
                get_links(new_page)
                time.sleep(1)
                print("----------------------------------------------------------------------")

get_links('')