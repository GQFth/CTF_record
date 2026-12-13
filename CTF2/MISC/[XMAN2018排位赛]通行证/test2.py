s = "kzna{blnl_abj_lbh_trg_vg}"
s1 = list("kzna")
s2 = list("blnl_abj_lbh_trg_vg")


for i in range(1, 26):
    res = ""
    for c in map(ord, s1):
        res += chr(c + i)
    res += '{'
    for c in map(ord, s2):
        res += chr(c + i)
    res += '}'
    print(res)