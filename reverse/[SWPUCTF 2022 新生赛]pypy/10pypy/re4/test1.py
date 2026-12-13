def init_S():
    global S
    for i in range(256):
        S.append(i)

def init_T():
    global Key, T
    Key = "abcdefg"
    keylen = len(Key)
    for i in range(256):
        tmp = Key[i % keylen]
        T.append(tmp)

def swap_S():
    j = 0
    for i in range(256):
        j = (j + S[i] + ord(T[i])) % 256
        tmp = S[i]
        S[i] = S[j]
        S[j] = tmp

def Get_KeyStream(txtlen):
    global KeyStream
    j, t = 0, 0
    for i in range(txtlen):
        i = i % 256
        j = (j + S[i]) % 256
        tmp = S[i]
        S[i] = S[j]
        S[j] = tmp
        t = (S[i] + S[j]) % 256
        KeyStream.append(S[t])

ciphertext = [84, 91, 254, 48, 129, 210, 135, 132, 112, 234, 208, 15, 213, 39, 108, 253, 86, 118, 248]

T, S, Key = [], [], []
KeyStream = []
text_len = len(ciphertext)

init_S()
init_T()
swap_S()

Get_KeyStream(text_len)

flag = ""
for i in range(text_len):
    flag += chr(ciphertext[i] ^ KeyStream[i])

print(flag)
