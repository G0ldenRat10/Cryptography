from Crypto.Cipher import AES
import hashlib
import random

with open("Cryptohack/Courses/SYMMETRIC_CRIPTOGRAPHY/Passwords_As_Keys/words.txt") as f:
    words = [w.strip() for w in f.readlines()]


def decrypt(ciphertext, password_hash):
    ciphertext = bytes.fromhex(ciphertext)
    key = password_hash

    cipher = AES.new(key, AES.MODE_ECB)
    try:
        decrypted = cipher.decrypt(ciphertext)
    except ValueError as e:
        return {"error": str(e)}

    return {"plaintext": decrypted.hex()}

# ovo outputuje onaj dole ciphertext:

#keyword = random.choice(words)
#KEY = hashlib.md5(keyword.encode()).digest()
#FLAG = ?

#def encrypt_flag():
#    cipher = AES.new(KEY, AES.MODE_ECB)
#    encrypted = cipher.encrypt(FLAG.encode())
#
#    return {"ciphertext": encrypted.hex()}

# Napad:
ciphertext = 'c92b7734070205bdf6c0087a751466ec13ae15e6f1bcdd3f3a535ec0f4bbae66'

# znam da je u enkripciji u pitanju md5 vrsta hash-a
md5_words = []
for word in words:
    word = hashlib.md5(word.encode()).digest() # svaki element u listi words pretvaram u md5 hashovanu verziju 
    md5_words.append(word)


# sad radim dictionary attack nad decrypt(ciphertext,password_hash) gde cu koristiti dictionary md5 verziju od words.txt 
# kao parametre dok ne ubodem sta treba
for md5_word in md5_words:
    plaintext = decrypt(ciphertext,md5_word)
    raw_bytes = bytes.fromhex(plaintext["plaintext"])
    if b"crypto{" in raw_bytes:
        print(raw_bytes.decode("utf-8"))
        break