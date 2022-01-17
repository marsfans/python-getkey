import requests
import json
import os
import wget
from mutagen.mp3 import MP3
import mutagen.id3
from mutagen.easyid3 import EasyID3

def tags(track,song_name,album):
	m=MP3(song_name+'.mp3',ID3=EasyID3)
	#m['artist']=artist
	m['track']=track
	m['title']=song_name
	#m['album_artist']=artist
	m['album']=album
	m.save()

key=input('请输入链接：')
ids=key.replace('https://www.ximalaya.com/album/','')
print(type(ids))
url='https://www.ximalaya.com/revision/album/v1/getTracksList?albumId='+ids
headers={
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
}
data=requests.get(url,headers=headers).json()
nub=data['data']['trackTotalCount']
if nub%30==0:
	nubs=int(nub/30)
else:
	nubs=int(nub/30)+1
for i in range(1,nubs+1):
	url1='https://www.ximalaya.com/revision/album/v1/getTracksList?albumId='+ids+'&pageNum='+str(i)+'&sort=0'
	data1=requests.get(url1,headers=headers).json()
	tracks=data1['data']['tracks']
	for track in tracks:
		index=track['index']
		trackId=track['trackId']
		title=track['title']
		playCount=track['playCount']
		createDateFormat=track['createDateFormat']
		albumTitle=track['albumTitle']
		print(str(index)+'\t'+str(trackId)+'\t'+title+'\t'+str(playCount)+'\t'+createDateFormat+'\t'+albumTitle)
		download = 'https://www.ximalaya.com/revision/play/v1/audio?id='+str(trackId)+'&ptype=1'
		play_data=requests.get(download,headers=headers).json()
		play_url=play_data['data']['src']
		wget.download(play_url, title + '.m4a')
		os.system("ffmpeg -i "+title+".m4a -vn -ar 44100 -ac 2 -ab 128k -f mp3 "+title+".mp3")
		os.remove(title+".m4a")
		tags(str(index),title,albumTitle)
		#print(play_url)
