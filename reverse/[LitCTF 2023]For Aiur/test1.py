
enc = [
    98, 77, 94, 91, 92, 107, 125, 66, 87, 70, 113, 92, 83, 70, 85, 81, 19, 21, 109, 99, 87, 107, 127, 65, 65, 64, 109,
    87, 93, 90, 65, 64, 64, 65, 81, 3, 109, 85, 86, 80, 91, 64, 91, 91, 92, 0, 94, 107, 66, 77, 94, 91, 92, 71
]

flag = 'LitCTF{'
num = 0

# 简化条件判断，假设我们只需要找到一个符合条件的 num
while True:
    if num % 2 == 0 and num % 4 == 0 and num % 6 == 0 and num % 8 == 0 and num % 12 == 0:
        k = str(num)
        if num % 13 == 11:  # 这个条件可能永远不会满足，可以根据实际情况调整
            break
    num += 1

if num == 0:
    print("未找到符合条件的 num")
else:
    for i in range(len(enc)):
        flag += chr(ord(k[i % len(k)]) ^ enc[i])

    flag += '}'
    print(flag)