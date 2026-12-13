s = "E`}J]OrQF[V8zV:hzpV}fVF[t"
print(''.join(chr(ord(s[i]) ^ 9) for i in range(len(s))))