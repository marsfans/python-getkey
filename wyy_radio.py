import requests
import json
import time,datetime
from mutagen.mp4 import MP4, MP4Cover
from prettytable import PrettyTable
from tqdm import tqdm
import os
import execjs
from mutagen.id3 import ID3, APIC, TPE2, TALB, TYER, TIT2, TPE1, USLT, TRCK,WCOP
from mutagen.flac import FLAC,Picture
from cloudmusic import sessions
from downloads import downloads

headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/99.0.4844.51 Safari/537.36',
    'cookie': '_iuqxldmzr_=32; _ntes_nnid=e69166398794f8c2be62ef4c7886f502,1632882160657; _ntes_nuid=e69166398794f8c2be62ef4c7886f502; NMTID=00O5U4d9punEEMGMEulii9mgB5UGewAAAF8L1x1EA; WEVNSM=1.0.0; WNMCID=sjxtdf.1632882164899.01.0; WM_TID=vQJMD%2FNlM49BAQEERQMq5Vj%2BMvCVvwza; vinfo_n_f_l_n3=0f3ac9213e775518.1.0.1638438181959.0.1638438285874; __csrf=1e171e138996b5f927495b5c102d853e; MUSIC_U=a4bd053dc4b6d23adc225a299b606433200bcd2947bdd3d76cdf3271bda433b1993166e004087dd3d78b6050a17a35e705925a4e6992f61dfe3f0151024f9e31; ntes_kaola_ad=1; JSESSIONID-WYYY=Oo02kAw%5Cm1YZnPU0zQMb6aP6aerswNHolCMjDmBblAscBhG5WCp8jDrzKdXQX%2FH70sx%2FBn2%5C8SKIyzpOYweu5zOec3TqvVy8I%2FPqQRbW87psYmP%5CjnZh2%2FyKR66xTjOR5FVA4Mqd3SaUQ%5CiZrPTQJ%5CCMTPNUgivIDCJBeqiGeCjgHqqo%3A1640998777693; WM_NI=oPbg%2BG7epeyYiLR9660XHtKV6qWNnDRfbwDDueXEKXqBymV6JsEOXtajp3Evg3R2ucvmj6c9vpVz9kaj%2BkrVnMPMYQSow9M7bkMyLCgS8u0olHNhgjTinHqBEU6%2B0pGGRTM%3D; WM_NIKE=9ca17ae2e6ffcda170e2e6eea8ec48a7bcfcb0f2649aeb8ba6d55b838f8a84f425839681b3d039b5bef8a8d22af0fea7c3b92aad90ae88aa4df5bbc086fc53ab949edab53ef4888895ca5ef6af99afed5092baae98c750b7bb98a6ca54b39eb78ed53e8aad8bb0db80a3b6c0d4c87ea5ed9ed3f869b6b3a6d7e233b6b09a9bbc61a3b6e58cf15eae93a0aedc5b91b1b9dad03da2b5839acf49a58df896b365b0988289e66298b7a2a9f44a878bfaccb37c85999eb5d037e2a3; playerid=34659370'
}


def getMusicUrl(id=''):
    u = 'http://music.fy6b.com/index/mp3orflac'
    d = f'type=netease&id={id}&option=flac'
    # {
    # 	"url": "http:\/\/m704.music.126.net\/20230305234939\/ccfe8832df4e3431dbe25dfea1118f1e\/jdymusic\/obj\/wo3DlMOGwrbDjj7DisKw\/22975550396\/2dbf\/d87f\/e6f2\/11dac549d861ba74f1d599d2f4f45cea.flac?authSecret=00000186b25ff97815c80aaba23719fb",
    # 	"size": 3278433,
    # 	"br": 512.575
    # }
    # r = self.httpw(u, 1, d.encode('utf-8'), {
    #     "Content-Type": "application/x-www-form-urlencoded",
    #     "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 8.1.0; MI 5s Build/OPM1.171019.018)"
    # })
    android_headers={
        "Content-Type": "application/x-www-form-urlencoded",
        "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 8.1.0; MI 5s Build/OPM1.171019.018)"
    }
    r=requests.post(f'{u}',data=d.encode('utf-8'),headers=android_headers)
    r = r.json()
    return r
