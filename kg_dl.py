import requests
import re
import wget
import os

html_url='https://www.kugou.com/yy/album/single/42496377.html'
headers={'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36'}

respence=requests.get(url=html_url,headers=headers)
# print(respence.text)
album=re.findall('https://www.kugou.com/yy/album/single/(.*?).html',html_url)
data=re.findall('"HASH":"(.*?)".*?"songname":"(.*?)","singername":"(.*?)".*?',respence.text)


for hashs,song,artist in data:
	json_url=f'https://wwwapi.kugou.com/yy/index.php?r=play/getdata&callback=jQuery19109136173550121531_1640061902314&hash={hashs}&dfid=2mT5Pm4g6XkA0kAJ0h2r0yhz&appid=1014&mid=2aead93b7b2811344ce735ce379dd845&platid=4&album_id={album[0]}'
	all_name=artist.encode().decode('unicode_escape')+"-"+song.encode().decode('unicode_escape')
	print(all_name)
	json_data=requests.get(url=json_url,headers=headers).text
	play_url=re.findall('"play_backup_url":"(.*?)"',json_data)
	play=play_url[0].replace("\\","")
	#os.system("aria2c "+play+" -o "+all_name+".mp3")
	#print(play)
	song_data=requests.get(url=play,headers=headers).content
	with open(all_name+'.mp3','wb') as f:
		f.write(song_data)
