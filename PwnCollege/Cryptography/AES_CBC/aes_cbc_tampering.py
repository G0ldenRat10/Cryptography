"""
CBC BIT-FLIPPING 

CBC decryption:
    P[i] = Dec(C[i]) XOR C[i-1]      (C[-1] = IV)

Changing Δ in C[i-1] (or IV for i=0) changes P[i] exactly by Δ:
    P'[i] = P[i] XOR Δ

Attack (sleep → flag!):
    Δ = b"sleep" XOR b"flag!"
    new_IV = IV XOR Δ          # only first 5 bytes

TASK structure:
    TASK = IV (16 B) || C[0] (16 B) || C[1] ...

"""

data_hex = '6e510dcc8260e51ab8f1da93dfc0c826939151fce676f1553dae41e9505e8c22'
data = bytes.fromhex(data_hex)
iv, ciphertext = data[:16], data[16:]

original = b"sleep"
target   = b"flag!"

delta = bytes(o ^ t for o, t in zip(original, target))

new_iv = bytearray(iv)
for i in range(len(delta)):
    new_iv[i] ^= delta[i]
new_iv = bytes(new_iv)

worker_input = new_iv.hex() + ciphertext.hex()
print(f'echo "TASK: {worker_input}" | ./worker')