import requests
import execjs
import time,datetime
from mutagen.mp4 import MP4, MP4Cover
from prettytable import PrettyTable
from tqdm import tqdm
import os
from mutagen.id3 import ID3, APIC, TPE2, TALB, TYER, TIT2, TPE1, USLT, TRCK,WCOP
from mutagen.flac import FLAC,Picture
from cloudmusic import sessions

def download(url, name,at):
    try:
        # api = sessions.api.Api()
        # url2 = api.get_song_url(dict(ID=[id1], level=br))['data'][0]['url']
        # if 'flac' in url:
        #     formats='flac'
        # elif 'm4a' in url :
        #     formats='m4a'
        # else:
        #     formats='mp3'
        r=requests.get(url,headers=headers,stream=True)
        pbar=tqdm(total=int(r.headers.get('Content-Length')),unit='B',unit_scale=True,desc=name+'.'+at)
        with open(name+'.'+at,'wb') as f:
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

def tags(title, artist, formats, album=None,pic=None, lrc=None, year=None, track=None, commot=None,company=None,album_dir=None,tracks=None):
    if album_dir!=None:    
        if os.path.isdir(album)==True:
            all_name=album+'/'+artist+'-'+title + '.' + formats
    else:
        all_name=artist+'-'+title + '.' + formats
    if formats == 'mp3':
        tags = ID3()
        tags.add(TIT2(encoding=3, text=title))
        tags.add(TPE1(encoding=3, text=artist))
        tags.add(TPE2(encoding=3, text=artist))
        if album != None:
            tags.add(TALB(encoding=3, text=album))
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
            m['\xa9alb'] = album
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
        m['album'] = album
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

def get_lyrics(mids):
    url='https://music.163.com/weapi/song/lyric?csrf_token='
    ctx=execjs.compile(js)
    result=ctx.call('lyric',mids)
    data={
        'params': result['encText'],
        'encSecKey': result['encSecKey']
    }
    data=requests.post(url,data=data,headers=headers).json()
    return data

def album_info(mids):
    url=f'https://music.163.com/weapi/v1/album/{mids}?csrf_token='
    ctx=execjs.compile(js)
    result=ctx.call('album_info',mids)
    data={
        'params': result['encText'],
        'encSecKey': result['encSecKey']
    }
    album_json=requests.post(url,data=data,headers=headers).json()
    desc=album_json['album']['description']
    publishTime=album_json['album']['publishTime']
    date=time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(int(str(publishTime)[:10])))
    company=album_json['album']['company']
    songs=album_json['songs']
    return desc,date,company,len(songs)

