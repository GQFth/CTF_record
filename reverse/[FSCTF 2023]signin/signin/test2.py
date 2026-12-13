s = list("FSCTF{1t_15_re4lly_0bv10u5_t0_f1nd}")
for i, j in enumerate(s):
    j = ord(j)
    if j == 49:
        s[i] = chr(105)
    elif j == 52:
        s[i] = chr(97)
    elif j == 53:
        s[i] = chr(115)
    elif j == 48:
        s[i] = chr(111)

print (''.join(s))