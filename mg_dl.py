import re
import requests
from mutagen.id3 import *
import json
import wget

key=input('请输入歌名:')
url='https://pd.musicapp.migu.cn/MIGUM2.0/v1.0/content/search_all.do?&ua=Android_migu&version=5.0.1&text='+key+'&pageNo=1&pageSize=10&searchSwitch={"song":1,"album":0,"singer":0,"tagSong":0,"mvSong":0,"songlist":0,"bestShow":1}'
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36', }
text=requests.get(url,headers=headers)
dics=json.loads(text.text)
#print(dics['songResultData']['result'][1]['rateFormats'][3])
a=1
for i in range(10):
    urls = []
    name=dics['songResultData']['result'][i]['name']
    singer_name=dics['songResultData']['result'][i]['singers'][0]['name']
    album_name = dics['songResultData']['result'][i]['albums'][0]['name']
    print(str(a)+'.'+'\t'+singer_name+'\t'+name)
    for j in range(4):
        if j==3:
            ios_url = dics['songResultData']['result'][i]['rateFormats'][j]['iosUrl']
            ios_play = ios_url.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
            android_url = dics['songResultData']['result'][i]['rateFormats'][j]['androidUrl']
            android_play = android_url.replace( 'ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
            #print(ios_play+'\n'+android_play)
            urls.append(ios_play)
            urls.append(android_play)
        else:
            play_url = dics['songResultData']['result'][i]['rateFormats'][j]['url']
            new_play = play_url.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
            #print(new_play)
            urls.append(new_play)
    a=a+1
    #print(urls)
    def lrc():
        txt=dics['songResultData']['result'][i]['lyricUrl']
        wget.download(txt, singer_name + '-' + name + '.lrc')

    print('0.LQ,1.PQ,2.HQ,3.(m4a)SQ,4.(FLAC)SQ')
    ty=input('请输入数字：')
    if ty=='0':
        wget.download(urls[int(ty)],singer_name+'-'+name+'.mp3')
        lrc()
        print('下载完成')
    elif ty=='1':
        wget.download(urls[int(ty)], singer_name + '-' + name + '.mp3')
        lrc()
        print('下载完成')
    elif ty=='2':
        wget.download(urls[int(ty)], singer_name + '-' + name + '.mp3')
        lrc()
        print('下载完成')
    elif ty=='3':
        wget.download(urls[int(ty)], singer_name + '-' + name + '.m4a')
        lrc()
        print('下载完成')
    elif ty=='4':
        wget.download(urls[int(ty)], singer_name + '-' + name + '.flac')
        lrc()
        print('下载完成')
    else:
        continue


'''title='林志炫-凤凰花开的路口.jpg'
with open(title,'wb') as f:
	f.write(text)

def SetMp3Info(path,info):
	songfile=ID3(path)
	songfile['APIC'] = APIC( #封面
		encoding=3,
		mine='image/jpeg',
		type=3,
		desc=u'Cover',
		data=info['picData']
		)
	songfile['TIT2']=TIT2( #标题
		encoding=3,
		text=info['title']
		)
	songfile['TPE1']=TPE1( #艺术家
		encoding=3,
		text=info['artist']
		)
	songfile['TALB']=TALB( #专辑名
		encoding=3,
		text=info['album']
		)
	songfile['SYLT']=SYLT( #歌词
		encoding=3
		text=info['SYLT']
		)
	songfile.save()

if __name__=='__main__':
	with open('林志炫-凤凰花开的路口.jpg','rb') as f:
		pic_data=f.read()
	info={'pic_Data':pic_data,'title':'凤凰花开的路口','artist':'林志炫','album':'绝对收藏'}
	songpath='凤凰花开的路口-林志炫.mp3'
	SetMp3Info(songpath,info)'''
#title=re.findall('.*?"result":\[{.*?"name":"(.*?)".*?"singers":\[{.*?"name":"(.*?)"}\],"albums":\[{.*?"name":"(.*?)".*?}\].*?',text.text)
#print(title)