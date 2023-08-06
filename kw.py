import requests
from tqdm import tqdm
import time
import os
import math
from downloads import downloads
from prettytable import PrettyTable
from kw_dl import *
from mutagen.mp3 import MP3
from mutagen.apev2 import APEv2File,APEValue,BINARY
from mutagen.mp4 import MP4,MP4Cover
from mutagen.flac import FLAC, Picture
import html
import execjs
from mutagen.id3 import ID3,TIT2,TPE2,TPE1,TALB,APIC,USLT,TRCK,TYER,COMM

headers={
	'Cookie': '_ga=GA1.2.1309955747.1655969648; Hm_lvt_cdb524f42f0ce19b169a8071123a4797=1667455285; _gid=GA1.2.108301880.1667455285; kw_token=A19XUWBZN4N; Hm_lpvt_cdb524f42f0ce19b169a8071123a4797=1667456823',
	# 'csrf':'2DM4TGPYT2T',
	'Host': 'www.kuwo.cn',
	'origin': 'https://www.kuwo.cn/',
	'Referer': 'https://www.kuwo.cn/',
	'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
}
headers1={
	'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
}

def down(url,all_name):
	r=requests.get(url,headers=headers1,stream=True)
	pbar=tqdm(total=int(r.headers.get('Content-Length')),unit='B',unit_scale=True,desc=all_name)
	with(open(all_name,'wb')) as f:
	    #f.write(url.content)
	    for chunk in r.iter_content(chunk_size=1024):
	        if chunk:
	            f.write(chunk)
	            f.flush()
	            pbar.update(1024)
	pbar.close()
	f.close()

def tags(song_name,artist,album,formats,pic=None,lrc=None,date=None,desc=None,track=None,tracks=None,all_name=None):
	if formats=='mp3':
		m=MP3(all_name+'.'+formats,ID3=ID3)
		picure=requests.get(pic).content
		m['TIT2']=TIT2(encoding=3,text=song_name)
		m['TPE1'] = TPE1(encoding=3, text=artist)
		m['TPE2'] =TPE2(encoding=3,text=artist)
		m['TALB'] =TALB(encoding=3,text=album)
		m['APIC'] =APIC(encoding=3,mime='image/jpeg',type=3,desc=song_name,data=picure)
		m['USLT']=USLT(encoding=3,lang='eng',text=lrc)
		if date!=None or track!=None or desc!=None:
			m['TRCK']=TRCK(encoding=3,text=str(track))
			m['TYER']=TYER(encoding=3,text=date)
			if desc!=None:
				m['COMM']=COMM(encoding=3,desc=desc,text=desc)
			else:
				pass
		else:
			pass
		'''m['artist']=artist
		m['title']=song_name
		m['albumartist']=artist
		m['album']=album'''
		m.save()
	elif formats=='ape':
		# m=APEv2File(artist+'-'+song_name+'.'+formats)
		# picure=requests.get(pic).content
		# m['Title']=song_name
		# m['AlbumArtist']=artist
		# m['Album']=album
		# m['Artist']=artist
		# m['Lyrics']=lrc
		# #cover_file=song_name+'jpg'
		# m['COVER ART (FRONT)']=APEValue(picure,BINARY)
		# m.save()
		tags=ID3()
		picure = requests.get(pic).content
		tags.add(TIT2(encoding=3, text=song_name))
		tags.add(TPE1(encoding=3, text=artist))
		tags.add(TPE2(encoding=3, text=artist))
		tags.add(TALB(encoding=3, text=album))
		tags.add(APIC(encoding=3, mime='image/jpeg', type=3, desc=song_name, data=picure))
		tags.add(USLT(encoding=3,text=lrc))
		if date!=None or track!=None or desc!=None:
			tags.add(TRCK(encoding=3,text=str(track)))
			tags.add(TYER(encoding=3,text=date))
			if desc==None:
				tags.add(COMM(encoding=3,desc=desc,text=desc))
			else:
				pass
		else:
			pass
		tags.save(all_name + '.'+formats)
	else:
		m = FLAC(all_name + '.' + formats)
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
def album_info(rid,albumid):
	album_url=f'https://www.kuwo.cn/api/www/album/albumInfo?albumId={albumid}&pn=1&rn=100&httpsStatus=1'
	data=requests.get(album_url,headers=headers).json()
	# print(data)
	try:
		desc=data['data']['albuminfo']
		date=data['data']['releaseDate']
		musiclist=data['data']['musicList']
		tracks=len(musiclist)
		for i in range(len(musiclist)):
			aid=musiclist[i]['musicrid'].replace('MUSIC_','')
			if str(rid)==aid:
				break
			else:
			    pass
		i=i+1
	except KeyError:
		i,desc,date,tracks=None,None,None,None
	
	return i,desc,date,tracks

