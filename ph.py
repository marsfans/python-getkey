import requests
from bs4 import BeautifulSoup
import wget

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/69.0.3497.100 Safari/537.36"
}


def ph():
    rss_url = input("请输入weibo:")
    rss_text = requests.get(url=rss_url, headers=headers).text
    soup = BeautifulSoup(rss_text, "lxml")
    print(rss_text)

ph()
