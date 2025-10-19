"""
p.38
ch3_05.py會根據連結逐個爬取網頁(忽略外部連結，因為有正規表達式限制)，建構網路地圖
現在我們不忽略外部連結，爬取整個網際網路上的資源，爬取前我們應該注意: 
1. 目標資料為何?是否只需爬取幾個特定網站(較容易實現)?或是真的毫無限制爬取整個網際網路中所有網站?
2. 程序爬取到特定網站時會立即順著此外部連結爬到另一個網站?或是繼續爬目前網站?
3. 有沒有想排除的網站?是否爬取英文網站?
4. 法律問題
"""

from urllib.request import urlopen, Request
from urllib.parse import urlparse
from bs4 import BeautifulSoup
import datetime
import time
import random as rd
import re # 正規表達式

START_URL = "http://oreilly.com"

pages = set()

# 將時間加入隨機種子以增強其隨機性
rd.seed(datetime.datetime.now().timestamp())

# 取得網頁上所有內部連結清單
def get_internal_links(bs, URL): 
    URL = "{}://{}".format(urlparse(URL).scheme, urlparse(URL).netloc)
    internal_links = []

    # 找出以"/"開頭的所有連結
    for link in bs.find_all('a', href = re.compile('^(/|.*' + URL + ')')): 
        if link.attrs['href'] not in internal_links:
            if (link.attrs['href'].startwith('/')): 
                internal_links.append(URL + link.attrs['href'])
            else: 
                internal_links.append(link.attrs['href'])

    return internal_links


# 取得網頁上所有外部連結清單
def get_external_links(bs, URL):
    external_links = []

    # 找出所有以http開頭且不含當前URL的連結
    for link in bs.find_all('a', href = re.compile('^(http|www)((?!' + URL + ').)*$')): 
        if link.attrs['href'] is not None:
            if link.attrs['href'] not in external_links:
                external_links.append(link.attrs['href'])

    return external_links


def get_random_external_link(starting_url):

    # 建立 Request，帶上 User-Agent
    req = Request(
        starting_url, 
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
        }
    )
    # 加上headers發送請求
    with urlopen(req) as response:
        html = response.read()
    bs = BeautifulSoup(html, 'html.parser')

    external_links = get_external_links(bs, urlparse(starting_url).netloc)
    if len(external_links) == 0: 
        print("No external link, looking around the site for one!")
        domain = "{}://{}".format(urlparse(starting_url).scheme, urlparse(starting_url).netloc)
        internal_links = get_internal_links(bs, domain)

        return get_random_external_link(internal_links[rd.randint(0, len(internal_links) - 1)])
    
    else: 
        return external_links[rd.randint(0, len(external_links) - 1)]



def follow_external_only(starting_site): 
    external_link = get_random_external_link(starting_site)
    print("Random external link:", external_link)
    follow_external_only(external_link)
    time.sleep(2)


follow_external_only(START_URL)