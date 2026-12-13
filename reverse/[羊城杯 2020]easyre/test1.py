import base64

str="EmBmP5Pmn7QcPU4gLYKv5QcMmB3PWHcP5YkPq3=cT6QckkPckoRG"
tmp=''
flag=""

for i in str:

    if ( ord(i)>= 64 and ord(i) <= 90 ):
        tmp += chr((ord(i) - 65 - 3) % 26 + 65)

    elif ( ord(i)>= 96 and ord(i) <= 122 ):
        tmp += chr((ord(i) - 97 - 3) % 26 + 97)

    elif ( ord(i)>= 47 and ord(i) <= 57 ):
        tmp += chr((ord(i) - 48 - 3) % 10 + 48)

    else:
        tmp+=i

flag = tmp[13: 26] + tmp[39:] + tmp[:13] + tmp[26: 39]
print(base64.b64decode(flag).decode())
