from pwn import *
# unpad not needed since everything was done here removing that extra byte block 
# no real padding applied anymore

context.log_level = "error"
BLOCK = 16

# 1) get ciphertext: iv ‖ c1 ‖ ... ‖ cn (last block is the full 0x10 padding block)
d = process(["/challenge/dispatcher", "pw"])
d.recvuntil(b"TASK: ")
data = bytes.fromhex(d.recvline().strip().decode())
d.close()

blocks = [data[i:i + BLOCK] for i in range(0, len(data), BLOCK)]
blocks = blocks[:-1]  # drop last block: it is just 0x10*16 padding, already known

# 2) worker oracle (one looping connection)
conn = None

def _connect():
    global conn
    conn = process("/challenge/worker")
    conn.recvline()  # drop banner

def oracle(prev, target):
    # send prev ‖ target; worker uses prev as iv, decrypts target, checks padding
    global conn
    task = f"TASK: {(bytes(prev) + target).hex()}".encode()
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

def recover(prev_real, target):
    # recover one block; prev_real is the real block before target (iv or c[i-1])
    inter = bytearray(BLOCK)
    fake = bytearray(BLOCK)
    for index in range(BLOCK - 1, -1, -1):
        pad_value = BLOCK - index
        for j in range(index + 1, BLOCK):
            fake[j] = inter[j] ^ pad_value
        for guess in range(256):
            fake[index] = guess
            if not oracle(fake, target):
                continue
            if index == BLOCK - 1:  # last byte: rule out a coincidental longer padding
                fake[index - 1] ^= 0xFF
                ok = oracle(fake, target)
                fake[index - 1] ^= 0xFF
                if not ok:
                    continue
            inter[index] = guess ^ pad_value
            break
        else:
            log.error(f"byte {index} not found")
            break
    # real plaintext = intermediate xor the real preceding block
    return bytes(inter[i] ^ prev_real[i] for i in range(BLOCK))

# 3) recover every data block using the block before it (iv for the first)
plaintext = b""
for i in range(1, len(blocks)):
    plaintext += recover(blocks[i - 1], blocks[i])

print("pw :", plaintext.decode("latin1"))

# 4) redeem for the flag (assumes redeem reads the password from stdin)
r = process("/challenge/redeem")
r.sendline(plaintext)
print(r.recvall(timeout=5).decode("latin1", "replace").strip())