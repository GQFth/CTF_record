res=[[150, 194, 49, 195, 23, 79, 66], [194, 136, 63, 147, 3, 2, 81], [132, 221, 57, 144, 83, 83, 93], [208, 223, 37, 193, 28, 0, 70], [154, 203, 108, 156, 28, 78, 68], [159, 221, 62, 146, 86, 82, 88], [197, 141, 117, 192, 31, 90, 85]]
t='flag{*'
t=list(t)
pad=[]
pad.append(ord(t[0])^ord(t[1])^ord(t[2])^res[0][0])
pad.append(ord(t[2])^ord(t[4])^pad[0]^res[0][5])
t5=res[0][4]^ord(t[4])^pad[0]^pad[1]
t[5]=chr(t5)
pad.append(ord(t[3])^ord(t[4])^pad[1]^res[0][1])
pad.append(ord(t[3])^ord(t[2])^ord(t[0])^ord(t[4])^res[0][6]^pad[1]^res[0][3])
pad.append(ord(t[2])^ord(t[0])^ord(t[4])^res[0][6])
pad.append(ord(t[5])^pad[1]^pad[3]^res[0][2])
flag=[]
for i in res:
    i3=pad[3] ^ pad[4] ^ pad[1]^i[3]
    i4=i3 ^ pad[1] ^ pad[2]^i[1]
    i5=pad[5] ^ pad[1] ^ pad[3]^i[2]
    i2= i4 ^ pad[0] ^ pad[1]^i[5]
    i0=i2 ^ i4 ^ pad[4]^i[6]
    i1=i0 ^ i2 ^ pad[0]^i[0]
    m=chr(i0)+chr(i1)+chr(i2)+chr(i3)+chr(i4)+chr(i5)
    flag.append(m)
print(''.join(flag))