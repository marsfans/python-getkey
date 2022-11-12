import requests
from mutagen.mp4 import MP4, MP4Cover
from tqdm import tqdm
import os
import re
import time
from prettytable import PrettyTable

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/103.0.0.0 Safari/537.36",
    "referer": "https://www.bilibili.com/",
    "cookie":"rpdid=|(u|kYmJJ|~R0J'uYukYlJRR|; buvid3=6E9BFCFA-45ED-7C0C-3330-03C109E6CBCF06043infoc; LIVE_BUVID=AUTO5516131728999233; CURRENT_QUALITY=80; video_page_version=v_old_home; i-wanna-go-back=-1; b_ut=5; buvid4=81F94D28-9929-B658-AC73-438DFE8E613C72199-022012922-cABoSJjJ1wPAC7s5+pG6x70wNWlskcVXxxkLLiPylNSI/hYX/m10uA==; CURRENT_BLACKGAP=0; fingerprint=bb8d87bec5146a6e4de13784e32cfd5d; buvid_fp_plain=undefined; buvid_fp=8003102286aec71b5997783862f643f5; DedeUserID=479407188; DedeUserID__ckMd5=c280ccc9b3c93d50; nostalgia_conf=-1; hit-dyn-v2=1; blackside_state=0; PVID=1; is-2022-channel=1; _uuid=E9B48C710-4104B-51BA-EA15-3C71C10971A4A98738infoc; bp_article_offset_479407188=692723305104277500; CURRENT_FNVAL=4048; SESSDATA=bcfe2b4c,1676933683,7ee0f*81; bili_jct=6b3616f52126ef74601497d762e0491b; sid=745nv29x; bp_video_offset_479407188=697998173606510600"
}
headers1 = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/103.0.0.0 Safari/537.36"
}

def timeStamp(timeNum):
    timeArray=time.localtime(timeNum)
    other=time.strftime("%Y-%m-%d %H:%M:%S", timeArray)
    return other

def tags(song_name, types, artist=None, album=None, lrc=None, pic=None, Comment=None):
    if types=='m4a':
        file=artist+'-'+song_name+'.'+types
    else:
        file=song_name+'.'+types
    print(file)
    m = MP4(file)
    if artist!=None:
        m['aART'] = artist
        m['\xa9ART'] = artist
    m['\xa9nam'] = song_name
    if album != None:
        m['\xa9alb'] = album
    if Comment != None:
        m['\xa9cmt'] = Comment
    if lrc!=None:
        m['\xa9lyr'] = lrc
    if pic!=None:
        imagedata = requests.get(pic).content
        m['covr'] = [MP4Cover(imagedata, imageformat=MP4Cover.FORMAT_JPEG)]
    m.save()

def download(title, author,format, url):
    r = requests.get(url, headers=headers1)
    pbar = tqdm(total=int(r.headers.get('Content-Length')), unit='B', unit_scale=True, desc=title)
    with(open(author + '-' + title + '.'+format, 'wb')) as f:
        # f.write(url.content)
        for chunk in r.iter_content(chunk_size=1024):
            if chunk:
                f.write(chunk)
                f.flush()
                pbar.update(1024)
    pbar.close()
    f.close()

def video_download(title, url,j):
    r = requests.get(url, headers=headers)
    pbar = tqdm(total=int(r.headers.get('Content-Length')), unit='B', unit_scale=True, desc=title+j)
    with(open(title +'['+j+ '].m4s', 'wb')) as f:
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
    if IDS=='q':
        exit()
    aui_info = f'https://www.bilibili.com/audio/music-service-c/web/song/info?sid={IDS}'
    aui_url = f'https://www.bilibili.com/audio/music-service-c/url?songid={IDS}&mid=293793435&privilege=2&quality=3&platform=android'
    # lrc_url='https://www.bilibili.com/audio/music-service-c/web/song/lyric?sid='+IDS
    play_url = requests.get(aui_url, headers=headers).json()['data']['cdns'][0]
    print(play_url)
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
        # download(title, author, 'm4a',play_url)
        os.system(f'wget "{play_url}" -O "{author}-{title}.m4a"')
        tags(title, 'm4a',author, lrc=lrc, pic=cover_url, Comment=intro)
    else:
        pass

