import requests
from tqdm import tqdm

url=input('请输入下载链接：')
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36'}
if url=='':
	exit()
else:
	r=requests.get(url,headers=headers)
	if r.status_code==301:
		r=r.url
	else:
		pass	
	if 'x-nos-object-name' in r.headers:
		filename=r.headers['x-nos-object-name']
	else:
		sp=url.split('/')
		filename=sp[len(sp)-1]
	#print(filename)
	pbar=tqdm(total=int(r.headers['content-length']),unit='B',unit_scale=True,desc=filename)
	with(open(filename,'ab')) as f:
	    #f.write(url.content)
	    for chunk in r.iter_content(chunk_size=1024):
	        if chunk:
	            f.write(chunk)
	            f.flush()
	            pbar.update(1024)
	pbar.close()
	f.close()