def download(tys,rid,song_name,singer_name,album,pic,lrc,date=None,desc=None,track=None,tracks=None,dir1=None):
	"""
		酷我的下载接口list：
		https://antiserver.kuwo.cn/anti.s?type=convert_url&rid=歌曲id&format=mp3&response=url 128k 
		https://antiserver.kuwo.cn/anti.s?type=convert_url3&br=歌曲id&format=mp3&response=url 128k
		https://www.kuwo.cn/api/v1/www/music/playUrl?mid=歌曲id&type=flac&httpsStatus=1&reqId=80b33650-8a62-11ed-a069-8d99eba73f2a 320k
		https://www.kuwo.cn/api/v1/www/music/playUrl?mid=6686316&type=convert_url3&br=128kmp3 192k
	"""
	if dir1!=None:
		if os.path.isdir(dir1)==True:
			pass
		else:
			os.mkdir(dir1)
		all_name=f'{dir1}/{singer_name}-{song_name}'
	else:
		all_name=f'{singer_name}-{song_name}'
	if tys=='1' or tys=='2' or tys=='3' or tys=='4' or tys=='5':
		brs={'1':'128kmp3','2':'192kmp3','3':'224kmp3','4':'256kmp3','5':'320kmp3'}
		# music_info_url=f'https://antiserver.kuwo.cn/anti.s?type=convert_url&format=mp3&response=url&rid={rid}&br={brs[tys]}'
		# music_info_url=f'https://antiserver.kuwo.cn/anti.s?type=convert_url3&format=mp3&response=url&rid={rid}&br={brs[tys]}'
		# music_info_url=f'https://www.kuwo.cn/api/v1/www/music/playUrl?mid={rid}&type=convert_url3&br={brs[tys]}'		
		# play_url=requests.get(music_info_url,headers=headers1).json()
		# print(play_url)
		# play_url=play_url['url']
		# music_json=requests.get(music_info_url,headers=headers).json()
		# play_url=play_url['data']['url']
		# play_info=KuWo1(str(rid))
		if tys=='1':
			play_info=KuWo7(str(rid))
		elif tys=='5':
			play_info=KuWo6(str(rid))
		play_url=play_info['url']
		play_formats=play_info['formats']
		if os.path.exists(all_name+'.'+play_formats)==True:
			pass
		else:
			downloads(play_url,all_name,play_formats)
		tags(song_name,singer_name,album,play_formats,pic=pic,lrc=lrc,date=date,desc=desc,track=track,all_name=all_name)
	elif tys=='6':
		ape_info=KuWo('1000kape',str(rid))
		ape=ape_info['url']
		play_formats=ape_info['formats']
		if ape=='':
			pass
		else:
			downloads(ape,all_name,play_formats)
			tags(song_name, singer_name, album,play_formats, pic=pic,lrc=lrc,date=date,desc=desc,track=track,all_name=all_name)
	elif tys=='7':
		# flac_info=KuWo('2000kflac',str(rid))
		flac_info=KuWo5(str(rid))
		flac=flac_info['url']
		play_formats=flac_info['formats']
		if flac=='':
			pass
		else:
			downloads(flac,all_name,play_formats)
			tags(song_name, singer_name, album,play_formats, pic=pic,lrc=lrc,date=date,desc=desc,track=track,tracks=tracks,all_name=all_name)
	elif tys=='quit':
		exit()
	else:
		pass

