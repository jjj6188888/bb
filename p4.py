import requests
from lxml import etree
import random
import time

# 搜索关键词
keyword = "手机"

# 请求头（模拟浏览器）
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Referer': 'https://www.jd.com/',
}

# 代理 IP 池（示例）
proxies = [
    'http://123.456.789.101:8080',
    'http://123.456.789.102:8080',
    'http://123.456.789.103:8080',
]


# 获取商品信息
def get_jd_products(keyword, page=1):
    url = f'https://search.jd.com/Search?keyword={keyword}&page={page}'

    # 随机选择代理 IP
    proxy = {'http': random.choice(proxies)}

    # 发送请求
    response = requests.get(url, headers=headers, proxies=proxy)
    if response.status_code != 200:
        print(f"请求失败，状态码: {response.status_code}")
        return []

    # 解析 HTML
    html = etree.HTML(response.text)
    # print('ppt')
    # print(response.text)
    # 提取商品信息
    products = []
    for item in html.xpath('//li[@class="gl-item"]'):
        name = item.xpath('.//div[@class="p-name"]/a/em/text()')
        price = item.xpath('.//div[@class="p-price"]/strong/i/text()')
        link = item.xpath('.//div[@class="p-name"]/a/@href')
        comment = item.xpath('.//div[@class="p-commit"]/strong/a/text()')

        # 处理数据
        if name and price and link and comment:
            products.append({
                'name': name[0].strip(),
                'price': price[0],
                'link': 'https:' + link[0],
                'comment': comment[0]
            })

    return products


# 抓取多页数据
def crawl_jd(keyword, max_page=3):
    all_products = []
    for page in range(1, max_page + 1):
        print(f"正在抓取第 {page} 页...")
        products = get_jd_products(keyword, page)
        all_products.extend(products)

        # 随机延迟，避免触发反爬虫
        time.sleep(random.uniform(1, 3))

    return all_products


# 主函数
if __name__ == '__main__':
    keyword = "手机"
    products = crawl_jd(keyword, max_page=3)

    # 打印结果
    for idx, product in enumerate(products, 1):
        print(f"商品 {idx}:")
        print(f"名称: {product['name']}")
        print(f"价格: {product['price']}")
        print(f"链接: {product['link']}")
        print(f"评价数: {product['comment']}")
        print("-" * 50)