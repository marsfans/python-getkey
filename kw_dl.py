import requests
import re
import wget

url='http://www.kuwo.cn/album_detail/5472'
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36'}
page=requests.get(url=url,headers=headers)
#print(page.text)
artist=re.findall('<span data-v-c0914d2c>(.*?)</span>',page.text)
titles=re.findall('<a title="(.*?)" href="/play_detail/(.*?)".*?>',page.text)
#print(artist[0])
#print(titles)    
for title,ids in titles:
	print(title)
	print(ids)
	music_info='http://www.kuwo.cn/api/v1/www/music/playUrl?mid='+str(ids)+'&type=music'
	repsonce=requests.get(url=music_info,headers=headers)
	if str(repsonce) == '<Response [403]>':
		print('这首歌是付费歌曲无法下载。')
	else:
		plays=repsonce.json()['data']['url']
		play=requests.get(url=plays,headers=headers).content
		with open(artist[0]+"-"+title+".mp3",'wb') as f:
			f.write(play)
	#wget.download(plays,artist[0]+"-"+title+".mp3")
