import json
from lxml import etree
import time
from selenium import webdriver
import requests
url ='https://huaban.com/search?q=%E5%93%AA%E5%90%92'
kka = webdriver.Chrome()
kka.get(url)
time.sleep(3)

dis = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

image_data = []
html = kka.page_source
print(html)
xp = etree.HTML(html)
urls = xp.xpath('//*[@id="rc-tabs-0-panel-pin"]/div/div[2]/div/div/div[1]/div/div/div/div/a/img/@src')[:20]
print(urls)
tites  = xp.xpath('//*[@id="rc-tabs-0-panel-pin"]/div/div[2]/div/div/div[1]/div/div/div/div/a/img/@title')[:20]
aaa = 0
for i,j in zip(urls,tites):
    aaa +=1
    # 下载图片
    image_response = requests.get(i, headers=dis)
    if image_response.status_code == 200:
        with open(f'data/img/{aaa}.jpg', 'wb') as f:
            f.write(image_response.content)

    # 存储图片信息
    image_data.append({
        'user': j,
        'url': i
    })

    # 将数据保存为JSON文件
# with open('data/csv/爬虫.json', 'w', encoding='utf-8') as f:
#     json.dump(image_data, f, ensure_ascii=False, indent=4)