# 咪咕音乐 api
- 搜索
  1. https://music.migu.cn/v3/api/search/suggest?keyword=`关键词`
  2. https://music.migu.cn/v3/search?page=1&type=singer&keyword=`歌手名`&f=html&s=1680329362&v=3.25.2&c=001002A&i=cd5c354dcb4b98d044aa16eb4eb28f97dbecc8a0   
  `Referer`: `https://music.migu.cn/v3/music/player/audio?from=migu`
  - type: song,singer,album,playlist,mv,lyric  
PS:返回的json数据中，就有`歌词url` ,`播放url`,但都不是高清，无损的。想要获取高清，无损的音质，就需要接下来的API2勒


+ 歌曲播放的API2：https://app.pd.nf.migu.cn/MIGUM3.0/v1.0/content/sub/listenSong.do?channel=mx&copyrightId={copyrightId}&contentId={contentId}&toneFlag={toneFlag}&resourceType={resourceType}netType=00

   - 参数说明：
   
      - copyrightId：每一首歌的唯一版权号
      - contentId：每一首歌的唯一的内容好，其实是https://m.music.migu.cn/migu/remoting/cms_detail_tag?cpid={版权id即copyrightId} 的json返回值的["qq"]下的["productId"]
      - toneFlag：音质：LQ,HQ,SQ,3D,24Bit（音质的选择是根据API1来判断的）
      - resourceType:固定值2

+ 歌曲详细页API：https://m.music.migu.cn/migu/remoting/cms_detail_tag?cpid={版权id即copyrightId}

+ 歌曲播放:https://app.c.nf.migu.cn/MIGUM2.0/strategy/listen-url/v2.2?netType=01&resourceType=E&songId=1002581818&toneFlag=ZQ
    - 参数说明：
        - songid:每一首歌的唯一版权号
        - resourceType: 固定值 E
        - toneFlag：音质：LQ,HQ,SQ,3D,ZQ
  * 标注：header{channel:0146951}

#### mobile端

**有时候web很难破解，此时可以尝试mobile端,但是mobile端很多时候是会数据不全，比如咪咕音乐就没有音质选择，没有无损，3D环绕等url**

* 搜索请求url：https://m.music.migu.cn/migu/remoting/scr_search_tag?rows=10&type=2&keyword=周杰伦&pgc=5

   + rows：每页展示歌曲数目
   + keyword：搜索关键词
   + pgc：页码

#### web端（未完成）
* 函数参数

``` javascript
t = {
    rawType: 2
    raw: {
        copyrightId: "6005661F31N" // 每首歌曲的唯一版权id
        type: 1 // 歌曲的音质：1，2（超清），3（无损）
        auditionsFlag: 0
    }
}
```

* 歌曲下载请求url：【get】https://music.migu.cn/v3/api/music/audioPlayer/getPlayInfo

* 歌词请求url：【get】https://music.migu.cn/v3/api/music/audioPlayer/getLyric?copyrightId=6005661F31N （copyrightId为歌曲唯一版权id）

* 歌曲图片url：【get】https://music.migu.cn/v3/api/music/audioPlayer/getSongPic?songId=1106588664 （songid为歌曲唯一标识id）

* 歌曲下载params参数：

``` 
dataType: 2
data: 加密
secKey: 加密
```
