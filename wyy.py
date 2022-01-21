import requests
import wget
import re
import cloudmusic
import eyed3

music_api='https://music.163.com/song/media/outer/url?id='
headers={
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36'}
def tags(song_name,artist,album,pic,lrc):
	m=eyed3.load(artist+'-'+song_name+'.mp3')
	m.tag.title=song_name
	m.tag.artist=artist
	m.tag.album_artist=artist
	m.tag.album=album
	imagedata=requests.get(pic).content
	m.tag.images.set(3,imagedata,"image/jpeg",song_name)
	m.tag.lyrics.set(lrc)
	m.tag.save()

def songs(ids):
	music=cloudmusic.getMusic(ids)
	print(music.artist[0]+'\t'+music.name)
	#print(type(str(music.url)))
	if str(music.url) == 'None':
		print('这个是付费歌曲')
	else:
		res_url=requests.get(url=music_api+music.id,headers=headers)
		wget.download(res_url.url,music.artist[0]+'-'+music.name+'.mp3')
		lrcs=music.getLyrics()
		if lrcs[1]=='':
			lrc=lrcs[0]
		else:
			lrc=lrcs[1]
		tags(music.name,music.artist[0],music.album,music.picUrl,lrc)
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
			tags(music.name, music.artist[0], music.album)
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
			tags(music.name, music.artist[0], music.album)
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