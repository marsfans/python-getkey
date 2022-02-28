import os,math,time
import requests
from kw_dl import KuWo
import wget
from mutagen.mp3 import MP3
from mutagen.apev2 import APEv2File,APEValue,BINARY
from mutagen.mp4 import MP4,MP4Cover
from mutagen.flac import FLAC, Picture
from mutagen.id3 import ID3,TIT2,TPE1,TPE2,TALB,APIC,USLT,TRCK,TYER,COMM

headers={
    'Cookie': '_ga=GA1.2.1897142952.1639460786; Hm_lvt_cdb524f42f0ce19b169a8071123a4797=1644902288,1645762276,1645781627,1645941189; _gid=GA1.2.2115759926.1645941189; Hm_lpvt_cdb524f42f0ce19b169a8071123a4797=1645942968; _gat=1; kw_token=MPZAZPN34I',
    'csrf': 'MPZAZPN34I',
    'Host': 'www.kuwo.cn',
    'origin': 'https://www.kuwo.cn/',
    'Referer': 'https://www.kuwo.cn/',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
}
headers1={
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
}
def tags(song_name,artist,album,formats,pic=None,lrc=None,date=None,desc=None,track=None):
    if formats=='mp3':
        m=MP3(artist+'-'+song_name+'.'+formats,ID3=ID3)
        picure=requests.get(pic).content
        m['TIT2']=TIT2(encoding=3,text=song_name)
        m['TPE1'] = TPE1(encoding=3, text=artist)
        m['TPE2'] =TPE2(encoding=3,text=artist)
        m['TALB'] =TALB(encoding=3,text=album)
        m['APIC'] =APIC(encoding=3,mime='image/jpeg',type=3,desc=song_name,data=picure)
        m['USLT']=USLT(encoding=3,lang='eng',text=lrc)
        if track!=None:
            m['TRCK']=TRCK(encoding=3,text=str(track))
        else:
            pass
        if date!=None:
            m['TYER']=TYER(encoding=3,text=date)
        else:
            pass
        if desc!=None:
            m['COMM']=COMM(encoding=3,desc=desc,text=desc)
        else:
            pass
        '''m['artist']=artist
        m['title']=song_name
        m['albumartist']=artist
        m['album']=album'''
        m.save()
    elif formats=='ape':
        # m=APEv2File(artist+'-'+song_name+'.'+formats)
        # picure=requests.get(pic).content
        # m['Title']=song_name
        # m['AlbumArtist']=artist
        # m['Album']=album
        # m['Artist']=artist
        # m['Lyrics']=lrc
        # #cover_file=song_name+'jpg'
        # m['COVER ART (FRONT)']=APEValue(picure,BINARY)
        # m.save()
        tags=ID3()
        picure = requests.get(pic).content
        tags.add(TIT2(encoding=3, text=song_name))
        tags.add(TPE1(encoding=3, text=artist))
        tags.add(TPE2(encoding=3, text=artist))
        tags.add(TALB(encoding=3, text=album))
        tags.add(APIC(encoding=3, mime='image/jpeg', type=3, desc=song_name, data=picure))
        tags.add(USLT(encoding=3,text=lrc))
        if track!=None:
            tags.add(TRCK(encoding=3,text=str(track)))
        else:
            pass
        if date!=None:
            tags.add(TYER(encoding=3,text=date))
        else:
            pass
        if desc!=None:
            tags.add(COMM(encoding=3,desc=desc,text=desc))
        else:
            pass
        tags.save(artist+'-'+song_name + '.'+formats)
    else:
        m = FLAC(artist + '-' + song_name + '.' + formats)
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
        if date!=None:
            m['year']=date
        else:
            pass
        if track!=None:
            # m['tracknumber']=str(track)
            m['tracktotal']=str(track)
        else:
            pass
        if desc!=None:
            m['description']=desc
        else:
            pass
        m.save()

