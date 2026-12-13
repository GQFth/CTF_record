from itertools import permutations

# 字母棋盘的生成
key = [['a', 'b', 'c', 'd', 'e'],
       ['f', 'g', 'h', 'i/j', 'k'],
       ['l', 'm', 'n', 'o', 'p'],
       ['q', 'r', 's', 't', 'u'],
       ['v', 'w', 'x', 'y', 'z']]

c = 'ouauuuoooeeaaiaeauieuooeeiea'
s = "aeiou"
for num in permutations(s, 5):                      # 元素全排列
    ordstr = ''
    for i in c:
        a = str(num.index(i))                       # 取下标
        ordstr += a
    ordstrList = list(map(int, ordstr))             # 将下标转换为整数
    flag = ''
    for i in range(0, len(c), 2):
        flag += key[ordstrList[i]][ordstrList[i+1]] # 两两一组获取对应明文
    print(flag)
