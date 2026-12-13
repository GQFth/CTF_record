s = "gmbhjtdbftbs"

for j in range(26):
    str_list = list(s)
    i = 0
    while i < len(s):
        if str_list[i].isalpha():
            a = 'A' if str_list[i].isupper() else 'a'
            str_list[i] = chr((ord(str_list[i]) - ord(a) + j) % 26 + ord(a))        
        i += 1

    print(''.join(str_list))