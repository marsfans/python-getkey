import os 
import requests
import json
import execjs
import re
import wget
from mutagen.mp3 import MP3
from mutagen.flac import FLAC,Picture
from mutagen.mp4 import MP4,MP4Cover
from mutagen.id3 import ID3,TIT2,TPE1,TPE2,TALB,APIC,USLT,TRCK,TYER,COMM
from bs4 import BeautifulSoup
from downloads import downloads


headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36'}

headers1={
    'referer': 'https://music.migu.cn/v3/music/player/audio?from=migu',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36'
}

def album_info(mid,ablum_id):
    urls=f'https://music.migu.cn/v3/music/album/{ablum_id}?from=migu'
    res=requests.get(urls,headers=headers).text
    # print(res)
    date=re.findall("<div class=\"pub-date\">(.*?)</div>",res)[0].replace('<span>发行时间：</span>','')
    mids=re.findall('data-mid="(.*?)"',res)
    # desc=re.findall('.*?<div class="intro" title="(+d)">.*?',res)[0].replace('\u3000','')
    bs=BeautifulSoup(res,'lxml')
    desc=bs.find('div',class_='intro').get('title').replace('\u3000','')
    new_mids=list(set(mids))
    new_mids.sort(key=mids.index)
    for i in range(len(new_mids)):
        if mid==new_mids[i]:
            break
        else:
            pass
    i=i+1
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
    else:
        pass
    return urls

def song_playv2(songid,quality):
    headers['cookie']='cookie:WT_FPC=id=2d3e67255394a28270b1647558962799:lv=1666579503294:ss=1666579481282'
    headers['channel']='0146951'
    headers['uid']='1234'
    url='https://app.c.nf.migu.cn/MIGUM2.0/strategy/listen-url/v2.2?netType=01&resourceType=E&songId={songid}&toneFlag=HQ'
    data=requests.get(url,headers=headers).json()
    return data
def song_playv3(songid,quality):
    # headers['cookie']='WT_FPC=id=2d3e67255394a28270b1647558962799:lv=1680412733449:ss=1680412672281'
    # headers['channel']='0146951'
    # headers['uid']='1234'
    headers['cookie']='mg_uem_user_id_9fbe6599400e43a4a58700a822fd57f8=36081c10-3f20-4da0-b25b-3217e94aa316; cookieId=uCs6ViUvnHr7c2dj_mfEdQ7gV4S3jLv1647558979413; w8zbrxVeBDxhS=5RzPlAjruJSXbDrlQMSYfS1gMPB5tYWeBXlVlsvI0UUpznyLwSIOgxs47wCD0479OyCyfi4cmhXuMNGhrAkC76a; w8zbrxVeBDxhO=5wyuIy0h1Jy1KhZXM7NDdHlKq2_eK.CUrET1cWQqr4D2_u9lYbOTeBAlzxKyLrKbnjOBkmy6msGw2ywVkUHl03q; migu_cookie_id=3a69515d-2939-4139-8540-9a9a2381fba6-n41680398163411; idmpauth=true@passport.migu.cn; migu_music_status=true; migu_music_uid=91210225557; migu_music_avatar=%252F%252Fcdnmusic.migu.cn%252Fv3%252Fstatic%252Fimg%252Fcommon%252Fheader%252Fdefault-avatar.png; migu_music_nickname=%E5%92%AA%E5%92%95%E9%9F%B3%E4%B9%90%E7%94%A8%E6%88%B7; migu_music_level=0; migu_music_credit_level=3; migu_music_platinum=0; migu_music_msisdn=Sj10SSyv%2B5G5hcycCXupog%3D%3D; migu_music_email=; migu_music_passid=418570083274107609; migu_music_sid=s%3ANEk-WFTT9uAwLp3RxQztza3I6f_LZYzg.2EZOe7dn7FqvdLP3SZaiArAHNn0KDENyxC5JkricjZg; player_stop_open=0; playlist_adding=1; addplaylist_has=1; audioplayer_new=1; add_play_now=1; audioplayer_open=1; playlist_change=0; audioplayer_exist=1; WT_FPC=id=2d3e67255394a28270b1647558962799:lv=1680412733449:ss=1680412672281'
    headers['referer']='https://music.migu.cn/v3/music/player/audio?from=migu'
    js=open('mg.js','r',encoding='utf-8').read()
    ctx=execjs.compile(js)
    result=ctx.call('mg_url',songid,quality)
    print(result)
    url=f"https://music.migu.cn/v3/api/music/audioPlayer/getPlayInfo?dataType=2&data={result['data']}&secKey={result['secKey']}"
    data=requests.get(url,headers=headers).json()
    # js.close()
    return data

# print(song_playv2('6008469Z0FR',2))
# print(song_playv2())
key=input('请输入歌名:')
url='https://pd.musicapp.migu.cn/MIGUM2.0/v1.0/content/search_all.do?&ua=Android_migu&version=5.0.1&text='+key+'&pageNo=1&pageSize=10&searchSwitch={"song":1,"album":0,"singer":0,"tagSong":0,"mvSong":0,"songlist":0,"bestShow":1}'
text=requests.get(url,headers=headers)
dics=json.loads(text.text)
#print(dics)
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

    print('1.LQ,2.PQ,3.HQ,4.(m4a)SQ,5.(FLAC)SQ,6.(m4a)ZQ,7.(FLAC)ZQ,quit(退出)(这个只有'+str(len(urls))+'个格式)')
    ty=input('请输入数字：')
    if ty=='1' or ty=='2' or ty=='3':
        if os.path.exists(singer_name + '-' + name + '.mp3') == True:
            continue
        else:
            downloads(urls[int(ty)-1],singer_name+'-'+name,'mp3')
        tags(name,singer_name,album_name,'mp3',lrc=lyric,pic=img,year=date[0],track=date[1],tracks=date[2],desc=date[3])
    elif ty=='4' or ty=='6':
        if os.path.exists(singer_name + '-' + name + '.m4a') == True:
            continue
        else:
            downloads(urls[int(ty)-1], singer_name + '-' + name , 'm4a')
        tags(name,singer_name,album_name,'m4a',lrc=lyric,pic=img,year=date[0],track=date[1],tracks=date[2],desc=date[3])
    elif ty=='5' or ty=='7':
        if os.path.exists(singer_name + '-' + name + '.flac') == True:
            continue
        else:
            downloads(urls[int(ty)-1], singer_name + '-' + name , 'flac')
        tags(name,singer_name,album_name,'flac',lrc=lyric,pic=img,year=date[0],track=date[1],tracks=date[2],desc=date[3])
    elif ty=='quit':
        break
    else:
        continue


"""
播放链接查询：
https://app.c.nf.migu.cn/MIGUM2.0/strategy/listen-url/v2.2?netType=01&resourceType=E&songId=1002581817&toneFlag=ZQ

"""