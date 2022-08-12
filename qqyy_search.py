import requests
import json
import wget
from prettytable import PrettyTable
from mutagen.mp4 import MP4,MP4Cover
from mutagen.oggvorbis import OggVorbis
from mutagen.id3 import ID3,TIT2,TPE2,TALB,APIC,USLT,TRCK,TYER,COMM
from mutagen.flac import FLAC,Picture
from downloads import downloads
from qqmusic_api import QQ_Music
import qmd_api

api=QQ_Music()
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36', 
    'referer': 'https://y.qq.com/',
    'cookie': 'RK=d1RgrgFqd1; ptcz=c9b1bb9443bd02beff83dc063666f45d3a25a2d947d5d86eb422791b58e0fbb5; tvfe_boss_uuid=f8a0141df7fe41a1; pgv_pvid=1622546043017045; o_cookie=2036692981; iip=0; sd_userid=80161624667215596; sd_cookie_crttime=1624667215596; ts_uid=9808542750; eas_sid=Q1S6m2c8l3F7V6T7b4A4J068Y1; fqm_pvqid=661875b6-1b40-4e8f-9429-9e5e6008d51f; tmeLoginType=2; euin=owni7wCqowEFov**; psrf_access_token_expiresAt=1661839007; pac_uid=1_2036692981; ptui_loginuin=2036692981; ts_refer=link.csdn.net/; fqm_sessionid=6aa2d2ee-22d5-4a66-bc07-5ad2a8709ce8; pgv_info=ssid=s3387131465; ts_last=y.qq.com/n/ryqq/mv/s0043qvfsph',}

def tags(song_name,artist=None,album=None,pic=None,lrc=None,desc=None,date=None,track=None,tracks=None,formats=None):
    if artist!=None:
        all_name=artist+'-'+song_name+'.'+formats
    else:
        all_name=song_name+'.'+formats
    if formats=='mp3':
        m=ID3(all_name)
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
    elif formats=='mp4' or formats=='m4a':
        m=MP4(all_name)
        m['\xa9nam'] = song_name
        if artist!=None:
            m['aART'] = artist
            m['\xa9ART'] = artist
        if album!=None:
            m['\xa9alb'] = album
        if lrc!=None:
            m['\xa9lyr']=lrc
        if date!=None or track!=None or tracks!=None or desc!=None:
            m['\xa9day']=date
            m['trkn']=[(track,tracks)]
            m['\xa9cmt']=desc
        imagedata = requests.get(pic).content
        m['covr']=[MP4Cover(imagedata,imageformat=MP4Cover.FORMAT_JPEG)]
        m.save()
    elif formats=='flac':
        m = FLAC(all_name)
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
        if date!=None or track!=None or desc!=None:
            m['year']=date
            if tracks!=None:
                m['tracknumber']=str(track)
                m['tracktotal']=str(tracks)
            else:
                pass
            if desc!=None:   
                m['description']=desc
            else:
                pass
        else:
            pass
        m.save()
    elif formats=='ogg':
        m=OggVorbis(all_name)
        m['title']=song_name
        m['artist'] =artist
        m['album'] =album
        image = Picture()
        image.type = 3
        image.mime = 'image/jpeg'
        image.desc = song_name
        image.data = requests.get(pic).content
        m.add_picture(image)
        # m['APIC'] =APIC(encoding=3,mime='image/jpeg',type=3,desc=song_name,data=picure)
        m['lyrics']=lrc
        m['comment']=desc
        m['track']=str(track)
        m['year']=date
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
    # for x in range(len(song_list)):
    #     if mid==song_list[x]['songmid']:
    #         break
    return desc,date,len(song_list)


