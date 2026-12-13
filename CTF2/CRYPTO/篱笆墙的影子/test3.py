s = "felhaagv{ewtehtehfilnakgw}"

first = s[::2]    # 奇数位（索引 0,2,4,...）
second = s[1::2]  # 偶数位（索引 1,3,5,...）

ans = first + second
print(ans)