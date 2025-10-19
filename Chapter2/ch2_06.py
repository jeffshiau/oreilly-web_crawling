"""
正規表達是+BeautifulSoup
爬取 "http://www.pythonscraping.com/pages/page3.html"

存取屬性: 
可用anyTag.attrs取得anyTag的屬性清單
這會回傳一個python字典，內容為該標籤的所有屬性
操作方式為: myImgTag.attrs["src"] => 取得該圖片的來源
"""

from urllib.request import urlopen
from bs4 import BeautifulSoup
import re

url = "http://www.pythonscraping.com/pages/page3.html"
html = urlopen(url)
bs = BeautifulSoup(html.read(), 'html.parser')

"""
輸出../img/gifts/img下，以.jpg結束的圖片路徑
"""
images = bs.find_all("img", {"src": re.compile("\.\.\/img\/gifts/img.*\.jpg")})
for image in images: 
    print("image", image)
    print("image[src]", image["src"])
    print()