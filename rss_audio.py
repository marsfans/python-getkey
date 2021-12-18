import re
import requests
from bs4 import BeautifulSoup
import wget

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/69.0.3497.100 Safari/537.36"
}


def rss():
    rss_url = input("请输入RSS:")
    rss_text = requests.get(url=rss_url, headers=headers)
    soup = BeautifulSoup(rss_text.text, 'lxml')
    item = soup.find_all("item")
    titles_list = []
    url_list = []
    j = 0
    for i in item:
        title = i.find("title").text
        url = i.find("enclosure")['url']
        titles_list.append(title)
        url_list.append(url)
        print(str(j) + "." + title)
        j = j + 1

    index = input("请问你要下载第几个:")
    wget.download(url_list[int(index)], titles_list[int(index)]+'.mp3')


rss()
