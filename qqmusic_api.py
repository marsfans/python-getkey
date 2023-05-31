import time
import base64
import requests
import json
import random
import re
import math
import hashlib

import zlib
from hashlib import md5
from Crypto.Cipher import AES


def _get_sign(data):
# zza+一段随机的小写字符串，由小写字母和数字组成，长度为10-16位+CJBPACrRuNy7和data取md5。
    st = 'abcdefghijklmnopqrstuvwxyz0123456789'
    count = (math.floor(random.randint(10, 16)))
    sign = 'zza'
    for i in range(count):
        sign += st[math.floor(random.randint(0, 35))]
    s = 'CJBPACrRuNy7' + data
    s_md5 = hashlib.md5(s.encode('utf-8')).hexdigest()
    sign += s_md5
    return sign

class QQ_Music:
	def __init__(self):
		self._headers = {
			'Accept': '*/*',
			'Accept-Encoding': 'gzip, deflate, br',
			'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
			'Referer': 'https://y.qq.com/',
			'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_3_1 like Mac OS X; zh-CN) AppleWebKit/537.51.1 ('
			              'KHTML, like Gecko) Mobile/17D50 UCBrowser/12.8.2.1268 Mobile AliApp(TUnionSDK/0.1.20.3) '
		}
		self._cookies = {}

	def set_cookie(self, cookie):  # 网页Cookie转换到Python字典格式
		list_ret = {}
		cookie_list = cookie.split('; ')  # 分隔符
		for i in range(len(cookie_list)):
			list_1 = cookie_list[i].split('=')  # 分割等于后面的值
			list_ret[list_1[0]] = list_1[1]  # 加入字典
		return list_ret

	def get_music_url(self, music_mid):  # 通过Mid获取音乐播放URL
		uin = ''.join(random.sample('1234567890', 10))  # UIN基本不校验,长度10就行,如果请求正常这是你的QQ号
		data = {
			"req": {
				"module": "CDN.SrfCdnDispatchServer",
				"method": "GetCdnDispatch",
				"param": {
					"guid": "1535153710",
					"calltype": 0,
					"userip": ""
				}
			},
			"req_0": {
				"module": "vkey.GetVkeyServer",
				"method": "CgiGetVkey",
				"param": {
					"guid": "1535153710",
					"songmid": [music_mid],
					"songtype": [0],
					"uin": uin,
					"loginflag": 1,
					"platform": "20",
				}
			},
			"comm": {
				"uin": uin,
				"format": "json",
				"ct": 24,
				"cv": 0
			}
		}
		ret = json.loads(requests.get('https://u.y.qq.com/cgi-bin/musicu.fcg?data={}'.format(json.dumps(data)),
		                              headers=self._headers, cookies=self._cookies).text)
		if ret['code'] == 500001:  # 如果返回500001表示提交的数据有问题或Cookie过期之类的(解析绿钻歌曲你不是绿钻也有可能给你这个)
			return 'Error'
		return 'https://dl.stream.qqmusic.qq.com/{}'.format(ret['req_0']['data']['midurlinfo'][0]['purl'])

	def get_music_info(self, music_id):  # 通过音乐的ID获取歌曲信息
		uin = ''.join(random.sample('1234567890', 10))
		data = {"comm": {"cv": 4747474, "ct": 24, "format": "json", "inCharset": "utf-8", "outCharset": "utf-8",
		                 "notice": 0, "platform": "yqq.json", "needNewCode": 1, "uin": uin,
		                 "g_tk_new_20200303": 708550273, "g_tk": 708550273},
		        "req_1": {"module": "music.trackInfo.UniformRuleCtrl", "method": "CgiGetTrackInfo",
		                  "param": {"ids": [music_id], "types": [0]}}}
		ret = json.loads(requests.get(url='https://u.y.qq.com/cgi-bin/musicu.fcg?data={}'.format(json.dumps(data)),
		                              headers=self._headers, cookies=self._cookies).text)
		if ret['code'] == 500001:  # 如果返回500001代表提交的数据有问题
			return 'Error'
		return ret['req_1']['data']['tracks']  # 直接返回QQ音乐服务器返回的结果,和搜索返回的感觉差不多,直接返回tracks数组\

	def get_album_info(self, album_mid):  # 获取专辑信息
		uin = ''.join(random.sample('1234567890', 10))  # 和音乐的那个一样,uin随机10个数字就行
		data = {"comm": {"cv": 4747474, "ct": 24, "format": "json", "inCharset": "utf-8", "outCharset": "utf-8",
		                 "notice": 0, "platform": "yqq.json", "needNewCode": 1, "uin": uin,
		                 "g_tk_new_20200303": 708550273, "g_tk": 708550273},
		        "req_1": {"module": "music.musichallAlbum.AlbumInfoServer", "method": "GetAlbumDetail",
		                  "param": {"albumMid": album_mid}}}
		resp = json.loads(requests.get(url='https://u.y.qq.com/cgi-bin/musicu.fcg?data={}'.format(json.dumps(data)),
		                               headers=self._headers, cookies=self._cookies).text)
		if resp['code'] == 500001:  # 如果返回500001代表提交的数据有问题
			return 'Error'
		return resp

	def search_music(self, name, types, limit=20):  # 搜索歌曲,name歌曲名,limit返回数量,(t: 0：单曲，2：歌单，3:用户 ,7：歌词，8：专辑，9：歌手，12：mv)
		return requests.get(url='https://c.y.qq.com/soso/fcgi-bin/client_search_cp', params={
			'w': name,
			't': types,
			'n': limit,
			'page': 1,
			'cr': 1,
			'new_json': 1,
			'format': 'json',
			'platform': 'yqq.json'
		}, timeout=1, headers=self._headers).json()#['data']['song']['list']

	def get_playlist_info(self, playlist_id):  # 通过歌单ID获取歌单信息,songList返回的内容和搜索返回的差不多
		return json.loads(str(re.findall('window.__INITIAL_DATA__ =(.*?)</script>',
		                                 requests.get(url='https://y.qq.com/n/ryqq/playlist/{}'.format(playlist_id),
		                                              headers=self._headers,
		                                              cookies=self._cookies).text)[0]).replace('undefined',
		                                                                                       '"undefined"'))

	def get_playlist_info_num(self, playlist_id, song_num):  # 逐个获取歌单ID内容
		data = {
			"req_0": {
				"module": "srf_diss_info.DissInfoServer",
				"method": "CgiGetDiss",
				"param": {
					"disstid": playlist_id,
					"onlysonglist": 1,
					"song_begin": song_num,
					"song_num": 15
				}
			},
			"comm": {
				"g_tk": 865217452,
				"uin": ''.join(random.sample('1234567890', 10)),
				"format": "json",
				"platform": "h5"
			}
		}
		resp = json.loads(requests.get(url='https://u.y.qq.com/cgi-bin/musicu.fcg?data={}'.format(json.dumps(data)),
		                               headers=self._headers, cookies=self._cookies).text)
		if resp['code'] == 500001:  # 如果返回500001代表提交的数据有问题
			return 'Error'
		return resp

	def get_recommended_playlist(self):  # 获取QQ音乐推荐歌单,获取内容应该和Cookie有关
		return json.loads(str(re.findall('window.__INITIAL_DATA__ =(.*?)</script>',
		                                 requests.get(url='https://y.qq.com/n/ryqq/category',
		                                              headers=self._headers,
		                                              cookies=self._cookies).text)[0]).replace('undefined',
		                                                                                       '"undefined"'))

	def get_lyrics(self, mid):  # 获取歌曲歌词信息
		return base64.b64decode(
			requests.get(url='https://c.y.qq.com/lyric/fcgi-bin/fcg_query_lyric_new.fcg?_={}'
			                 '&format=json&loginUin={}&songmid={}'.format(time.time(),
			                                                              ''.join(random.sample('1234567890', 10)),
			                                                              mid),
			             headers=self._headers, cookies=self._cookies).json()['lyric']).decode('utf-8')

	def get_radio_info(self):  # 获取个性电台信息
		return json.loads(str(re.findall('window.__INITIAL_DATA__ =(.*?)</script>',
		                                 requests.get(url='https://y.qq.com/n/ryqq/radio',
		                                              headers=self._headers,
		                                              cookies=self._cookies).text)[0]).replace('undefined',
		                                                                                       '"undefined"'))

	def get_toplist_music(self):
		return json.loads(re.compile('firstPageData\\s=(.*?)\n').findall(
			requests.get(url='https://i.y.qq.com/n2/m/share/details/toplist.html?ADTAG=ryqq.toplist&type=0&id=4',
			             headers=self.headers).text)[0])

	def get_mv_url(self, vid):  # 获取MV信息,下载地址
		data = {"comm": {"ct": 6, "cv": 0, "g_tk": 1366999994, "uin": ''.join(random.sample('1234567890', 10)),
		                 "format": "json", "platform": "yqq"},
		        "mvInfo": {"module": "video.VideoDataServer", "method": "get_video_info_batch",
		                   "param": {"vidlist": [vid],
		                             "required": ["vid", "type", "sid", "cover_pic", "duration", "singers",
		                                          "new_switch_str", "video_pay", "hint", "code", "msg", "name", "desc",
		                                          "playcnt", "pubdate", "isfav", "fileid", "filesize", "pay",
		                                          "pay_info", "uploader_headurl", "uploader_nick", "uploader_uin",
		                                          "uploader_encuin"]}},
		        "mvUrl": {"module": "music.stream.MvUrlProxy", "method": "GetMvUrls",
		                  "param": {"vids": [vid], "request_type": 10003, "addrtype": 3, "format": 264}}}
		return requests.post(url='https://u.y.qq.com/cgi-bin/musicu.fcg', data=json.dumps(data), timeout=1,
		                     headers=self._headers).json()
	def get_song_url_v2(self, song_mid, media_id, quality):
		headers={
			'referer': 'https://y.qq.com/',
			'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/103.0.0.0 Safari/537.36',
			'cookie': 'pgv_pvi=4494215168; RK=jSDpnzsjc0; ptcz=c30876d675c93284c369a93ebaee31709ce5286fdd5a9b2a5f90ea7dd9b70235; pgv_pvid=183073198; tvfe_boss_uuid=13ad967377ae1463; o_cookie=212420081; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%221808cd30f3d378-0591f1d019d8878-594f2612-2073600-1808cd30f3e8a0%22%2C%22first_id%22%3A%22%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E8%87%AA%E7%84%B6%E6%90%9C%E7%B4%A2%E6%B5%81%E9%87%8F%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fwww.baidu.com%2Flink%22%7D%2C%22%24device_id%22%3A%221808cd30f3d378-0591f1d019d8878-594f2612-2073600-1808cd30f3e8a0%22%7D; fqm_pvqid=eb74067b-7adb-4304-b0bd-80d93fc120bb; ts_uid=9733827148; tmeLoginType=2; euin=owni7wCqowEFov**; fqm_sessionid=ddb879ed-b1d0-4337-b4c1-f250651fef00; pgv_info=ssid=s4289702350; ts_last=y.qq.com/; _qpsvr_localtk=0.7878332694605619; login_type=1; qm_keyst=Q_H_L_5O23xFx7BVNhc3RS2k7i6hnnGvkhMKYJ5EmNPnbAiki4Bg7YASo8Qiw; wxopenid=; psrf_musickey_createtime=1678946698; qqmusic_key=Q_H_L_5O23xFx7BVNhc3RS2k7i6hnnGvkhMKYJ5EmNPnbAiki4Bg7YASo8Qiw; wxunionid=; psrf_qqrefresh_token=B347F3580BC3E003C8FF7671419326D3; psrf_qqaccess_token=9400D4B26DE4CF6A2133E2D17795AA78; wxrefresh_token=; qm_keyst=Q_H_L_5O23xFx7BVNhc3RS2k7i6hnnGvkhMKYJ5EmNPnbAiki4Bg7YASo8Qiw; psrf_qqopenid=71DB52EE65876095A7BF12E2F2E4818C; psrf_qqunionid=F3B148694B5AFFCF5130F72F73E64A4C; psrf_access_token_expiresAt=1686722698; uin=2036692981'
		}
		switcher={'RS01':'flac','F000': 'flac','A000': 'ape','M800': 'mp3','C600': 'm4a','M500': 'mp3'}
		uin = ''.join(random.sample('1234567890', 10))
		guid = "1535153710"
		filename = '{}{}.{}'.format(quality, media_id, switcher.get(quality))
		data = {
		    "req_0": {
		        "module": "vkey.GetVkeyServer",
		        "method": "CgiGetVkey",
		        "param": {
		            "filename": [filename],
		            "guid": guid,
		            "songmid": [song_mid],
		            "songtype": [0],
		            "uin": str(uin),  # NOTE: must be a string
		            "loginflag": 1,
		            "platform": "20"
		        }
		    },
		    "comm": {
		        "uin": str(uin),
		        "format": "json",
		        "ct": 19,
		        "cv": 0
		    }
		}
		data_str = json.dumps(data)
		sign = _get_sign(data_str)
		params = {
		    'sign': sign,
		    'g_tk': 5381,
		    'loginUin': '',
		    'hostUin': 0,
		    'format': 'json',
		    'inCharset': 'utf8',
		    'outCharset': 'utf-8¬ice=0',
		    'platform': 'yqq.json',
		    'needNewCode': 0,
		    'data': data_str
		}
		url = 'https://u.y.qq.com/cgi-bin/musicu.fcg'
		# TODO: 似乎存在一种有效时间更长的cookies, https://github.com/PeterDing/chord
		resp = requests.get(url, params=params,headers=headers)
		js = resp.json()
		midurlinfo = js['req_0'].get('data', {}).get('midurlinfo')
		if midurlinfo and midurlinfo[0]['purl']:
		    return 'http://isure.stream.qqmusic.qq.com/{}'.format(midurlinfo[0]['purl'])
		return ''
	@property
	def headers(self):
		return self._headers



