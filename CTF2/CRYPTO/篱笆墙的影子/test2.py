s = "felhaagv{ewtehtehfilnakgw}"
mid = len(s) // 2
a = "felhaagv"
b = "ewtehtehfilnakgw"

res_a = ""
res_b = ""
for i in range(mid):
    if i % 2:
        res_a += s[i]
    else:
        res_b += s[i]

for i in range(mid, len(s)):
    if i % 2 == 0:
        res_a += s[i]
    else:
        res_b += s[i]

ans = res_a + '{' + res_b + '}'
print(ans)