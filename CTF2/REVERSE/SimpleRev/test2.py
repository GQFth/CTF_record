text = "killshadow"       # 目标密文
key = "adsfkndcls"        # 已转小写的密钥
v5 = len(key)             # 10

flag = ""
for i in range(len(text)):
    # 从大写 'A' 开始尝试，直到 'z'
    for j in range(ord('A'), ord('z') + 1):
        str2 = (j - 39 - ord(key[i % v5]) + 97) % 26 + 97
        # 如果加密结果等于目标密文的当前字符
        if chr(str2) == text[i]:
            flag += chr(j)
            break

print(flag)