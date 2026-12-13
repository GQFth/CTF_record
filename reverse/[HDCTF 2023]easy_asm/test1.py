s = """
4E  6F 74 20 65 71 75 61 6C
21 24 45 71 75 61 6C 21  24 58 54 53 44 56 6B 5A
65 63 64 4F 71 4F 75 23  63 69 4F 71 43 7D 6D 24
"""

s = list(s.split())
for i in range(len(s)):
    s[i] = int(s[i], 16)

print(s)

for c in s:
    print(chr(c), end = '')