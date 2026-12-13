# analyze_source.py — analysis of the "Latent Source" file (Python 3 standard library only)
import sys, struct, hashlib, math
from collections import Counter

path = sys.argv[1]
data = open(path, "rb").read()

print("File size:", len(data), "bytes")
print("SHA-256 of the file:", hashlib.sha256(data).hexdigest())
print("SHA-256 of the word 'test':", hashlib.sha256(b"test").hexdigest())

magic = data[0:6].decode("ascii")
payload_len = struct.unpack("<H", data[14:16])[0]
values = struct.unpack("<%df" % (payload_len // 4), data[16:16 + payload_len])
print("Header:", magic, "| payload length:", payload_len, "bytes |", len(values), "float32 numbers")
print("Values:", values)

n = len(values)
mu = sum(values) / n
var = sum((v - mu) ** 2 for v in values) / n
print("μ  =", round(mu, 6))
print("σ² =", round(var, 6))

counts = Counter(values)
H = -sum((c / n) * math.log2(c / n) for c in counts.values())
print("Shannon entropy H(X) =", round(H, 4), "bits (maximum for", n, "numbers:", math.log2(n), "bits)")

# Betti number β0 (number of connected components) at different thresholds ε
def beta0(vals, eps):
    s = sorted(vals)
    return 1 + sum(1 for a, b in zip(s, s[1:]) if b - a > eps)
for eps in (0.1, 0.49, 0.5):
    print("β0 at ε =", eps, "→", beta0(values, eps))
