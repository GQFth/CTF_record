c = ":D@J::K=r<ecXi^\[V:X\jXit"

for i in range(26):
    m = ''
    for j in c:
        m += chr(ord(j) + i)
    if '{' in m and '}' in m:
        print('m =', m)
