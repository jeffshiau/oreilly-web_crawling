"""
內容同web_climbing02，將其改寫為func以便維護使用
"""
from urllib.request import urlopen
from urllib.error import HTTPError, URLError
from bs4 import BeautifulSoup

# 確認目標url，回傳html
def getHTML(url): 
    """
        解析目標URL的HTML
        若不存在則輸出錯誤原因，並回傳None
    """
    try:
        html = urlopen(url)
    except HTTPError as e:
        print(e)
        return None
    except URLError as e:
        print(e)
        return None
    return html

# 確認目標html中有title並回傳
def getTitle(html):
    try: 
        bs = BeautifulSoup(html.read(), 'html.parser')
        # title = bs.body.h1
        title = bs.h1

    except AttributeError as e: 
        print("tag not found")
        return None

    else: 
        if title == None: 
            print("title not found")
            return None
        else: 
            # print(title)
            return title


url = "http://www.pythonscraping.com/pages/page1.html"
html = getHTML(url)

if html != None:
    title = getTitle(html)
    print(title)
