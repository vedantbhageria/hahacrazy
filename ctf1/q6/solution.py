import string
from collections import Counter
import numpy as np

ALPHABET_START = 0x20
ALPHABET_SIZE  = 95   # 0x20 .. 0x7E inclusive

def is_in_alphabet(c: str) -> bool:
    return ALPHABET_START <= ord(c) < ALPHABET_START + ALPHABET_SIZE

with open("freqanalysis.txt", "r", encoding="utf-8") as f:
    text = f.read()

with open("ciphertext.txt", "r", encoding="utf-8") as f:
    ciphertext = f.read()

def freq_vector(chars):
    counts = Counter(ord(c) - ALPHABET_START for c in chars if is_in_alphabet(c))
    vec = np.array([counts.get(k, 0) for k in range(95)], dtype=float)
    return vec

#every character at a position i where i mod 12 is the same is shifted by the same number, so we can make columns of consisting of i, i+12, i+ 24

length = len(ciphertext)
columns = []
for j in range(12):
    a = [ciphertext[i] for i in range(j,length,12)]
    columns.append(a)

ref_vec = freq_vector(text)
ref_probs = ref_vec/ref_vec.sum()

key = []
for j in range(12):
    col_vec = freq_vector(columns[j])   
    best_shift, best_score = None, float("inf")
    for shift in range(95):

        shifted = np.array([col_vec[(k + shift) % 95] for k in range(95)])
        shifted_probs = shifted / shifted.sum()
        score = np.sum(((shifted_probs - ref_probs) ** 2)/(ref_probs + 1e-6))
        if score < best_score:
            best_score, best_shift = score, shift
    key.append(best_shift)

key_str = "".join(chr(ALPHABET_START + s) for s in key)
print("Recovered key:", repr(key_str))

def decrypt(ciphertext, key):
    L = len(key)
    out = []
    for i, c in enumerate(ciphertext):
        k = ord(key[i % L]) - ALPHABET_START
        p = (ord(c) - ALPHABET_START - k) % 95
        out.append(chr(ALPHABET_START + p))
    return "".join(out)

plaintext = decrypt(ciphertext, key_str)
print(plaintext)








