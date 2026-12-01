from typing import List
from Crypto.Util.strxor import strxor

A = 0x243f6a8885a308d313198a2e03707345
C = 0xb7e151628aed2a6abf7158809cf4f3c7
M = 2 ** 128

def load_ciphertexts(filename="ciphertexts.hex") -> List[bytes]:
    _ciphertexts = []
    with open(filename, "r") as f:
        for _line in f.readlines():
            _ciphertexts.append(bytes.fromhex(_line))

    return _ciphertexts

def mod_inv(_x: int, _M: int) -> int:
    """
    Modular Inverse of _x mod _M
    _x⁻¹ (mod _M)
    """

    return pow(_x, -1, _M)


ciphertexts: List[bytes] = load_ciphertexts()

A = 0x243f6a8885a308d313198a2e03707345
C = 0xb7e151628aed2a6abf7158809cf4f3c7
M = 2 ** 128

Cmod = C%M
Amod = A%M
Amodinv = mod_inv(A, M)

#key = msg xor cipher
#key = ((given) + (char encoded)) xor cipher
#key = (given xor cipher[0:14]) | (char_encoded xor cipher[15])

message = bytes()
for i in range(len(ciphertexts)):
    starting15_key = (bytes(a^b for a,b in zip(("The next char: ").encode('utf-8'), ciphertexts[i][:15])))
    seed = 0
    for j in range(256):
        seed = (int.from_bytes(starting15_key + bytes([j])) - Cmod) * Amodinv
        seed = seed % M
        if (seed < 2**64):
            message = message + bytes([ciphertexts[i][15] ^ j])
            break

message.decode('utf-8')
print(message)
    
   
#key = (Amod * seed) mod + Cmod
#key - Cmod = (Amod * seed) mod
#(key - Cmod) * Amodinv = seed mod 