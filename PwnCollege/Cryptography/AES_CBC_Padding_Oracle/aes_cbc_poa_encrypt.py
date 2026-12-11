#!/usr/bin/env python3
from pwn import process, remote, context, PTY
from Crypto.Util.Padding import pad
from Crypto.Util.strxor import strxor

context.log_level = "error"   
BLOCK = 16

def connect():
    return process(["/challenge/worker"], stdin=PTY, stdout=PTY)

io = connect()

def send_task(blob: bytes) -> bytes:
    """Posalje jedan 'TASK: <hex>' i vrati JEDNU liniju odgovora (bez \\n).
       Ako veza pukne (EOF), reconnectuje i posalje ponovo."""
    global io
    line = b"TASK: " + blob.hex().encode()
    try:
        io.sendline(line)
        return io.recvline(timeout=5)
    except EOFError:
        io = connect()
        io.sendline(line)
        return io.recvline(timeout=5)

def oracle(blob: bytes) -> bool:
    """Padding-oracle: True ako je padding ISPRAVAN
       (worker NIJE javio 'Error'). blob = ono sto saljes kao ceo TASK
       (prvih 16 bajtova worker chita kao IV, ostatak kao telo)."""
    return b"Error" not in send_task(blob)


TARGET = b"please give me the flag, kind worker process!"
padded = pad(TARGET, BLOCK)                              
msg_blocks = [padded[i:i+BLOCK] for i in range(0, len(padded), BLOCK)]

def recover_intermediate(target_block: bytes) -> bytes:
    intermediate = bytearray(BLOCK)
    for k in range(BLOCK - 1, -1, -1):
        pad_len = BLOCK - k
        fake = bytearray(BLOCK)
        for j in range(k + 1, BLOCK):
            fake[j] = intermediate[j] ^ pad_len
        for guess in range(256):
            fake[k] = guess
            if oracle(bytes(fake) + target_block):
                if k == BLOCK - 1:
                    probe = bytearray(fake)
                    probe[k - 1] ^= 0xFF
                    if not oracle(bytes(probe) + target_block):
                        continue
                intermediate[k] = guess ^ pad_len
                break
    return bytes(intermediate)


def forge() -> bytes:
    anchor = bytes(BLOCK)
    cipher_blocks = [anchor]
    for block in reversed(msg_blocks):
        inter = recover_intermediate(cipher_blocks[0])
        prev = strxor(inter, block)
        cipher_blocks.insert(0, prev)
    return b"".join(cipher_blocks)

if __name__ == "__main__":
    forged = forge()
    io.sendline(b"TASK: " + forged.hex().encode())
    print(io.recvrepeat(2).decode(errors="replace"))