import json 
import os

def a(key):
	with open("lizhi_data.json",'r',encoding='utf-8') as f:
		su=json.load(f)
	data=su['data']
	for i in data:
		if i.__contains__(key)==True:
			url=data[key]
			break
		else:
			continue
	f.close()
	try:
		url
	except NameError:
		exit()
	return url
#print(a('怡乐'))