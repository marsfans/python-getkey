import json 
import os
from prettytable import PrettyTable
import requests
from bs4 import BeautifulSoup

headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36' }
def geturl(key):
	with open("lizhi_data.json",'r',encoding='utf-8') as f:
		su=json.load(f)
	data=su['data']
	try:
		for i in data:
			if i.__contains__(key)==True:
				url=data[key]
				break
			else:
				continue
	except KeyError:
		return 'null'
	f.close()
	return url
def show_All():
    table=PrettyTable(['节目'])
    with open('lizhi_data.json','rb') as f:
        s=json.load(f)
    data = s['data']
    for i in data.keys():
        table.add_row([i])
    f.close()
    return table
def add_show(urls):
	link=urls.replace('https://www.lizhi.fm/user/','https://www.lizhifm.com/user/')
	#print(link_ids)
	#link = 'https://www.lizhi.fm/user/'+link_ids
	res = requests.get(url=link, headers=headers).text
	soup = BeautifulSoup(res, "lxml")
	titles=soup.find("h1",class_="user-info-name").text
	new_title=titles.split(' ')[1]
	print(new_title)
	with open('lizhi_data.json','rb') as f:
		json_ob=json.load(f)
	y={new_title:link}
	json_ob['data'].update(y)
	#print(json_ob)
	f.close()
	with open('lizhi_data.json','w',encoding='utf-8') as wf:
		json.dump(json_ob,wf,indent=4,ensure_ascii=False)
	wf.close()

# print(add_show('https://www.lizhifm.com/user/2513816802261356588'))
