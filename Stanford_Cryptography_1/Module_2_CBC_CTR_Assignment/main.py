from math import ceil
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


def aes_ctr_encrypt(plaintext):
    # Convert plaintext to hexadecimal value:
    plaintext = plaintext.encode('utf-8')
    # Generate random 16 bytes key:
    key = get_random_bytes(16)
    # Generate Initialization Vectior (IV):
    iv = get_random_bytes(16)
    # Setting up AES encryption standard to use:
    cipher = AES.new(key,AES.MODE_ECB)  # usage: cipher.encrypt(blok) 
    # Calculate how much blocks are needed for keystream:
    ks_blocks = ceil(len(plaintext) / 16)
    # Declare starting counter:
    counter0 = int.from_bytes(iv, 'big')

    # Iterate for every keystream block:
    # Block is in range from 0,1,2,...,n-blocks
    # So naturally for the first iteration: counter0 + 0
    keystream = b''
    for n in range(ks_blocks):
        # Declare counter,
        # modulo 2**128 if counter passes 128-bit value ,
        # Convert the counter block to bytes:
        ctr_block = ((counter0 + n) % 2**128).to_bytes(16, 'big')
        ks_block = cipher.encrypt(ctr_block)
        keystream += ks_block
    keystream = keystream[:len(plaintext)]
    body = strxor(plaintext,keystream)
    ciphertext = iv + body
    return ciphertext, key

def aes_ctr_decrypt(ciphertext, key):
    iv = ciphertext[:16]
    body = ciphertext[16:]
    cipher = AES.new(key,AES.MODE_ECB)  # usage: cipher.encrypt(blok) 
    counter0 = int.from_bytes(iv, 'big')
    ks_blocks = ceil(len(body) / 16)
    keystream = b''
    for n in range(ks_blocks):
        ctr_block = ((counter0 + n) % 2**128).to_bytes(16, 'big')
        ks_block = cipher.encrypt(ctr_block)
        keystream += ks_block
    keystream = keystream[:len(body)]
    body = strxor(body,keystream)
    plaintext = body
    return plaintext.decode()









