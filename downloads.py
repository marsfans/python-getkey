# from tqdm import tqdm
import requests
from pathlib import Path
from rich.progress import Progress, BarColumn, DownloadColumn, TransferSpeedColumn, TimeRemainingColumn

headers={
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/98.0.4758.102 Safari/537.36'
}
# def downloads(url,title,types=None):
#     new_url = requests.get(url,headers=headers,stream=True)
#     pbar=tqdm(total=int(new_url.headers['content-length']),unit='B',unit_scale=True,desc=title+'.'+types)
#     with(open(title+'.'+types,'wb')) as f:
#         #f.write(url.content)
#         for chunk in new_url.iter_content(chunk_size=1024):
#             if chunk:
#                 f.write(chunk)
#                 f.flush()
#                 pbar.update(1024)
#     pbar.close()
#     f.close()


def downloads(url,title,types):
    file_name=f'{title}.{types}'
    response = requests.get(url, headers=headers,stream=True)
    file_size = int(response.headers.get('content-length', 0))

    progress = Progress(
        BarColumn(),
        DownloadColumn(),
        TransferSpeedColumn(),
        TimeRemainingColumn()
    )

    file_path = Path(file_name)
    if file_path.exists():
        print(f"Error: File already exists: {file_name}")
        exit(1)

    with open(file_name, 'wb') as f:
        with progress:
            task = progress.add_task(f"{file_name}", total=file_size)
            for data in response.iter_content(chunk_size=1024):
                f.write(data)
                progress.update(task, advance=len(data))
    f.close()

    # print(f"Download complete: {file_name}")
# downloads('http://win.web.nf01.sycdn.kuwo.cn/84ebe9be454f0a71189bc070d2179281/63f17652/resource/n2/38/9/3093046828.mp3','梦','mp3')
