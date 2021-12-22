import requests
import wget
import re
import os
import cloudmusic

def songs(self,ids):
	musiclist=cloudmusic.getMusic(ids)
	for music in musiclist:
		print(music.artist[0]+'\t'+music.name)
		#print(type(str(music.url)))
		if str(music.url) == 'None':
			print('这个是付费歌曲')
		else:
			wget.download(music.url,music.artist[0]+'-'+music.name+'.m4a')

def album(ids):
	musiclist=cloudmusic.getAlbum(ids)
	for music in musiclist:
		print(music.artist[0]+'\t'+music.name)
		if str(music.url) == 'None':
			print('这个是付费歌曲')
		else:
			wget.download(music.url,music.artist[0]+'-'+music.name+'.m4a')

def playlist(self,ids):
	musiclist=cloudmusic.getPlaylist(ids)
	for music in musiclist:
		print(music.artist[0]+'\t'+music.name)
		#print(type(str(music.url)))
		if str(music.url) == 'None':
			print('这个是付费歌曲')
		else:
			wget.download(music.url,music.artist[0]+'-'+music.name+'.m4a')

urls='https://music.163.com/#/album?id=136159734'
url=re.findall('https://music.163.com/#/(.*?)\?id=(.*)',urls)
for types,ids in url:
	print(ids)
	if types == 'song':
		songs(ids)
	elif types == 'album':
		album(ids)
	else:
		playlist(ids)