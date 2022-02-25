import os
import requests
import json
import wget
from mutagen.mp3 import MP3
from mutagen.flac import FLAC,Picture
from mutagen.mp4 import MP4,MP4Cover
import mutagen.id3
from mutagen.easyid3 import EasyID3
import eyed3

key=input('请输入歌名:')
url='https://pd.musicapp.migu.cn/MIGUM2.0/v1.0/content/search_all.do?&ua=Android_migu&version=5.0.1&text='+key+'&pageNo=1&pageSize=10&searchSwitch={"song":1,"album":0,"singer":0,"tagSong":0,"mvSong":0,"songlist":0,"bestShow":1}'
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36', }
text=requests.get(url,headers=headers)
dics=json.loads(text.text)
#print(dics)
a=1
lists=dics['songResultData']['result']
def tags(song_name, artist, album, types, lrc=None, pic=None):
    if types == 'mp3':
        m = eyed3.load(artist + '-' + song_name + '.mp3')
        m.tag.title = song_name
        m.tag.artist = artist
        m.tag.album_artist = artist
        m.tag.album = album
        imagedata = requests.get(pic).content
        m.tag.images.set(3, imagedata, "image/jpeg", song_name)
        m.tag.lyrics.set(lrc)
        m.tag.save()
    elif types == 'flac':
        m = FLAC(artist + '-' + song_name + '.' + types)
        m['artist'] = artist
        m['title'] = song_name
        m['albumartist'] = artist
        image = Picture()
        image.type = 3
        image.mime = 'image/jpeg'
        image.desc = song_name
        image.data = requests.get(pic).content
        m.add_picture(image)
        m['lyrics']=lrc
        m['album'] = album
        m.save()
    else:
        m = MP4(artist + '-' + song_name + '.' + types)
        m['aART'] = artist
        m['\xa9ART'] = artist
        m['\xa9nam'] = song_name
        m['\xa9alb'] = album
        m['\xa9lyr']=lrc
        imagedata = requests.get(pic).content
        m['covr']=[MP4Cover(imagedata,imageformat=MP4Cover.FORMAT_JPEG)]
        m.save()
for i in range(len(lists)):
    urls = []
    name=dics['songResultData']['result'][i]['name']
    singer_name=dics['songResultData']['result'][i]['singers'][0]['name']
    album_name = dics['songResultData']['result'][i]['albums'][0]['name']
    lyric1=dics['songResultData']['result'][i]['lyricUrl']
    lyric2=dics['songResultData']['result'][i]['trcUrl']
    lyrics=[lyric1,lyric2]
    if lyrics[1]=='':
        lyric_url=lyrics[0]
    else:
        lyric_url=lyrics[1]
    img=dics['songResultData']['result'][i]['imgItems'][0]['img']
    dic=dics['songResultData']['result'][i]['rateFormats']
    dic1=dics['songResultData']['result'][i]['newRateFormats']
    lyric=requests.get(lyric_url,headers=headers).text
    print(str(a)+'.'+'\t'+singer_name+'\t'+name+'\t'+album_name)
    for j in range(len(dic)):
        if j==3:
            ios_url = dic[j]['iosUrl']
            ios_play = ios_url.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
            android_url = dic[j]['androidUrl']
            android_play = android_url.replace( 'ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
            #print(ios_play+'\n'+android_play)
            urls.append(ios_play)
            urls.append(android_play)
        else:
            play_url = dic[j]['url']
            new_play = play_url.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
            #print(new_play)
            urls.append(new_play)
    if len(dic1)==4:
        ios_url1 = dic1[3]['iosUrl']
        ios_play1 = ios_url1.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
        android_url1 = dic1[3]['androidUrl']
        android_play1 = android_url1.replace( 'ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
        #print(ios_play+'\n'+android_play)
        urls.append(ios_play1)
        urls.append(android_play1)
    else:
        pass
    a=a+1
    # print(dic1)
    # print(urls)

    print('1.LQ,2.PQ,3.HQ,4.(m4a)SQ,5.(FLAC)SQ,6.(m4a)ZQ,7.(FLAC)ZQ,quit(退出)(这个只有'+str(len(urls))+'个格式)')
    ty=input('请输入数字：')
    if ty=='1':
        if os.path.exists(singer_name + '-' + name + '.mp3') == True:
            continue
        else:
            wget.download(urls[int(ty)-1],singer_name+'-'+name+'.mp3')
        tags(name,singer_name,album_name,'mp3',lrc=lyric,pic=img)
        print('下载完成')
    elif ty=='2':
        if os.path.exists(singer_name + '-' + name + '.mp3') == True:
            continue
        else:
            wget.download(urls[int(ty)-1], singer_name + '-' + name + '.mp3')
        tags(name, singer_name, album_name, 'mp3', lrc=lyric, pic=img)
        print('下载完成')
    elif ty=='3':
        if os.path.exists(singer_name + '-' + name + '.mp3') == True:
            continue
        else:
            wget.download(urls[int(ty)-1], singer_name + '-' + name + '.mp3')
        tags(name, singer_name, album_name, 'mp3', lrc=lyric, pic=img)
        print('下载完成')
    elif ty=='4' or ty=='6':
        if os.path.exists(singer_name + '-' + name + '.m4a') == True:
            continue
        else:
            wget.download(urls[int(ty)-1], singer_name + '-' + name + '.m4a')
        tags(name,singer_name,album_name,'m4a',lrc=lyric,pic=img)
        print('下载完成')
    elif ty=='5' or ty=='7':
        if os.path.exists(singer_name + '-' + name + '.flac') == True:
            continue
        else:
            wget.download(urls[int(ty)-1], singer_name + '-' + name + '.flac')
        tags(name,singer_name,album_name,'flac',lrc=lyric,pic=img)
        print('下载完成')
    elif ty=='quit':
        break
    else:
        continue