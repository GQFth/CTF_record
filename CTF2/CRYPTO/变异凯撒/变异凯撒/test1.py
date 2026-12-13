s = "afZ_r9VYfScOeO_UL^RWUc"

print(a := ord('a') - ord('f'))
print(ord('f') - ord('l'))

i = 0
for c in s:
    print(chr(ord(c) - a + i), end = '')
    i += 1