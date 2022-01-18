import requests
import wget
import re
import os
import cloudmusic
from mutagen.id3 import *

music_api='https://music.163.com/song/media/outer/url?id='
headers={
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36'}
def SetMp3Info(path,info):
	songfile=ID3(path)
	songfile['APIC']=APIC( #封面
		encoding=3,
		mine='image/jpeg',
		type=3,
		desc=u'Cover',
		data=info('picData')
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
	songfile.save()

def songs(ids):
	music=cloudmusic.getMusic(ids)
	print(music.artist[0]+'\t'+music.name)
	#print(type(str(music.url)))
	if str(music.url) == 'None':
		print('这个是付费歌曲')
	else:
		res_url=requests.get(url=music_api+music.id,headers=headers)
		wget.download(res_url.url,music.artist[0]+'-'+music.name+'.mp3')
		'''lrc=music.getLyrics()[0]
		with open(music.artist[0]+'-'+music.name+'.lrc','wb') as f:
			f.write(lrc.encode())'''
	print("")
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

for i in range(10):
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
				playlist(ids)