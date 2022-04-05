import requests
import json
import time,datetime
from mutagen.mp4 import MP4, MP4Cover
from prettytable import PrettyTable
from tqdm import tqdm
import os
from mutagen.id3 import ID3, APIC, TPE2, TALB, TYER, TIT2, TPE1, USLT, TRCK,WCOP

headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/99.0.4844.51 Safari/537.36',
}
def download(id1, name):
    # url1 = 'https://music.163.com/song/media/outer/url?id=' + str(id1) + '.mp3'
    # url2 = requests.get(url1, headers=headers1)
    url=f'https://autumnfish.cn/song/url?id={id1}&br=128000'
    try:
        url2=requests.get(url,headers=headers).json()['data'][0]['url']
        r=requests.get(url2,headers=headers,stream=True)
        pbar=tqdm(total=int(r.headers.get('Content-Length')),unit='B',unit_scale=True,desc=name+'.mp3')
        with open(name+'.mp3','wb') as f:
            #f.write(url.content)
            for chunk in r.iter_content(chunk_size=1024):
                if chunk:
                    f.write(chunk)
                    f.flush()
                    pbar.update(1024)
        pbar.close()
        f.close()
    except requests.exceptions.MissingSchema:
        pass

def vdieo_download(url, name, formats):
    r=requests.get(url,headers=headers,stream=True)
    pbar=tqdm(total=int(r.headers.get('Content-Length')),unit='B',unit_scale=True,desc=name+'.'+formats)
    with open(name+'.'+formats,'wb') as f:
        #f.write(url.content)
        for chunk in r.iter_content(chunk_size=1024):
            if chunk:
                f.write(chunk)
                f.flush()
                pbar.update(1024)
    pbar.close()
    f.close()


def tags(title, artist, format, ablum=None,pic=None, lrc=None, year=None, track=None, commot=None,company=None,album_dir=None):
    if album_dir!=None:    
        if os.path.isdir(ablum)==True:
            all_name=ablum+'/'+artist+'-'+title + '.' + format
    else:
        all_name=artist+'-'+title + '.' + format
    if format == 'mp3':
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
    elif format == 'mp4':
        m = MP4(all_name)
        m['aART'] = artist
        m['\xa9ART'] = artist
        m['\xa9nam'] = title
        if pic != None:
            m['\xa9alb'] = ablum
        else:
            pass
        if pic != None:
            m['\xa9lyr'] = lrc
        else:
            pass
        if pic != None:
            imagedata = requests.get(pic).content
            m['covr'] = [MP4Cover(imagedata, imageformat=MP4Cover.FORMAT_JPEG)]
        else:
            pass
        if commot != None:
            m['\xa9cmt'] = commot
        else:
            pass
        m.save()

def album_info(rid,mid):
    info_url=f'https://autumnfish.cn/album?id={mid}'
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
    return desc,pic,date,company,i


def song(search_url):
    info_url='https://autumnfish.cn/song/detail?ids='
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
        tables.add_row([str(i), single_name, single_artist, single_albumname, single_id])
    print(tables)
    while True:
        ind = input('选择下载第几个(q为退出)：')
        if ind == 'q':
            exit()
        else:
            music_id=songs_json['data'][int(ind)-1]['id']
            req=requests.get(info_url+str(music_id),headers=headers).json()['privileges'][0]
            fee=req['fee']
            lrc=requests.get('https://autumnfish.cn/lyric?id='+str(music_id),headers=headers).json()['lrc']['lyric']
            if fee==1 or fee==4:
                print('这是一首会员或付费的歌曲')
                exit()
            song=songs_json['data'][int(ind)-1]
            info=album_info(song['id'],song['albumid'])
            download(song['id'], song['artist'] + '-' + song['songname'])
            tags(song['songname'],song['artist'],'mp3',ablum=song['albumname'],lrc=lrc,pic=info[1],track=info[4],commot=info[0],year=info[2],company=info[3])
            print('\n')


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
    info_url=f'https://autumnfish.cn/album?id={mids[int(ind)-1]}'
    album_json=requests.get(info_url,headers=headers).json()
    desc=album_json['album']['description']
    al=desc=album_json['album']['name']
    ar=desc=album_json['album']['artist']['name']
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
    for x in songs:
        song_name=x['name']
        sid=x['id']
        # track=x['no']
        fee=x['fee']
        try:
            lrc=requests.get('https://autumnfish.cn/lyric?id='+str(sid),headers=headers).json()['lrc']['lyric']
        except KeyError:
            lrc=None
        print(song_name+'\t'+ar+'\t'+al)
        if fee==4:
            pass
            print('这是付费歌曲或无版权')
        else:
            download(sid,al+'/'+ar+'-'+song_name)
            print('\n')
            tags(song_name,ar,'mp3',ablum=al,pic=pic,lrc=lrc,year=date,track=i,company=company,album_dir=al)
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
    url = 'https://autumnfish.cn/dj/program?rid=' + ids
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
    url1 = 'https://autumnfish.cn/dj/program?rid=' + ids + '&limit=' + str(nub) + '&asc=true'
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
    mv_urls = 'https://autumnfish.cn/mv/url?id=' + str(mv_ids[int(ind) - 1]) + '&r=1080'
    mv_url = requests.get(mv_urls, headers=headers).json()
    mv_play = mv_url['data']['url']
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
    search_url = 'https://autumnfish.cn/search?keywords=' + keyword + '&type=' + keys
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