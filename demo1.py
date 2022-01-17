from urllib.request import urlretrieve
from urllib.parse import quote
import requests
import random
import json
from mutagen.mp3 import MP3
import mutagen.id3
from mutagen.easyid3 import EasyID3

def tags(song_name,artist,album):
    m=MP3(artist+'-'+song_name+'.mp3',ID3=EasyID3)
    m['artist']=artist
    m['title']=song_name
    #m['album_artist']=artist
    m['album']=album
    m.save()

musicName=input('请输入歌曲名称：')
encodName=quote(musicName)
url='https://www.kuwo.cn/api/www/search/searchMusicBykeyWord?key={}&pn=1&rn=30&httpsStatus=1'.format(encodName)
referer='https://www.kuwo.cn/search/list?key={}'.format(encodName)
# 请求头
headers = {
    "Cookie": "_ga=GA1.2.2021007609.1602479334; Hm_lvt_cdb524f42f0ce19b169a8071123a4797=1602479334,1602673632; _gid=GA1.2.168402150.1602673633; Hm_lpvt_cdb524f42f0ce19b169a8071123a4797=1602673824; kw_token=5LER5W4ZD1C",
    "csrf": "5LER5W4ZD1C",
    "Referer": "{}".format(referer),
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36",
}
response=requests.get(url=url,headers=headers)
#print(response.text)
dict2=json.loads(response.text)
musicInfo=dict2['data']['list']
musicNames=list()   # 歌曲名称的列表
rids=list()    # 存储歌曲rid的列表
for i in range(len(musicInfo)):
    name=musicInfo[i]['artist'].replace('&nbsp;',' ')
    songname=musicInfo[i]['name'].replace('&nbsp;',' ')
    musicNames.append(name+'-'+songname)
    rids.append(musicInfo[i]['rid'])
    print('{}\t{}\t{}'.format(i+1,name,songname))
headers1={
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
}
for i in range(len(musicInfo)):
    id=int(input('请输入歌曲序号:'))
    musicRid=rids[id-1]
    print(musicRid)
    url2='http://www.kuwo.cn/api/v1/www/music/playUrl?mid={}&type=music&httpsStatus=1'.format(musicRid)
    response2=requests.get(url=url2,headers=headers1)
    dict3=json.loads(response2.text)
    downloadUrl=dict3['data']['url']
    print(downloadUrl)