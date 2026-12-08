from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Util.strxor import strxor
from Crypto.Random import get_random_bytes


def aes_cbc_encrypt(plaintext):
    # Padding hexadecimal value:
    padded = pad(plaintext.encode('utf-8'), 16)
    # Generating classic 16 bytes AES key:
    key = get_random_bytes(16)
    # Generate Initialization Vectior (IV):
    iv = get_random_bytes(16)
    # Setting up AES encryption standard to use:
    cipher = AES.new(key,AES.MODE_ECB)  # usage: cipher.encrypt(blok) 
    # Starting point:
    ciphertext = iv      # IV is always at the start of output
    previous = iv

    for i in range(0,len(padded), 16):
        block = padded[i:i+16]
        entrance = strxor(block,previous)
        encrypted = cipher.encrypt(entrance)
        ciphertext += encrypted
        previous = encrypted

    return ciphertext, key

def aes_cbc_decrypt(ciphertext,key):
    # Pulling out IV from ciphertext:
    iv = ciphertext[:16]
    # The rest after isolating IV is ciphertext:
    ciphertext = ciphertext[16:]
    # Setting up AES decryption standard to use:
    cipher = AES.new(key,AES.MODE_ECB)  # usage: cipher.decrypt(blok) 
    # Setting for the first iteration iv as "previous",
    # on other it will be plaintext
    previous = iv
    plaintext_blocks = []
    #Decryption proces:
    for i in range(0,len(ciphertext),16):
        c_block = ciphertext[i:i+16]
        c_block_decrypted = cipher.decrypt(c_block)
        plaintext = strxor(c_block_decrypted,previous)
        plaintext_blocks.append(plaintext)
        previous = c_block

    plaintext = ""
    for block in plaintext_blocks:
        plaintext += block.decode()
    return plaintext









