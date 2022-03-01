import os,json
import requests
from bs4 import BeautifulSoup
from prettytable import PrettyTable

def rss_data(key):
    with open("podcasts_data.json", 'r', encoding='utf-8') as f:
        su = json.load(f)
    data = su['data']
    for i in data:
        if i.__contains__(key) == True:
            url = data[key]
            break
        else:
            continue
    f.close()
    try:
        url
    except KeyError:
        exit()
    return url
def show_All():
    table=PrettyTable(['节目'])
    with open('podcasts_data.json','rb') as f:
        s=json.load(f)
    data = s['data']
    for i in data.keys():
        table.add_row([i])
    f.close()
    return table
def add_show():
    url=input('请输入要添加的节目：')
    text=requests.utils.unquote(url,encoding='utf-8')
    lists=text.split('/')
    titles=lists[5]
    mid=lists[6].replace('id','')
    urls=f'https://amp-api.podcasts.apple.com/v1/catalog/do/podcasts/{mid}/episodes?l=es-MX'
    print(titles)
    with open('podcasts_data.json','rb') as f:
        json_ob=json.load(f)
    y={titles:urls}
    json_ob['data'].update(y)
    f.close()
    with open('podcasts_data.json','w',encoding='utf-8') as wf:
        json.dump(json_ob,wf,indent=4,ensure_ascii=False)
    wf.close()
# add_show()