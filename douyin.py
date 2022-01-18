import requests
import re
import wget

urls=input('请输入抖音链接：')

headers={
	'cookie': 'ttwid=1%7CBKXC0NGPFcOhWusd9sJW45PsQjhsCW-yPhc9_YhWOOk%7C1635226075%7C74143ee56319fc54c8c8670f39645f4d0eaa8485fc375e5c7496b4f1e8c3efa2; ttcid=2de8f7d2cdd341b3b20af95da118f33430; odin_tt=33119aed424bf313e6cf76022b617f0dae35eafac99c8283397b82f658d516cdd85c84f81511d702b3501914f39f58abdaaeb22bfe8c60b97ab37a2c1b366657; MONITOR_DEVICE_ID=426bf866-6a41-43ef-9c4c-16a740c7e2e8; passport_csrf_token_default=d31a42fc98a49d29d9981eea82d5f9b6; passport_csrf_token=d31a42fc98a49d29d9981eea82d5f9b6; __ac_nonce=061e274ff00b76b28a9f0; __ac_signature=_02B4Z6wo00f01QIF-FwAAIDBggcCH1DREuECJfzAACFlfFd1Q.LDcfkGU1ocZwPSvaP61gzrV3eh7aEVhdYnlpJgJXw3-9p-4XzJf5k.McwcinkEYNy914Af-rsF4VNkVIZ.7RxSFp5GApIxa9; _tea_utm_cache_6383=undefined; douyin.com; AB_LOGIN_GUIDE_TIMESTAMP=1642231046416; MONITOR_WEB_ID=c9a6324c-d936-4dbe-8884-8a2b89bb2ef3; theme=light; s_v_web_id=verify_kyfhyzol_yA7s9ixp_q4xU_4VW5_BIPS_v1lIZmfcLqwR; _tea_utm_cache_1300=undefined; pwa_guide_count=3; tt_scid=f9YTaplrGyoYxMpUMPqEvwKOTdi0NqF.JETf-9SaA-VSd1xBiSueDq8GguWykPeQ9258; home_can_add_dy_2_desktop=1; THEME_STAY_TIME=299686; IS_HIDE_THEME_CHANGE=1; msToken=d24pGSGlCFyV_VhzrPy9QO-dqYERC8Z5cc0w8HQZ8PYCa9843HTs7mXCfAAcki4qdgl8902sr1-MBwhaT-xSquPWSyWiBGjBxqh5pF9ikYfxpzrRQ7szh5-gE8OWAYIxRJc-pw==; msToken=FNr0dFx7yQf-oCKIZNXCDUH9JJWaMpe7g0vBLgwip7AHvWPszrpnQg8Uf2dAlzJRlKIVzyZNXUugNwdyS7f_G6Mdo7kYygEDMdW-xVOrpf5oEWUqROVTuHI=',
	'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36',
}
res=requests.get(urls,headers=headers)
title=re.findall('<title data-react-helmet="true">(.*?)</title>',res.text)[0].replace(' - 抖音','')
print(title)
video_url=re.findall('src(.*?)vr%3D%2',res.text)[1]
play_url=requests.utils.unquote(video_url).replace('":"','https:')
wget.download(play_url,title+'.mp4')