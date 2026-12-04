import requests

from bs4 import BeautifulSoup

url ='https://quotes.toscrape.com/'
resp=requests.get(url,timeout=10)
resp.encoding='utf-8'
soup = BeautifulSoup(resp.text, 'html.parser')


##print(soup.prettify())

quotes=soup.select('.quote')

for quote in quotes:
    text=quote.select_one('.text').get_text()

    author=quote.select_one(".author").get_text()

    tags=[t.get_text() for t in quote.select('.tag')]

    print(f"{text},{author}, 标签  {'  '.join(tags)}")
