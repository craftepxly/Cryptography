d = {}
for line in open("message.txt"):
    k, v = line.split("=", 1)
    d[k.strip()] = v.strip()
p, A, b = int(d["p"]), int(d["A"]), int(d["b"])
enc = bytes.fromhex(d["enc"])

key = pow(A, b, p) % 256
print(bytes(x ^ key for x in enc).decode())

for k in range(256):
    t = bytes(x ^ k for x in enc)
    if t.startswith(b"academy{"):
        print("brute:", k, t.decode())
