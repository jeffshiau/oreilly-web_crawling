"""
p.50
使用ch4_02.py中定義的類別撰寫Crawler爬取指定URL網站特定標題與內容

透過一個固定模板 "高效率爬取" 多個網站，參數模型以字串(放入list)呈現
犧牲一些彈性，但提高效率
"""

import requests
from bs4 import BeautifulSoup
import ch4_02

class Crawler:
    def get_page(self, url):
        try: 
            req = requests.get(url)
        except requests.exceptions.RequestException: 
            return None
        return BeautifulSoup(req.text, 'html.parser')

    def safe_get(self, pageObj, selector): 
        """
        從BeautifulSoup物件選擇器取得內容字串的工具函式
        若沒有找到指定選擇器物件 則回傳空字串
        """
        selectElements = pageObj.select(selector)
        if selectElements is not None and len(selectElements) > 0: 
            return "\n".join([element.get_text() for element in selectElements])
        return ""

    def parse(self, site, url): 
        """
        從指定網頁URL擷取內容
        """
        bs = self.get_page(url)
        if bs is not None: 
            title = self.safe_get(bs, site.title_tag)
            body = self.safe_get(bs, site.body_tag)
            if title != '' and body != '': 
                content = ch4_02.Content(url, title, body)
                content.print()


# 定義網站物件並啟動
crawler = Crawler()

site_data = [
    ["O\"Reilly Media", "http://oreilly.com", "h1", "section#product-description"], 
    ["Reuters", "http://reuters.com", "h1", "div.StandardArticleBody_body_1gnLA"], 
    ["Brookings", "http://www.brookings.edu", "h1", "div.post-body"], 
    ["New York Times", "http://nytimes.com", "h1", "p.story-content"]
]
websites = []

for row in site_data: 
    websites.append(ch4_02.Website(row[0], row[1], row[2], row[3]))

crawler.parse(websites[0], "http://shop.oreilly.com/product/0636920028154.do")
crawler.parse(websites[1], "http://www.reuters.com/article/us-usa-epa-pruitt-idUSKBN10W2D0")
crawler.parse(websites[2], "https://www.brookings.edu/blog/techtank/2016/03/01/idea-to-retire-old-methods-of-policy-education/")
crawler.parse(websites[3], "https://www.nytimes.com/2018/01/28/business/energy-environment/oil-boom.html")

print("websites", websites)