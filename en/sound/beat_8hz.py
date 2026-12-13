# beat_8hz.py — "the sound of the document": two pure tones 8 Hz apart (standard library only)
import math, struct, wave

RATE = 44100          # sample rate, Hz
SECONDS = 40          # how long the tone sounded in Chapter 7
F1, F2 = 220.0, 228.0 # two tones; the 8 Hz difference gives a beat 8 times per second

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
print("Done: beat_8hz.wav,", SECONDS, "s, tones", F1, "and", F2, "Hz, beat", F2 - F1, "Hz")
