import os,json
from prettytable import PrettyTable

def rss_data(key):
    with open('kanlixiang.json', 'r', encoding='utf-8') as f:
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
    with open('kanlixiang.json','rb') as f:
        s=json.load(f)
    data = s['data']
    for i in data.keys():
        table.add_row([i])
    f.close()
    return table