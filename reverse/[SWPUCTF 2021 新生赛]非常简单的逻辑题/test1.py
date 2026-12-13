s = 'wesyvbniazxchjko1973652048@$+-&*<>'
result = 'v0b9n1nkajz@j0c4jjo3oi1h1i937b395i5y5e0e$i'

res = [result[i : i + 2] for i in range(0, len(result), 2)]


for i in range(len(res)):
    for x in range(32, 127):
        s1 = x // 17
        s2 = x % 17
        c = s[(s1 + i) % 34] + s[-(s2 + i  + 1) % 34]
        if c == res[i]:
            print(chr(x), end = '')

# print(len(result))
# for j in range(1, len(result), 2):
#     i = j // 2

#     s1, s2 = result[i - 1], result[i]
#     # result += s[(s1+i)%34]+s[-(s2+i+1)%34]
#     for x in range(0, 34):
#         if 0 <= x <= 7:
