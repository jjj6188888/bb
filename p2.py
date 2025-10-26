import os
import requests
import json
from lxml import etree
# 目标URL（搜索“哪吒”）
url = 'https://huaban.com/v3/search/file?text=%E5%93%AA%E5%90%92&sort=all&limit=40&page=1&position=search_pin&fields=pins:PIN%7Ctotal,facets,split_words,relations,rec_topic_material,topics'

# 设置请求头，模拟浏览器访问
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}
aaa = 0
# 发送HTTP请求
response = requests.get(url, headers=headers)
html = response.json()
image_data = []
for i in html['pins']:
    name = i['user_id']
    key = i['file']['key']
    uu = f'https://gd-hbimg.huaban.com/{key}'
    print(name,uu)
    aaa += 1
    if aaa>20:
        break
    # 下载图片
    image_response = requests.get(uu, headers=headers)
    if image_response.status_code == 200:
        with open(f'data/img/{aaa}.jpg', 'wb') as f:
            f.write(image_response.content)
        # 存储图片信息

        image_data.append({
            'user': name,
            'url': uu
        })

        # 将数据保存为JSON文件
    with open('data/csv/爬虫.json', 'w', encoding='utf-8') as f:
        json.dump(image_data, f, ensure_ascii=False, indent=4)