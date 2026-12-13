# beat_8hz.py — «звук документа»: два чистых тона, разнесённые на 8 Гц (только стандартная библиотека)
import math, struct, wave

RATE = 44100          # частота дискретизации, Гц
SECONDS = 40          # столько звучал тон в главе 7
F1, F2 = 220.0, 228.0 # два тона; разница 8 Гц даёт биение 8 раз в секунду

with wave.open("beat_8hz.wav", "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(RATE)
    frames = bytearray()
    for i in range(RATE * SECONDS):
        t = i / RATE
        s = 0.25 * (math.sin(2 * math.pi * F1 * t) + math.sin(2 * math.pi * F2 * t))
        frames += struct.pack("<h", int(s * 32767))
    w.writeframes(bytes(frames))
print("Готово: beat_8hz.wav,", SECONDS, "с, тоны", F1, "и", F2, "Гц, биение", F2 - F1, "Гц")
