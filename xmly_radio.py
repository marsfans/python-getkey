import requests
import json
import time
import wget
import os
import re
from prettytable import PrettyTable
from mutagen.mp3 import MP3
from mutagen.id3 import ID3,TIT2,TPE1,TPE2,TALB,APIC,TRCK,TYER
from downloads import downloads

headers={
	    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
	}

def tags(track,song_name,artist,album,pic,year,types='mp3'):
	m=MP3(album+'/'+song_name+'.'+types,ID3=ID3)
	picure=requests.get(pic).content
	m['TIT2']=TIT2(encoding=3,text=song_name)
	m['TPE1'] = TPE1(encoding=3, text=artist)
	m['TPE2'] =TPE2(encoding=3,text=artist)
	m['TALB'] =TALB(encoding=3,text=album)
	m['APIC'] =APIC(encoding=3,mime='image/jpeg',type=3,desc=song_name,data=picure)
	m['TYER']=TYER(encoding=3,text=year)
	m['TRCK']=TRCK(encoding=3,text=str(track))
	m.save()

def timeStamp(timeNum):
	timeStamp=float(timeNum/1000)
	timeArray=time.localtime(timeStamp)
	other=time.strftime("%Y-%m-%d %H:%M:%S", timeArray)
	return other


def album_info(ids):
	url='https://www.ximalaya.com/revision/album/v1/getTracksList?albumId='+ids
	
	data=requests.get(url,headers=headers).json()
	albumtitle=re.sub('[\/:*?"<>|]',' ',data['data']['tracks'][0]['albumTitle'])
	if not os.path.exists(albumtitle):
		os.mkdir(albumtitle)
	nub=data['data']['trackTotalCount']
	if nub%30==0:
		nubs=int(nub/30)
	else:
		nubs=int(nub/30)+1
	for i in range(1,nubs+1):
		# url1='https://www.ximalaya.com/revision/album/v1/getTracksList?albumId='+ids+'&pageNum='+str(i)+'&sort=0'
		url1=f'https://mobile.ximalaya.com/mobile/v1/album/track/ts-1616939755368?albumId={ids}&device=android&isAsc=false&isQueryInvitationBrand=true&pageId={i}&pageSize=30&pre_page=35'
		data1=requests.get(url1,headers=headers).json()
		tracks=data1['data']['list']
		for track in tracks:
			artist=track['nickname']
			index=track['orderNo']
			trackId=track['trackId']
			title=re.sub('[\/:*?"<>|]',' ',track['title'])
			playCount=track['comments']
			createDateFormat=track['createdAt']
			albumTitle=re.sub('[\/:*?"<>|]',' ',track['albumTitle'])
			play_url=track['playUrl64']
			image=track['coverLarge']
			date=timeStamp(createDateFormat)
			print(str(index)+'\t'+str(trackId)+'\t'+title+'\t'+str(playCount)+'\t'+date+'\t'+albumTitle)
			# download = 'https://www.ximalaya.com/revision/play/v1/audio?id='+str(trackId)+'&ptype=1'
			# play_data=requests.get(download,headers=headers).json()
			# play_url=play_data['data']['src']
			if not os.path.exists(albumtitle+'/'+title + '.mp3'):
				# wget.download(play_url, albumtitle+'/'+title + '.mp3')
				downloads(play_url,albumtitle+'/'+title ,'mp3')
			# os.system("ffmpeg -i "+title+".m4a -vn -ar 44100 -ac 2 -ab 128k -f mp3 "+title+".mp3")
			# os.remove(title+".m4a")
				tags(str(index),title,artist,albumTitle,image,date)
			#print(play_url)

def search():
	key=input('请输入关键字：')
	search=f'https://www.ximalaya.com/revision/search/main?core=album&kw={key}&page=1&spellchecker=true&rows=20&condition=relation&device=iPhone&fq=&paidFilter=false'
	lists=requests.get(search,headers=headers).json()['data']['album']['docs']
	table=PrettyTable(['序号','主播','专辑名','时间'])
	s=1
	album_id=[]
	for i in lists:
		artist=i['nickname']
		album_name=re.sub('[\/:*?"<>|]',' ',i['title'])
		updatedAt=i['updatedAt']
		date=timeStamp(updatedAt)
		table.add_row([s,artist,album_name,date])
		s=s+1
		album_id.append(i['albumId'])
	print(table)
	index=input('选择要下载的专辑:')
	if index=='q':
		exit()
	ids=album_id[int(index)-1]
	album_info(str(ids)) 

if __name__ == '__main__':
	search()