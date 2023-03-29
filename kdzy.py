import requests
import json
import re
from prettytable import PrettyTable
from downloads import downloads

headers={
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36'}
def song(url1):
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
        """
        酷狗的api列表：
        https://wwwapi.kugou.com/yy/index.php?r=play/getdata&callback=jQuery&hash={hash}&dfid=dfid&mid=mid&platid=4&album_id={a_id}
        https://wwwapi.kugou.com/yy/index.php?r=play/getdata&callback=jQuery&hash={hash}&dfid=dfid&mid=mid
        
        cookeie 'kg_mid=09fbe19da8563f6fd444a3657c4c71f6; kg_dfid=0hoWuV15LpJc3XeE0j46EoR1; Hm_lvt_aedee6983d4cfc62f509129360d6bb3d=1633592836'
        """
        #data=json.loads(js,strict=False)
        #print(data)
        ty=input('请输入数字(1.128k;quit为退)：')
        if ty=='1':
            PQ=json_data['data']['play_backup_url']
            print(PQ)
        elif ty=='quit':
            exit()
        #wget.download(PQ,Singername+'-'+Songname+'.mp3')
        print('下载完成')

def mv(url1):
    indexs=requests.get(url=url1,headers=headers).json()
    #jsons = json.loads(indexs.text[12:-2])
    lists=indexs['data']['lists']
    table=PrettyTable(['序号','名称','作者'])
    i=1
    mvhashs=[]
    for x in lists:
        name=x['MvName'].replace('<em>','').replace('</em>','')
        singer=x['SingerName'].replace('<em>','').replace('</em>','')
        mvhash=x['MvHash']
        table.add_row([i,name,singer])
        mvhashs.append(mvhash)
        i=i+1
    print(table)
    ind=input('选择要下载哪一个：')
    mv_info=f'http://m.kugou.com/app/i/mv.php?cmd=100&hash={mvhashs[int(ind)-1]}&ismp3=1&ext=mp4'
    mv_data=requests.get(mv_info,headers=headers).json()
    # print(mv_data)
    if 'rq' in mv_data['mvdata']:
        tys='rq'
    elif 'sq' in mv_data['mvdata']:
        tys='sq'
    else:
        tys='le'
    downurl=mv_data['mvdata'][tys]['downurl']
    mv_name=mv_data['songname'].replace('/','')
    downloads(downurl,mv_name,'mp4')

    
types=input('请输入类型：')
key=input('请输入文字：')
#url='https://api.zsfmyz.top/music/song?songmid=000aWBBQ2fMyBJ&guid=126548448'
#url1 = 'https://songsearch.kugou.com/song_search_v2?callback=jQuery1124047909927884881864_1584769239146&keyword='+key+'&page=1&pagesize=30&userid=-1&clientver=&platform=WebFilter&tag=em&filter=2&iscorrection=1&privilege_filter=0&_=1584769239150'
if types=='1':
    url1=f'https://songsearch.kugou.com/song_search_v2?callback=jQuery1124047909927884881864_1584769239146&keyword={key}&page=1&pagesize=30&userid=-1&clientver=&platform=WebFilter&tag=em&filter=2&iscorrection=1&privilege_filter=0&_=1584769239150'
    song(url1)
elif types=='2':
    url1=f'http://mvsearch.kugou.com/mv_search?keyword={key}&page=1&pagesize=30&userid=-1&clientver=&platform=WebFilter&tag=em&filter=2&iscorrection=1&privilege_filter=0&_=1515052279917'
    mv(url1)
    


