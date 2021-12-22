import requests
import re 
import json
import time
import wget
urls='https://y.qq.com/n/ryqq/albumDetail/000y5gq7449K9I'
get_urls=re.findall('https://y.qq.com/n/ryqq/albumDetail/(.*)',urls)
#print(get_urls[0])
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36'}
url = 'https://c.y.qq.com/v8/fcg-bin/musicmall.fcg?ct=24&inCharset=utf-8&outCharset=utf-8&notice=0&cmd=get_album_buy_page&albummid='+get_urls[0]
response = requests.get(url,headers=headers)
title=re.findall('.*?"name":"(.*?)".*?"songmid":"(.*?)","songname":"(.*?)".*?',response.text)
# print(title)
for name,ids,songname in title:
        print(name+'\t'+songname)
        url1 = 'https://u.y.qq.com/cgi-bin/musicu.fcg'
        params1 = {
            '_': time.time()*1000,
            'sign': 'zzakgej75pk8w36d82032784bdb9204d99bf6351acb7d',
            "data": '{"req":{"module":"vkey.GetVkeyServer","method":"CgiGetVkey","param":{"guid":"7469768631","songmid":["' + ids + '"],"songtype":[0],"uin":"1164153961","loginflag":1,"platform":"20"}}}'
        }
        response = requests.get(url1, params=params1, headers=headers)
        #print(response.json())
        songlink = response.json()['req']['data']['midurlinfo'][0]['purl']
        #print(songlink)
        if songlink == '':
            print('这首歌是付费歌曲无法下载。')
        else:
            wget.download('https://isure.stream.qqmusic.qq.com/'+songlink,name+"-"+songname+".m4a")
#print('下载完成')
