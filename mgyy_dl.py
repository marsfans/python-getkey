import requests
from bs4 import BeautifulSoup

headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36', }
ids='6005973LMZN'
url='https://music.migu.cn/v3/api.music/audioPlayer/getSongBizInfo?copyrightId='+ids
res=requests.get(url=url,headers=headers)
print(res.text)
