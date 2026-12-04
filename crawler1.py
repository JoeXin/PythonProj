import requests
url='https://httpbin.org/get'
resp=requests.get(url,params={
    "name":"test",
    "page":1
},timeout=5)

print("状态码",resp.status_code)
print("响应头",resp.headers.get("Content-Type"))

print("返回的JSON")
print(resp.json())

resp2 = requests.get("https://cloud.qiyeqianbao.com", timeout=10)
print("\n网页前 200 字：")
print(resp2.text[:8100])