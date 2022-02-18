import requests
from mutagen.mp4 import MP4, MP4Cover
from tqdm import tqdm
import os
import pprint
from prettytable import PrettyTable

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/97.0.4692.99 Safari/537.36",
    "referer": "https://www.bilibili.com/"
}


def tags(song_name, artist, types, album=None, lrc=None, pic=None, Comment=None):
    m = MP4(artist + '-' + song_name + '.' + types)
    m['aART'] = artist
    m['\xa9ART'] = artist
    m['\xa9nam'] = song_name
    if album != None:
        m['\xa9alb'] = album
    else:
        pass
    if Comment != None:
        m['\xa9cmt'] = Comment
    else:
        pass
    m['\xa9lyr'] = lrc
    imagedata = requests.get(pic).content
    m['covr'] = [MP4Cover(imagedata, imageformat=MP4Cover.FORMAT_JPEG)]
    m.save()


def download(title, author, url):
    r = requests.get(url, headers=headers)
    pbar = tqdm(total=int(r.headers.get('Content-Length')), unit='B', unit_scale=True, desc=title)
    with(open(author + '-' + title + '.m4a', 'wb')) as f:
        # f.write(url.content)
        for chunk in r.iter_content(chunk_size=1024):
            if chunk:
                f.write(chunk)
                f.flush()
                pbar.update(1024)
    pbar.close()
    f.close()


def audio():
    IDS = input('输入B站音频链接：').replace('https://www.bilibili.com/audio/au', '')
    aui_info = 'https://www.bilibili.com/audio/music-service-c/web/song/info?sid=' + IDS
    aui_url = 'http://www.bilibili.com/audio/music-service-c/web/url?sid=' + IDS
    # lrc_url='https://www.bilibili.com/audio/music-service-c/web/song/lyric?sid='+IDS
    play_url = requests.get(aui_url, headers=headers).json()['data']['cdns'][0]
    infos = requests.get(aui_info).json()['data']
    author = infos['author']
    title = infos['title'].replace(' | ', '')
    cover_url = infos['cover']
    intro = infos['intro']
    lrc_url = infos['lyric']
    if lrc_url != '':
        lrc = requests.get(lrc_url, headers=headers).text
    else:
        lrc = '[00:00.00]暂无歌词'
    if os.path.exists(author + '-' + title + '.m4a') != True:
        download(title, author, play_url)
        tags(title, author, 'm4a', lrc=lrc, pic=cover_url, Comment=intro)
    else:
        pass


def video(items):
    urlv = 'https://api.bilibili.com/x/player/playurl?bvid=BV1os411m7Ga&cid=2449546657&qn=0&fnval=80&fnver=0&fourk=1'
    v_json = requests.get(urlv, headers=headers).json()
    print(v_json)

def media_ft(ep,title):
    print(ep,title)
    urlv='http://api.bilibili.com/pgc/view/web/season?ep_id='+str(ep)
    req=requests.get(urlv,headers=headers).json()['result']['episodes']
    for i in range(len(req)):
        print(req[i])


def search():
    keys = input('输入关键字：')
    ty = input('选择类型(1.视频;2.番剧;3.影视):')
    types = {'1': 'video', '2': 'media_bangumi', '3': 'media_ft'}
    search_json = 'https://api.bilibili.com/x/web-interface/search/type?search_type=' + types[ty] + '&keyword=' + keys
    all_items = requests.get(search_json, headers=headers).json()
    data = all_items['data']['result']
    # pprint.pprint(data)
    if ty == '1':
        table = PrettyTable(['序号', 'bv号', '标题', '作者'])
        for i in range(len(data)):
            title = data[i]['title'].replace('<em class="keyword">', '').replace('</em>', '')
            bvid = data[i]['bvid']
            author = data[i]['author']
            table.add_row([i + 1, bvid, title, author])
        print(table)
    elif ty == '2':
        pass
    elif ty == '3':
        table = PrettyTable(['序号', 'ep号', '标题'])
        eps = data[0]['eps']
        dic={'data':[]}
        for i in range(len(eps)):
            eid = eps[i]['id']
            title = eps[i]['title']
            ls={'eid':eid,'title':title}
            dic['data'].append(ls)
            table.add_row([i + 1, eid, title])
        print(table)
        ind=input('请输入要下载那个')
        data=dic['data'][int(ind)-1]
        media_ft(data['eid'],data['title'])
    else:
        pass


search()