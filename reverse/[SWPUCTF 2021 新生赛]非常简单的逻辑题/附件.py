flag = 'xxxxxxxxxxxxxxxxxxxxx'
s = 'wesyvbniazxchjko1973652048@$+-&*<>'
result = ''
for i in range(len(flag)):
    s1 = ord(flag[i])//17
    s2 = ord(flag[i])%17
    result += s[(s1+i)%34]+s[-(s2+i+1)%34]
print(result)
# result = 'v0b9n1nkajz@j0c4jjo3oi1h1i937b395i5y5e0e$i'

# 字符表是 s
# 结果是 res
# 从左往右枚举
# s1 计算给当前的 ord(flag[i]) // 17 整除结果
# s2 是计算 余数结果
# res 呢 就是 将这些结果 计算然后根据s 得到对应字符
# (s1 + i) % 34 (整数结果 + 当前索引) % 34
# (整数结果 + 当前索引 + 1) % 34
# 那也就是说 res 是 s1, s2, s1, s2
