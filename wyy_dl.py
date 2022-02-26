import os
import re
import requests

mid = 1856148961
api = "https://interface3.music.163.com/api/song/enhance/player/url"
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
}
post_data = {
    "ids": str(mid),
    "br": "128000"
}
data=requests.post(api,data=post_data,headers=headers).text
print(data)
# https://raw.githubusercontent.com/pojiezhiyuanjun/freev2/master/1219.txt
# https://cdn.jsdelivr.net/gh/changfengoss/pub@main/data/2021_12_20/bxBnqF.txt