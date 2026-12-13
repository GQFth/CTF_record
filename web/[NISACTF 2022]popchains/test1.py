import base64

s = b'TlNTQ1RGezVjY2JhOWU4LWZhY2UtNDU4Ni04ZmYyLTdjMmIxODVkNjAwYX0K'
print(base64.b64decode(s).decode())