import requests
import re
import os
from downloads import downloads
from prettytable import PrettyTable
from mutagen.mp3 import MP3
from mutagen.flac import FLAC,Picture
from mutagen.mp4 import MP4,MP4Cover
from mutagen.id3 import ID3,TIT2,TPE1,TPE2,TALB,APIC,USLT,TRCK,TYER,COMM
from bs4 import BeautifulSoup

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36',
    'referer': 'https://m.music.migu.cn/'}

headers1={
	'referer': 'https://music.migu.cn/v3/music/player/audio?from=migu',
	'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36'
}

def tags(song_name, artist, album, types, lrc=None, pic=None,year=None,track=None,tracks=None,desc=None):
    if types == 'mp3':
        # m = eyed3.load(artist + '-' + song_name + '.mp3')
        # m.tag.title = song_name
        # m.tag.artist = artist
        # m.tag.album_artist = artist
        # m.tag.album = album
        # if year!=None or track!=None or tracks!=None or desc!=None:
        #     m.tag.year=year
        #     m.tag.track=str(track)
        #     m.tag.comment=desc
        # else:
        #     pass
        # imagedata = requests.get(pic).content
        # m.tag.images.set(3, imagedata, "image/jpeg", song_name)
        # m.tag.lyrics.set(lrc)
        # m.tag.save()
        m=MP3(artist+'-'+song_name+'.'+types,ID3=ID3)
        picure=requests.get(pic).content
        m['TIT2']=TIT2(encoding=3,text=song_name)
        m['TPE1'] = TPE1(encoding=3, text=artist)
        m['TPE2'] =TPE2(encoding=3,text=artist)
        m['TALB'] =TALB(encoding=3,text=album)
        m['APIC'] =APIC(encoding=3,mime='image/jpeg',type=3,desc=song_name,data=picure)
        m['USLT']=USLT(encoding=3,lang='eng',text=lrc)
        if track!=None or year!=None or desc!=None:
            m['TRCK']=TRCK(encoding=3,text=str(track))
            m['TYER']=TYER(encoding=3,text=year)
            m['COMM']=COMM(encoding=3,desc=desc,text=desc)
        else:
            pass
        m.save()
    elif types == 'flac':
        m = FLAC(artist + '-' + song_name + '.' + types)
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
        if year!=None or track!=None or tracks!=None or desc!=None:
            m['year']=year
            m['tracknumber']=str(tracks)
            m['tracktotal']=str(track)
            m['description']=desc
        else:
            pass
        m.save()
    else:
        m = MP4(artist + '-' + song_name + '.' + types)
        m['aART'] = artist
        m['\xa9ART'] = artist
        m['\xa9nam'] = song_name
        m['\xa9alb'] = album
        m['\xa9lyr']=lrc
        if year!=None or track!=None or tracks!=None or desc!=None:
            m['\xa9day']=year
            m['trkn']=[(track,tracks)]
            m['\xa9cmt']=desc
        else:
            pass
        imagedata = requests.get(pic).content
        m['covr']=[MP4Cover(imagedata,imageformat=MP4Cover.FORMAT_JPEG)]
        m.save()

def album_info(mid,album_id):
	urls=f'https://music.migu.cn/v3/music/album/{album_id}?from=migu'
	res=requests.get(urls,headers=headers).text
	# print(res)
	date=re.findall("<div class=\"pub-date\">(.*?)</div>",res)[0].replace('<span>发行时间：</span>','')
	mids=re.findall('data-mid="(.*?)"',res)
	# desc=re.findall('.*?<div class="intro" title="(+d)">.*?',res)[0].replace('\u3000','')
	bs=BeautifulSoup(res,'lxml')
	desc=bs.find('div',class_='intro').get('title').replace('\u3000','')
	new_mids=list(set(mids))
	new_mids.sort(key=mids.index)
	for i in range(len(new_mids)):
	    if mid==new_mids[i]:
	        break
	    else:
	        pass
	i=i+1
	return date,i,len(new_mids),desc