def download(id1, name,br='standard'):
    # url1 = 'https://music.163.com/song/media/outer/url?id=' + str(id1) + '.mp3'
    # url2 = requests.get(url1, headers=headers)
    # url=f'http://cloud-music.pl-fe.cn/song/url?id={id1}&br={br}'
    try:
        api = sessions.api.Api()
        if br=='lossless':
            url2 = getMusicUrl(id1)['url']
        else:
            url2 = api.get_song_url(dict(ID=[id1], level=br))['data'][0]['url']
        # print(url2)
        if 'flac' in url2:
            formats='flac'
        elif 'm4a' in url2 :
            formats='m4a'
        else:
            formats='mp3'
        # r=requests.get(url2,headers=headers,stream=True)
        # pbar=tqdm(total=int(r.headers.get('Content-Length')),unit='B',unit_scale=True,desc=name+'.'+formats)
        # with open(name+'.'+formats,'wb') as f:
        #     #f.write(url.content)
        #     for chunk in r.iter_content(chunk_size=1024):
        #         if chunk:
        #             f.write(chunk)
        #             f.flush()
        #             pbar.update(1024)
        # pbar.close()
        # f.close()
        if url2 != None:
            downloads(url2,name,formats)
    except requests.exceptions.MissingSchema:
        pass
    return formats

def vdieo_download(url, name, formats):
    # r=requests.get(url,headers=headers,stream=True)
    # pbar=tqdm(total=int(r.headers.get('Content-Length')),unit='B',unit_scale=True,desc=name+'.'+formats)
    # with open(name+'.'+formats,'wb') as f:
    #     #f.write(url.content)
    #     for chunk in r.iter_content(chunk_size=1024):
    #         if chunk:
    #             f.write(chunk)
    #             f.flush()
    #             pbar.update(1024)
    # pbar.close()
    # f.close()
    downloads(url,name,formats)

def tags(title, artist, formats, ablum=None,pic=None, lrc=None, year=None, track=None, commot=None,company=None,album_dir=None,tracks=None):
    if album_dir!=None:    
        if os.path.isdir(ablum)==True:
            all_name=ablum+'/'+artist+'-'+title + '.' + formats
    else:
        all_name=artist+'-'+title + '.' + formats
    if formats == 'mp3':
        tags = ID3()
        tags.add(TIT2(encoding=3, text=title))
        tags.add(TPE1(encoding=3, text=artist))
        tags.add(TPE2(encoding=3, text=artist))
        if ablum != None:
            tags.add(TALB(encoding=3, text=ablum))
        else:
            pass
        if year != None:
            tags.add(TYER(encoding=3, text=year))
        else:
            pass
        if pic != None:
            pic_data = requests.get(pic).content
            tags.add(APIC(encoding=3, mime='image/jpeg', type=3, desc=title, data=pic_data))
        else:
            pass
        if lrc != None:
            tags.add(USLT(encoding=3, text=lrc))
        else:
            pass
        if track != None:
            tags.add(TRCK(encoding=3, text=str(track)))
        else:
            pass
        if company!=None:
            tags.add(WCOP(encoding=3,text=company))
        tags.save(all_name)
    elif formats == 'mp4' or formats=='m4a':
        m = MP4(all_name)
        m['aART'] = artist
        m['\xa9ART'] = artist
        m['\xa9nam'] = title
        if pic != None:
            m['\xa9alb'] = ablum
        if pic != None:
            m['\xa9lyr'] = lrc
        if track!=None:
            m['trkn']=[(track,tracks)]
        if year!=None:
            m['\xa9day']=year
        if pic != None:
            imagedata = requests.get(pic).content
            m['covr'] = [MP4Cover(imagedata, imageformat=MP4Cover.FORMAT_JPEG)]
        if commot != None:
            m['\xa9cmt'] = commot
        else:
            pass
        m.save()
    elif formats=='flac':
        m = FLAC(all_name)
        m['artist'] = artist
        m['title'] = title
        m['albumartist'] = artist
        image = Picture()
        image.type = 3
        image.mime = 'image/jpeg'
        image.desc = title
        image.data = requests.get(pic).content
        m.add_picture(image)
        m['lyrics'] = lrc
        m['album'] = ablum
        if year != None or track != None or company != None:
            m['year'] = year
            if tracks != None:
                m['tracknumber'] = str(track)
                m['tracktotal'] = str(tracks)
            else:
                pass
            if commot != None:
                m['description'] = commot
            else:
                pass
        else:
            pass
        m.save()

