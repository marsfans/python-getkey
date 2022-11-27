import requests
import re
import os
from prettytable import PrettyTable


headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36', }
def bangumi(vid):
    url = f'https://www.acfun.cn/bangumi/{vid}?quickViewId=videoInfo&reqID=18&ajaxpipe=1&t=1669507609755'
    response = requests.get(url=url, headers=headers).text.replace('\\','')
    data=re.findall('window.pageInfo = window.bangumiData =(.*?)</script>',response)[0]
    # print(data)
    ep=re.findall('episodeName\":\"(.*?)\"',data)[0]
    title=re.findall('bangumiTitle\":\"(.*?)\"',data)[0]
    showTitle=re.findall('showTitle\":\"(.*?)\"',data)[0]
    extendsStatus=re.findall('extendsStatus\":\"(.*?)\",\"latestItem\":\"(.*?)\"',response)[0]
    m3u8_info=eval(re.findall('adaptationSet\":(.*?)\}\",\"ksPlayJsonHevc',response)[0])[0]['representation']
    list_url=[]
    table=PrettyTable(['序号','清晰度','编码'])
    s=1
    for i in m3u8_info:
        url=i['url']
        codecs=i['codecs']
        quality=i['qualityType']
        table.add_row([s,quality,codecs])
        list_url.append(url)
        s=s+1
    print(f'{showTitle}\n{extendsStatus[0]}\t{extendsStatus[1]}')
    print(table)
    index=input('请输入要下载的清晰度：')
    iurl=list_url[int(index)-1]
    os.system(f'yt-dlp "{iurl}" -o "{showTitle}.mp4"')
    # m3u8_url=re.findall('backupUrl(.*?)\"]',response)[0].replace('"','').split('\\')[-4]
    # title=re.findall('"title":"(.*?)"',response)

    # print(f'{m3u8_url}\n{title}')
def eps_info(vid):
    url=f'https://www.acfun.cn/bangumi/aa{vid}?pagelets=pagelet_partlist&reqID=0&ajaxpipe=1&t=1669534376518'
    response = requests.get(url=url, headers=headers).text.replace('\\','').replace('/*<!-- fetch-stream -->*/','')
    eps=re.findall('data-href=\'/bangumi/(.*?)\'.*?data-title="(.*?)&nbsp;"',response)
    table=PrettyTable(['序号','标题'])
    s=1
    for x in eps:
        title=x[1]
        table.add_row([s,title])
        s=s+1
    print(table)
    while True:
        index=input('请选择节目:')
        if index=='q':
            exit()
        bangumi(eps[int(index)-1][0])

def video_info(vid):
    url=f'https://www.acfun.cn/v/ac{vid}?quickViewId=videoInfo_new&reqID=4&ajaxpipe=1&t=1669553759600'
    response = requests.get(url=url, headers=headers).text.replace('\\','').replace('/*<!-- fetch-stream -->*/','')
    data=re.findall('window.pageInfo = window.videoInfo =(.*?)</script>',response)[0]
    print(data)
    m3u8_info=eval(re.findall('adaptationSet\":(.*?)\}\",\"ksPlayJsonHevc',data)[0])[0]['representation']
    title=re.findall('title\":\"(.*?)\",.*?',data)[1]
    list_url=[]
    table=PrettyTable(['序号','清晰度','编码'])
    s=1
    for i in m3u8_info:
        url=i['url']
        codecs=i['codecs']
        quality=i['qualityType']
        table.add_row([s,quality,codecs])
        list_url.append(url)
        s=s+1
    print(f'{title}')
    print(table)
    index=input('请输入要下载的清晰度：')
    iurl=list_url[int(index)-1]
    os.system(f'yt-dlp "{iurl}" -o "{title}.mp4"')
    print(m3u8_info)
def search(key):
    type_dict=[('video','video-list'),('bgm','bangumi-list')]
    types=input('请选择类型(1.视频,2.番剧)：')
    url=f'https://www.acfun.cn/search?keyword={key}&type={type_dict[int(types)-1][0]}&quickViewId={type_dict[int(types)-1][1]}&reqID=3&ajaxpipe=1&keyword={key}&type=bgm&t=1669525678401'
    response = requests.get(url=url, headers=headers).text.replace('\\','').replace('/*<!-- fetch-stream -->*/','')
    # print(response)
    eps=re.findall('content_id":(.*?),.*?"title":"(.*?)"',response)
    eps=list(set(eps))
    table=PrettyTable(['id','名称'])
    for x in eps:
        vid=x[0]
        name=x[1]
        table.add_row([vid,name])
    print(table)
    index=input('请选择节目:')
    if index=='q':
        exit()
    if types=='1':
        video_info(eps[int(index)-1][0])
    elif types=='2':
        eps_info(eps[int(index)-1][0])
if __name__=='__main__':
    index=input('请输入关键字:')
    search(index)


#'https://www.acfun.cn/bangumi/aa5024876?pagelets=pagelet_partlist&reqID=0&ajaxpipe=1&t=1669534376518'
#'https://www.acfun.cn/v/ac37505872?quickViewId=videoInfo_new&reqID=6&ajaxpipe=1&t=1669537757555'
