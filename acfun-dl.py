import requests
import re

url = 'https://www.acfun.cn/bangumi/aa6000686_36188_1704062?quickViewId=videoInfo&reqID=18&ajaxpipe=1&t=1669507609755'
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36', }
response = requests.get(url=url, headers=headers).text.replace('\\','')
data=re.findall('window.pageInfo = window.bangumiData =(.*?)</script>',response)[0]
print(data)
# m3u8_url=re.findall('backupUrl(.*?)\"]',response)[0].replace('"','').split('\\')[-4]
# title=re.findall('"title":"(.*?)"',response)

# print(f'{m3u8_url}\n{title}')
