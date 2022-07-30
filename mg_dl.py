import os 
import requests
import json
import re
import wget
from mutagen.mp3 import MP3
from mutagen.flac import FLAC,Picture
from mutagen.mp4 import MP4,MP4Cover
from mutagen.id3 import ID3,TIT2,TPE1,TPE2,TALB,APIC,USLT,TRCK,TYER,COMM
from bs4 import BeautifulSoup


headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36'}

headers1={
    'origin': 'https://music.migu.cn/v3/music/player/audio?from=migu',
    'referer': 'https://music.migu.cn/v3/music/player/audio?from=migu',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36'
}

def album_info(mid,ablum_id):
    urls=f'https://music.migu.cn/v3/music/album/{ablum_id}?from=migu'
    res=requests.get(urls,headers=headers1).text
    # print(res)
    date=re.findall("<div class=\"pub-date\">(.*?)</div>",res)[0].replace('<span>发行时间：</span>','')
    mids=re.findall('data-mid="(.*?)"',res)
    # desc=re.findall('.*?<div class="intro" title="(+d)">.*?',res)[0].replace('\u3000','')
    bs=BeautifulSoup(res,'lxml')
    desc=bs.find('div',class_='intro').get('title').replace('\u3000','')
    new_mids=list(set(mids))
    new_mids.sort(key=mids.index)
    print(new_mids)
    for i in range(len(new_mids)):
        if mid==new_mids[i]:
            break
        else:
            pass
    # i=i+1
    return date,i,len(new_mids),desc

def tags(song_name, artist, album, types, lrc=None, pic=None,year=None,track=None,tracks=None,desc=None):
    if types == 'mp3':
        # m = eyed3.load(artist + '-' + song_name + '.mp3')
        # m.tag.title = song_name
        # m.tag.artist = artist
        # m.tag.album_artist = artist
        # m.tag.album = album
        # if year!=None or track!=None or tracks!=None or desc!=None:
        #     m.tag.year=year
        #     m.tag.track=str(track)
        #     m.tag.comment=desc
        # else:
        #     pass
        # imagedata = requests.get(pic).content
        # m.tag.images.set(3, imagedata, "image/jpeg", song_name)
        # m.tag.lyrics.set(lrc)
        # m.tag.save()
        m=MP3(artist+'-'+song_name+'.'+types,ID3=ID3)
        picure=requests.get(pic).content
        m['TIT2']=TIT2(encoding=3,text=song_name)
        m['TPE1'] = TPE1(encoding=3, text=artist)
        m['TPE2'] =TPE2(encoding=3,text=artist)
        m['TALB'] =TALB(encoding=3,text=album)
        m['APIC'] =APIC(encoding=3,mime='image/jpeg',type=3,desc=song_name,data=picure)
        m['USLT']=USLT(encoding=3,lang='eng',text=lrc)
        if track!=None or year!=None or desc!=None:
            m['TRCK']=TRCK(encoding=3,text=str(track))
            m['TYER']=TYER(encoding=3,text=year)
            m['COMM']=COMM(encoding=3,desc=desc,text=desc)
        else:
            pass
        m.save()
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
        if year!=None or track!=None or tracks!=None or desc!=None:
            m['year']=year
            m['tracknumber']=str(track)
            m['tracktotal']=str(tracks)
            m['description']=desc
        else:
            pass
        m.save()
    else:
        m = MP4(artist + '-' + song_name + '.' + types)
        m['aART'] = artist
        m['\xa9ART'] = artist
        m['\xa9nam'] = song_name
        m['\xa9alb'] = album
        m['\xa9lyr']=lrc
        if year!=None or track!=None or tracks!=None or desc!=None:
            m['\xa9day']=year
            m['trkn']=[(track,tracks)]
            m['\xa9cmt']=desc
        else:
            pass
        imagedata = requests.get(pic).content
        m['covr']=[MP4Cover(imagedata,imageformat=MP4Cover.FORMAT_JPEG)]
        m.save()

