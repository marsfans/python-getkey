import redis
import requests,wget
import datetime
from prettytable import PrettyTable
from tqdm import tqdm

headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36'}
def download(url,filename):
    r=requests.get(url,headers=headers)
    pbar=tqdm(total=int(r.headers.get('Content-Length')),unit='B',unit_scale=True,desc=filename)
    with(open(filename,'ab')) as f:
        #f.write(url.content)
        for chunk in r.iter_content(chunk_size=1024):
            if chunk:
                f.write(chunk)
                f.flush()
                pbar.update(1024)
    pbar.close()
    f.close()
red=redis.Redis(host='106.15.42.89',port=6379,password='134679',db=0,decode_responses=True)
keys=red.keys()
t=PrettyTable(['名称'])
for n in keys:
	t.add_row([n])
print(t)
ind=input('选择那个名称:')
lists=eval(red.get(ind))[::-1]
ts=PrettyTable(['序号','节目','时间'])
for k in range(len(lists)):
	ts.add_row([k+1,lists[k][0],lists[k][1]])
print(ts)
ke=input('要下载哪一个：')
a=lists[int(ke)-1]
url=a[2]
nyr=a[1]
for i in range(5):
    res=requests.get(url)
    if res.status_code==200:
        break
    else:
        d=datetime.datetime.strptime(nyr,"%Y-%m-%d").date()
        nyr=(d+datetime.timedelta(days=-1)).strftime("%Y-%m-%d")
        url=url.replace(url[28:38],nyr.replace('-','/'))
download(url,a[0]+'.mp3')