def songs(keyword):
    # response = requests.get(url, params=params,headers=headers).json()
    # response=api.search_music(keyword,0)
    # song_list=response['data']['song']['list']
    # print(song_list[0])
    song_list=qmd_api.searchMusic(keyword)
    for lists in song_list:
        song_name=lists['name']
        artist=lists['singer'][0]['name']
        album_name=lists['album']['name']
        mid=lists['mid']
        MediaMid=lists['file']['media_mid']
        index=lists['index_album']
        if lists['file']['size_hires']!=0:
            qu='Hi-Res'
            pass
        elif lists['file']['size_flac']!=0:
            qu='SQ'
            pass
        elif lists['file']['size_320mp3']!=0:
            qu='HQ'
            pass
        print(song_name+'\t'+artist+'\t'+album_name+'\t'+mid+'\t'+qu)
        # url1='https://u.y.qq.com/cgi-bin/musicu.fcg'
        # params1={
        #     'format': 'json',
        #     'data': '{"req_0":{"module":"vkey.GetVkeyServer","method":"CgiGetVkey","param":{"filename":["M500'+mid+mid+'.mp3"],"guid":"10000","songmid":["'+mid+'"],"songtype":[0],"uin":"0","loginflag":1,"platform":"20"}},"loginUin":"0","comm":{"uin":"0","format":"json","ct":24,"cv":0}}'
        # }
        # music_info=requests.get(url1,params=params1,headers=headers).json()
        # #print(music_info)
        # purl=music_info['req_0']['data']['midurlinfo'][0]['purl']
        quality={'1':'M500',
            '2':'C600',
            '3':'O600',
            '4': 'M800',
            '5': 'A000',
            '6': 'F000',
            '7':'RS01'}
        formats={'1':'mp3','2':'m4a','3':'ogg','4':'mp3','5':'ape','6':'flac','7':'flac'}
        albumid=lists['album']['mid']
        info=album_info(mid,albumid)
        pic_url='http://y.gtimg.cn/music/photo_new/T002R800x800M000'+str(albumid)+'.jpg'
        lrc_url='https://c.y.qq.com/lyric/fcgi-bin/fcg_query_lyric_new.fcg?songmid='+mid+'&format=json&nobase64=1'
        lrc_text=requests.get(lrc_url,headers=headers).json()['lyric']
        types=input("1.128k;2.192k;3.ogg;4.320k;5.ape;6.flac;7.(24bit)FLAC:")
        if types=='q':
            break
        elif types=='1' or types=='2' or types=='3' or types=='4' or types=='5' or types=='6':
            # purl=api.get_song_url_v2(quality[types],mid,MediaMid)
            purl=qmd_api.geturl(quality[types],mid,MediaMid,formats[types])
            #print(pic_url)
            if purl=='':
                print('这首歌是付费歌曲')
                continue
            else:
                # play_url='http://ws.stream.qqmusic.qq.com/'+purl
                #print(purl+'\n'+play_url)
                wget.download(purl,artist+'-'+song_name+'.'+formats[types])
                print('\n')
                tags(song_name,artist,album_name,pic=pic_url,lrc=lrc_text,desc=info[0],date=info[1],track=index,tracks=info[2],formats=formats[types])
        elif types=='7':
            purl=qmd_api.geturl(quality[types],mid,MediaMid,formats[types])
            if purl==None:
                print('这首歌是付费歌曲')
                continue
            else:
                wget.download(purl,artist+'-'+song_name+'.'+formats[types])
                print('\n')
                tags(song_name,artist,album_name,pic=pic_url,lrc=lrc_text,desc=info[0],date=info[1],track=index,tracks=info[2],formats=formats[types])
        else:
            continue

def mv(keyword):
    # response = requests.get(url, params=params,headers=headers).json()
    response=api.search_music(keyword,12)
    song_list=response['data']['mv']['list']
    tables=PrettyTable(['序号','艺术家','歌曲','vid'])
    i=1
    vid_infos=[]
    for lists in song_list:
        song_name=lists['mv_name']
        artist=lists['singer_name']
        vid=lists['v_id']
        tables.add_row([i,artist,song_name,vid])
        vid_infos.append([vid,artist,song_name])
        i=i+1
    print(tables)
    ind=input('选择要下载那一个(q为退出):')
    if ind=='q':
        exit()
    
    data=api.get_mv_url(vid_infos[int(ind)-1][0])
    # mv_url='http://106.15.42.89:3200/getMvPlay?vid='+vid_infos[int(ind)-1][0]
    # play_url=requests.get(mv_url,headers=headers).json()['response']['getMVUrl']['data'][vid_infos[int(ind)-1][0]]['mp4'][4]['freeflow_url'][0]
    play_url=data['mvUrl']['data'][vid_infos[int(ind)-1][0]]['mp4'][4]['freeflow_url'][0]
    downloads(play_url,vid_infos[int(ind)-1][2],'mp4')
    tags(vid_infos[int(ind)-1][2],formats='mp4')

keys=input('0.歌曲,12.MV:')
keyword=input('请输入歌曲：')
# headers1 = {
#     'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
#     'Referer':'https://y.qq.com/portal/player.html',
# }
# url = 'https://c.y.qq.com/soso/fcgi-bin/client_search_cp'
# params = {
#     'g_tk': '938407465',
#     'uin': '0',
#     'format': 'json',
#     'inCharset': 'utf-8',
#     'outCharset': 'utf-8',
#     'notice': '0',
#     'platform': 'h5',
#     'needNewCode': '1',
#     'w': {keyword},
#     'zhidaqu': '1',
#     'catZhida': '1',
#     't': '12',
#     'flag': '1',
#     'ie': 'utf-8',
#     'sem': '1',
#     'aggr': '0',
#     'perpage': '20',
#     'n': '10',
#     'p': '1',
#     'remoteplace': 'txt.mqq.all',
#     '_': '1459991037831',
# }
if keys=='0':
    songs(keyword)
elif keys=='12':
    mv(keyword)