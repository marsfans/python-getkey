import os
import requests
from mutagen.id3 import ID3, APIC, TPE2, TALB, TYER, TIT2, TPE1, USLT, TRCK,WCOP
from mutagen.flac import FLAC,Picture

def tags(title, artist, formats, ablum=None,pic=None, lrc=None, year=None, track=None, commot=None,company=None,album_dir=None,tracks=None):
    if album_dir!=None:    
        if os.path.isdir(ablum)==True:
            all_name=f'{album}/{artist}-{title}.{formats}'
    else:
        all_name=f'{artist}-{title}.{formats}'
    if formats == 'mp3':
        tags = ID3()
        tags.add(TIT2(encoding=3, text=title))
        tags.add(TPE1(encoding=3, text=artist))
        tags.add(TPE2(encoding=3, text=artist))
        if ablum != None:
            tags.add(TALB(encoding=3, text=ablum))
        
        if year != None:
            tags.add(TYER(encoding=3, text=year))
        
        if pic != None:
            pic_data = requests.get(pic).content
            tags.add(APIC(encoding=3, mime='image/jpeg', type=3, desc=title, data=pic_data))
       
        if lrc != None:
            tags.add(USLT(encoding=3, text=lrc))
      
        if track != None:
            tags.add(TRCK(encoding=3, text=str(track)))
        
        if company!=None:
            tags.add(WCOP(encoding=3,text=company))
        tags.save(all_name)
    elif formats == 'mp4' or formats=='m4a':
        m = MP4(all_name)
        m['aART'] = artist
        m['\xa9ART'] = artist
        m['\xa9nam'] = title
        if pic != None:
            m['\xa9alb'] = ablum
        if pic != None:
            m['\xa9lyr'] = lrc
        if track!=None:
            m['trkn']=[(track,tracks)]
        if year!=None:
            m['\xa9day']=year
        if pic != None:
            imagedata = requests.get(pic).content
            m['covr'] = [MP4Cover(imagedata, imageformat=MP4Cover.FORMAT_JPEG)]
        if commot != None:
            m['\xa9cmt'] = commot
        
        m.save()
    elif formats=='flac':
        m = FLAC(all_name)
        m['artist'] = artist
        m['title'] = title
        m['albumartist'] = artist
        image = Picture()
        image.type = 3
        image.mime = 'image/jpeg'
        image.desc = title
        image.data = requests.get(pic).content
        m.add_picture(image)
        if lrc!=None:
            m['lyrics'] = lrc
        m['album'] = ablum
        if year != None or track != None or company != None:
            m['year'] = year
            if tracks != None:
                m['tracknumber'] = str(track)
                m['tracktotal'] = str(tracks)

            if commot != None:
                m['description'] = commot
            
        m.save()