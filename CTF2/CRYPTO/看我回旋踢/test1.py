import codecs
s = "synt{5pq1004q-86n5-46q8-o720-oro5on0417r1}"
print(ord('f') - ord('s'))
for c in s:
    print(chr(ord(c) - 13), end = '')
print()

print(codecs.encode(s, "rot13"))