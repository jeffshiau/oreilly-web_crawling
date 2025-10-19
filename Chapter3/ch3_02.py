"""
p.31
# 僅取出"主題連結"
ch3_01.py 會爬出該網站中所有連結，但會包含一些不需要的連結，如Contact_us、Privacy_policy等
因此，我們需要判斷"主題連結(重要的，跟目標網站內容相關的連結)"或"其他連結"
主題連結通常有三個特徵:
1. 都在id為bodyContent的div中
2. URL中沒有冒號
3. URL以/wiki/開頭
上述規則可用正規表達式整理為 ^(/wiki/)((?!:).)*$")
"""
from urllib.request import urlopen, Request
from bs4 import BeautifulSoup
import re # 正規表達式

url = "https://en.wikipedia.org/wiki/Kevin_Bacon"

# 建立 Request，帶上 User-Agent
req = Request(
    url, 
    headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
    }
)

# 加上headers發送請求
with urlopen(req) as response:
    html = response.read()

bs = BeautifulSoup(html, 'html.parser')

# 搜尋所有div中id為bodyContent且"符合規則"的超連結(規則用正規表達式表達)
for link in bs.find('div', {'id': 'bodyContent'}).find_all('a', href = re.compile('^(/wiki/)((?!:).)*$')): 
    if 'href' in link.attrs: 
        print(link.attrs['href'])