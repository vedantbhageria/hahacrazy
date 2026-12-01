from Crypto.Util.strxor import strxor
from Crypto.Random import get_random_bytes



with open("ciphertext1.enc", 'rb') as f:
    c1 = f.read()

with open("ciphertext2.enc", 'rb') as f:
    c2 = f.read()

m1m2 = strxor(c1, c2)

guess = b"cs409m{decryption_of_encrypted_data_reveal_information}"
guess_padded_flag = guess.ljust(len(m1m2), b'\x00') 

result = strxor(m1m2, guess_padded_flag)
print(result[:len(guess)])  

#flagc looks like cs409m{
#msgc is related to cryptography