def song_info(copyright):
    info_url=f'https://c.musicapp.migu.cn/MIGUM2.0/v1.0/content/resourceinfo.do?copyrightId={copyright}&resourceType=2'
    data=requests.get(info_url,headers=headers1).json()['resource'][0]
    dic=data['rateFormats']
    dic1=data['newRateFormats']
    urls=[]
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
    if 'z3dCode' in data:
        dic2=data['z3dCode']
        ios_url2 = dic2['iosUrl']
        ios_play2 = ios_url2.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
        android_url2 = dic2['androidUrl']
        android_play2 = android_url2.replace( 'ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
        urls.append(android_play2)
        urls.append(ios_play2)
    else:
        pass
    return urls

key=input('请输入歌名:')
url='https://pd.musicapp.migu.cn/MIGUM2.0/v1.0/content/search_all.do?&ua=Android_migu&version=5.0.1&text='+key+'&pageNo=1&pageSize=10&searchSwitch={"song":1,"album":0,"singer":0,"tagSong":0,"mvSong":0,"songlist":0,"bestShow":1}'
text=requests.get(url,headers=headers)
dics=json.loads(text.text)
# print(dics)
a=1
lists=dics['songResultData']['result']
for i in range(len(lists)):
    name=dics['songResultData']['result'][i]['name']
    mid=dics['songResultData']['result'][i]['id']
    copyrightId=dics['songResultData']['result'][i]['copyrightId']
    singer_name=dics['songResultData']['result'][i]['singers'][0]['name']
    album_name = dics['songResultData']['result'][i]['albums'][0]['name']
    album_id=dics['songResultData']['result'][i]['albums'][0]['id']
    if album_id!='':
        date=album_info(mid,album_id)
    else:
        date=(None,None,None,None)
    lyric1=dics['songResultData']['result'][i]['lyricUrl']
    lyric2=dics['songResultData']['result'][i]['trcUrl']
    lyrics=[lyric1,lyric2]
    if lyrics[1]=='':
        lyric_url=lyrics[0]
    else:
        lyric_url=lyrics[1]
    img=dics['songResultData']['result'][i]['imgItems'][0]['img']
    
    lyric=requests.get(lyric_url,headers=headers).text
    print(str(a)+'.'+'\t'+singer_name+'\t'+name+'\t'+album_name)
    urls=song_info(copyrightId)
    # dic=dics['songResultData']['result'][i]['rateFormats']
    # dic1=dics['songResultData']['result'][i]['newRateFormats']
    # urls = []
    # for j in range(len(dic)):
    #     if j==3:
    #         ios_url = dic[j]['iosUrl']
    #         ios_play = ios_url.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
    #         android_url = dic[j]['androidUrl']
    #         android_play = android_url.replace( 'ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
    #         #print(ios_play+'\n'+android_play)
    #         urls.append(ios_play)
    #         urls.append(android_play)
    #     else:
    #         play_url = dic[j]['url']
    #         new_play = play_url.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
    #         #print(new_play)
    #         urls.append(new_play)
    # if len(dic1)==4:
    #     ios_url1 = dic1[3]['iosUrl']
    #     ios_play1 = ios_url1.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
    #     android_url1 = dic1[3]['androidUrl']
    #     android_play1 = android_url1.replace( 'ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
    #     #print(ios_play+'\n'+android_play)
    #     urls.append(ios_play1)
    #     urls.append(android_play1)
    # else:
    #     pass
    a=a+1
    # print(dic1)
    # print(urls)

    print('1.LQ,2.PQ,3.HQ,4/5.(m4a/FLAC)SQ,6/7.(m4a/FLAC)ZQ,8/9(wav/m4a)Z3D,quit(退出)(这个只有'+str(len(urls))+'个格式)')
    ty=input('请输入数字：')
    if ty=='1' or ty=='2' or ty=='3':
        if os.path.exists(singer_name + '-' + name + '.mp3') == True:
            continue
        else:
            wget.download(urls[int(ty)-1],singer_name+'-'+name+'.mp3')
            print("")
        tags(name,singer_name,album_name,'mp3',lrc=lyric,pic=img,year=date[0],track=date[1],tracks=date[2],desc=date[3])
    elif ty=='4' or ty=='6' or ty=='9':
        if os.path.exists(singer_name + '-' + name + '.m4a') == True:
            continue
        else:
            wget.download(urls[int(ty)-1], singer_name + '-' + name + '.m4a')
            print("")
        tags(name,singer_name,album_name,'m4a',lrc=lyric,pic=img,year=date[0],track=date[1],tracks=date[2],desc=date[3])
    elif ty=='5' or ty=='7':
        if os.path.exists(singer_name + '-' + name + '.flac') == True:
            continue
        else:
            wget.download(urls[int(ty)-1], singer_name + '-' + name + '.flac')
            print("")
        tags(name,singer_name,album_name,'flac',lrc=lyric,pic=img,year=date[0],track=date[1],tracks=date[2],desc=date[3])
    elif ty=='8':
        if os.path.exists(singer_name + '-' + name + '.wav') == True:
            continue
        else:
            wget.download(urls[int(ty)-1], singer_name + '-' + name + '.wav')
            print("")
        tags(name,singer_name,album_name,'wav',lrc=lyric,pic=img,year=date[0],track=date[1],tracks=date[2],desc=date[3])
    elif ty=='quit':
        break
    else:
        continue