s = "gmbhjtdbftbs"

for i in range(26):
    now_s = list(s)
    for j in range(len(now_s)):
        a_ = 'A' if s[j].isupper() else 'a'
        now_s[j] = chr((ord(s[j]) + i + 1) % 26 + ord(a_))
    
    print(''.join(now_s))