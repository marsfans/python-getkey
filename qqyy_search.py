import requests
import json
import wget
from prettytable import PrettyTable
from mutagen.mp4 import MP4,MP4Cover
from mutagen.mp3 import MP3
from mutagen.id3 import ID3,TIT2,TPE2,TALB,APIC,USLT,TRCK,TYER,COMM
from mutagen.flac import FLAC,Picture
from downloads import downloads
from qqmusic_api import QQ_Music,testGetLink
import qqmusic_api1
import qmd_api

api=qqmusic_api1.QQ_Music()
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36', 
    'referer': 'https://y.qq.com/',
    'cookie': 'pgv_pvi=4494215168; RK=jSDpnzsjc0; ptcz=c30876d675c93284c369a93ebaee31709ce5286fdd5a9b2a5f90ea7dd9b70235; pgv_pvid=183073198; tvfe_boss_uuid=13ad967377ae1463; o_cookie=212420081; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%221808cd30f3d378-0591f1d019d8878-594f2612-2073600-1808cd30f3e8a0%22%2C%22first_id%22%3A%22%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E8%87%AA%E7%84%B6%E6%90%9C%E7%B4%A2%E6%B5%81%E9%87%8F%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fwww.baidu.com%2Flink%22%7D%2C%22%24device_id%22%3A%221808cd30f3d378-0591f1d019d8878-594f2612-2073600-1808cd30f3e8a0%22%7D; fqm_pvqid=eb74067b-7adb-4304-b0bd-80d93fc120bb; ts_uid=9733827148; tmeLoginType=2; euin=owni7wCqowEFov**; fqm_sessionid=ddb879ed-b1d0-4337-b4c1-f250651fef00; pgv_info=ssid=s4289702350; ts_last=y.qq.com/; _qpsvr_localtk=0.7878332694605619; login_type=1; qm_keyst=Q_H_L_5O23xFx7BVNhc3RS2k7i6hnnGvkhMKYJ5EmNPnbAiki4Bg7YASo8Qiw; wxopenid=; psrf_musickey_createtime=1678946698; qqmusic_key=Q_H_L_5O23xFx7BVNhc3RS2k7i6hnnGvkhMKYJ5EmNPnbAiki4Bg7YASo8Qiw; wxunionid=; psrf_qqrefresh_token=B347F3580BC3E003C8FF7671419326D3; psrf_qqaccess_token=9400D4B26DE4CF6A2133E2D17795AA78; wxrefresh_token=; qm_keyst=Q_H_L_5O23xFx7BVNhc3RS2k7i6hnnGvkhMKYJ5EmNPnbAiki4Bg7YASo8Qiw; psrf_qqopenid=71DB52EE65876095A7BF12E2F2E4818C; psrf_qqunionid=F3B148694B5AFFCF5130F72F73E64A4C; psrf_access_token_expiresAt=1686722698; uin=2036692981'
}

def tags(song_name,artist=None,album=None,pic=None,lrc=None,desc=None,date=None,track=None,tracks=None,formats=None):
    if artist!=None:
        all_name=artist+'-'+song_name+'.'+formats
    else:
        all_name=song_name+'.'+formats
    if formats=='mp3':
        m=MP3(all_name,ID3=ID3)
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

def download(song_name,artist,album_name,mid,MediaMid,types=None,quality=None,pic=None,lrc=None,desc=None,date=None,track=None,tracks=None,formats=None):
    if types=='q':
        exit()
    elif types=='1' or types=='2' or types=='3' or types=='4' or types=='5' or types=='6':
        # purl=qmd_api.geturl(quality[types],mid,MediaMid,formats[types])
        #print(pic_url)
        purl1=QQ_Music().get_song_url_v2(mid,MediaMid,quality)
        print(purl1)
        qs={'1':'mp3','3':'hq','5':'sq','6':'hr'}
        purl=testGetLink(qqmusicID=mid, platform='qq',quality=qs[types])['data']
        if purl=='':
            print('这首歌是付费歌曲')
            pass
        else:
            # play_url='http://ws.stream.qqmusic.qq.com/'+purl
            # print(purl)
            # wget.download(purl,artist+'-'+song_name+'.'+formats[types])
            downloads(purl,f'{artist}-{song_name}',formats)
            # print('\n')
            tags(song_name,artist,album_name,pic=pic,lrc=lrc,desc=desc,date=date,track=track,tracks=tracks,formats=formats)
    elif types=='6n':
        purl=qmd_api.geturl(quality,mid,MediaMid,formats)
        if purl==None:
            print('这首歌是付费歌曲')
            pass
        else:
            # wget.download(purl,artist+'-'+song_name+'.'+formats[types])
            downloads(purl, f'{artist}-{song_name}', formats)
            print('\n')
            tags(song_name,artist,album_name,pic=pic,lrc=lrc,desc=desc,date=date,track=track,tracks=tracks,formats=formats)
    else:
        pass

