import re
import requests
import json
import wget
from mutagen.mp3 import MP3
from mutagen.flac import FLAC
from mutagen.mp4 import MP4
import mutagen.id3
from mutagen.easyid3 import EasyID3

key=input('请输入歌名:')
url='https://pd.musicapp.migu.cn/MIGUM2.0/v1.0/content/search_all.do?&ua=Android_migu&version=5.0.1&text='+key+'&pageNo=1&pageSize=10&searchSwitch={"song":1,"album":0,"singer":0,"tagSong":0,"mvSong":0,"songlist":0,"bestShow":1}'
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36', }
text=requests.get(url,headers=headers)
dics=json.loads(text.text)
#print(dics['songResultData']['result'][1]['rateFormats'][3])
a=1
lists=dics['songResultData']['result']
for i in range(len(lists)):
    urls = []
    name=dics['songResultData']['result'][i]['name']
    singer_name=dics['songResultData']['result'][i]['singers'][0]['name']
    album_name = dics['songResultData']['result'][i]['albums'][0]['name']
    print(str(a)+'.'+'\t'+singer_name+'\t'+name)
    for j in range(4):
        if j==3:
            ios_url = dics['songResultData']['result'][i]['rateFormats'][j]['iosUrl']
            ios_play = ios_url.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
            android_url = dics['songResultData']['result'][i]['rateFormats'][j]['androidUrl']
            android_play = android_url.replace( 'ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
            #print(ios_play+'\n'+android_play)
            urls.append(ios_play)
            urls.append(android_play)
        else:
            play_url = dics['songResultData']['result'][i]['rateFormats'][j]['url']
            new_play = play_url.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
            #print(new_play)
            urls.append(new_play)
    a=a+1
    #print(urls)
    def lrc():
        txt=dics['songResultData']['result'][i]['lyricUrl']
        wget.download(txt, singer_name + '-' + name + '.lrc')
    def tags(song_name,artist,album,types):
        if types=='mp3':
            m=MP3(artist+'-'+song_name+'.'+types,ID3=EasyID3)
            m['artist']=artist
            m['title']=song_name
            #m['album_artist']=artist
            m['album']=album
            m.save()
        elif types=='flac':
            m=FLAC(artist+'-'+song_name+'.'+types)
            m['artist']=artist
            m['title']=song_name
            #m['album_artist']=artist
            m['album']=album
            m.save()
        else:
            m=MP4(artist+'-'+song_name+'.'+types)
            m['aART']=artist
            m['\xa9ART']=artist
            m['\xa9nam']=song_name
            #m['album_artist']=artist
            m['\xa9alb']=album
            m.save()

    print('0.LQ,1.PQ,2.HQ,3.(m4a)SQ,4.(FLAC)SQ')
    ty=input('请输入数字：')
    if ty=='0':
        wget.download(urls[int(ty)],singer_name+'-'+name+'.mp3')
        tags(name,singer_name,album_name,'mp3')
        print('下载完成')
    elif ty=='1':
        wget.download(urls[int(ty)], singer_name + '-' + name + '.mp3')
        tags(name,singer_name,album_name,'mp3')
        print('下载完成')
    elif ty=='2':
        wget.download(urls[int(ty)], singer_name + '-' + name + '.mp3')
        tags(name,singer_name,album_name,'mp3')
        print('下载完成')
    elif ty=='3':
        wget.download(urls[int(ty)], singer_name + '-' + name + '.m4a')
        tags(name,singer_name,album_name,'m4a')
        print('下载完成')
    elif ty=='4':
        wget.download(urls[int(ty)], singer_name + '-' + name + '.flac')
        tags(name,singer_name,album_name,'flac')
        print('下载完成')
    else:
        continue