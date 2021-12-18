import wget
import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/69.0.3497.100 Safari/537.36"
}


def lizhiDW():
    link = input("请输入荔枝链接:")  # https://www.lizhifm.com/user/2513816802261356588/
    res = requests.get(url=link, headers=headers).text
    soup = BeautifulSoup(res, "lxml")
    so = soup.find_all("a", class_="audio-list-item")
    # pd = soup.find_all("p", class_="aduioTime")
    uls = soup.find("ul", class_="js-audio-list")
    jishu = uls.select('a')
    pd = uls.select('.aduioTime')
    title = uls.select('.audioName')
    j = 0
    for i in title:
        print(
            "[" + str(j) + "]" + i.text + "-" + pd[j].text[0:4] + "年" + pd[j].text[5:7] + "月" + pd[j].text[8:10] + "日")
        print("https://cdn5.lizhi.fm/audio/" + pd[j].text[0:4] + "/" + pd[j].text[5:7] + "/" + pd[j].text[8:10] + "/" +
              jishu[j].attrs['data-id'] + "_hd.mp3")
        j = j + 1
''' sel = input("请输入要下载第几个:")
    wget.download(
        'https://cdn5.lizhi.fm/audio/' + str(pd[int(sel)].text[0:4]) + '/' + str(pd[int(sel)].text[5:7]) + '/' + str(
            pd[int(sel)].text[8:10]) + '/' + str(jishu[int(sel)].attrs['data-id']) + '_hd.mp3',
        '/home/ecd_fans_147010355062245/Downloads/' + str(title[int(sel)].text) + '.mp3')
    print("下载完成")
'''

lizhiDW()
