"""
p.40
相較ch3_06.py只修改get_all_external_liks(優化)
將爬取程式區分成"內部網站"及"外部網站"分別處理
兩者在爬到陌生連結(第一次爬到)時都是直接加入清單，區別為在爬取到重複的連結(已經在清單中)時，
內部: 不理會(加入清單也沒差)
外部: 不加入清單
"""

from urllib.request import urlopen, Request
from urllib.parse import urlparse
from bs4 import BeautifulSoup

from ch3_06 import get_internal_links, get_external_links

START_URL = "http://oreilly.com"

# 蒐集所有網站用的set
all_external_links = set()
all_internal_links = set()

def get_all_external_liks(URL): 

    # 建立 Request，帶上 User-Agent
    req = Request(
        URL, 
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
        }
    )
    # 加上headers發送請求
    with urlopen(req) as response:
        html = response.read()
    bs = BeautifulSoup(html, 'html.parser')

    domain = "{}://{}".format(urlparse(URL).scheme, urlparse(URL).netloc)

    external_links = get_external_links(bs, domain)
    internal_links = get_internal_links(bs, domain)

    for link in external_links: 
        if link not in external_links: 
            print(link)
            all_internal_links.add(link)

    for link in internal_links: 
        if link not in all_internal_links: 
            print(link)
            all_internal_links.add(link)
            get_all_external_liks(link)


all_internal_links.add(START_URL)
get_all_external_liks(START_URL)