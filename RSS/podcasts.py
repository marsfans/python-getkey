import requests
from mutagen.id3 import ID3,TIT2,TPE1,TPE2,TALB,APIC,TRCK,TYER,COMM
from mutagen.mp3 import MP3
from mutagen.mp4 import MP4,MP4Cover
from prettytable import PrettyTable
from podcasts_data import rss_data,show_All,add_show
from downloads import downloads


headers={
	'authorization': 'Bearer eyJhbGciOiJFUzI1NiIsInR5cCI6IkpXVCIsImtpZCI6IkNSRjVITkJHUFEifQ.eyJpc3MiOiI4Q1UyNk1LTFM0IiwiaWF0IjoxNjYwMTYwNDA5LCJleHAiOjE2Njc0MTgwMDksInJvb3RfaHR0cHNfb3JpZ2luIjpbImFwcGxlLmNvbSJdfQ.RwgwhE35rgdzrA6--e_u_daVv9FD658fzDHsdoglbU6cNgK3cuCatGN1O8U9Jn-5Gjdzvf9ktUR46VbVgUJqvw',
	'origin': 'https://podcasts.apple.com',
	'referer': 'https://podcasts.apple.com',
	'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/98.0.4758.102 Safari/537.36'
}
proixes={
	'http':'http://127.0.0.1:1082'
}
def tags(song_name, artist, album, types, pic=None,year=None,track=None,tracks=None,desc=None,grp=None,website_url=None,catg=None,egid=None,cprt=None):
    if types == 'mp3':
        m=MP3(song_name+'.'+types,ID3=ID3)
        if 'png' in pic:
        	mime='image/png'
        else:
        	mime='image/jpeg'
        picure=requests.get(pic).content
        m['TIT2']=TIT2(encoding=3,text=song_name)
        m['TPE1'] = TPE1(encoding=3, text=artist)
        m['TPE2'] =TPE2(encoding=3,text=artist)
        m['TALB'] =TALB(encoding=3,text=album)
        m['APIC'] =APIC(encoding=3,mime=mime,type=3,desc=song_name,data=picure)
        m['TRCK']=TRCK(encoding=3,text=track)
        m['TYER']=TYER(encoding=3,text=year)
        m['COMM']=COMM(encoding=3,desc=desc,text=desc)
        m.save()
    else:
        m = MP4(song_name + '.' + types)
        m['aART'] = artist
        m['\xa9ART'] = artist
        m['\xa9nam'] = song_name
        m['\xa9alb'] = album
        m['\xa9day']=year
        m['trkn']=[(int(track),tracks)]
        m['\xa9cmt']=desc
        m['purl']=website_url
        m['egid']=egid
        m['catg']=catg
        m['cprt']=cprt
        m['\xa9grp']=grp
        imagedata = requests.get(pic).content
        if 'png' in pic:
        	m['covr']=[MP4Cover(imagedata,imageformat=MP4Cover.FORMAT_PNG)]
        else:
        	m['covr']=[MP4Cover(imagedata,imageformat=MP4Cover.FORMAT_JPEG)]
        m.save()
print(show_All())
keys = input('输入要下载的节目(1.添加电台)：')
if keys=='1':
    add_show()
    exit()
else:
    pass
try:
	url=rss_data(keys)
except UnboundLocalError:
	print('没有找到，请添加！')
	exit()
infos={'data':[]}
while True:
	js=requests.get(url,headers=headers).json()
	# print(js)
	data=js['data']
	# print(data)
	for i in data:
		mid=i['id']
		mtype=i['type']
		try:
			pic_url=i['attributes']['artwork']['url'][:-14]+'/900x0w'
			artistname=i['attributes']['artistName']
			name=i['attributes']['name'].replace('|',' ')
			date=i['attributes']['releaseDateTime']
			guid=i['attributes']['guid']
			genre=i['attributes']['genreNames'][0]
			website_url=i['attributes']['websiteUrl']
			assetUrl=i['attributes']['assetUrl']
			desc=i['attributes']['description']['standard']
			copyright=i['attributes']['copyright']
		except KeyError:
			pic_url,artistname,date,guid,genre,website_url,desc,copyright=None,None,None,None,None,None,None,None
		# print(name)
		infos['data'].append({'id':mid,'type':mtype,'artistname':artistname,'name':name,'copyright':copyright,'date':date,'guid':guid,'website_url':website_url,'assetUrl':assetUrl,'pic_url':pic_url,'genre':genre,'desc':desc})
	try:
		nexts=js['next']
	except KeyError:
		break
	url='https://amp-api.podcasts.apple.com'+nexts
new_list=infos['data']
print(keys)
ind=0
table=PrettyTable(['数量','标题','播客主','日期'])
for i in new_list:
	ind=ind+1
	table.add_row([ind,i['name'],i['artistname'],i['date']])
print(table)
while True:
	index=input('你要下载那个(q为退出):')
	if index=='q':
		exit()
	ts=new_list[int(index)-1]
	if 'png' in ts['pic_url']:
		picUrl=ts['pic_url']+'.png'
	else:
		picUrl=ts['pic_url']+'.jpeg'
	if ts['assetUrl']!=None:
		if 'm4a' in ts['assetUrl']:
			types='m4a'
		else:
			types='mp3'
		downloads(ts['assetUrl'],ts['name'].replace(':',''),types)
		tags(ts['name'].replace(':',''),ts['artistname'],keys,types,pic=picUrl,year=ts['date'],track=index,tracks=len(new_list),desc=ts['desc'],grp=ts['genre'],website_url=ts['website_url'],catg=ts['type'],egid=ts['guid'],cprt=ts['copyright'])
	else:
		pass
