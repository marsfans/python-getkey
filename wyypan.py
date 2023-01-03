import requests
from prettytable import PrettyTable

headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/99.0.4844.51 Safari/537.36',
    'cookie': '_iuqxldmzr_=32; _ntes_nnid=e69166398794f8c2be62ef4c7886f502,1632882160657; _ntes_nuid=e69166398794f8c2be62ef4c7886f502; NMTID=00O5U4d9punEEMGMEulii9mgB5UGewAAAF8L1x1EA; WEVNSM=1.0.0; WNMCID=sjxtdf.1632882164899.01.0; WM_TID=vQJMD%2FNlM49BAQEERQMq5Vj%2BMvCVvwza; vinfo_n_f_l_n3=0f3ac9213e775518.1.0.1638438181959.0.1638438285874; __csrf=1e171e138996b5f927495b5c102d853e; MUSIC_U=a4bd053dc4b6d23adc225a299b606433200bcd2947bdd3d76cdf3271bda433b1993166e004087dd3d78b6050a17a35e705925a4e6992f61dfe3f0151024f9e31; ntes_kaola_ad=1; JSESSIONID-WYYY=Oo02kAw%5Cm1YZnPU0zQMb6aP6aerswNHolCMjDmBblAscBhG5WCp8jDrzKdXQX%2FH70sx%2FBn2%5C8SKIyzpOYweu5zOec3TqvVy8I%2FPqQRbW87psYmP%5CjnZh2%2FyKR66xTjOR5FVA4Mqd3SaUQ%5CiZrPTQJ%5CCMTPNUgivIDCJBeqiGeCjgHqqo%3A1640998777693; WM_NI=oPbg%2BG7epeyYiLR9660XHtKV6qWNnDRfbwDDueXEKXqBymV6JsEOXtajp3Evg3R2ucvmj6c9vpVz9kaj%2BkrVnMPMYQSow9M7bkMyLCgS8u0olHNhgjTinHqBEU6%2B0pGGRTM%3D; WM_NIKE=9ca17ae2e6ffcda170e2e6eea8ec48a7bcfcb0f2649aeb8ba6d55b838f8a84f425839681b3d039b5bef8a8d22af0fea7c3b92aad90ae88aa4df5bbc086fc53ab949edab53ef4888895ca5ef6af99afed5092baae98c750b7bb98a6ca54b39eb78ed53e8aad8bb0db80a3b6c0d4c87ea5ed9ed3f869b6b3a6d7e233b6b09a9bbc61a3b6e58cf15eae93a0aedc5b91b1b9dad03da2b5839acf49a58df896b365b0988289e66298b7a2a9f44a878bfaccb37c85999eb5d037e2a3; playerid=34659370'
}

def get_yun():
    url='http://cloud-music.pl-fe.cn/user/cloud?offset=2'
    data=requests.get(url,headers=headers).json()['data']
    table=PrettyTable(['歌曲','歌手','专辑','id'])
    for x in data:
        name=x['simpleSong']['name']
        sid=x['simpleSong']['id']
        artist=x['simpleSong']['ar'][0]['name']
        album=x['simpleSong']['al']['name']
        if x['simpleSong']['al']['tns']!=[]:
            tns=x['simpleSong']['al']['tns'][0]
            album=f'{album}({tns})'
        table.add_row([name,artist,album,sid])
    print(table)

def re_id():
    get_yun()
    while True:
        sid=input('请输入要修改的id(exit):')
        asid=input('请输入修改后的id:')
        if sid=='exit':
            exit()
        url=f'http://cloud-music.pl-fe.cn/cloud/match?uid=476365533&sid={sid}&asid={asid}'
        data=requests.get(url,headers=headers).json()
        print(data)
re_id()