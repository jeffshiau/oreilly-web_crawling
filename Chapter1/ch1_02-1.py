"""
try...except... 防止出錯
"""
from urllib.request import urlopen
from urllib.error import HTTPError, URLError
from bs4 import BeautifulSoup

url = "http://www.pythonscraping.com/pages/page1.html"

# 確認目標URL存在
try: 
    html = urlopen(url) 

except HTTPError as e:
    print(e)

except URLError as e:
    print(e)

else:
    print("it worked!")


# URL確實存在，但內容標籤未必符合我們爬取格式規範
# 再次檢查，檢查內容標籤格式(若目標標籤不存在，bs會回傳NoneType)
html = urlopen(url) 
bs = BeautifulSoup(html.read(), 'html.parser')

"""
nonExistingTag、anotherTag是兩個不存在的tag，此處用來測試
"""
try: 
    badContent = bs.nonExistingTag.anotherTag

except AttributeError as e: 
    print("tag not found")

else: 
    if badContent == None: 
        print("tag not found")
    else: 
        print(badContent)