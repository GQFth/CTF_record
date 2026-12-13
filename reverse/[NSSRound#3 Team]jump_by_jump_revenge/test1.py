s = "~4G~M:=WV7iX,zlViGmu4?hJ0H-Q*"

for i in range(len(s) - 1, -1, -1):
    tmp = ord(s[i]) - 32 - ord(s[(i * i + 123) % 21])
    while tmp < 33:
        tmp += 96
    s = s[:i] + chr(tmp) + s[i + 1:]
print(s)
