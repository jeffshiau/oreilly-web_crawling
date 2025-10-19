"""
簡易bs連線
"""
from urllib.request import urlopen
from bs4 import BeautifulSoup

url = "http://www.pythonscraping.com/pages/page1.html"
url2 = "https://www.google.com"

html = urlopen(url) # 回傳 http.client.HTTPResponse 物件
# print(html.read())  # 用read()取得html內容

"""
BeautifulSoup() 中傳入兩個參數，第一個參數為 HTML文字；第二個參數為 BeautifulSoup用來解構HTML的程序(通常沒差)
也可以用lxml 解析，lxml更能處理雜亂的HTML，如無封閉的tag，缺點為依賴第三方C語言進行安裝，易用性可能有問題
e.g. bs = BeautifulSoup(html.read(), 'lxml')
也能用html5lib，也能處理雜亂的HTML，缺點為依賴第三方C語言進行安裝，且速度較前兩者慢
e.g. bs = BeautifulSoup(html.read(), 'html5lib')
"""
# bs = BeautifulSoup(html, 'html.parser')
bs = BeautifulSoup(html.read(), 'html.parser')
print(bs)