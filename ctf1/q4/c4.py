from typing import List

def decrypt(ciphers: List[bytes]) -> str:
    length = len(ciphers[0])
    result = [0] * length       
    for c in ciphers:
        for i in range(length):
            result[i] |= c[i]
    return bytes(result).decode('utf-8')

def decrypt_wrapper(filename: str = "ciphers.dat") -> str:
    with open(filename, "r") as f:
        ciphers = [bytes.fromhex(line.strip()) for line in f if line.strip()]

    return decrypt(ciphers)

if __name__ == "__main__":
    print(decrypt_wrapper()) # output the flag
