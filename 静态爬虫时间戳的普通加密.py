import hashlib
import requests
def generate_sign(param1, param2, secret_key):
    data = f"{param1}{param2}{secret_key}"
    return hashlib.md5(data.encode()).hexdigest()
sign = generate_sign("value1", "value2", "secret_key")
# url = f"https://www.example.com/api/data?param1=value1&param2=value2&sign={sign}"
# print(url)
# response = requests.get(url)
# print(response.text)
kka = generate_sign(1,2,3)
print(kka)
vv = hashlib.md5(b'kaka').hexdigest() #一个加密方法
print(vv)

import time
import base64
timestamp = str(int(time.time() * 1000))
encrypted_timestamp = base64.b64encode(timestamp.encode()).decode()
# t1 = str(encrypted_timestamp,'utf-8')
# print(t1)
url = f"https://www.example.com/api/data?timestamp={encrypted_timestamp}"
# response = requests.get(url)
print(url)


import time
import hashlib
def generate_sign(timestamp, secret_key):
    data = f"{timestamp}{secret_key}"
    return hashlib.md5(data.encode()).hexdigest()
timestamp = int(time.time() * 1000)
secret_key = "情歌被打败爱以不存在"
sign1 = generate_sign(timestamp, secret_key)
print(sign1)
url = f"https://www.example.com/api/data?timestamp={timestamp}&sign={sign1}"
response = requests.get(url)