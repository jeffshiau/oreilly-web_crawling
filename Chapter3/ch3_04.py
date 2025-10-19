"""
p.34
"完整爬取"一個網站的方法一般是從頂層網站開始爬取，搜尋該頁面的所有內部連結，遍歷每個連結後再逐次爬取每個連結中的所有子連結
缺點為爬取數量會成指數型暴漲，且極有可能爬取到重覆連結
為避免爬取重複連結，我們將所有內部連結格式一致化後存入集合中，並將其打包成函式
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
                print("-----------------------------")

get_links('')