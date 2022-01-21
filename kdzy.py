import requests
import json
import re
import wget
key=input('请输入文字：')
#url='https://api.zsfmyz.top/music/song?songmid=000aWBBQ2fMyBJ&guid=126548448'
url1 = 'https://songsearch.kugou.com/song_search_v2?callback=jQuery1124047909927884881864_1584769239146&keyword='+key+'&page=1&pagesize=30&userid=-1&clientver=&platform=WebFilter&tag=em&filter=2&iscorrection=1&privilege_filter=0&_=1584769239150'
headers={
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36'}
indexs=requests.get(url=url1,headers=headers)
jsons = json.loads(indexs.text[43:-2])
lists=jsons['data']['lists']
for i in range(len(lists)):
    Res=jsons['data']['lists'][i]['ResFileHash']
    SQ=jsons['data']['lists'][i]['SQFileHash']
    HQ=jsons['data']['lists'][i]['HQFileHash']
    PQ=jsons['data']['lists'][i]['FileHash']
    Singername=jsons['data']['lists'][i]['SingerName']
    Songname=jsons['data']['lists'][i]['SongName']
    pat=re.compile('<[^>]+>',re.S)
    Singername=pat.sub('',Singername)
    Songname=pat.sub('',Songname)
    ids=jsons['data']['lists'][i]['AlbumID']
    print(Singername+'\t'+Songname)
    downurl='https://wwwapi.kugou.com/yy/index.php?r=play/getdata&callback=jQuery191006287980471670584_1584780452839&hash='+PQ+'&album_id='+ids+'&dfid=3dTk9E0IfcV50gyRKr3OGZey&mid=0407f15d60c01b0ccb16bf2323d904b2&platid=4&_=1584780452841'
    play_data=requests.get(downurl,headers=headers)
    play_datas=play_data.text[42:-2]
    json_data=json.loads(play_datas)
    
    #data=json.loads(js,strict=False)
    #print(data)
    print('')
    ty=input('请输入数字(1.128k;quit为退)：')
    if ty=='1':
        PQ=json_data['data']['play_backup_url']
        print(PQ)
        #wget.download(PQ,Singername+'-'+Songname+'.mp3')
        print('下载完成')
    else:
        continue

