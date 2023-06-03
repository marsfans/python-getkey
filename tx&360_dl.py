import requests
import time
from prettytable import PrettyTable
import json
from bs4 import BeautifulSoup
from downloads import downloads
import re

# def downloads(name,filename,url):
# 	print(name)
# 	wget.download(url,filename)

def _360(url1,headers):
	tables=PrettyTable(['序号','软件名称','软件版本','更新时间','下载大小'])
	res=requests.get(url1,headers=headers).text
	# data=res[22:-1]
	data_json=json.loads(res)
	# print(data_json)
	data_list=data_json['data']['list']
	titles=[]
	filenames=[]
	url1=[]
	j=1
	for i in data_list:
		bname=i['softname']
		version=i['version']
		date=i['date']
		size=i['size']
		# filename=i['edition_info']['default_edition']['down']['default']['name']
		# size_format=str(round(size/1024/1024,2))
		# format_date=time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(date))
		desc=i['desc']
		durl=i['soft_download']
		filename=durl.split('/')[-1]
		print(filename)
		titles.append(bname)
		filenames.append(filename)
		url1.append(durl)
		tables.add_row([str(j),bname,version,date,size])
		j=j+1
	print(tables)
	nub=input('你要下载那个软件:')
	print(titles[int(nub)-1])
	downloads(url1[int(nub)-1],(filenames[int(nub)-1]).split('.')[-2],(filenames[int(nub)-1]).split('.')[-1])
def tx(url1,headers):
	tables=PrettyTable(['序号','软件名称','软件版本','更新时间','下载大小'])
	res=requests.get(url1,headers=headers).text
	data=json.loads(res[15:-2])['list']
	#data_json=json.loads(data)
	titles=[]
	filenames=[]
	url1=[]
	j=1
	for i in data:
		xmlinfo=i['xmlInfo']
		xml=BeautifulSoup(xmlinfo,'xml')
		title=xml.displayname.string.replace(' ','').replace('\n','')
		filename=xml.filename.string
		publishdate=xml.publishdate.string
		versionname=xml.versionname.string
		filesize=xml.filesize.string
		size=round(int(filesize)/1024/1024,2)
		url=xml.url.string.replace(' ','').replace('\n','')
		titles.append(title)
		filenames.append(filename)
		url1.append(url)
		tables.add_row([str(j),title,versionname,publishdate,str(size)+'MB'])
		j=j+1
	print(tables)
	nub=input('你要下载那个软件:')
	print(titles[int(nub)-1])
	downloads(url1[int(nub)-1],(filenames[int(nub)-1]).split('.')[-2],(filenames[int(nub)-1]).split('.')[-1])

ind=input('请选择源(1.360；2.腾讯)：')
key=input('输入要下载的软件')
headers={
	'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
}
if ind=='1':
	url1=f'https://bapi.safe.360.cn/soft/search?keyword={key}&page=1&channel='
	# url1=f'https://service-6a3aok3z-1251999258.bj.apigw.tencentcs.com/release/360/{key}'
	_360(url1,headers)
elif ind=='2':
	# url1=f'https://service-6a3aok3z-1251999258.bj.apigw.tencentcs.com/release/tencent/{key}/30/1'
	url1=f'https://s.pcmgr.qq.com/tapi/web/searchcgi.php?type=search&callback=searchCallback&keyword={key}&page=1&pernum=30&more=0'
	tx(url1,headers)
else:
	print('')

