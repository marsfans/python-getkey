import requests
import random
from prettytable import PrettyTable

express_number=input('请输入快递单号:')

headers={
	'cookie': 'csrftoken=rZVAgjAvr1X_DAcIuqsA4HDwH6Nyuwwv_OmVaw-LuIE; _adadqeqwe1321312dasddocTitle=kuaidi100; _adadqeqwe1321312dasddocReferrer=; _adadqeqwe1321312dasddocHref=; Hm_lvt_22ea01af58ba2be0fec7c11b25e88e6c=1669285430,1669362302; Hm_lpvt_22ea01af58ba2be0fec7c11b25e88e6c=1669362302; snt_query_meta=%7B%22date%22%3A%2220221025%22%2C%22nums%22%3A%5B%229851688175486%22%5D%7D',
	'host': 'www.kuaidi100.com',
	'referer': 'https://www.kuaidi100.com/',
	'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/107.0.0.0 Safari/537.36'
}

def get_type(number):
	url=f'https://www.kuaidi100.com/autonumber/autoComNum?resultv2=1&text={number}'
	rs=requests.get(url,headers=headers).json()
	kd_type=rs['auto'][0]['comCode']
	return kd_type

def get_info(numbers):
	url = 'https://www.kuaidi100.com/query'
	kd_type=get_type(numbers)
	print(kd_type)
	paylod = {"type": kd_type, "postid": express_number,"temp":str(random.random())}
	re = requests.get(url=url,params=paylod,headers=headers)
	data = re.json()['data']
	print(data)
	table=PrettyTable(['时间','地点'])
	for su in data:
		times=su['time']
		context=su['context']
		table.add_row([times,context])
	print(table)
get_info(express_number)