def songs(url):
	response=requests.get(url=url,headers=headers)
	json_data=response.json()
	data_list=json_data['data']['list']
	# print(data_list)
	for data in data_list:
		song_name=html.unescape(data['name'])
		singer_name=html.unescape(data['artist'])
		album=html.unescape(data['album'])
		albumid=data['albumid']
		rid=data['rid']
		pic=data['pic'].replace('120','1000')
		if '-' in song_name:
			song_name=song_name.split('-')[0]
		else:
			pass
		lrc_url='https://m.kuwo.cn/newh5/singles/songinfoandlrc?musicId='+str(rid).replace('MUSIC_','')
		lrc_json=requests.get(lrc_url,headers=headers).json()
		if 'None' in str(lrc_json['data']['lrclist']):
			lrc='[00:00.00]纯音乐，请欣赏'
		else:
			lrc=''
			for item in lrc_json['data']['lrclist']:
				text=item['lineLyric']
				times=item['time']
				mc=int(float(str(math.modf(float(times))[0])[0:4])*1000)
				t=time.strftime('%M:%S',time.gmtime(float(times)))
				lrc+='['+str(t)+'.'+str(mc)[0:2]+']'+text+'\n'
		print(rid)
		if albumid!='0':
			info=album_info(rid,albumid)
		else:
			info=(None,None,None,None)
		#print(lrc)
		print(singer_name+'\t'+song_name+'\t'+album)
		#f'http://www.kuwo.cn/api/v1/www/music/playUrl?mid={rid}&type=convert_url3&br=320kmp3'
		tys=input('请输入要下载的音质(1.128k;2.192k;3.224k;4.256k;5.320k;6.ape;7.flac;quit为退)：')
		download(tys,rid,song_name,singer_name,album,pic,lrc,date=info[2],desc=info[1],track=info[0],tracks=info[3])

def album(url):
	json=requests.get(url,headers=headers).json()
	albumlist=json['data']['albumList']
	table=PrettyTable(['序号','歌手','专辑','时间'])
	albumids=[]
	for x in range(len(albumlist)):
		artist=albumlist[x]['artist'].replace('&nbsp;',' ')
		date=albumlist[x]['releaseDate']
		album=albumlist[x]['album'].replace('&nbsp;',' ')
		albumid=albumlist[x]['albumid']
		x=x+1
		table.add_row([x,artist,album,date])
		albumids.append(albumid)
	print(table)
	key=input('选择要下载哪张专辑：')
	tys=input('请输入要下载的音质(1.128k;2.192k;3.224k;4.256k;5.320k;6.ape;7.flac;quit为退)：')
	album_url=f'https://www.kuwo.cn/api/www/album/albumInfo?albumId={albumids[int(key)-1]}&pn=1&rn=100&httpsStatus=1'
	data=requests.get(album_url,headers=headers).json()
	desc=data['data']['albuminfo']
	date=data['data']['releaseDate']
	pic=data['data']['pic'].replace('300','1000')
	musiclist=data['data']['musicList']
	tracks=len(musiclist)
	# print(data)
	for data in range(len(musiclist)):
		song_name=musiclist[data]['name'].replace('&nbsp;',' ').replace("&apos;","'")
		singer_name=musiclist[data]['artist'].replace('&nbsp;',' ').replace("&apos;","'")
		album=musiclist[data]['album'].replace('&nbsp;',' ').replace("&apos;","'")
		rid=musiclist[data]['musicrid'].replace('MUSIC_','')
		lrc_url='https://m.kuwo.cn/newh5/singles/songinfoandlrc?musicId='+str(rid).replace('MUSIC_','')
		lrc_json=requests.get(lrc_url,headers=headers1).json()
		if 'None' in str(lrc_json['data']['lrclist']):
			lrc='[00:00.00]纯音乐，请欣赏'
		else:
			lrc=''
			for item in lrc_json['data']['lrclist']:
				text=item['lineLyric']
				times=item['time']
				mc=int(float(str(math.modf(float(times))[0])[0:4])*1000)
				t=time.strftime('%M:%S',time.gmtime(float(times)))
				lrc+='['+str(t)+'.'+str(mc)[0:2]+']'+text+'\n'
		print(rid)
		print(singer_name+'\t'+song_name+'\t'+album)
		#f'http://www.kuwo.cn/api/v1/www/music/playUrl?mid={rid}&type=convert_url3&br=320kmp3'
		download(tys,rid,song_name,singer_name,album,pic,lrc,date=date,desc=desc,track=data+1,tracks=tracks)