def songinfo(mid):
    song_url=f'http://m.kuwo.cn/newh5/singles/songinfoandlrc?musicId={mid}&httpsStatus=1'
    info=requests.get(song_url,headers=headers).json()
    # print(info)
    songinfo=info['data']['songinfo']
    artist=songinfo['artist']
    album=songinfo['album']
    songName=songinfo['songName']
    albumid=songinfo['albumId']
    pic=songinfo['pic'].replace('240','800')
    if 'None' in str(info['data']['lrclist']):
        lrc='[00:00.00]纯音乐，请欣赏'
    else:
        lrc=''
        for item in info['data']['lrclist']:
            text=item['lineLyric']
            times=item['time']
            mc=int(float(str(math.modf(float(times))[0])[0:4])*1000)
            t=time.strftime('%M:%S',time.gmtime(float(times)))
            lrc+='['+str(t)+'.'+str(mc)[0:2]+']'+text+'\n'
    album_url=f'https://www.kuwo.cn/api/www/album/albumInfo?albumId={albumid}&pn=1&rn=100&httpsStatus=1'
    data=requests.get(album_url,headers=headers).json()
    desc=data['data']['albuminfo']
    date=data['data']['releaseDate']
    musiclist=data['data']['musicList']
    for i in range(len(musiclist)):
        rid=musiclist[i]['musicrid'].replace('MUSIC_','')
        if mid==rid:
            break
        else:
            pass
    i=i+1
    return songName,artist,album,i,desc,date,lrc,pic


def downloads(rid,songName,artist,album,i,desc,date,lrc,pic):
    tys=input('请输入要下载的音质(1.128k;2.192k;3.224k;4.256k;5.320k;6.ape;7.flac;quit为退)：')
    if tys=='1' or tys=='2' or tys=='3' or tys=='4' or tys=='5':
        brs={'1':'128kmp3','2':'192kmp3','3':'224kmp3','4':'256kmp3','5':'320kmp3'}
        music_info_url=f'https://antiserver.kuwo.cn/anti.s?type=convert_url&format=mp3&response=url&rid='+rid+'&br='+brs[tys]  
        play_url=requests.get(music_info_url,headers=headers1).text
        if os.path.exists(artist+'-'+songName+'.mp3')==True:
            pass
        else:
            wget.download(play_url,artist+'-'+songName+'.mp3')
        tags(songName,artist,album,'mp3',pic=pic,lrc=lrc,date=date,desc=desc,track=i)
        print('\n')
    elif tys=='6':
        ape=KuWo('1000kape',rid)
        if ape=='':
            pass
        else:
            wget.download(ape,artist+'-'+songName+'.ape')
            tags(songName, artist, album,'ape', pic=pic,lrc=lrc,date=date,desc=desc,track=i)
            print('\n')
    elif tys=='7':
        flac=KuWo('2000kflac',rid)
        if flac=='':
            pass
        else:
            wget.download(flac,artist+'-'+songName+'.flac')
            tags(songName, artist, album,'flac', pic=pic,lrc=lrc,date=date,desc=desc,track=i)
            print('\n')
    elif tys=='quit':
        exit()
    else:
        pass
if __name__ == '__main__':
    key=input('请输入单曲的id：')
    if ',' in key:
        indexs=key.split(',')
        for j in indexs:
            S=songinfo(j)
            print(S[0]+'\t'+S[1]+'\t'+S[2])
            downloads(j,S[0],S[1],S[2],S[3],S[4],S[5],S[6],S[7])
    else:
        S=songinfo(key)
        print(S[0]+'\t'+S[1]+'\t'+S[2])
        downloads(key,S[0],S[1],S[2],S[3],S[4],S[5],S[6],S[7])
# https://raw.githubusercontent.com/pojiezhiyuanjun/freev2/master/1219.txt
# https://cdn.jsdelivr.net/gh/changfengoss/pub@main/data/2021_12_20/bxBnqF.txt