def geturl(bvid,cid,title,author=None,pic=None,desc=None):
    urlv = f'https://api.bilibili.com/x/player/playurl?bvid={bvid}&cid={str(cid)}&qn=80&fnver=0&fnval=4048&fourk=1'
    v_json = requests.get(urlv, headers=headers).json()
    # print(v_json)
    v_play = v_json['data']['dash']['video']
    a_play = v_json['data']['dash']['audio']
    avs=v_play+a_play
    # print(v_json)
    table=PrettyTable(['id','类型','编码','分辨率'])
    for js in avs:
        av_id=js['id']
        av_codecs=js['codecs']
        av_type=js['mime_type']
        hw=str(js['width'])+'x'+str(js['height'])
        if hw=='0x0':
            hw=None
        else:
            pass
        table.add_row([av_id,av_type,av_codecs,hw])
    print(table)
    if author!=None:
        ta=author+'-'+title.replace(' ', '_')
    else:
        ta=title.replace(' ', '_')
    av = input('是否要下载视频/音频（e.3+13/13)：')
    if '+' in av and 2==len(av.split('+')):
        av_list=av.split('+')
        for j in av_list:
            video_download(title.replace(' ', ''), avs[int(j)-1]['baseUrl'], j)
        os.system(f"ffmpeg -i {title.replace(' ', '')}[{av_list[0]}].m4s -i {title.replace(' ', '')}[{av_list[1]}].m4s -vcodec copy -acodec copy {title.replace(' ', '_')}.mp4")
        os.rename(title.replace(' ', '_') + '.mp4', title.replace('_', ' ') + '.mp4')
        os.remove(f"{title.replace(' ', '')}[{av_list[0]}].m4s")
        os.remove(f"{title.replace(' ', '')}[{av_list[1]}].m4s")
        tags(title, 'mp4',author, pic=pic, Comment=desc)
    else:
        download(title.replace(' ', '_'),author,'m4s',avs[int(av)-1]['baseUrl'])
        os.system('ffmpeg -i '+author+'-'+title.replace(' ', '_')+'.m4s -acodec copy '+author+'-'+title.replace(' ', '_')+'.m4a')
        os.rename(author+'-'+title.replace(' ', '_') + '.m4a', author+'-'+title.replace('_', ' ') + '.m4a')
        os.remove(author+'-'+title.replace(' ', '_') + '.m4s')
        tags(title,'m4a',author,pic=pic,Comment=desc)

def video(title,author,bvid,pic,desc):
    cid_url='https://api.bilibili.com/x/player/pagelist?bvid='+bvid
    data=requests.get(cid_url,headers=headers).json()
    cid=data['data'][0]['cid']
    geturl(bvid,cid,title,author=author,pic=pic,desc=desc)

def bangumi(season_id,title):
    bg_url=f'https://api.bilibili.com/pgc/view/web/season?season_id={season_id}'
    eps=requests.get(bg_url,headers=headers).json()['result']['episodes']
    print(title)
    table=PrettyTable(['标题','bv号','cid','会员'])
    for item in eps:
        share_copy=item['share_copy'].replace('《','').replace('》',' ')
        bvid=item['bvid']
        cid=item['cid']
        text=item['badge_info']['text']
        table.add_row([share_copy,bvid,cid,text])
    print(table)
    ep=input('选择下载那个')
    bv=eps[int(ep)-1]['bvid']
    t=eps[int(ep)-1]['share_copy'].replace('《','').replace('》','：')
    cid=eps[int(ep)-1]['cid']
    text=eps[int(ep)-1]['badge_info']['text']
    if text=='会员':
        exit()
    else:
        geturl(bv,cid,t)

