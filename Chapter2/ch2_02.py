"""
大致同 session2_01
詳細解釋 BeautifulSoup: find() and find_all()
"""
from urllib.request import urlopen
from bs4 import BeautifulSoup

url = "http://www.pythonscraping.com/pages/warandpeace.html"


html = urlopen(url)
bs = BeautifulSoup(html.read(), 'html.parser')

"""
find() and find_all()參數比較(大部分只需要大部分只需要tag及attributes) : 
find(tag, attributes, recursive, text, keywords)
find_all(tag, attributes, recursive, text, limit, keywords)

# 參數逐一解釋 : 
tag : 想抓取目標的tagnamt
attributes : 想抓取目標的屬性名稱
recursive : 參數為布林值。若recursive為true，函式會從該標籤及其子標籤抓取相符的所有標籤；
            若recursive為false，則只會抓取該文件的第一層
text : 較罕見，根據標籤的文字內容而非屬性進行撈取
limit : 僅find_all()有此參數，指定要抓取網頁前x筆資料(但未必會依順序))
keywords : 可選取帶有特定屬性或設定屬性的標籤(不常用)
"""

# 透過 find_all 取得所有 tag為span 且 class為green 的內容
nameList = bs.find_all("span", {"class": "green"})
for name in nameList:
    """
        name:取得整個標籤
        name.get_text():取得標籤中文字部分，若有超連結、圖片也會轉成純文字回傳。
        由於get_text()會破壞內容結構，因此應該作為最後輸出的操作手段。
    """
    # print("name", name)
    print(name.get_text())