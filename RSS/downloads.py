from tqdm import tqdm
import requests

def downloads(url,title):
    new_url = requests.get(url,stream=True)
    pbar=tqdm(total=int(new_url.headers['content-length']),unit='B',unit_scale=True,desc=title+'.mp3')
    with(open(title+'.mp3','ab')) as f:
        #f.write(url.content)
        for chunk in new_url.iter_content(chunk_size=1024):
            if chunk:
                f.write(chunk)
                f.flush()
                pbar.update(1024)
    pbar.close()
    f.close()