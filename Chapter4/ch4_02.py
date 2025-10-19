"""
p.49
類別範例，擴充ch4_01.py的class
不單獨處理所有標籤參數: 使用 beautifulsoup.select與CSS選擇器字串組成的物件
"""

class Content: 
    def __init__(self, url, title, body):
        self.url = url
        self.title = title
        self.body = body

    def print(self):
        """
            彈性輸出函式控制列印項目
        """
        print("title: {}".format(self.title))
        print("URL: {}".format(self.url))
        print("body: {}".format(self.body))


class Website:
    """
        包含網站結構資訊
        此類別不儲存蒐集自該網頁的資訊，而是儲存如何蒐集該資料的指令
    """
    def __init__(self, name, url, title_tag, body_tag):
        self.name = name
        self.url = url
        self.title_tag = title_tag
        self.body_tag = body_tag
