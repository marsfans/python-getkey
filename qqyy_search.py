import requests
import json
import wget
from mutagen.mp3 import MP3
from mutagen.id3 import ID3,TIT2,TPE2,TALB,APIC,USLT,TRCK,TYER,COMM
from mutagen.easyid3 import EasyID3

headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36', }
def tags(song_name,artist,album,pic=None,lrc=None,desc=None,date=None,track=None):
    m=MP3(artist+'-'+song_name+'.mp3',ID3=ID3)
    picure=requests.get(pic).content
    m['TIT2']=TIT2(encoding=3,text=song_name)
    m['TPE2'] =TPE2(encoding=3,text=artist)
    m['TALB'] =TALB(encoding=3,text=album)
    m['APIC'] =APIC(encoding=3,mime='image/jpeg',type=3,desc=song_name,data=picure)
    m['USLT']=USLT(encoding=3,lang='eng',text=lrc)
    m['COMM']=COMM(encoding=3,text=desc)
    m['TRCK']=TRCK(encoding=3,text=str(track))
    m['TYER']=TYER(encoding=3,text=date)
    m.save()
def album_info(mid,aid):
    url='https://c.y.qq.com/v8/fcg-bin/musicmall.fcg'
    params={
        '_': '1646432099716',
        'cv': '4747474',
        'ct': '24',
        'format': 'json',
        'inCharset': 'utf-8',
        'outCharset': 'utf-8',
        'notice': '0',
        'platform': 'yqq.json',
        'needNewCode': '1',
        'uin': '0',
        'g_tk_new_20200303': '5381',
        'g_tk': '5381',
        'cmd': 'get_album_buy_page',
        'albummid': str(aid),
        'albumid': '0'
    }
    json_data=requests.get(url,params=params,headers=headers).json()['data']
    desc=json_data['desc']
    date=json_data['publictime']
    song_list=json_data['songlist']
    for x in range(len(song_list)):
        if mid==song_list[x]['songmid']:
            break
    return desc,date,x+1

keyword=input('请输入歌曲：')

headers1 = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
    'Referer':'https://y.qq.com/portal/player.html',
}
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
#print(song_list)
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
    #print(music_info)
    purl=music_info['req_0']['data']['midurlinfo'][0]['purl']
    albumid=lists['albummid']
    info=album_info(mid,albumid)
    pic_url='http://y.gtimg.cn/music/photo_new/T002R800x800M000'+str(albumid)+'.jpg'
    lrc_url='https://c.y.qq.com/lyric/fcgi-bin/fcg_query_lyric_new.fcg?songmid='+mid+'&format=json&nobase64=1'
    lrc_text=requests.get(lrc_url,headers=headers1).json()['lyric']
    #print(pic_url)
    if purl=='':
        print('这首歌是付费歌曲')
        continue
    else:
        play_url='http://ws.stream.qqmusic.qq.com/'+purl
        #print(purl+'\n'+play_url)
        swith=input('是否需要下载(1.是;quit为退):')
        if swith=='1':
            wget.download(play_url,artist+'-'+song_name+'.mp3')
            print('\n')
            tags(song_name,artist,album_name,pic=pic_url,lrc=lrc_text,desc=info[0],date=info[1],track=info[2])
        elif swith=='quit':
            break
        else:
            continue