def album_info(rid,mid):
    info_url=f'http://cloud-music.pl-fe.cn/album?id={mid}'
    album_json=requests.get(info_url,headers=headers).json()
    desc=album_json['album']['description']
    pic=album_json['album']['picUrl']+'?param=1000y1000'
    publishTime=album_json['album']['publishTime']
    date=time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(int(str(publishTime)[:10])))
    company=album_json['album']['company']
    songs=album_json['songs']
    for i in range(len(songs)):
        if rid==songs[i]['id']:
            break
    i=i+1
    return desc,pic,date,company,i,len(songs)

def song(search_url):
    info_url='http://cloud-music.pl-fe.cn/song/detail?ids='
    res = requests.get(search_url, headers=headers).json()
    songs_list = res['result']['songs']
    # print(songs_list)
    tables = PrettyTable(['序号', '曲名', '歌手', '专辑名', 'id'])
    i = 0
    songs_json={'data':[]}
    for single in songs_list:
        single_name = single['name']
        single_artist = single['artists'][0]['name']
        single_albumname = single['album']['name']
        single_id = single['id']
        album_id=single['album']['id']
        songs_json['data'].append({'id':single_id,'songname':single_name,'artist':single_artist,'albumname':single_albumname,'albumid':album_id})
        i = i + 1
        tables.add_row([str(i), single_name, single_artist, single_albumname,single_id])
    print(tables)
    while True:
        ind = input('选择下载第几个(q为退出)：')
        if ind == 'q':
            exit()
        else:
            music_id=songs_json['data'][int(ind)-1]['id']
            req=requests.get(info_url+str(music_id),headers=headers).json()['privileges'][0]
            fee=req['fee']
            lrc=requests.get('http://cloud-music.pl-fe.cn/lyric?id='+str(music_id),headers=headers).json()['lrc']['lyric']
            # print(fee)
            if fee==4:
                print('这是一首会员或付费的歌曲')
                exit()
            song=songs_json['data'][int(ind)-1]
            info=album_info(song['id'],song['albumid'])
            if req['maxbr']==999000:
                br="SQ"
                pass
            elif req['maxbr']==320000:
                br="HQ"
                pass
            print(f'最高品质为{br}')
            types=input("请输入品质:")
            quality = {"1": "standard", "2": "higher", "3": "exhigh", "4": "lossless"}
            formats=download(song['id'], song['artist'] + '-' + song['songname'],br=quality[types])
            tags(song['songname'],song['artist'],formats,ablum=song['albumname'],lrc=lrc,pic=info[1],track=info[4],commot=info[0],year=info[2],company=info[3],tracks=info[5])
            # print('\n')


def albums(search_url):
    info=requests.get(search_url,headers=headers).json()['result']['albums']
    table=PrettyTable(['序号','歌手','专辑名'])
    mids=[]
    for x in range(len(info)):
        artist=info[x]['artist']['name']
        name=info[x]['name']
        mid=info[x]['id']
        mids.append(mid)
        table.add_row([x+1,artist,name])
    print(table)
    ind=input('选择下载哪张专辑:')
    info_url=f'http://cloud-music.pl-fe.cn/album?id={mids[int(ind)-1]}'
    album_json=requests.get(info_url,headers=headers).json()
    desc=album_json['album']['description']
    al=album_json['album']['name']
    ar=album_json['album']['artist']['name']
    pic=album_json['album']['picUrl']+'?param=1000y1000'
    publishTime=album_json['album']['publishTime']
    date=time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(int(str(publishTime)[:10])))
    company=album_json['album']['company']
    songs=album_json['songs']
    try:
        os.mkdir(al)
    except FileExistsError:
        pass
    i=1
    types = input("请输入品质:")
    quality = {"1": "standard", "2": "higher", "3": "exhigh", "4": "lossless"}
    for x in songs:
        song_name=x['name']
        sid=x['id']
        # track=x['no']
        fee=x['fee']
        try:
            lrc=requests.get('http://cloud-music.pl-fe.cn/lyric?id='+str(sid),headers=headers).json()['lrc']['lyric']
        except KeyError:
            lrc=None
        print(song_name+'\t'+ar+'\t'+al)
        if fee==1 or fee==4:
            pass
            print('这是付费歌曲或无版权')
        else:
            formats=download(sid,al+'/'+ar+'-'+song_name,br=quality[types])
            tags(song_name,ar,formats,ablum=al,pic=pic,lrc=lrc,year=date,track=i,company=company,album_dir=al,tracks=len(info))
        i=i+1


