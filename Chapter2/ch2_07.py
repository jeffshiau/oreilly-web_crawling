"""
Lambda 表達式
可透過lambda傳入另一個函式做為搜尋目標
"""

"""
範例: 
bs.find_all(lambda tag: len(tag.attrs) == 2) : 取得所有有兩個屬性的tag
bs.find_all(lambda tag: tag.get_text() == "Or maybe he\'s only resting?") : 可取代BeautifulSoup中的函式
上方範例若不用lambda需寫成 bs.find_all('', text = "Or maybe he\'s only resting?") 
兩者皆可
"""