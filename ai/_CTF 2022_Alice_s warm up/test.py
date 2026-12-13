import numpy as np

chars = '0123456789abcdefghijklmnopqrstuvwxyz*CTF{ALIZE}'
idx = {c: i for i, c in enumerate(chars)}

a = np.fromfile(r'E:\ctf\ai\_CTF 2022_Alice_s warm up\archive\data\0', dtype='<f4').reshape(47, 47)
G = {i: [j for j, v in enumerate(a[i]) if v > 0.5] for i in range(47)}

start = idx['*']
end = idx['}']
L = 16

ans = []

def dfs(u, depth, s):
    if depth == L - 1:
        if u == end:
            ans.append(s)
        return
    for v in G[u]:
        dfs(v, depth + 1, s + chars[v])

dfs(start, 0, '*')
print(ans)