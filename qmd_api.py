# -*- coding: utf-8 -*-
import base64
import requests
import os
import json
from pyDes import des, PAD_PKCS5, CBC

# 加解密工具


def decryptAndSetCookie(text: str):
    replace = text.replace("-", "").replace("|", "")

    if len(replace) < 10 or replace.find("%") == -1:
        return False

    split = replace.split("%")
    key = split[0]
    qq = str(decryptDES(split[1], key[0:8]), "utf-8")
    if len(qq) < 8:
        qq += "QMD"
    mkey = str(decryptDES(key, qq[0:8]), "utf-8")
    return mkey, qq   # 用对象的encrypt方法加密


# des解密
def decryptDES(strs: str, key: str): return des(
    key, CBC, key, padmode=PAD_PKCS5).decrypt(base64.b64decode(str(strs)))


# des加密
def encryptDES(text: str, key: str): return str(base64.b64encode(
    des(key, CBC, key, padmode=PAD_PKCS5).encrypt(text)), 'utf-8')


# 加密字符串
def encryptText(text: str, qq: str):
    key = ("QMD"+qq)[0:8]
    return encryptDES(text, key)


# 解密字符串
def decryptText(text: str, qq: str): return str(decryptDES(
    text.replace("-", ""), ("QMD" + qq)[0:8]), 'utf-8')


def getHead():
    return {
        'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/70.0.3538.77 Safari/537.36',
        'content-type': 'application/json; charset=UTF-8',
        "referer": "https://y.qq.com/portal/profile.html"
    }


sess = requests.Session()


def clear():
    print('\033c', end='')


def buildSearchContent(song='', page=1, page_per_num=20):
    return {
        "comm": {"ct": "19", "cv": "1845"},
        "music.search.SearchCgiService": {
            "method": "DoSearchForQQMusicDesktop",
            "module": "music.search.SearchCgiService",
            "param": {"query": song, "num_per_page": page_per_num, "page_num": page}
        }
    }


def searchMusic(key="", page=1):
    # base url
    url = "https://u.y.qq.com/cgi-bin/musicu.fcg"
    # base data content from qqmusic pc-client-apps
    data = buildSearchContent(key, page)
    data = json.dumps(data, ensure_ascii=False)
    data = data.encode('utf-8')
    res = sess.post(url, data, headers=getHead())
    jsons = res.json()
    
    # 开始解析QQ音乐的搜索结果
    res = jsons['music.search.SearchCgiService']['data']
    list = res['body']['song']['list']
    meta = res['meta']

    # 数据清洗,去掉搜索结果中多余的数据
    list_clear = []
    for i in list:
        list_clear.append({
            'album': i['album'],
            'docid': i['docid'],
            'id': i['id'],
            'mid': i['mid'],
            'name': i['title'],
            'singer': i['singer'],
            'time_public': i['time_public'],
            'title': i['title'],
            'file': i['file'],
            'index_album':i['index_album']
        })

    # rebuild json
    # list_clear: 搜索出来的歌曲列表
    # {
    #   size 搜索结果总数
    #   next 下一搜索页码 -1表示搜索结果已经到底
    #   cur  当前搜索结果页码
    # }
    return list_clear
    # , {
    #     'size': meta['sum'],
    #     'next': meta['nextpage'],
    #     'cur': meta['curpage']
    # }


def getCookie():
    uid = "822a3b85-a5c9-438e-a277-a8da412e8265"
    systemVersion = "1.7.2"
    versionCode = "76"
    deviceBrand = "360"
    deviceModel = "QK1707-A01"
    appVersion = "7.1.2"
    encIP = encryptText(
        f'{uid}{deviceModel}{deviceBrand}{systemVersion}{appVersion}{versionCode}', "F*ckYou!")

    u = 'http://8.136.185.193/api/Cookies'
    d = f'\{{"appVersion":"{appVersion}","deviceBrand":"{deviceBrand}","deviceModel":"{deviceModel}","ip":"{encIP}","systemVersion":"{systemVersion}","uid":"{uid}","versionCode":"{versionCode}"\}}'.replace(
        "\\", "")

    ret = sess.post(u, d, headers={
        'Content-Type': 'application/json;  charset=UTF-8'
    })
    return ret.text


