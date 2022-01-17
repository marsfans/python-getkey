import requests
import wget
from mutagen.mp3 import MP3
import mutagen.id3
from mutagen.easyid3 import EasyID3

def tags(song_name,artist,album):
	m=MP3(artist+'-'+song_name+'.mp3',ID3=EasyID3)
	m['artist']=artist
	m['title']=song_name
	#m['album_artist']=artist
	m['album']=album
	m.save()

key=input('请输入歌名：')
url='http://www.kuwo.cn/api/www/search/searchMusicBykeyWord?key='+key+'&pn=1&rn=10'
headers={
	'Cookie': '_ga=GA1.2.1897142952.1639460786; Hm_lvt_cdb524f42f0ce19b169a8071123a4797=1640077078,1640149603,1640486246,1640825524; Hm_lpvt_cdb524f42f0ce19b169a8071123a4797=1640825524; _gid=GA1.2.467871692.1640825524; _gat=1; kw_token=X7O936HRC8E',
	'csrf': 'X7O936HRC8E',
	'Host': 'www.kuwo.cn',
	'origin': 'https://www.kuwo.cn/',
	'Referer': 'https://www.kuwo.cn/',
	'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
}
headers1={
	'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
}
response=requests.get(url=url,headers=headers)
json_data=response.json()
data_list=json_data['data']['list']
#print(data_list)
for data in data_list:
	song_name=data['name']
	singer_name=data['artist']
	album=data['album']
	rid=data['rid']
	print(singer_name+'\t'+song_name+'\t'+album)
	#f'http://www.kuwo.cn/api/v1/www/music/playUrl?mid={rid}&type=convert_url3&br=320kmp3'
	tys=input('请输入要下载的音质(1.128k;2.192k;3.320k)：')
	if tys=='1':
		music_info_url=f'https://antiserver.kuwo.cn/anti.s?type=convert_url&format=mp3&response=url&rid='+str(rid)+'&br=128kmp3'	
		play_url=requests.get(music_info_url,headers=headers1).text
		#music_json=requests.get(music_info_url,headers=headers).json()
		#play_url=music_json['data']['url']
		wget.download(play_url,singer_name+'-'+song_name+'.mp3')
		tags(song_name,singer_name,album)
		print('\n')
	elif tys=='2':
		music_info_url=f'https://antiserver.kuwo.cn/anti.s?type=convert_url&format=mp3&response=url&rid='+str(rid)+'&br=192kmp3'	
		play_url=requests.get(music_info_url,headers=headers1).text
		#music_json=requests.get(music_info_url,headers=headers).json()
		#play_url=music_json['data']['url']
		wget.download(play_url,singer_name+'-'+song_name+'.mp3')
		tags(song_name,singer_name,album)
		print('\n')
	elif tys=='3':
		music_info_url=f'https://antiserver.kuwo.cn/anti.s?type=convert_url&format=mp3&response=url&rid='+str(rid)+'&br=320kmp3'	
		play_url=requests.get(music_info_url,headers=headers1).text
		#music_json=requests.get(music_info_url,headers=headers).json()
		#play_url=music_json['data']['url']
		wget.download(play_url,singer_name+'-'+song_name+'.mp3')
		tags(song_name,singer_name,album)
		print('\n')
	else:
		continue
	