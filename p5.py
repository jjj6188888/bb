import requests
from lxml import etree
import time

url = 'https://www.bilibili.com/'

dis = {
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36 QuarkPC/2.3.5.272',
    'referer':'https://www.bilibili.com/',
}

resp = requests.get(url,headers=dis)
print(resp.text)