def getDownloadLink(fileName):
    u = 'http://8.136.185.193/api/MusicLink/link'
    d = f'"{encryptText(fileName, mqq_)}"'
    ret = sess.post(
        u, d, headers={
            "Content-Type": "application/json;charset=utf-8"
        })
    return ret.text


def getMusicFileName(code, mid, format): return f'{code}{mid}.{format}'


def getQQServersCallback(url, method=0, data={}):
    global mqq_
    global mkey_
    d = json.dumps(data, ensure_ascii=False)
    h = {
        'referer': 'https://y.qq.com/portal/profile.html',
        'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/70.0.3538.77 Safari/537.36',
        'cookie': f'qqmusic_key={mkey_};qqmusic_uin={mqq_};',
        'content-type': 'application/json; charset=utf-8'
    }
    if method == 0:
        d = sess.get(url, headers=h)
    else:
        d = sess.post(url, d, headers=h)
    return d


def getMediaLyric(mid):
    d = getQQServersCallback(
        f'https://c.y.qq.com/lyric/fcgi-bin/fcg_query_lyric_new.fcg?songmid={mid}&g_tk=5381')
    d = d.text  # MusicJsonCallback(...)
    d = d[18:-1]
    return json.loads(d)


def parseSectionByNotFound(filename, songmid):
    d = getQQServersCallback('https://u.y.qq.com/cgi-bin/musicu.fcg', 1, {"comm": {"ct": "19", "cv": "1777"}, "queryvkey": {"method": "CgiGetVkey", "module": "vkey.GetVkeyServer",                                 "param": {
        "uin": mqq_,
        "guid": "QMD50",
        "referer": "y.qq.com",
        "songtype": [1],
        "filename": [filename], "songmid": [songmid]
    }}})
    d = d.json()
    vkey = d['queryvkey']['data']['midurlinfo'][0]['purl']
    return vkey


mkey_ = ""
mqq_ = ""


def downSingle(prefix,mid,media_mid,extra):
    # songmid = it['mid']
    file = getMusicFileName(prefix, media_mid, extra)
    # log = f"{it['singer']} - {it['title']} [{it['notice']}] {round(int(it['size'])/1024/1024,2)}MB - {file}"
    # print(f'正在下载 | {it["album"]} / {log}')
    link = getDownloadLink(file)
    if link.find('qqmusic.qq.com') == -1:
        if link.find('"title":"Not Found"') != -1:
            # 开始第二次解析
            vkey = parseSectionByNotFound(file, mid)
            if vkey == '':
                # print(f"找不到资源文件! 解析歌曲下载地址失败！{log}")
                return None
            link = f'http://ws.stream.qqmusic.qq.com/{vkey}&fromtag=140'
        else:
            # print(f"无法加载资源文件！解析歌曲下载地址失败！{log}")
            return None
    return link

    # # prepare
    # localFile = f"{it['singer']} - {it['title']}.{it['extra']}".replace(
    #     "/", "\\")
    # localLrcFile = f"{it['singer']} - {it['title']}.lrc".replace(
    #     "/", "\\")
    # mShower = localFile
    # my_path = download_home+it['singer']+'/'

    # if not onlyShowSingerSelfSongs:
    #     if not os.path.exists(my_path):
    #         os.mkdir(f"{my_path}")
    # my_path = f"{my_path}{it['album']}"
    # if not os.path.exists(my_path):
    #     os.mkdir(f"{my_path}")
    # localFile = os.path.join(my_path, f"{localFile}")
    # localLrcFile = os.path.join(my_path, f"{localLrcFile}")

    # # 下载歌词
    # if not os.path.exists(localLrcFile):
    #     print(f"本地歌词文件不存在,准备自动下载: {localLrcFile}.")
    #     lyric = getMediaLyric(songmid)  # lyric trans
    #     if int(lyric['retcode']) == 0:
    #         # "retcode": 0,
    #         # "code": 0,
    #         # "subcode": 0,

    #         # {'retcode': -1901, 'code': -1901, 'subcode': -1901}
    #         # 外语歌曲有翻译 但是👴不需要！
    #         lyric = base64.b64decode(lyric['lyric'])
    #         with open(localLrcFile, 'wb') as code:
    #             code.write(lyric)
    #             code.flush()
    #     else:
    #         print(f"歌词获取失败!服务器上搜索不到此首 [{it['singer']} - {it['title']}] 歌曲歌词!")

    # # 下载歌曲
    # if os.path.exists(localFile):
    #     if os.path.getsize(localFile) == int(it['size']):
    #         print(f"本地已下载,跳过下载 [{it['album']} / {mShower}].")
    #         return True
    #     else:
    #         print(
    #             f"本地文件尺寸不符: {os.path.getsize(localFile)}/{int(it['size'])},开始覆盖下载 [{mShower}].")

    # f = sess.get(link)
    # with open(localFile, 'wb') as code:
    #     code.write(f.content)
    #     code.flush()

    # return True


