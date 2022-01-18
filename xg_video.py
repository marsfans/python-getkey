import requests
from prettytable import PrettyTable
import base64
import re
keys=input('请输入西瓜视频链接')
ids=re.findall('https://www.ixigua.com/(.*?)\?logTag=.*?',keys)[0]
url='https://www.ixigua.com/api/public/videov2/brief/details?_signature=_02B4Z6wo00f01oem07gAAIDCB6Qp-PwPaOqHgtcAAMBIb1&group_id='+ids
headers={
	    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
	}
data=requests.get(url,headers=headers).json()
lists=data['data']['videoResource']['normal']['video_list']
title=data['data']['title']
print(title)
video_1=lists['video_1']
video_2=lists['video_2']
video_3=lists['video_3']
video_4=lists['video_4']
video_list=[video_1,video_2,video_3,video_4]
play_urls=[]
table=PrettyTable(['清晰度','格式','帧数','编码格式','大小'])
for video_info in video_list:
	definition=video_info['definition']
	types=video_info['vtype']
	fps=video_info['fps']
	codec_type=video_info['codec_type']
	size=video_info['size']
	url=video_info['main_url']
	table.add_row([definition,types,str(fps),codec_type,str(int(size/1024/1024))+'MB'])
	play_url=str(base64.b64decode(url),'utf-8')
	play_urls.append(play_url)
print(table)
nub=input('请选择清晰度度(1.360P 2.480P 3.720 4.1080P)：')
wget.download(play_url[int(nub)-1],title+'.mp4')
