from pwn import *

HOST = "10.129.6.191"
PORT = 8081

# Uncomment the 'process' line below when you want to test locally, uncomment the 'remote' line below when you want to execute your exploit on the server
# target = process(["python", "./server.py"])
target = remote(HOST, PORT)

def recvuntil(msg):
    resp = target.recvuntil(msg.encode()).decode()
    print(resp)
    return resp

def sendline(msg):
    print(msg)
    target.sendline(msg.encode())

def recvline():
    resp = target.recvline().decode()
    print(resp)
    return resp

def recvall():
    resp = target.recvall().decode()
    print(resp)
    return resp


s = b"A"*4000
payload = s.hex()
# ===== YOUR CODE ABOVE =====


recvuntil("string: ")
sendline(payload)

for level in range(100):
    recvuntil("c1: ")
    c1 = recvline().strip()

    recvuntil("c2: ")
    c2 = recvline().strip()
    
    recvuntil("c1 or c2: ")

    # ===== YOUR CODE BELOW =====
    ct_A = bytes.fromhex(c1)
    ct_B = bytes.fromhex(c2)

    d_A = bytes(a ^ b for a, b in zip(ct_A, s))
    d_B = bytes(a ^ b for a, b in zip(ct_B, s))

    if 0x00 not in d_A:
        guess = 1     
    else:
        guess = 2     

    print(level, guess)
    # ===== YOUR CODE ABOVE =====

    sendline(f"c{guess}")

# recvall()
try:
    resp = target.recvall(timeout=5).decode()
except Exception as e:
    print("recvall issue:", e)
print(resp)
target.close()
