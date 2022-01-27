import wget
import requests
import re
from bs4 import BeautifulSoup
import datetime
import os
from lizhi_data import a

headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36' }


def lizhiDW():
    keys=input('请输入链接：')#https://www.lizhifm.com/user/2513816802261356588    # https://www.lizhifm.com/user/2376944
    link=a(keys)
    if link!=None:
        print('')
    else:
        exit()
    link_ids=link.replace('https://www.lizhifm.com/user/','')
    #print(link_ids)
    link = 'https://www.lizhi.fm/user/'+link_ids
    res = requests.get(url=link, headers=headers).text
    #print(res)
    soup = BeautifulSoup(res, "lxml")
    titles=soup.find("h1",class_="user-info-name")
    number=soup.find("div",class_="box-title-with-radio-controller").text
    numbers=re.findall("声音列表\（(.*?)\）",number)
    isfile=os.path.exists(titles.text+'.txt')
    if isfile==True:
        os.remove(titles.text+'.txt')
    print(numbers)
    numbers=int(numbers[0])
    if numbers%10==0:
        nub=int(numbers/10)
    else:
        nub=int(numbers/10)+1
    print(titles.text)
    for s in range(1,nub+1):
        sm='https://www.lizhi.fm/user/'+link_ids+'/p/'+str(s)+'.html'
        res1=requests.get(url=sm,headers=headers).text
        soup1=BeautifulSoup(res1,"lxml")
        so = soup1.find_all("a", class_="audio-list-item")
        # pd = soup1.find_all("p", class_="aduioTime")
        indexs=soup1.find_all("span",class_="radio-list-item-index")
        uls = soup1.find("ul", class_="js-audio-list")
        jishu = uls.select('a')
        pd = uls.select('.aduioTime')
        title = uls.select('.audioName')
        j = 0
        for i in title:
            nyr=pd[j].text[0:10]
            play_title=indexs[j].text + "." + i.text + "-" + pd[j].text[0:4] + "年" + pd[j].text[5:7] + "月" + pd[j].text[8:10] + "日"
            play_url="https://cdn5.lizhi.fm/audio/" + nyr.replace('-','/') + "/" +jishu[j].attrs['data-id'] + "_hd.mp3"
            with open(titles.text+'.txt','a+',encoding='utf-8') as f:
                    f.write(play_title+'\n'+play_url+'\n')
            '''for i in range(5):
                play_url="https://cdn5.lizhi.fm/audio/" + nyr.replace('-','/') + "/" +jishu[j].attrs['data-id'] + "_hd.mp3"
                res=requests.get(play_url)
                if res.status_code==200:
                    print(play_title+"\n"+play_url)
                    with open(titles.text+'.txt','a+',encoding='utf-8') as f:
                        f.write(play_title+'\n'+play_url+'\n')
                    break
                else:
                    a=datetime.datetime.strptime(nyr,"%Y-%m-%d").date()
                    nyr=(a+datetime.timedelta(days=-1)).strftime("%Y-%m-%d")'''
            j = j + 1
            
    f.close()
        
        #print(int(int(numbers[0])/10))
    ''' sel = input("请输入要下载第几个:")
        wget.download(
            'https://cdn5.lizhi.fm/audio/' + str(pd[int(sel)].text[0:4]) + '/' + str(pd[int(sel)].text[5:7]) + '/' + str(
                pd[int(sel)].text[8:10]) + '/' + str(jishu[int(sel)].attrs['data-id']) + '_hd.mp3',
            '/home/ecd_fans_147010355062245/Downloads/' + str(title[int(sel)].text) + '.mp3')
        print("下载完成")
    '''

lizhiDW()
