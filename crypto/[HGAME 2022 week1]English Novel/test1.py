def check_up_lo(message, ciphertext):
    return all([1 if message[i].isupper() == ciphertext[i].isupper() else 0 for i in range(len(message))])

def check(plaintext_file, encrypt_file):
    with open(plaintext_file, "r") as f:
        message = f.read()
    with open(encrypt_file, "r") as f:
        ciphertext = f.read()
    if (len(message) != len(ciphertext)) or (not check_up_lo(message, ciphertext)):
        return None
    return (message, ciphertext)

def decrypt(enc, key):
    message = []
    for i in range(len(enc)):
        if chr(enc[i]).isupper():
            message.append(chr((enc[i] - key[i] - 65) % 26 + 65))
        elif chr(enc[i]).islower():
            message.append(chr((enc[i] - key[i] - 97) % 26 + 97))
        else:
            message.append(chr(enc[i]))
    return "".join(message)

with open(r"E:\ctf\crypto\[HGAME 2022 week1]English Novel\flag.enc", "rb") as f:
    enc = f.read().strip()

key = [-1] * len(enc)
for i in range(410):
    for j in range(410):
        if key.count(-1) == 0:
            break
        plaintext_file = fr"original\\part{i}.txt"
        encrypt_file = f"encrypt\\part{j}.txt"
        match_part = check(plaintext_file, encrypt_file)
        if match_part:
            print(i, j)
            message, ciphertext = match_part
            for k in range(len(enc)):
                if message[k].isupper() or message[k].islower():
                    key[k] = (ord(ciphertext[k]) - ord(message[k])) % 26
print(decrypt(enc, key))
# hgame{D0_y0u_kn0w_'Kn0wn-pla1ntext_attack'?}