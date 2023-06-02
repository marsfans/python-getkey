import json
import uuid
import requests

class QQ_Music():
	mQQCookie = "iip=0; pgv_pvid=7997505848; fqm_pvqid=c913a4f5-2ed0-4373-9f95-13b052ffc71f; ts_uid=5097573875; RK=50UgqiFRb1; ptcz=09bfaf03176606310db6a6a551590a161ee1ffbce45a26faee680dafa754ef09; o_cookie=2036692981; pac_uid=1_2036692981; tvfe_boss_uuid=474d49042fb9075e; ts_refer=ai-bot.cn/; fqm_sessionid=c9072045-ba36-4246-9513-6b31981a71f0; pgv_info=ssid=s2909610121; _qpsvr_localtk=0.21622000045143608; login_type=1; qqmusic_key=Q_H_L_5RWusObNtHRnEkNUU9IBmXGDfD2kKG7vmHxd2jDXb6KETEik6Or8dfQ; wxrefresh_token=; psrf_qqopenid=71DB52EE65876095A7BF12E2F2E4818C; psrf_qqunionid=F3B148694B5AFFCF5130F72F73E64A4C; euin=owni7wCqowEFov**; uin=2036692981; tmeLoginType=2; psrf_qqrefresh_token=B347F3580BC3E003C8FF7671419326D3; wxunionid=; psrf_qqaccess_token=9400D4B26DE4CF6A2133E2D17795AA78; psrf_access_token_expiresAt=1693378787; wxopenid=; psrf_musickey_createtime=1685602787; qm_keyst=Q_H_L_5RWusObNtHRnEkNUU9IBmXGDfD2kKG7vmHxd2jDXb6KETEik6Or8dfQ; qm_keyst=Q_H_L_5RWusObNtHRnEkNUU9IBmXGDfD2kKG7vmHxd2jDXb6KETEik6Or8dfQ; ts_last=y.qq.com/n/ryqq/search"

	def getCookie(self):
	    return self.mQQCookie

	def setQQCookie(self, ck: str):
	    self.mQQCookie = ck

	def getHead(self):
	    return {
	        "User-Agent": "QQ音乐/73222 CFNetwork/1406.0.2 Darwin/22.4.0".encode("utf-8"),
	        "Accept": "*/*",
	        "Accept-Language": "zh-CN,zh-Hans;q=0.9",
	        "Referer": "http://y.qq.com",
	        'Content-Type': 'application/json; charset=UTF-8',
	        "Cookie": self.getCookie(),
	    }
	def getQQMusicSearch(self, key: str = "", types: int = 0, page: int = 1, size: int = 30) -> (dict, dict):
	    """搜索音乐

	    参数:
	        key (str): 搜索关键词. 默认是 "".
	        page (int): 分页序号. 默认是 1.

	    返回值:
	        dict: 返回搜索列表
	    """
	    # base url
	    url = "https://u.y.qq.com/cgi-bin/musicu.fcg"
	    # url = "https://u.y.qq.com/cgi-bin/musics.fcg" # 需要加密 懒得动了
	    # base data content from qqmusic pc-client-apps

	    # 一次获取最多获取30条数据 否则返回空列表
	    page_per_num = size
	    data = {
	        "comm": {
	            "ct": 19, "cv": 1845
	        },
	        "music.search.SearchCgiService": {
	            "method": "DoSearchForQQMusicDesktop",
	            "module": "music.search.SearchCgiService",
	            "param": {
	                "query": key,
	                "num_per_page": page_per_num,
	                "page_num": page
	            }
	        }
	    }

	    data = {
	        "comm": {
	            "wid": "",
	            "tmeAppID": "qqmusic",
	            "authst": "",
	            "uid": "",
	            "gray": "0",
	            "OpenUDID": "2d484d3157d4ed482e406e6c5fdcf8c3d3275deb",
	            "ct": "6",
	            "patch": "2",
	            "psrf_qqopenid": "",
	            "sid": "",
	            "psrf_access_token_expiresAt": "",
	            "cv": "80600",
	            "gzip": "0",
	            "qq": "",
	            "nettype": "2",
	            "psrf_qqunionid": "",
	            "psrf_qqaccess_token": "",
	            "tmeLoginType": "2"
	        },
	        "music.search.SearchCgiService.DoSearchForQQMusicDesktop": {
	            "module": "music.search.SearchCgiService",
	            "method": "DoSearchForQQMusicDesktop",
	            "param": {
	                "num_per_page": page_per_num,
	                "page_num": page,
	                "remoteplace": "txt.mac.search",
	                "search_type": types, #0：歌曲,1:歌手,2:专辑,4:mv,8：歌单
	                "query": key,
	                "grp": 1,
	                "searchid": uuid.uuid1().__str__(),
	                "nqc_flag": 0
	            }
	        }
	    }
	    d=json.dumps(data,ensure_ascii=False)
	    d=d.encode('utf-8')
	    res = requests.post(
	        url, d, headers={
	            "referer": "https://y.qq.com/portal/profile.html",
	            "Content-Type": "json/application;charset=utf-8",
	            "user-agent": "QQ%E9%9F%B3%E4%B9%90/73222 CFNetwork/1406.0.3 Darwin/22.4.0"
	        })
	    # print(res.text)
	    jsons = res.json()
	    return jsons['music.search.SearchCgiService.DoSearchForQQMusicDesktop']

# api=QQ_Music()
# data=api.getQQMusicSearch(key='你的名字',types=4)
# print(data)