def media_ft(ep,atitle,s):
    print(ep,atitle)
    urlv='http://api.bilibili.com/pgc/view/web/season?season_id='+str(ep)
    req=requests.get(urlv,headers=headers).json()['result']['episodes']
    table=PrettyTable(['序号','标题','类型'])
    j=1
    for i in req:
        bvid=i['bvid']
        cid=i['cid']
        badge=i['badge']
        index=i['title']
        title=i['long_title']
        table.add_row([j,title,badge])
        j=j+1
    print(table)
    while True:
        s=input('请输入要下载哪一个：')
        if s=='q':
            exit()
        badge=req[int(s)-1]['badge']
        # print(badge)
        if badge!='会员':
            cid=req[int(s)-1]['cid']
            share_copy=req[int(s)-1]['long_title']
            bvid=req[int(s)-1]['bvid']
            index=req[int(s)-1]['title']
            all_name=atitle+'：'+index+'.'+share_copy.replace('_',' ')+'.mp4'
            print(all_name)
            if os.path.isfile(all_name):
                continue
            urls=f'http://api.bilibili.com/x/player/playurl?bvid={bvid}&cid={cid}&qn=80&fnver=0&fnval=4048&fourk=1'
            av_list=[]
            r=requests.get(urls,headers=headers).json()
            v_play=r['data']['dash']['video'][1]['baseUrl']
            a_play=r['data']['dash']['audio'][0]['baseUrl']
            av_list.append(v_play)
            av_list.append(a_play)
            for j in range(len(av_list)):
                video_download(share_copy.replace(' ',''),av_list[j],str(j))
            os.system(f"ffmpeg -i {share_copy.replace(' ','')}[0].m4s -i {share_copy.replace(' ','')}[1].m4s -vcodec copy -acodec copy {share_copy.replace(' ','_')}.mp4")
            os.rename(share_copy.replace(' ','_')+'.mp4',all_name)
            os.remove(share_copy.replace(' ','')+'[0].m4s')
            os.remove(share_copy.replace(' ','')+'[1].m4s')
        else:
            print('这个是会员视频，暂不能下载')
            exit()

def search():
    keys = input('输入关键字：')
    ty = input('选择类型(1.视频;2.番剧;3.影视;4.音乐):')
    if ty=='4':
      while True:            
        audio()
    else:
        types = {'1': 'video', '2': 'media_bangumi', '3': 'media_ft'}
        search_json = 'https://api.bilibili.com/x/web-interface/search/type?search_type=' + types[ty] + '&keyword=' + keys
        all_items = requests.get(search_json, headers=headers).json()
        data = all_items['data']['result']
        # pprint.pprint(data)
        if ty == '1':
            i_json={'data':[]}
            table = PrettyTable(['序号', 'bv号', '标题', '作者','时间'])
            for i in range(len(data)):
                title = data[i]['title'].replace('<em class="keyword">', '').replace('</em>', '')
                bvid = data[i]['bvid']
                author = data[i]['author']
                pic='https:'+data[i]['pic']
                tag=data[i]['tag'].replace(',',';')
                create_time=timeStamp(data[i]['pubdate'])
                y={'title':title,'bvid':bvid,'author':author,'pic':pic,'tag':tag,'year':create_time}
                i_json['data'].append(y)
                table.add_row([i + 1, bvid, title, author,create_time])
            print(table)
            ind=input('请输入要下载哪一个：')
            if ind=='q':
                exit()
            newi_json=i_json['data'][int(ind)-1]
            video(newi_json['title'],newi_json['author'],newi_json['bvid'],newi_json['pic'],newi_json['tag'])
        elif ty == '2':
            table = PrettyTable(['序号', 'ssid号', '标题'])
            # print(data)
            j=1
            mids_titles={'data':[]}
            for i in data:
                season_id=i['season_id']
                title=i['title'].replace('<em class="keyword">','').replace('</em>','')
                mids_titles['data'].append({'season_id':season_id,'title':title})
                table.add_row([j,season_id,title])
                j=j+1
            print(table)
            ind=input('选择那个节目：')
            if ind=='q':
                exit()
            bangumi(mids_titles['data'][int(ind)-1]['season_id'],mids_titles['data'][int(ind)-1]['title'])
        elif ty == '3':
            table = PrettyTable(['序号', 'ep号', '标题'])
            # eps = data[0]['eps']
            # eps.reverse()
            # print(data)
            dic={'data':[]}
            for i in range(len(data)):
                eid = data[i]['season_id']
                title = data[i]['title'].replace('<em class="keyword">','').replace('</em>','')
                ls={'eid':eid,'title':title}
                dic['data'].append(ls)
                table.add_row([i + 1, eid, title])
            print(table)
            ind=input('请输入要下载那个:')
            if ind=='q':
                exit()
            data=dic['data'][int(ind)-1]
            media_ft(data['eid'],data['title'],ind)

search()