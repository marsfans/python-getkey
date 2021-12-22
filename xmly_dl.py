import os
import requests
import wget
import re
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36', }
mp3_info = 42551351
index_url = 'https://www.ximalaya.com/revision/album/v1/getTracksList?albumId='+str(mp3_info)+'&pageNum=1&sort=0'
response = requests.get(url=index_url, headers=headers)
titles=re.findall('.*?"trackId":(.*?),.*?"title":"(.*?)".*?',response.text)
print(titles)
'''title_list = []
download_list = []
for i in range(30):
    trackId = response.json()['data']['tracks'][i]['trackId']
    title = response.json()['data']['tracks'][i]['title']
    download = 'https://www.ximalaya.com/revision/play/v1/audio?id={trackId}&ptype=1'
    response_1 = requests.get(url=download, headers=headers)
    play_url = response_1.json()['data']['src']
    print(title)
    wget.download(play_url, title + '.m4a')
    os.system("ffmpeg -i "+title+".m4a -vn -ar 44100 -ac 2 -ab 128k -f mp3 "+title+".mp3")
    os.remove(title+".m4a")'''
download = 'https://www.ximalaya.com/revision/play/v1/audio?id='+str(344045272)+'&ptype=1'
response_1 = requests.get(url=download, headers=headers)
print(response_1.text)
for trackId,title in titles:
    #print(title)
    download = 'https://www.ximalaya.com/revision/play/v1/audio?id='+str(trackId)+'&ptype=1'
    response_1 = requests.get(url=download, headers=headers)
    plays=re.findall('.*?"src":"(.*?)".*?',response_1.text)

    #print(plays[0])
print("下载完成")
