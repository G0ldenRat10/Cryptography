def otp_encrypt(plaintext: bytes, key: bytes) -> bytes:
    if len(key) < len(plaintext):
        raise ValueError("Key is not the same size as text!")
    return bytes(p^k for p, k in zip(plaintext,key))

key = bytes.fromhex('436125c17ee8b9636c740ae55185fc55189ccebb05813494c5bcea77217bab36b88e3cce7a10cae6a60f19e3d11b405001c3bb613dbadfe329ba960d')
ciphertext = bytes.fromhex('33164bef1d87d50f09136f9e61ecb31d40c5a3fc44b059d7f6f5bc1a1909ee51f3f674a5376888c8f7572980ab563a27428dc33469f4eaa653edeb07')

flag = otp_encrypt(ciphertext, key)
print(flag.decode("ascii"))

# pwn.college{}
