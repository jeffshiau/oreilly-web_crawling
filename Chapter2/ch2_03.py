"""
走訪樹(tree)
處理子節點、後代(.children、.descendants)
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

# .children: 獲取ID為giftList的下面一層元件
print("get children: ")
for child in bs.find('table', {'id': 'giftList'}).children: 
    print(child)

print("--------------------------------------------------------------------------------------")

# .descendants: 獲取ID為giftList的下面所有元件
print("get descendants: ")
for des in bs.find('table', {'id': 'giftList'}).descendants: 
    print(des)

print("Done!")