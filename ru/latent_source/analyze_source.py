# analyze_source.py — разбор файла «Латентного истока» (только стандартная библиотека Python 3)
import sys, struct, hashlib, math
from collections import Counter

path = sys.argv[1]
data = open(path, "rb").read()

print("Размер файла:", len(data), "байт")
print("SHA-256 файла:", hashlib.sha256(data).hexdigest())
print("SHA-256 слова 'test':", hashlib.sha256(b"test").hexdigest())

magic = data[0:6].decode("ascii")
payload_len = struct.unpack("<H", data[14:16])[0]
values = struct.unpack("<%df" % (payload_len // 4), data[16:16 + payload_len])
print("Заголовок:", magic, "| длина полезной части:", payload_len, "байт |", len(values), "чисел float32")
print("Значения:", values)

n = len(values)
mu = sum(values) / n
var = sum((v - mu) ** 2 for v in values) / n
print("μ  =", round(mu, 6))
print("σ² =", round(var, 6))

counts = Counter(values)
H = -sum((c / n) * math.log2(c / n) for c in counts.values())
print("Энтропия Шеннона H(X) =", round(H, 4), "бит (максимум для", n, "чисел:", math.log2(n), "бит)")

# Числа Бетти β0 (число связных компонент) при разных порогах ε
def beta0(vals, eps):
    s = sorted(vals)
    return 1 + sum(1 for a, b in zip(s, s[1:]) if b - a > eps)
for eps in (0.1, 0.49, 0.5):
    print("β0 при ε =", eps, "→", beta0(values, eps))