def song_info(mid,quality):
	info_url=f'https://c.musicapp.migu.cn/MIGUM2.0/v1.0/content/resourceinfo.do?copyrightId={mid}&resourceType=2'
	data=requests.get(info_url,headers=headers1).json()['resource'][0]
	# print(data)
	song_name=data['songName']
	singer_name=data['singer'].replace('|',',')
	album_name=data['album']
	album_id=data['albumId']
	song_id=data['songId']
	if album_id!='':
	    date=album_info(song_id,album_id)
	else:
	    date=(None,None,None,None)
	lyric1=data['lrcUrl']
	lyric2=data['trcUrl']
	lyrics=[lyric1,lyric2]
	if lyrics[1]=='':
	    lyric_url=lyrics[0]
	else:
	    lyric_url=lyrics[1]
	lyric=requests.get(lyric_url,headers=headers).text
	img=data['albumImgs'][0]['img']
	urls=[]
	dic=data['rateFormats']
	dic1=data['newRateFormats']
	print(f'{song_name}\t{singer_name}\t{album_name}')
	for j in range(len(dic)):
		if j==3:
		    ios_url = dic[j]['iosUrl']
		    ios_play = ios_url.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
		    android_url = dic[j]['androidUrl']
		    android_play = android_url.replace( 'ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
		    #print(ios_play+'\n'+android_play)
		    urls.append(ios_play)
		    urls.append(android_play)
		else:
		    play_url = dic[j]['url']
		    new_play = play_url.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
		    #print(new_play)
		    urls.append(new_play)
	if len(dic1)==4:
		ios_url1 = dic1[3]['iosUrl']
		ios_play1 = ios_url1.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
		android_url1 = dic1[3]['androidUrl']
		android_play1 = android_url1.replace( 'ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
		#print(ios_play+'\n'+android_play)
		urls.append(ios_play1)
		urls.append(android_play1)
	if 'z3dCode' in data:
	    dic2=data['z3dCode']
	    ios_url2 = dic2['iosUrl']
	    ios_play2 = ios_url2.replace('ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
	    android_url2 = dic2['androidUrl']
	    android_play2 = android_url2.replace( 'ftp://218.200.160.122:21', 'https://freetyst.nf.migu.cn')
	    urls.append(android_play2)
	    urls.append(ios_play2)
	else:
		pass
	# print(urls)
	if quality=='1' or quality=='2' or quality=='3':
	    if os.path.exists(singer_name + '-' + song_name + '.mp3') == True:
	        pass
	    else:
	        downloads(urls[int(quality)-1] , singer_name+'-'+song_name , 'mp3')
	        print("")
	    tags(song_name,singer_name,album_name,'mp3',lrc=lyric,pic=img,year=date[0],track=date[1],tracks=date[2],desc=date[3])
	elif quality=='4' or quality=='6' or quality=='9':
	    if os.path.exists(singer_name + '-' + song_name + '.m4a') == True:
	        pass
	    else:
	        downloads(urls[int(quality)-1], singer_name + '-' + song_name , 'm4a')
	    tags(song_name,singer_name,album_name,'m4a',lrc=lyric,pic=img,year=date[0],track=date[1],tracks=date[2],desc=date[3])
	elif quality=='5' or quality=='7':
	    if os.path.exists(singer_name + '-' + song_name + '.flac') == True:
	        pass
	    else:
	        downloads(urls[int(quality)-1], singer_name + '-' + song_name , 'flac')
	    tags(song_name,singer_name,album_name,'flac',lrc=lyric,pic=img,year=date[0],track=date[1],tracks=date[2],desc=date[3])
	elif ty=='8':
	    if os.path.exists(singer_name + '-' + name + '.wav') == True:
	        pass
	    else:
	        downloads(urls[int(quality)-1], singer_name + '-' + name , 'wav')
	    tags(song_name,singer_name,album_name,'wav',lrc=lyric,pic=img,year=date[0],track=date[1],tracks=date[2],desc=date[3])
	else:
		pass

def songs(data):
	lists=data['musics']
	table=PrettyTable(['序号','歌曲名','歌手','专辑'])
	copyrights=[]
	i=1
	for x in lists:
		song_name=x['songName']
		artist=x['artist']
		album=x['albumName']
		copyright=x['copyrightId']
		table.add_row([i,song_name,artist,album])
		copyrights.append(copyright)
		i=i+1
	print(table)
	while True:
		mid=input('选择下载那个(q为退出):')
		if mid=='q':
			break
		quality=input('1.LQ,2.PQ,3.HQ,4.(m4a)SQ,5.(FLAC)SQ,6.(m4a)ZQ,7.(FLAC)ZQ:')
		song_info(copyrights[int(mid)-1],quality)

def album(data):
	lists=data['albums']
	table=PrettyTable(['序号','歌手','专辑','日期'])
	album_ids=[]
	i=1
	for x in lists:
		singer_name=x['singer'][0]['name']
		album_name=x['title']
		publishDate=x['publishDate']
		aid=x['id']
		album_ids.append(aid)
		table.add_row([i,singer_name,album_name,publishDate])
		i=i+1
	print(table)
	sid=input('选择下载那个(q为退出);s为自定义id:')
	if sid=='q':
		exit()
	elif sid=='s':
		album_ids=input('请输入你想要专辑的id:')
	else:
		album_ids=album_ids[int(sid)-1]
	quality=input('1.LQ,2.PQ,3.HQ,4/5.(m4a/FLAC)SQ,6/7.(m4a/FLAC)ZQ,8/9(wav/m4a)Z3D,quit(退出):')
	url=f'https://app.c.nf.migu.cn/MIGUM2.0/v1.0/content/queryAlbumSong?albumId={album_ids}&pageNo=1'
	all_songs=requests.get(url,headers=headers).json()['songList']
	# print(res)
	print(f'此张专辑共{len(all_songs)}首')
	for x in all_songs:
		aid=x['copyrightId']
		song_info(aid,quality)

def main():
	keys=input('请输入关键字：')
	types=input('请输入类型(1.歌手;2.歌曲;4.专辑):')
	search_url='https://m.music.migu.cn/migu/remoting/scr_search_tag'
	params={
		'keyword':keys,
		'pgc':'1',
		'rows':'10',
		'type':types
	}
	data=requests.get(search_url,params=params,headers=headers).json()
	if types=='2':
		songs(data)
	elif types=='4':
		album(data)

if __name__ == '__main__':
	main()