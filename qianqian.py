import time
import hashlib
import requests
from downloads import downloads
from mutagen.mp3 import MP3
from mutagen.id3 import ID3,TIT2,TPE1,TPE2,TALB,APIC,USLT,TYER,TSRC
'''千千音乐下载类'''
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.82 Safari/537.36',
    'Referer': 'https://music.taihe.com/'
}
search_url = 'https://music.91q.com/v1/search'
tracklink_url = 'https://music.91q.com/v1/song/tracklink'
mp3_info_api = 'http://play.91q.com/data/music/songlink'
def calcSign(keyword, appid, TSID=None):
    secret = '0b50b02fd0d73a9c4c8c3a781c30845f'
    if TSID is None:
        e = {
            'word': keyword,
            'appid': appid,
            'timestamp': str(int(time.time()))
        }
        n = list(e.keys())
        n.sort()
        i = f'{n[0]}={e[n[0]]}'
        for r in range(1, len(n)):
            o = n[r]
            i += f'&{o}={e[o]}'
        sign = hashlib.md5((i + secret).encode('utf-8')).hexdigest()
    else:
        sign = hashlib.md5((f'TSID={TSID}&appid={appid}&timestamp={str(int(time.time()))}{secret}').encode('utf-8')).hexdigest()
    return sign
def tags(artist,song_name,album,isrc,year,lyric,pic):
    m = MP3(artist + '-' + song_name + '.mp3', ID3=ID3)
    picure = requests.get(pic).content
    m['TIT2'] = TIT2(encoding=3, text=song_name)
    m['TPE1'] = TPE1(encoding=3, text=artist)
    m['TPE2'] = TPE2(encoding=3, text=artist)
    m['TALB'] = TALB(encoding=3, text=album)
    m['APIC'] = APIC(encoding=3, mime='image/jpeg', type=3, desc=song_name, data=picure)
    m['USLT'] = USLT(encoding=3, lang='eng', text=lyric)
    m['TYER']=TYER(encoding=3,text=year)
    m['TSRC']=TSRC(encoding=3,text=isrc)
    m.save()
def search():
    keyword=input('输入关键字：')
    params = {
        'sign': calcSign(keyword, '16073360'),
        'word': keyword,
        'timestamp': str(int(time.time())),
        'appid': '16073360',
    }
    response = requests.get(search_url, headers=headers, params=params)
    all_items = response.json()['data']['typeTrack']
    songinfos = []
    for item in all_items:
        allRate=item['allRate']
        id=item['TSID']
        params = {
            'sign': calcSign(keyword, '16073360', item['TSID']),
            'TSID': item['TSID'],
            'timestamp': str(int(time.time())),
            'appid': '16073360',
        }
        response1 = requests.get(tracklink_url, headers=headers, params=params)
        response_json = response1.json()['data']
        #print(allRate)
        artist = response_json['artist'][0]['name']
        song_name = response_json['title']
        album = response_json['albumTitle']
        lyric = response_json['lyric']
        pic = response_json['pic']
        new_pic=pic+'@w_800,h_800'
        isrc=response_json['isrc']
        year=response_json['releaseDate'][0:10]
        print(year)
        print(artist + '\t' + song_name + '\t' + '\t' + album)
        if lyric!='':
            lyric_text=requests.get(lyric,headers=headers).text
        else:
            lyric_text='[00:00.00]纯音乐,请欣赏'
        if response_json.__contains__('path') == True:
            play_url = response_json['path']
        else:
            break
        ind=input('选择是否要下载(1.128k;quit为退):')
        if ind=='1':
            downloads(play_url,artist+'-'+song_name,'mp3')
            tags(artist,song_name,album,isrc,year,lyric_text,new_pic)
        elif ind=='quit':
            break
        else:
            continue

search()