def parseList(types):
    code = ""
    format = ""
    qStr = ""
    fsize = 0
    
    if types == '1':
        # 高解析无损音质
        code = "RS01"
        format = "flac"
        qStr = "高解析无损 Hi-Res"
    elif types == '2':
        isEnc = False  # 这句代码是逆向出来的 暂时无效
        if(isEnc):
            code = "F0M0"
            format = "mflac"
        else:
            code = "F000"
            format = "flac"
        qStr = "无损品质 FLAC"
    elif types != '3':
        code = "M800"
        format = "mp3"
        qStr = "超高品质 320kbps"
    elif types == '4':
        isEnc = False  # 这句代码是逆向出来的 暂时无效
        if(isEnc):
            code = "O6M0"
            format = "mgg"
        else:
            code = "O600"
            format = "ogg"
        qStr = "高品质 OGG"
    elif types == '5':
        isEnc = False  # 这句代码是逆向出来的 暂时无效
        if(isEnc):
            code = "O4M0"
            format = "mgg"
        else:
            code = "M500"
            format = "mp3"
        qStr = "标准品质 128kbps"
    elif types == '6':
        code = "C400"
        format = "m4a"
        qStr = "低品质 96kbps"
    return code,format,qStr
    


def _main():
    global mkey_
    global mqq_

    cookie = getCookie()

    mkey, qq = decryptAndSetCookie(cookie)
    mkey_ = mkey
    mqq_ = qq

    # 根据文件名获取下载链接
    # getDownloadLink("RS01003w2xz20QlUZt.flac")

    # filename = "ID9TZr-ensC/-rJ2t6-atFsm+sRG+2S6CqS"
    # filename = decryptText(filename, qq)
    # # 解密后 RS01 003w2xz20QlUZt . flac

    target=input("关键词：")
    lists = searchMusic(target)
    # lists, songs = parseList(lists, target)
    # print(songs)   
    for li in lists:
        print(li)
        title=li['title']
        singer=li['singer'][0]['name']
        album=li['album']['name']
        print(f'{title}\t{singer}\t{album}')
        types=input('选择类型:')
        if types=='q':
            break
        pa=parseList(types)
        mid=li['mid']
        media_mid=li['file']['media_mid']
        print(mid,media_mid)
        # it = songs[int(op)-1]
        print(downSingle(pa[0],mid,media_mid,pa[1]))
        # print("下载完成!")

def geturl(prefix,mid,media_mid,extra):
    global mkey_
    global mqq_
    cookie = getCookie()
    mkey, qq = decryptAndSetCookie(cookie)
    mkey_ = mkey
    mqq_ = qq
    # print(prefix,mid,media_mid,extra)
    return downSingle(prefix,mid,media_mid,extra)

# print(searchMusic("你的名字"))