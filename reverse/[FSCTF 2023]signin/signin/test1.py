s = "FSCTF{1t_15_re4lly_0bv10u5_t0_f1nd}"
ans = ''
for x in s:
    if ord(x) == 49:
        x = chr(105)
    elif ord(x) > 49:
        if ord(x) == 52:
            x = chr(97)
        elif ord(x) == 53:
            x = chr(115)
    elif ord(x) == 48:
        x = chr(111)
    ans += x
print(ans)