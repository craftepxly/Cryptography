import codecs

ct = open("values.txt").read().strip()
pt = codecs.decode(ct, "rot13")
print(pt)
assert codecs.decode(pt, "rot13") == ct
