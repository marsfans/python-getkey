import requests
import time
from tqdm import tqdm
from mutagen.id3 import TIT2, TPE1, TPE2, TALB, ID3, APIC, TYER
from mutagen.mp3 import MP3
from RSS_data import rss_data, show_All,add_show
import re
from prettytable import PrettyTable
from downloads import downloads

def tags(title, album, pic=None, time=None, imagetype=None):
    if imagetype == 'jpg':
        types = 'image/jpeg'
    else:
        types = 'image/png'
    m = MP3(title + '.mp3', ID3=ID3)
    picure = requests.get(pic).content
    m['TIT2'] = TIT2(encoding=3, text=title)
    # m['TPE1'] = TPE1(encoding=3, text=artist)
    # m['TPE2'] = TPE2(encoding=3, text=artist)
    m['TALB'] = TALB(encoding=3, text=album)
    m['APIC'] = APIC(encoding=3, mime=types, type=3, desc=title, data=picure)
    m['TYER']=TYER(encoding=3,text=time)
    m.save()


def datetimes(t):
    mons = {"Jan": "01", "Feb": "02", "Mar": "03", "Apr": "04", "May": "05", "Jun": "06", "Jul": "07", "Aug": "08",
            "Sep": "09", "Oct": "10", "Nov": "11", "Dec": "12"}
    day = t[5:7]
    mon = t[8:11]
    year = t[12:16]
    times1 = t[17:26]
    month = mons[mon]
    return year + '-' + month + '-' + day + ' ' + times1


print(show_All())
keys = input('输入要下载的节目(1.添加电台)：')
if keys=='1':
    add_show()
    exit()
else:
    pass
url = rss_data(keys)
indexs = requests.get(url)
indexs.encoding='utf-8'
index=indexs.text
#print(index)
title = re.findall('.*?<title>(.*?)</title>.*?', index)[2:]
urls = re.findall('.*?<enclosure url="(.*?)".*?', index)
times = re.findall('<itunes:duration>(.*?)</itunes:duration>', index)
image = re.findall('.*?<itunes:image href="(.*?)".*?', index)[0]
pub = re.findall('<pubDate>(.*?)</pubDate>', index)
album_title = re.findall('.*?<title>(.*?)</title>.*?', index)[0].replace('<![CDATA[ ', '').replace(' ]]>', '')
#print(image)
if 'jpg' in image:
    imagetype = 'jpg'
else:
    imagetype = 'png'
#print(imagetype)
table = PrettyTable(['序号', '标题', '时长', '时间'])
ts = []
for i in range(len(title)):
    t = datetimes(pub[i])
    table.add_row([i + 1, title[i].replace('<![CDATA[ ', '').replace(' ]]>', '').replace('#',''), times[i], t])
    ts.append(t)
print(table)
nubmer = input('输入要下载那个(q为退)：')
if nubmer == 'q':
    exit()
else:
    new_url = urls[int(nubmer) - 1]
    new_title = title[int(nubmer) - 1].replace('<![CDATA[', '').replace(' ]]>', '').replace('#','')
    downloads(new_url,new_title)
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
    tags(new_title, album_title, image, ts[int(nubmer) - 1], imagetype)
