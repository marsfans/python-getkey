import re
import requests
import wget
from bs4 import BeautifulSoup

url = 'https://www.ximalaya.com/album/42551351'
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36', }
response = requests.get(url=url, headers=headers)
mp3_info = re.findall('<a href="/sound/(\d+)"><span class="title b_t">(.*?)</span>', response.text) #
print(response.text)
for mp3_info,title in mp3_info:
    # print(title)
    index_url = f'https://www.ximalaya.com/revision/play/v1/audio?id={mp3_info}&ptype=1'
    response_1 = requests.get(url=index_url, headers=headers)
    play_url = response_1.json()['data']['src']
    # play_content = requests.get(url=play_url, headers=headers).content
    # with open(title + '.mp3', mode='wb') as f:
    # f.write(play_content)
    # wget.download(play_url,title+'.mp3')
    print(title, play_url)
