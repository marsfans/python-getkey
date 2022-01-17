import requests
import json
import wget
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

keyword=input('请输入歌曲：')
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36', }
url = 'https://c.y.qq.com/soso/fcgi-bin/client_search_cp'
params = {
    'g_tk': '938407465',
    'uin': '0',
    'format': 'json',
    'inCharset': 'utf-8',
    'outCharset': 'utf-8',
    'notice': '0',
    'platform': 'h5',
    'needNewCode': '1',
    'w': {keyword},
    'zhidaqu': '1',
    'catZhida': '1',
    't': '0',
    'flag': '1',
    'ie': 'utf-8',
    'sem': '1',
    'aggr': '0',
    'perpage': '20',
    'n': '10',
    'p': '1',
    'remoteplace': 'txt.mqq.all',
    '_': '1459991037831',
}

response = requests.get(url, params=params, headers=headers).json()
song_list=response['data']['song']['list']
print(song_list)
for lists in song_list:
    song_name=lists['songname']
    artist=lists['singer'][0]['name']
    album_name=lists['albumname']
    mid=lists['songmid']
    print(song_name+'\t'+artist+'\t'+album_name+'\t'+mid)
    url1='https://u.y.qq.com/cgi-bin/musicu.fcg'
    params1={
    'format': 'json',
    'data': '{"req_0":{"module":"vkey.GetVkeyServer","method":"CgiGetVkey","param":{"filename":["M500'+mid+mid+'.mp3"],"guid":"10000","songmid":["'+mid+'"],"songtype":[0],"uin":"0","loginflag":1,"platform":"20"}},"loginUin":"0","comm":{"uin":"0","format":"json","ct":24,"cv":0}}'
    }
    music_info=requests.get(url1,params=params1,headers=headers).json()
    purl=music_info['req_0']['data']['midurlinfo'][0]['purl']
    if purl=='':
        print('这首歌是付费歌曲')
        continue
    else:
        play_url='http://ws.stream.qqmusic.qq.com/'+purl
        #print(purl+'\n'+play_url)
        swith=input('是否需要下载(1.是):')
        if swith=='1':
            wget.download(play_url,artist+'-'+song_name+'.mp3')
            tags(song_name,artist,album_name)
        else:
            continue
