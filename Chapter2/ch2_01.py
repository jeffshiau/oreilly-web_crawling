"""
取得特定屬性的所有標籤
"""
from urllib.request import urlopen
from bs4 import BeautifulSoup

url = "http://www.pythonscraping.com/pages/warandpeace.html"


html = urlopen(url)
bs = BeautifulSoup(html.read(), 'html.parser')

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