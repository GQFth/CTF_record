import base64
from urllib.parse import urlencode

params = {
    's:10': '"YES I love";'
}
print(f"{urlencode(params)}")

print(base64.b64decode("PD8NCiRGTEFHPSAiRkxBR3t5MHVfYXJlX2wwdmUhISEhfSINCj8+DQo="))