def playlist(search_url):
    print('')


def radio(search_url):
    res = requests.get(search_url, headers=headers).json()
    tables = PrettyTable(['播客主', '名称'])
    radio_list = res['result']['djRadios']
    radio_list1 = []
    anames = []
    abnames = []
    for talk_shows in radio_list:
        aid = talk_shows['id']
        abname = talk_shows['dj']['nickname']
        aname = talk_shows['name']
        tables.add_row([abname, aname])
        radio_list1.append(aid)
        abnames.append(abname)
        anames.append(aname)
    print(tables)
    ines = input('选择哪个播客节目：')
    ar = abnames[int(ines) - 1]
    ab = anames[int(ines) - 1]
    ids = str(radio_list1[int(ines) - 1])
    '''key=input('请输入链接：')
    ids=key.replace('https://music.163.com/#/djradio?id=','')'''
    url = 'http://cloud-music.pl-fe.cn/dj/program?rid=' + ids
    data = requests.get(url, headers=headers).json()
    nub = data['count']
    radio_title = data['programs'][0]['dj']['brand']
    signature = data['programs'][0]['dj']['signature']
    print(radio_title + '\n' + signature)
    '''if nub%100==0:
        index=int(nub/100)
    else:
        index=int(nub/100)+1
    for i in range(index):'''
    url1 = 'http://cloud-music.pl-fe.cn/dj/program?rid=' + ids + '&limit=' + str(nub) + '&asc=false'
    # print(url1)
    a = requests.get(url1, headers=headers).json()
    # print(a)
    lists = a['programs']
    titles = []
    ida = []
    coverUrls = []
    ots = []
    table = PrettyTable(['编号', '标题', '播放量', '赞', '时间', 'id'])
    for data_json in lists:
        t_id = data_json['mainTrackId']
        t_name = data_json['name']
        listenerCount = data_json['listenerCount']
        serialNum = data_json['serialNum']
        likedCount = data_json['likedCount']
        createTime = data_json['createTime']
        coverUrl = data_json['coverUrl']
        timea = time.localtime(createTime / 1000)
        ot = time.strftime("%Y-%m-%d %H:%M:%S", timea)
        titles.append(t_name)
        ida.append(t_id)
        coverUrls.append(coverUrl)
        ots.append(ot)
        # print(str(serialNum)+'\t'+t_name,str(listenerCount)+'\t'+str(likedCount)+'\t'+ot+'\t'+str(t_id))
        table.add_row([str(serialNum), t_name, str(listenerCount), str(likedCount), ot, str(t_id)])
    # table.set_style(SINGLE_BORDER)
    print(table)
    ind = input('选择下载第几个(q为退出)：')
    if ind == 'q':
        print('')
    else:
        download(ida[int(ind) - 1], titles[int(ind) - 1])
        pic = coverUrls[int(ind) - 1]
        tags(titles[int(ind) - 1], ar, 'mp3', ab, pic=pic, track=ind, year=ots[int(ind) - 1])