# des解密
def decryptDES(strs: str, key: str): return des(
    key, CBC, key, padmode=PAD_PKCS5).decrypt(base64.b64decode(str(strs)))


# des加密
def encryptDES(text: str, key: str): return str(base64.b64encode(
    des(key, CBC, key, padmode=PAD_PKCS5).encrypt(text)), 'utf-8')


# 加密字符串
def encryptText(text: str, qq: str):
    key = (qq)[0:8]
    return encryptDES(text, key)


# 解密字符串
def decryptText(text: str, qq: str): return str(decryptDES(
    text.replace("-", ""), (qq)[0:8]), 'utf-8')


def AESEncrypt(data: str, key: str):
    password = key.encode("utf-8")  # 秘钥，b就是表示为bytes类型
    aes = AES.new(password, AES.MODE_ECB)  # 创建一个aes对象
    # AES.MODE_ECB 表示模式是ECB模式
    text = pad(AES.block_size, data)
    text = text.encode("utf-8")  # 需要加密的内容，bytes类型
    en_text = aes.encrypt(text)  # 加密明文
    return en_text


def pad(length, text):
    """
    填充函数，使被加密数据的字节码长度是block_size的整数倍
    """
    return text + (length - len(text) % length) * chr(length - len(text) % length)

hexs = [a for a in "0123456789abcdef"]


