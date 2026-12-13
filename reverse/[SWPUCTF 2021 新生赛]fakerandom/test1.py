import random

result = [201, 8, 198, 68, 131, 152, 186, 136, 13, 130, 190, 112, 251, 93, 212, 1, 31, 214, 116, 244]
random.seed(1)


random.seed(1)
l = []
for i in range(4):
    l.append(random.getrandbits(8))
ans = []
for i in range(len(l)):
    random.seed(l[i])
    for n in range(5):
        ans.append(random.getrandbits(8))
print(ans)



for i in range(len(result)):
    print(chr(result[i] ^ ans[i]), end = '')

