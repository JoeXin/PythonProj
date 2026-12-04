import time
from bs4 import BeautifulSoup
import requests
from urllib.parse import urljoin

base='https://quotes.toscrape.com/'
url=base

all_quotes=[]

while url:
    resp=requests.get(url,timeout=10)
    resp.encoding='utf-8'
    soup=BeautifulSoup(resp.text,'html.parser')

    for quote in soup.find_all('div',class_='quote'):
        text = quote.select_one(".text").get_text().strip().strip("“”")
        author=quote.select_one('.author').get_text()
        tags = [t.get_text().strip() for t in quote.select(".tag")]
        all_quotes.append({
            "text":text,
            "author":author,
            "tags":tags
        })

    next_link = soup.select_one("li.next a")
    url = urljoin(base, next_link["href"]) if next_link else None

    print(next_link)
    time.sleep(1)

print(all_quotes)
print(len(all_quotes))
authors={quote['author'] for quote in all_quotes}
print(f"共{len(authors)} 位作者")