def mv(search_url):
    res = requests.get(search_url, headers=headers).json()
    mv_ids = []
    mv_names = []
    mv_artists = []
    mv_comm = []
    tables = PrettyTable(['序号', '表演者', '歌名', '注释'])
    lists = res['result']['mvs']
    i = 0
    for mv_list in lists:
        i = i + 1
        mv_id = mv_list['id']
        mv_name = mv_list['name']
        brief = mv_list['briefDesc']
        mv_artist = mv_list['artistName']
        tables.add_row([str(i), mv_artist, mv_name, brief])
        mv_ids.append(mv_id)
        mv_names.append(mv_name)
        mv_artists.append(mv_artist)
        mv_comm.append(brief)
    print(tables)
    ind = input('选择下载第几个(q为退出)：')
    if ind=='q':
        exit()
    mv_urls = 'http://cloud-music.pl-fe.cn/mv/url?id=' + str(mv_ids[int(ind) - 1]) + '&r=1080'
    mv_url = requests.get(mv_urls, headers=headers).json()
    mv_play = mv_url['data']['url']
    # js=open('wyy_js.js','r',encoding='utf-8').read()
    # ctx=execjs.compile(js)
    # result=ctx.call('mv_info',str(mv_ids[int(ind)-1]))
    # data={
    #     'params':result['encText'],
    #     'encSecKey':result['encSecKey']
    # }
    # mv_headers={
    #     'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
    #     'cookie': '_iuqxldmzr_=32; _ntes_nnid=e69166398794f8c2be62ef4c7886f502,1632882160657; _ntes_nuid=e69166398794f8c2be62ef4c7886f502; NMTID=00O5U4d9punEEMGMEulii9mgB5UGewAAAF8L1x1EA; WEVNSM=1.0.0; WNMCID=sjxtdf.1632882164899.01.0; WM_TID=vQJMD%2FNlM49BAQEERQMq5Vj%2BMvCVvwza; vinfo_n_f_l_n3=0f3ac9213e775518.1.0.1638438181959.0.1638438285874; __csrf=1e171e138996b5f927495b5c102d853e; MUSIC_U=a4bd053dc4b6d23adc225a299b606433200bcd2947bdd3d76cdf3271bda433b1993166e004087dd3d78b6050a17a35e705925a4e6992f61dfe3f0151024f9e31; ntes_kaola_ad=1; JSESSIONID-WYYY=Oo02kAw%5Cm1YZnPU0zQMb6aP6aerswNHolCMjDmBblAscBhG5WCp8jDrzKdXQX%2FH70sx%2FBn2%5C8SKIyzpOYweu5zOec3TqvVy8I%2FPqQRbW87psYmP%5CjnZh2%2FyKR66xTjOR5FVA4Mqd3SaUQ%5CiZrPTQJ%5CCMTPNUgivIDCJBeqiGeCjgHqqo%3A1640998777693; WM_NI=oPbg%2BG7epeyYiLR9660XHtKV6qWNnDRfbwDDueXEKXqBymV6JsEOXtajp3Evg3R2ucvmj6c9vpVz9kaj%2BkrVnMPMYQSow9M7bkMyLCgS8u0olHNhgjTinHqBEU6%2B0pGGRTM%3D; WM_NIKE=9ca17ae2e6ffcda170e2e6eea8ec48a7bcfcb0f2649aeb8ba6d55b838f8a84f425839681b3d039b5bef8a8d22af0fea7c3b92aad90ae88aa4df5bbc086fc53ab949edab53ef4888895ca5ef6af99afed5092baae98c750b7bb98a6ca54b39eb78ed53e8aad8bb0db80a3b6c0d4c87ea5ed9ed3f869b6b3a6d7e233b6b09a9bbc61a3b6e58cf15eae93a0aedc5b91b1b9dad03da2b5839acf49a58df896b365b0988289e66298b7a2a9f44a878bfaccb37c85999eb5d037e2a3; playerid=34659370',
    #     'referer': 'https://music.163.com/mv?id='+str(mv_ids[int(ind)-1])
    # }
    # mv_url='https://music.163.com/weapi/song/enhance/play/mv/url?=csrf_token=c03cd4c58e98eec2839f8317c55e43c3'
    # mv_play=requests.post(url=mv_url,data=data,headers=mv_headers).json()['data']['url']
    # print(mv_play)
    if ind == 'q':
        exit()
    else:
        vdieo_download(mv_play, mv_artists[int(ind) - 1] + '-' + mv_names[int(ind) - 1], 'mp4')
        tags(mv_names[int(ind) - 1], mv_artists[int(ind) - 1], 'mp4', commot=mv_comm[int(ind) - 1])


def main():
    print(' 1: 单曲, 10: 专辑, 100: 歌手, 1000: 歌单, 1002: 用户, 1004: MV, 1006: 歌词, 1009: 电台, 1014: 视频, 1018:综合')
    # types_json={'1': '单曲', '10': '专辑', '100': '歌手', '1000': '歌单', '1002': '用户', '1004': 'MV', '1006': '歌词', '1009': '电台', '1014': '视频', '1018':'综合'}
    keys = input('请输入类型：')
    keyword = input('请输入关键字：')
    # key=types_json[keys]
    search_url = 'http://cloud-music.pl-fe.cn/search?keywords=' + keyword + '&type=' + keys
    if keys == '1':
        song(search_url)
    elif keys == '10':
        albums(search_url)
    elif keys == '100':
        print('')
    elif keys == '1000':
        playlist(search_url)
    elif keys == '1004':
        mv(search_url)
    elif keys == '1006':
        print('')
    elif keys == '1009':
        radio(search_url)
    elif keys == '1014':
        print('')
    elif keys == '1018':
        print('')
    else:
        print('输入为空！')

main()