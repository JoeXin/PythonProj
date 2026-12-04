import csv
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from app.database import get_conn

base="https://quotes.toscrape.com/"

url=base

all_quotes=[]

while url:
    resp=requests.get(url,timeout=10)
    resp.encoding='utf-8'
    soup=BeautifulSoup(resp.text,'html.parser')

    for quote in soup.select