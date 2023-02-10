import requests
import re
import os
from prettytable import PrettyTable

vid=input('请输入快递单号:')

headers={
	# 'cookie': 'csrftoken=rZVAgjAvr1X_DAcIuqsA4HDwH6Nyuwwv_OmVaw-LuIE; _adadqeqwe1321312dasddocTitle=kuaidi100; _adadqeqwe1321312dasddocReferrer=; _adadqeqwe1321312dasddocHref=; Hm_lvt_22ea01af58ba2be0fec7c11b25e88e6c=1669285430,1669362302; Hm_lpvt_22ea01af58ba2be0fec7c11b25e88e6c=1669362302; snt_query_meta=%7B%22date%22%3A%2220221025%22%2C%22nums%22%3A%5B%229851688175486%22%5D%7D',
	# 'host': 'www.kuaidi100.com',
	# 'referer': 'https://www.kuaidi100.com/',
	'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/107.0.0.0 Safari/537.36'
}
# VIDApQJ0vgc3hS0cpHC5dIQ4211116
#vid='VIDApQJ0vgc3hS0cpHC5dIQ4211116'

def downloads(m3u8,name):
	os.system(f'vsd save "{m3u8}" -o "{name}.mp4"')

def getm3u8url(guid):
	url=f'https://vdn.apps.cntv.cn/api/getHttpVideoInfo.do?pid={guid}'
	data=requests.get(url,headers=headers).json()
	title=data['title']
	m3u8=data['hls_url']
	print(m3u8)
	downloads(m3u8,title)
	

def getVideoListByAlbumId(vid):
	url=f'https://api.cntv.cn/NewVideo/getVideoListByAlbumIdNew?id={vid}&serviceId=tvcctv&pub=1&mode=0&p=1&n=36&sort=asc&cb=Callback1&cb=Callback1'
	data=requests.get(url,headers=headers).text
	lists=eval(re.findall('Callback1\((.*?)\);',data)[0])['data']['list']
	table=PrettyTable(['序号','标题','guid'])
	guids=[]
	s=1
	for i in lists:
		title=i['title']
		guid=i['guid']
		guids.append(guid)
		table.add_row([s,title,guid])
		s=s+1
		# print(f'{title}\t{guid}')
	print(table)
	while True:
		index=input('请输入要下载的集数(q为退):')
		if index == 'q':
			exit()
		svid=guids[int(index)-1]
		getm3u8url(svid)

		
getVideoListByAlbumId(vid)
# print(getm3u8url('4d5bf5abe9714678b26665bbcd446080'))