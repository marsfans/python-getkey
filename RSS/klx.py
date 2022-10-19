import requests
import os
from prettytable import PrettyTable
from klx_data import show_All,rss_data


print(show_All())
keys = input('输入要下载的节目(1.添加电台)：')
try:
    url = rss_data(keys)
except UnboundLocalError:
    print('没有找到，请添加！')
    exit()
# print(url)
table=PrettyTable(['序号','标题'])
data=requests.get(url).json()['data']['article_list']
data_list=[]
for x in data:
    number=str(int(x['sort_number'])+1)
    title=x['title']
    play_url=x['media_key_full_url']
    table.add_row([number,title])
    data_list.append((title,play_url))
print(table)
# print(data_list)
while True:
    index=input('请输入你要收听哪一集：')
    if index=='q':
        exit()
    elif index=='':
        continue
    else:
        print(data_list[(int(index)-1)][0])
        os.system(f'mpv {data_list[(int(index)-1)][1]}')