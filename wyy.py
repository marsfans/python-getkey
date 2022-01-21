import requests
import wget
import re
import os
from mutagen.flac import FLAC, Picture
from mutagen.mp4 import MP4, MP4Cover
import cloudmusic
from mutagen.easyid3 import EasyID3
from mutagen.id3 import *
from mutagen.mp3 import MP3

music_api='https://music.163.com/song/media/outer/url?id='
headers={
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36'}
def tags(artist,song_name,album,lrc,pic,qulitay):
	if qulitay=='flac':
		m=FLAC(os.getcwd()+"\\cloudmusic\\"+artist+'-'+song_name+'.'+qulitay)
		m['artist']=artist
		#m['track']=track
		m['title']=song_name
		m['albumartist']=artist
		m['album']=album
		m['lyrics']=lrc
		image = Picture()
		image.type = 3
		image.mime = 'image/jpeg'
		image.desc = song_name
		image.data=requests.get(pic).content
		m.add_picture(image)
		m.save()
	else:
		m = MP4(os.getcwd() + "\\cloudmusic\\" + artist + '-' + song_name + '.' + qulitay)
		m['aART']=artist
		m['\xa9ART']=artist
		m['\xa9nam']=song_name
		m['\xa9alb']=album
		m['\xa9lyr']=lrc
		imgagedata=requests.get(pic).content
		m['covr']=[MP4Cover(imgagedata,imageformat=MP4Cover.FORMAT_JPEG)]
		m.save()

def downloads(music):
	try:
		if music.getLyrics()[1]=='':
			lyric=music.getLyrics()[0]
		else:
			lyric=music.getLyrics()[1]
	except KeyError:
		lyric=music.getLyrics()[0]
	ind=input('输入要下载的品质(1.128k;2.192k;3.320k;4.无损;quit为退):')
	if os.path.exists(os.getcwd()+'\\cloudmusic\\'+music.name+' - '+music.artist[0]+'.m4a')==False or os.path.exists(os.getcwd()+"\\cloudmusic\\"+music.artist[0]+'-'+music.name+'.flac')==False:
		if ind=='1':
			music.download(level='standard')
		elif ind =='2':
			music.download(level='higher')
		elif ind =='3':
			music.download(level='exhigh')
		elif ind=='4':
			music.download(level='lossless')
		elif ind=='quit':
			exit()
		else:
			pass
	else:
		pass
	if os.path.exists(os.getcwd()+'\\cloudmusic\\'+music.name+' - '+music.artist[0]+'.m4a')==True:
		os.rename(os.getcwd()+'\\cloudmusic\\'+music.name+' - '+music.artist[0]+'.m4a',os.getcwd()+"\\cloudmusic\\"+music.artist[0]+'-'+music.name+'.m4a')
		tags(music.artist[0],music.name,music.album,lyric,music.picUrl+'?param=1000y1000','m4a')
	elif os.path.exists(os.getcwd()+'\\cloudmusic\\'+music.name+' - '+music.artist[0]+'.flac')==True:
		os.rename(os.getcwd()+'\\cloudmusic\\'+music.name+' - '+music.artist[0]+'.flac',os.getcwd()+"\\cloudmusic\\"+music.artist[0]+'-'+music.name+'.flac')
		tags(music.artist[0], music.name, music.album, lyric, music.picUrl+'?param=1000y1000',  'flac')
	else:
		print('这首歌曲没有下载')
		pass

def search():
	keyword=input('选择输入的类型(1.歌曲,2.专辑,3.歌单)：')
	keys=input('输入要输入的内容:')
	if keyword=='1':
		song_id=cloudmusic.search(keys,10)
		for item in song_id:
			songs(item.id)
	elif keyword=='2':
		pass
	else:
		pass

def songs(ids):
	music=cloudmusic.getMusic(ids)
	print(music.artist[0]+'\t'+music.name+'\t'+music.album)
	downloads(music)
def album(ids):
	musiclist=cloudmusic.getAlbum(ids)
	for music in musiclist:
		print(music.id)
		print(music.artist[0]+'\t'+music.name)
		if str(music.url) == 'None':
			print('这个是付费歌曲')
		else:
			res_url=requests.get(url=music_api+music.id,headers=headers)
			wget.download(res_url.url,music.artist[0]+'-'+music.name+'.mp3')
	print("\n")

def playlist(ids):
	musiclist=cloudmusic.getPlaylist(ids)
	for music in musiclist:
		print(music.artist[0]+'\t'+music.name)
		#print(type(str(music.url)))
		if str(music.url) == 'None':
			print('这个是付费歌曲')
		else:
			res_url=requests.get(url=music_api+music.id,headers=headers)
			wget.download(res_url.url,music.artist[0]+'-'+music.name+'.mp3')
	print("")

'''for i in range(10):
	urls=input('请输入网易云音乐的链接(退出为quit)：')
	if urls == 'quit':
		break
	else:
		url=re.findall('https://music.163.com/#/(.*?)\?id=(.*)',urls)
		for types,ids in url:
			print(ids)
			if types == 'song':
				songs(ids)
			elif types == 'album':
				album(ids)
			else:
				playlist(ids)'''
search()