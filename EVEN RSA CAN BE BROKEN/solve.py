from Crypto.Util.number import inverse, long_to_bytes, isPrime

vals = {}
for line in open("output.txt"):
    k, v = line.split(":", 1)
    vals[k.strip()] = int(v)
N, e, c = vals["N"], vals["e"], vals["cyphertext"]

assert N % 2 == 0
p, q = 2, N // 2
print("q prime:", isPrime(q))
phi = (p - 1) * (q - 1)
d = inverse(e, phi)
print(long_to_bytes(pow(c, d, N)).decode())
