from Crypto.Util.number import *
import base64

ms = "Someone script kiddie just invented a new encryption scheme. It is described as a blend of modern and ancient cryptographic techniques. Can you prove that the encryption scheme is insecure by decoding the ciphertext below?"
s = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/="
cipher = "OoDVP4LtFm7lKnHk+JDrJo2jNZDROl/1HH77H5Xv"
plain = ""
for c in cipher:
    plain += s[(s.index(c) + 14) % 64]
print(base64.b64decode(plain))