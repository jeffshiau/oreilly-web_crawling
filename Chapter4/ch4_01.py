"""
p.43
網站爬取模型
本章主要討論從各種網站蒐集有限類型的資料並以python object存進資料庫中

最佳方式為 : 完全無視網站(屏蔽特殊性)，不針對特定網站有的特定資料，而是根據需求找出擷取方法
意即不取無關緊要的特殊資料，擷取前確認是否必要，如果必要，是否可以之後另外擷取

** 建立類別(class)統一爬取格式 **

以下為一content類別實例，
(p.48)
"""
import requests
from bs4 import BeautifulSoup

class Content: 
    def __init__(self, url, title, body):
        self.url = url
        self.title = title
        self.body = body


def get_page(url): 
    req = requests.get(url)
    return BeautifulSoup(req.text, 'html.parser')


def scrape_NY_times(url): 
    bs = get_page(url)
    print("ny bs: \n")
    for i, x in enumerate(bs): 
        print(i, x)

    title = bs.find("h1").text
    lines = bs.find_all("p", {"class": "story-content"})
    body = "\n".join([line.text for line in lines])
    return Content(url, title, body)


def scrape_brookings(url): 
    bs = get_page(url)
    title = bs.find("h1").text
    body = bs.find_all("div", {"class": "post-body"})
    return Content(url, title, body)

# ---------------------------- 開始執行 ---------------------------
# ex1
url = "https://www.brookings.edu/blog/future-development/2018/01/26/delivering-inclusive-urban-access-3-uncomfortable-truths/"

content = scrape_brookings(url)
print("content", content)
print("title: {}".format(content.title))
print("URL: {}".format(content.url))
print("body: {}".format(content.body))

print(f"----------------------------------------ex1 Done----------------------------------------")

# ex2 
# 有error
url2 = "https://www.nytimes.com/2018/01/25/opinion/sunday/silicon-valley-immortality.html"

content2 = scrape_NY_times(url2)
print("content", content2)
print("title: {}".format(content2.title))
print("URL: {}".format(content2.url))
print("body: {}".format(content2.body))