def playlist(url):
	json=requests.get(url,headers=headers).json()
	# print(json)
	albumlist=json['data']['list']
	table=PrettyTable(['序号','用户','歌单名','播放量'])
	playlistids=[]
	for x in range(len(albumlist)):
		uname=albumlist[x]['uname'].replace('&nbsp;',' ')
		listencnt=albumlist[x]['listencnt']
		name=albumlist[x]['name'].replace('&nbsp;',' ')
		playlistid=albumlist[x]['id']
		x=x+1
		table.add_row([x,uname,name,listencnt])
		playlistids.append(playlistid)
	print(table)
	key=input('选择要下载哪张专辑：')
	tys=input('请输入要下载的音质(1.128k;2.192k;3.224k;4.256k;5.320k;6.ape;7.flac;quit为退)：')
	playlist_url=f'https://kuwo.cn/api/www/playlist/playListInfo?pid={playlistids[int(key)-1]}&pn=1&rn=30&httpsStatus=1'
	data=requests.get(playlist_url,headers=headers).json()['data']
	musiclist=data['musicList']
	playlist_name=data['name']
	print(f'{playlist_name}共{len(musiclist)}首')
	for s in musiclist:
		name=s['name']
		artist=s['artist']
		album=s['album']
		rid=s['rid']
		releaseDate=s['releaseDate']
		track=s['track']
		albumid=s['albumid']
		albumpic=s['albumpic'].replace('500','900')
		lrc_url='https://m.kuwo.cn/newh5/singles/songinfoandlrc?musicId='+str(rid).replace('MUSIC_','')
		lrc_json=requests.get(lrc_url,headers=headers1).json()
		if 'None' in str(lrc_json['data']['lrclist']):
			lrc='[00:00.00]纯音乐，请欣赏'
		else:
			lrc=''
			for item in lrc_json['data']['lrclist']:
				text=item['lineLyric']
				times=item['time']
				mc=int(float(str(math.modf(float(times))[0])[0:4])*1000)
				t=time.strftime('%M:%S',time.gmtime(float(times)))
				lrc+='['+str(t)+'.'+str(mc)[0:2]+']'+text+'\n'
		info=album_info(rid,albumid)
		download(tys,rid,name,artist,album,albumpic,lrc,date=releaseDate,desc=info[1],track=track,tracks=info[3],dir1=playlist_name)

def mv(url):
	mv_info=requests.get(url,headers=headers).json()
	# print(mv_info)
	mvlist=mv_info['data']['mvlist']
	table=PrettyTable(['序号','名称','艺术家'])
	mvs=[]
	for x in range(len(mvlist)):
		name=mv_info['data']['mvlist'][x]['name']
		artist=mv_info['data']['mvlist'][x]['artist']
		mid=mv_info['data']['mvlist'][x]['id']
		mvs.append(mid)
		x=x+1
		table.add_row([x,name,artist])
	print(table)
	ind=input('你要下载哪一个：')
	mvurl=f'https://m.kuwo.cn/newh5app/api/mobile/v1/video/info/{mvs[int(ind)-1]}?source=7'
	mv_data=requests.get(mvurl,headers=headers1).json()
	play_url=mv_data['data']['url']
	mvname=mv_data['data']['name']
	downloads(play_url,mvname,'mp4')

		
keys=input('选择类型(1.单曲;2.专辑;3.歌单;4.mv)：')
key=input('请输入歌名：')
music_list={'1':'Music','2':'Album','3':'PlayList','4':'Mv'}
url=f'http://www.kuwo.cn/api/www/search/search{music_list[keys]}BykeyWord?key={key}&pn=1&rn=30&httpsStatus=1'
# response = requests.get(f'http://kuwo.cn/search/list?key={key}', headers=headers)
# token = response.cookies.get('kw_token')
# headers['csrf'] = token
# headers['Cookie']=f'_ga=GA1.2.1309955747.1655969648; Hm_lvt_cdb524f42f0ce19b169a8071123a4797=1687593793; Hm_lpvt_cdb524f42f0ce19b169a8071123a4797=1687593793; _gid=GA1.2.1128930948.1687593794; _ga_ETPBRPM9ML=GS1.2.1687593795.1.1.1687593814.41.0.0; kw_token={token}'
js=open('secret.js','r',encoding='utf-8').read()
ctx=execjs.compile(js)
secret=ctx.call('secret')
headers['Cookie']=secret[1]
headers['Secret']=secret[0]
if keys=='1':
	songs(url)
elif keys=='2':
	album(url)	
elif keys=='3':
	playlist(url)
elif keys=='4':
	mv(url)

js.Close()