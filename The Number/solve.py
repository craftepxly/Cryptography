lines = [
    "16 9 3 15 3 20 6 { 20 8 5",
    "14 21 13 2 5 18 19 13 1",
    "19 15 14 }",
]
out = []
for tok in " ".join(lines).split():
    out.append(chr(ord("A") + int(tok) - 1) if tok.isdigit() else tok)
print("".join(out))
