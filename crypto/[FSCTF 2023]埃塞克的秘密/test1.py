s = "117 36 114 37 117 76 37 57 111 63 60 48 74 64 70 78"
nums = list(map(int, s.split()))
m = ''
for i in nums:
    m += chr(i)
print(m)

def rot47(text):
    return ''.join(
        chr(33 + (ord(c) - 33 + 47) % 94) if 33 <= ord(c) <= 126 else c
        for c in text
    )

print(rot47(m))