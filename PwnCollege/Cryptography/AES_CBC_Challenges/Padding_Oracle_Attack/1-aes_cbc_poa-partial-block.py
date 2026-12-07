from pwn import *
from Crypto.Util.Padding import unpad

context.log_level = "error"
BLOCK = 16

# 1) get the encrypted password straight from the dispatcher
d = process(["/challenge/dispatcher", "pw"])
d.recvuntil(b"TASK: ")
data = bytes.fromhex(d.recvline().strip().decode())
d.close()
iv, ct = data[:BLOCK], data[BLOCK:]

# 2) padding-oracle attack against the worker (one looping connection)
conn = None

def _connect():
    global conn
    conn = process("/challenge/worker")
    conn.recvline()  # drop banner

def oracle(fake_iv):
    # true if padding is valid (worker prints "Error:" only on bad padding)
    global conn
    task = f"TASK: {(bytes(fake_iv) + ct).hex()}".encode()
    if conn is None:
        _connect()
    try:
        conn.sendline(task)
        resp = conn.recvline()
    except EOFError:
        _connect()
        conn.sendline(task)
        resp = conn.recvline()
    return b"Error" not in resp

intermediate = bytearray(BLOCK)
fake = bytearray(BLOCK)

for index in range(BLOCK - 1, -1, -1):
    pad_value = BLOCK - index
    for j in range(index + 1, BLOCK):
        fake[j] = intermediate[j] ^ pad_value
    for guess in range(256):
        fake[index] = guess
        if not oracle(fake):
            continue
        if index == BLOCK - 1:  # last byte: rule out a longer existing padding
            fake[index - 1] ^= 0xFF
            still_valid = oracle(fake)
            fake[index - 1] ^= 0xFF
            if not still_valid:
                continue
        intermediate[index] = guess ^ pad_value
        break
    else:
        log.error(f"byte {index} not found")
        break

password = unpad(bytes(intermediate[i] ^ iv[i] for i in range(BLOCK)), BLOCK)
print("pw :", password.decode("latin1"))

# 3) redeem for the flag (assumes redeem reads the password from stdin)
r = process("/challenge/redeem")
r.sendline(password)
print(r.recvall(timeout=5).decode("latin1", "replace").strip())