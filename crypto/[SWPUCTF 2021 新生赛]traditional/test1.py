origin='001000100 001100001 000110000 000110001 001110011 001100001 001101100 001101100'
origin=origin.split(' ')
for i in range(0,len(origin)):
    print(chr(int(origin[i],2)),end='')