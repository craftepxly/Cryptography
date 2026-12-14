import re, sys
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding

img = open("image.jpg", "rb").read()
i = img.index(b"\xff\xfe")
n = int.from_bytes(img[i + 2:i + 4], "big")
comment = img[i + 4:i + 2 + n].decode()
hexstr = re.sub(r"[^0-9a-fA-F]", "", comment)
pem = bytes.fromhex(hexstr)
key = serialization.load_pem_private_key(pem, password=None)
ct = open("flag.enc", "rb").read()
print(key.decrypt(ct, padding.PKCS1v15()).decode())