def songs(keyword):
    # response = requests.get(url, params=params,headers=headers).json()
    # response=api.search_music(keyword,0)
    # song_list=response['data']['song']['list']
    # print(song_list[0])
    # song_list=qmd_api.searchMusic(keyword)
    song_list=api.getQQMusicSearch(keyword)['data']['body']['song']['list']
    # print(song_list)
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
            '3': 'M800',
            '4': 'A000',
            '5': 'F000',
            '6':'RS01'}
        formats={'1':'mp3','2':'m4a','3':'mp3','4':'ape','5':'flac','6':'flac'}
        albumid=lists['album']['mid']
        info=album_info(mid,albumid)
        pic_url='http://y.gtimg.cn/music/photo_new/T002R800x800M000'+str(albumid)+'.jpg'
        lrc_url='https://c.y.qq.com/lyric/fcgi-bin/fcg_query_lyric_new.fcg?songmid='+mid+'&format=json&nobase64=1'
        lrc_text=requests.get(lrc_url,headers=headers).json()['lyric']
        types=input("1.128k;2.192k;3;320k;4.ape;5.flac;6.(24bit)FLAC:")
        # download(song_name,artist,album_name,mid,MediaMid,types=types,quality=quality[types],pic=pic_url,lrc=lrc_text,desc=info[0],date=info[1],track=index,tracks=info[2],format=formats[types])
        if types=='q':
            break
        elif types=='1' or types=='2' or types=='3' or types=='4' or types=='5' or types=='6':
            # purl=qmd_api.geturl(quality[types],mid,MediaMid,formats[types])
            #print(pic_url)
            purl1=QQ_Music().get_song_url_v2(mid,MediaMid,quality[types])
            print(purl1)
            qs={'1':'mp3','3':'hq','5':'sq','6':'hr'}
            purl=testGetLink(qqmusicID=mid, platform='qq',quality=qs[types])['data']
            if purl=='':
                print('这首歌是付费歌曲')
                continue
            else:
                # play_url='http://ws.stream.qqmusic.qq.com/'+purl
                # print(purl)
                # wget.download(purl,artist+'-'+song_name+'.'+formats[types])
                downloads(purl,f'{artist}-{song_name}',formats[types])
                # print('\n')
                tags(song_name,artist,album_name,pic=pic_url,lrc=lrc_text,desc=info[0],date=info[1],track=index,tracks=info[2],formats=formats[types])
        elif types=='6n':
            purl=qmd_api.geturl(quality[types],mid,MediaMid,formats[types])
            if purl==None:
                print('这首歌是付费歌曲')
                continue
            else:
                # wget.download(purl,artist+'-'+song_name+'.'+formats[types])
                downloads(purl, f'{artist}-{song_name}', formats[types])
                print('\n')
                tags(song_name,artist,album_name,pic=pic_url,lrc=lrc_text,desc=info[0],date=info[1],track=index,tracks=info[2],formats=formats[types])
        else:
            continue

def album(keyword):
    # response = requests.get(url, params=params,headers=headers).json()
    # response=api.search_music(keyword,0)
    # song_list=response['data']['song']['list']
    # print(song_list[0])
    # song_list=qmd_api.searchMusic(keyword)
    song_list=api.getQQMusicSearch(keyword,types=2)['data']['body']['album']['list']
    # print(song_list)
    tables=PrettyTable(['序号','艺术家','专辑名'])
    i=1
    album_mids=[]
    for lists in song_list:
        album_name=lists['albumName']
        artist=lists['singerName']
        album_id=lists['albumID']
        album_mid=lists['albumMID']
        pic_url=(lists['albumPic']).replace('180','800')
        tables.add_row([i,artist,album_name])
        album_mids.append([artist,album_name,album_mid,album_id])
        i=i+1
    print(tables)
    ind=input('选择要下载那一个(q为退出):')
    if ind=='q':
        exit()
    info=QQ_Music().album_info(album_mids[int(ind)-1][2])
    # print(info)
    picurl=info['headpiclist'][0]['picurl']
    types=input("1.128k;2.192k;3;320k;4.ape;5.flac;6.(24bit)FLAC:")
    formats={'1':'mp3','2':'m4a','3':'mp3','4':'ape','5':'flac','6':'flac'}
    qs={'1':'mp3','3':'hq','5':'sq','6':'hr'}
    for x in info['songlist']:
        mid=x['albumid']
        albumid=x['albummid']
        songmid=x['songmid']
        info=album_info(mid,albumid)
        pic_url='http://y.gtimg.cn/music/photo_new/T002R800x800M000'+str(albumid)+'.jpg'
        lrc_url='https://c.y.qq.com/lyric/fcgi-bin/fcg_query_lyric_new.fcg?songmid='+songmid+'&format=json&nobase64=1'
        lrc_text=requests.get(lrc_url,headers=headers).json()['lyric']
        songname=x['songname']
        artist=x['singer'][0]['name']
        albumname=x['albumname']
        index=x['belongCD']
        purl=testGetLink(qqmusicID=songmid, platform='qq',quality=qs[types])['data']
        print(f'{songname}\t{artist}\t{albumname}')
        if purl=='':
            print('这首歌是付费歌曲')
            continue
        else:
            # play_url='http://ws.stream.qqmusic.qq.com/'+purl
            # print(purl)
            # wget.download(purl,artist+'-'+song_name+'.'+formats[types])
            downloads(purl,f'{artist}-{songname}',formats[types])
            # print('\n')
            tags(songname,artist,album_name,pic=pic_url,lrc=lrc_text,desc=info[0],date=info[1],track=index,tracks=info[2],formats=formats[types])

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

keys=input('0.歌曲,2.专辑,12.MV:')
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
elif keys=='2':
    album(keyword)
elif keys=='12':
    mv(keyword)