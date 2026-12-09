"""
CBC BIT-FLIPPING + PKCS7 PADDING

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

from Crypto.Util.Padding import pad

data_hex = '2117f138da6ad160bc5034c4c90fda363b3e2eebd4061d2a0baf7dd8efaebdee'
data = bytes.fromhex(data_hex)
print(data)
iv, ciphertext = data[:16], data[16:]

original = b"sleep"
target   = b"flag"

# Padding the original and target since they are not the same length anymore,
# like in previous challenge (where it was 5 bytes each), now I'll have to make them into same length
# fully 16 bytes block both and add padding for the missing parts of blocks

# Since b"sleep" has 5 bytes now, Ill have to add 16-5 = [11] pads
original = pad(original, 16)  # b'sleep\x0b\x0b\x0b\x0b\x0b\x0b\x0b\x0b\x0b\x0b\x0b'     (11 × 0x0b)

# Since b"flag" has 4 bytes now, Ill have to add 16-4 = [12] pads
target = pad(target, 16)      # b'flag\x0c\x0c\x0c\x0c\x0c\x0c\x0c\x0c\x0c\x0c\x0c\x0c'  (12 × 0x0c)

delta = bytes(o ^ t for o, t in zip(original, target))

new_iv = bytearray(iv)
for i in range(len(delta)):
    new_iv[i] ^= delta[i]
new_iv = bytes(new_iv)

worker_input = new_iv.hex() + ciphertext.hex()
print(f'echo "TASK: {worker_input}" | ./worker')