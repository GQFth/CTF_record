arr=[29, 0, 16, 23, 18, 61, 43, 41, 13, 28, 88, 94, 49, 110, 66, 44, 43, 28, 91, 108, 61, 7, 22, 7, 43, 51, 44, 46, 9, 18, 20, 6, 2, 24]

# N ^ a = 29 
# a = N ^ 29
ans = ['N']
for i in range(len(arr)):
    now = chr(ord(ans[-1]) ^ arr[i])
    ans.append(now)
print(''.join(ans))