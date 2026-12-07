from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

#flag = open("/flag", "rb").read()
#key = get_random_bytes(16)
#cipher = AES.new(key=key, mode=AES.MODE_CBC)
#ciphertext = cipher.iv + cipher.encrypt(pad(flag, cipher.block_size))
#print(f"AES Key (hex): {key.hex()}")
#print(f"Flag Ciphertext (hex): {ciphertext.hex()}")

def decrypt(encoded: bytes, key: bytes) -> str:
    iv , ciphertext = encoded[:AES.block_size], encoded[AES.block_size:]  #  iv = intialization vector

    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)
    return plaintext.decode("utf-8")
    

aes_key = bytes.fromhex('041f1a06143a438ad4a53f348ac1bc9b')
flag_ciphertext = bytes.fromhex('8ba5db0ece1816f5c03aa8e2ab3d536abce6cc4667c4fbba3328b3bdd435796baa402cbb04b94080aa6ff01df594e934b34ec3710950099d30feee2f74c0ca1c089ebf2f8eb6fc3a2502384e92e1013e')

print(decrypt(flag_ciphertext,aes_key))