"""
走訪樹(tree)
處理姊妹、父節點(next_siblings、parents)
"""
from urllib.request import urlopen
from bs4 import BeautifulSoup

url = "http://www.pythonscraping.com/pages/page3.html"


html = urlopen(url)
bs = BeautifulSoup(html.read(), 'html.parser')
# print("All HTML: ", bs)

"""
子節點(children) : 在父節點下面一層
後代(descendant) : 在父節點下任一層

BeautifulSoup 都能處理目標標籤的後代
"""

# .next_siblings: 從表格中獲取資料，特別擅長有標題列的表格
print("get sibling: ")
for sibling in bs.find('table', {'id': 'giftList'}).tr.next_siblings: 
    print(sibling)

# 另有 previous_siblings與next_siblings相對，從尾端姊妹開始往前取
"""
回傳除第一列標題外產品表格的所有產品列
跳過標題列是因為物件本身(即標題)並不是自己的姊妹，會從下一個姊妹開始呼叫
"""


print("-----------------------------------------------------------------------------")

# .parents: 取得父節點
print("get parents: ")
print(bs.find('img', {'src': '../img/gifts/img1.jpg'}).parent.previous_sibling.get_text())

"""
目標HTML如下: 
<tr>
    -td
    -td
    -td   ---(3)
        -"$15.00"   ---(4)
    -td    ---(2)
        - <img src = "../img/gifts/img1.jpg">    ---(1)

bs.find('img', {'src': '../img/gifts/img1.jpg'}).parent.previous_sibling.get_text()撈取順序如上方順序所示
"""