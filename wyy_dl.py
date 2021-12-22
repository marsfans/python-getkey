import os
import re
import requests
import wget
from bs4 import BeautifulSoup
import cloudmusic

id = 1856148961
# url='https://music.163.com/#/song?id='+str(id)
# play_url='https://music.163.com/artist/album?id='+str(id)+'&limit=12&offset=1'
download_url = 'https://music.163.com/song/media/outer/url?id=' + str() + '.mp3'
# os.system("aria2c "+play_url)
sea=cloudmusic.search("小霞 另外三件往事",3)
def remove(string):
    return string.replace(" ","")
for name in sea:
    print(name.url)
    print(name.artist[0]+"-"+remove(name.name)+"-"+name.album+"-"+str(name.albumId))
    '''wget.download(name.url,name.artist[0]+"-"+str(name.name)+".m4a")
    os.system("ffmpeg -i " +name.artist[0]+"-"+str(name.name) + ".m4a -vn -ar 44100 -ac 2 -ab 128k -f mp3 " + name.artist[0]+"-"+str(name.name) + ".mp3")
    os.remove(name.artist[0]+"-"+str(name.name)+".m4a")'''
    os.system("wget "+name.url+" -o"+name.artist[0]+"-"+remove(name.name) + ".m4a")
    os.system("ffmpeg -i " +name.artist[0]+"-"+remove(name.name) + ".m4a -vn -ar 44100 -ac 2 -ab 128k -f mp3 " + name.artist[0]+"-"+remove(name.name) + ".mp3")
    os.remove(name.artist[0]+"-"+remove(name.name)+".m4a")
musiclist = cloudmusic.getMusic(id)
print(musiclist.url)
'''wget.download(musiclist.url, musiclist.artist[0] + "-" + musiclist.name + ".m4a")
os.system("ffmpeg -i " + musiclist.artist[0] + "-" + musiclist.name + ".m4a -vn -ar 44100 -ac 2 -ab 256k -f mp3 " +
          musiclist.artist[0] + "-" + musiclist.name + ".mp3")
os.remove(musiclist.artist[0] + "-" + musiclist.name + ".m4a")
'''
#for music in musiclist:
#    print(music.artist[0] + " " + music.name)
    # download_url = 'https://music.163.com/song/media/outer/url?id=' + str(music.id) + '.mp3'
    # os.system("wget "+download_url+" "+music.name+".mp3 ")

# https://raw.githubusercontent.com/pojiezhiyuanjun/freev2/master/1219.txt
# https://cdn.jsdelivr.net/gh/changfengoss/pub@main/data/2021_12_20/bxBnqF.txt