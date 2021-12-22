import requests
import re 
import json
import time
import wget
keyword='可惜不是你'
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36', }
for i in range(1):
    url = 'https://c.y.qq.com/soso/fcgi-bin/client_search_cp'
    params = {
        "ct": " 24",
        "qqmusic_ver": " 1298",
        "new_json": " 1",
        "remoteplace": " txt.yqq.song",
        "searchid": " 66595602585102401",
        "t": " 0",
        "aggr": " 1",
        "cr": " 1",
        "catZhida": " 1",
        "lossless": " 0",
        "flag_qc": " 0",
        "p": str(i),
        "n": " 10",
        "w": keyword,
        "g_tk_new_20200303": " 1390029147",
        "g_tk": " 1390029147",
        "loginUin": " 1164153961",
        "hostUin": " 0",
        "format": " json",
        "inCharset": " utf8",
        "outCharset": " utf-8",
        "notice": " 0",
        "platform": " yqq.json",
        "needNewCode": " 0"
    }

    response = requests.get(url, params=params, headers=headers)
    print(type(response.text))
    jsons=re.findall('callback\((.*)\)', response.text)[0]
    # json_1=eval(jsons[0])
    print(type(jsons))
    search_result = re.findall('.*?"name":"(.*?)".*?"songmid":"(.*?)","songname":"(.*?)".*?', jsons)
    #print(search_result)
    for name,ids,songname in search_result:
        print(name+'\t'+songname)
        url1 = 'https://u.y.qq.com/cgi-bin/musicu.fcg'
        params1 = {
            '_': time.time()*1000,
            'sign': 'zzakgej75pk8w36d82032784bdb9204d99bf6351acb7d',
            "data": '{"req":{"module":"vkey.GetVkeyServer","method":"CgiGetVkey","param":{"guid":"7469768631","songmid":["' + ids + '"],"songtype":[0],"uin":"1164153961","loginflag":1,"platform":"20"}}}'
        }
        response = requests.get(url1, params=params1, headers=headers)
        # print(response.json())
        songlink = response.json()['req']['data']['midurlinfo'][0]['purl']
        '''if songlink == '':
            print('这首歌是付费歌曲无法下载。')
        else:
            wget.download('https://isure.stream.qqmusic.qq.com/'+songlink,name+"-"+songname+".m4a")'''
print('下载完成')