def hex2Str(hx: str):
    a = hx.lower()
    length = int(len(a) / 2)
    bt = bytearray()
    for i in range(0, length - 1):
        i2 = i * 2
        b = int(a[i2:i2 + 2], 16) & 255
        bt.append(b)
    return bytes(bt)


def byte2hex(bt: bytes):
    strs = ""
    for i in bt:
        s = hex(i)[2:].upper()
        if len(s) > 3:
            strs += s[6:]
        elif len(s) < 2:
            strs += '0' + s
        else:
            strs += s
    return strs


def hashMd5(s: str):
    return md5(s.encode("utf-8")).hexdigest()

def testGetLink(qqmusicID='003cI52o4daJJL', platform='qq', quality='sq'):
    # quality = sq hr hq mp3
    t1_MusicID = qqmusicID
    platform = platform
    t2 = quality
    device = 'MI 14 Pro Max'
    osVersion = '27'
    times = str(int(time.time()))
    # f389249d91bd845c9b817db984054cfb 1678713735 6562653262383463363633646364306534333663
    lowerCase = hashMd5("f389249d91bd845c9b817db984054cfb" + times + "6562653262383463363633646364306534333663").lower()

    s6 = "{\\\"method\\\":\\\"GetMusicUrl\\\",\\\"platform\\\":\\\"" + platform + "\\\",\\\"t1\\\":\\\"" + t1_MusicID + "\\\",\\\"t2\\\":\\\"" + t2 + "\\\"}"
    s7 = "{\\\"uid\\\":\\\"\\\",\\\"token\\\":\\\"\\\",\\\"deviceid\\\":\\\"84ac82836212e869dbeea73f09ebe52b\\\",\\\"appVersion\\\":\\\"4.1.0.V4\\\",\\\"vercode\\\":\\\"4100\\\",\\\"device\\\":\\\"" + device + "\\\",\\\"osVersion\\\":\\\"" + osVersion + "\\\"}"
    s8 = "{\n\t\"text_1\":\t\"" + s6 + "\",\n\t\"text_2\":\t\"" + s7 + "\",\n\t\"sign_1\":\t\"" + lowerCase + "\",\n\t\"time\":\t\"" + times + "\",\n\t\"sign_2\":\t\"" + hashMd5(
        s6.replace("\\", "") + s7.replace("\\", "") + lowerCase + times + "NDRjZGIzNzliNzEx").lower() + "\"\n}"

    # 资源大师接口
    # s5 = hashMd5(
    #     "2c6d031981d1b6920fefd537043fd6eb" + time + "6562653262383463363633646364306534333663").lower()
    # s6 = "{\\\"method\\\":\\\"GetMusicUrl\\\",\\\"platform\\\":\\\"" + platform + "\\\",\\\"t1\\\":\\\"" + t1_MusicID + "\\\",\\\"t2\\\":\\\"" + t2 + "\\\"}"
    # s7 = "{\\\"uid\\\":\\\"\\\",\\\"token\\\":\\\"\\\",\\\"deviceid\\\":\\\"84c599d711066ef740eb49109dac9782\\\",\\\"appVersion\\\":\\\"4.0.9.V1\\\",\\\"vercode\\\":\\\"4090\\\",\\\"device\\\":\\\"" + device + "\\\",\\\"osVersion\\\":\\\"" + osVersion + "\\\"}"
    # s8 = "{\n\t\"text_1\":\t\"" + s6 + "\",\n\t\"text_2\":\t\"" + s7 + "\",\n\t\"sign_1\":\t\"" + s5 + "\",\n\t\"time\":\t\"" + time + "\",\n\t\"sign_2\":\t\"" + hashMd5(
    #     s6.replace("\\", "") + s7.replace("\\", "") + s5 + time + "NDRjZGIzNzliNzEx").lower() + "\"\n}"
    # 资源大师接口结束

    s8 = AESEncrypt(s8, "6480fedae539deb2")
    s8 = byte2hex(s8)
    s8 = byte2hex(s8.encode("utf-8")).encode("utf-8")
    s8 = zlib.compress(s8)
    url = [
        "http://app.kzti.top:1030/client/cgi-bin/api.fcg",
        "http://119.91.134.171:1030/client/cgi-bin/api.fcg",
        "http://106.52.68.150:1030/client/cgi-bin/api.fcg"  # 资源大师接口
    ]
    url = url[0]
    header={}
    res = requests.Session().post(url,s8,headers=header)
    try:
        res = zlib.decompress(res.content).decode("utf-8")
    except:
        print("下载失败，无法获取原始文件链接。")
        return "下载失败，无法获取原始文件链接。"
    res = json.loads(res)
    types={'mp3':'mp3','hq':'mp3','sq':'flac','hr':'flac'}
    res['type']=types[quality]
    if res['code'] == '403':
        print("下载失败，解析服务器返回403错误代码。")
        return "下载失败，解析服务器返回403错误代码。"
    print(res)
    return res

testGetLink(qqmusicID='000gu0aA3qZYOG', platform='qq',quality='hq')

# QQM = QQ_Music()
# vid = '你的名字'
# data = QQM.search_music(vid,12)
# print(data)