url1='https://music.163.com/weapi/cloudsearch/get/web?csrf_token=1e171e138996b5f927495b5c102d853e'
js=open('wyy_js.js','r',encoding='utf-8').read()
ctx=execjs.compile(js)
result=ctx.call('main',input('请输入歌曲名:'))
#print(result['encText']+'\n'+result['encSecKey'])
data={
    'params': result['encText'],
    'encSecKey': result['encSecKey']
}
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/99.0.4844.51 Safari/537.36',
    'cookie': '_ntes_nuid=5713b6de0989592f2d56990aef783360; NMTID=00OytnSiChF6ImaVk3PmFdSP1GA1ogAAAF3WtcAog; WM_TID=HoamZ%2FmuaTlBVQAQUUN%2Ff3LJtm8CYYG4; WEVNSM=1.0.0; WNMCID=clzmot.1624262625953.01.0; ntes_kaola_ad=1; vinfo_n_f_l_n3=b7f8ea2144a550d7.1.0.1657179601847.0.1657179608514; __snaker__id=EFJrM25X4MOJa3h0; YD00000558929251%3AWM_NI=pH%2FRs3scubSyyqGjOVP%2B75cyLZpcCrX1hAIbefeTiBL9oVAH3R9Ogs4cWixTLAduCdPJA9gko%2BF0z6wcvIe%2BnfXrD0y6AJxuAEwOu0tHI1bGVktDM4%2BSrIS2CbXviwfAYUI%3D; YD00000558929251%3AWM_NIKE=9ca17ae2e6ffcda170e2e6eeaae566a59783a6b85dafb08fa7d54e869e9f87d446fcb7c092b233a68da0d5c22af0fea7c3b92ab498e1b3f239b1bdbb83d273bbaf898bce5e94f5f9d6e2739086c084c27a9cefa8a2cc6aa7baabb5ec4a90e7a1b7c444f18ef7b0e679f8bd998afb60909fac96c27094968fdae661adf58ad1f93eb5bdbaaae821aeba9893c73cbbea8fabfb7f839bb9b0f83cb89887d2e14d96b5bca5d040e98dbeaad23a81be9897ec7da69f97b6cc37e2a3; YD00000558929251%3AWM_TID=s4TtOka6aqlEFUAFAFLEY9y5%2Bz4aSasT; MUSIC_U=a4bd053dc4b6d23adc225a299b606433d923009ef0845b56fd76bcff6b10011d993166e004087dd38a793fc54e192fd28078aa33c447794c743a9169a5b3c2e71e8c7b6378397e7ca0d2166338885bd7; __csrf=f053ad9a288107adc445cfe17b991b80; _ntes_nnid=5713b6de0989592f2d56990aef783360,1680946925868; JSESSIONID-WYYY=txyXSA3Q9NrQFkM8ZOgWQQkRuI2oV5E8COaFC2H%5C8xmlszChmwc%2F8E4mXtsFX5WjH0rAUT6QrAVFOw1mBzjvcbydCgMVbbI3iZ6frj3FHANMnxHMO4koZi%2Bn7wtHJIBqQ3jnZsVBTyf4j2zOodiE4%2BsBU7iVysXhgRFNRMwZahBHEkO6%3A1680948726728; _iuqxldmzr_=33; WM_NI=t%2FpMmKyaBxZN0qP%2BBnRbrvD8jYAi5oVV7s%2FB932uw01tdFko4BCO0%2B3oyReSZYHBlKA25Ra21tZ5Pq3m66IMBqBNpDEUYshfexQbunmyvaxYY0qfx6aWs9%2BJvByyIxufTzc%3D; WM_NIKE=9ca17ae2e6ffcda170e2e6eeb5aa48b59cf89be94faab08fb7c84b838f9eacd56eabb49ab9f16de99cf89bb32af0fea7c3b92ab8f1c0aef041bbbf8e99d946f4afa0ccc16692bebe97c734aa878f8ab865968af994ae4afbedfe96f63cf3acaca7ea65f89e8db0b321f1b1b7b3e8599a8788a3ef4183eefbb3e43af3ac96d6d37bf1b3fad7cc4782af8eaff350878b9794eb6ea7a89f83f866afa7ba82fb539bf0bf87fb3ea389bddaaa42b69eb79acc74b7ba9c9be237e2a3'
}
songs=requests.post(url1,data=data,headers=headers).json()['result']['songs']
for song in songs:
    # print(song)
    album_name=song['al']['name']
    singer_name=song['ar'][0]['name']
    song_name=song['name']
    song_id=song['id']
    album_id=song['al']['id']
    picurl=song['al']['picUrl']
    track=song['no']
    print(singer_name+'\t'+song_name+'\t'+album_name)
    album=album_info(album_id)
    # print(album_info)
    types = input("请输入品质(q为退出):")
    if types=='q':
        exit()
    elif types!='':
        quality = {"1": "standard", "2": "higher", "3": "exhigh", "4": "lossless"}
        at={'1':'mp3','2':'mp3','3':'mp3','4':'flac'} 
        url='https://music.163.com/weapi/song/enhance/player/url/v1?csrf_token=1e171e138996b5f927495b5c102d853e'
        # js=open('wyy_js.js','r',encoding='utf-8').read()
        ctx=execjs.compile(js)
        result=ctx.call('song',song_id,quality[types],at[types])
        # print(result['encText']+'\n'+result['encSecKey'])
        data={
            'params': result['encText'],
            'encSecKey': result['encSecKey']
        }
        # headers={
        #     'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
        #     'cookie': '_iuqxldmzr_=32; _ntes_nnid=e69166398794f8c2be62ef4c7886f502,1632882160657; _ntes_nuid=e69166398794f8c2be62ef4c7886f502; NMTID=00O5U4d9punEEMGMEulii9mgB5UGewAAAF8L1x1EA; WEVNSM=1.0.0; WNMCID=sjxtdf.1632882164899.01.0; WM_TID=vQJMD%2FNlM49BAQEERQMq5Vj%2BMvCVvwza; vinfo_n_f_l_n3=0f3ac9213e775518.1.0.1638438181959.0.1638438285874; __csrf=1e171e138996b5f927495b5c102d853e; MUSIC_U=a4bd053dc4b6d23adc225a299b606433200bcd2947bdd3d76cdf3271bda433b1993166e004087dd3d78b6050a17a35e705925a4e6992f61dfe3f0151024f9e31; ntes_kaola_ad=1; JSESSIONID-WYYY=Oo02kAw%5Cm1YZnPU0zQMb6aP6aerswNHolCMjDmBblAscBhG5WCp8jDrzKdXQX%2FH70sx%2FBn2%5C8SKIyzpOYweu5zOec3TqvVy8I%2FPqQRbW87psYmP%5CjnZh2%2FyKR66xTjOR5FVA4Mqd3SaUQ%5CiZrPTQJ%5CCMTPNUgivIDCJBeqiGeCjgHqqo%3A1640998777693; WM_NI=oPbg%2BG7epeyYiLR9660XHtKV6qWNnDRfbwDDueXEKXqBymV6JsEOXtajp3Evg3R2ucvmj6c9vpVz9kaj%2BkrVnMPMYQSow9M7bkMyLCgS8u0olHNhgjTinHqBEU6%2B0pGGRTM%3D; WM_NIKE=9ca17ae2e6ffcda170e2e6eea8ec48a7bcfcb0f2649aeb8ba6d55b838f8a84f425839681b3d039b5bef8a8d22af0fea7c3b92aad90ae88aa4df5bbc086fc53ab949edab53ef4888895ca5ef6af99afed5092baae98c750b7bb98a6ca54b39eb78ed53e8aad8bb0db80a3b6c0d4c87ea5ed9ed3f869b6b3a6d7e233b6b09a9bbc61a3b6e58cf15eae93a0aedc5b91b1b9dad03da2b5839acf49a58df896b365b0988289e66298b7a2a9f44a878bfaccb37c85999eb5d037e2a3; playerid=34659370'
        # }
        data=requests.post(url,data=data,headers=headers).json()
        play_url=data['data'][0]['url']
        types=data['data'][0]['type']
        lyric=get_lyrics(song_id)['lrc']['lyric']
        if play_url==None:
            print('这是付费歌曲或无版权')
            continue
        else:
            if os.path.exists(f'{singer_name}-{song_name}.{types}')!=True:
                download(play_url,f'{singer_name}-{song_name}',types)
                tags(song_name,singer_name,types,album=album_name,pic=picurl,lrc=lyric,commot=album[0],year=album[1],company=album[2],tracks=album[3],track=track)
    else:
        continue
js.Close()