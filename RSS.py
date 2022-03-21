import requests
import time,os
from tqdm import tqdm
from mutagen.id3 import TIT2, TPE1, TPE2, TALB, ID3, APIC, TYER,COMM
from mutagen.mp3 import MP3
from mutagen.aac import AAC
from mutagen.mp4 import MP4, MP4Cover
from RSS_data import rss_data, show_All,add_show
import re
from prettytable import PrettyTable
from bs4 import BeautifulSoup
from downloads import downloads

def tags(title, artist, album, pic=None, time=None, imagetype=None,au_type=None,comment=None):
    imty_json={'png':'image/png','jpg':'image/jpeg'}
    im_ty=imty_json[imagetype]
    if au_type=='mp3' or au_type=='aac':
        tags=ID3()
        picure = requests.get(pic).content
        tags.add(TIT2(encoding=3, text=title))
        # m['TPE1'] = TPE1(encoding=3, text=artist)
        # m['TPE2'] = TPE2(encoding=3, text=artist)
        tags.add(TPE1(encoding=3,text=artist))
        tags.add(TPE2(encoding=3,text=artist))
        tags.add(COMM(encoding=3,desc=comment,text=comment))
        tags.add(TALB(encoding=3, text=album))
        tags.add(APIC(encoding=3, mime=im_ty, type=3, desc=title, data=picure))
        tags.add(TYER(encoding=3,text=time))
        tags.save(title + '.'+au_type)
    elif au_type=='m4a':
        m=MP4(title+'.'+au_type)
        m['\xa9nam']=title
        m['\xa9ART']=artist
        m['aART']=artist
        m['\xa9alb']=album
        m['\xa9com']=comment
        m['\xa9day']=time
        imgagedata=requests.get(pic).content
        cover_dic={'png':MP4Cover.FORMAT_PNG,'jpg':MP4Cover.FORMAT_JPEG}
        cover=cover_dic[imagetype]
        m['covr']=[MP4Cover(imgagedata,imageformat=cover)]
        m.save()
    else:
        pass

def datetimes(t):
    mons = {"Jan": "01", "Feb": "02", "Mar": "03", "Apr": "04", "May": "05", "Jun": "06", "Jul": "07", "Aug": "08",
            "Sep": "09", "Oct": "10", "Nov": "11", "Dec": "12"}
    time_list=t.split(' ')
    # day = t[5:7]
    # mon = t[8:11]
    # year = t[12:16]
    # times1 = t[17:26]
    month = mons[time_list[2]]
    return time_list[3] + '-' + month + '-' + time_list[1] + ' ' + time_list[4]


print(show_All())
keys = input('输入要下载的节目(1.添加电台)：')
if keys=='1':
    add_show()
    exit()
else:
    pass
try:
    url = rss_data(keys)
except UnboundLocalError:
    print('没有找到，请添加！')
    exit()
indexs = requests.get(url)
if indexs.status_code==404:
    print('这个链接现在有问题')
    exit()
indexs.encoding='utf-8'
index=indexs.text
bs=BeautifulSoup(index,'lxml')
#print(index)
title = re.findall('.*?<title>(.*?)</title>.*?', index)[2:]
author=bs.find('itunes:author').text.replace('<![CDATA[ ','').replace(' ]]>','')
desc=bs.find('itunes:summary').text.replace('<![CDATA[','').replace(']]>','')
print(desc)
#urls = re.findall('.*?<enclosure url="(.*?)".*?', index)
#lengths=re.findall('.*?length="(.*?)".*?',index)
enclosure=bs.find_all('enclosure')
times = re.findall('<itunes:duration>(.*?)</itunes:duration>', index)
image = re.findall('.*?<itunes:image href="(.*?)".*?', index)[0]
pub = re.findall('<pubDate>(.*?)</pubDate>', index)
album_title = re.findall('.*?<title>(.*?)</title>.*?', index)[0].replace('<![CDATA[ ', '').replace(' ]]>', '')
if 'jpg' in image:
    imagetype = 'jpg'
else:
    imagetype = 'png'
#print(imagetype)
table = PrettyTable(['序号', '标题', '时长', '时间','格式'])
ts = []
for i in range(len(title)):
    t = datetimes(pub[i])
    table.add_row([i + 1, title[i].replace('<![CDATA[ ', '').replace(' ]]>', '').replace('#',''), times[i], t,enclosure[i].get('type')])
    ts.append(t)
print(table)
nubmer = input('输入要下载那个(q为退)：')
if nubmer == 'q':
    exit()
else:
    dic={'audio/x-m4a':'m4a','audio/mpeg':'mp3','audio/aac':'aac'}
    new_url = enclosure[int(nubmer) - 1].get('url')
    ty = enclosure[int(nubmer) - 1].get('type')
    ta=dic[ty]
    new_title = title[int(nubmer) - 1].replace('<![CDATA[', '').replace(']]>', '').replace('#','')
    if os.path.exists(new_title+'.'+ta)==False:
        downloads(new_url,new_title.replace(':',''),ta)
        tags(new_title.replace(':',''), author, album_title, pic=image, time=ts[int(nubmer) - 1], imagetype=imagetype,au_type=ta,comment=desc)
    else:
        pass
    '''new_url = requests.get(url,stream=True)
    print(new_url.url)
    pbar=tqdm(total=int(new_url.headers['content-length']),unit='B',unit_scale=True,desc=new_title+'.mp3')
    with(open(new_title+'.mp3','ab')) as f:
        #f.write(new_url.content)
        for chunk in new_url.iter_content(chunk_size=1024):
            if chunk:
                f.write(chunk)
                f.flush()
                pbar.update(1024)
    pbar.close()
    f.close()'''
    #wget.download(new_url.url, new_title + '.mp3')
    
