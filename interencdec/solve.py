import base64, re

s = open("enc_flag").read().strip()
layer1 = base64.b64decode(s).decode()
inner = re.search(r"b'(.*)'", layer1).group(1)
layer2 = base64.b64decode(inner).decode()

def shift(t, k):
    return "".join(
        chr((ord(c) - (65 if c.isupper() else 97) + k) % 26 + (65 if c.isupper() else 97))
        if c.isalpha() else c for c in t)

for k in range(26):
    t = shift(layer2, k)
    if t.startswith("academy{"):
        print(t)
