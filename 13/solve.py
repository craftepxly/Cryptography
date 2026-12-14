import codecs

ct = open("challenge.txt").read().strip()
pt = codecs.decode(ct, "rot13")
print(pt)
assert codecs.decode(pt, "rot13") == ct
