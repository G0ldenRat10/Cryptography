# Ranjivost ECB/CBC mismatch:
# Enkripcija koristi CBC režim, pa šifrat ima oblik IV || C1 || C2 || ..., IV (Initialization Vector) je
# prvih 16 bajtova = prvih 32 heksadecimalne cifre šifrata koji vraća encrypt_flag
# gde CBC dekripcija zahteva P[i] = AES_Decrypt(C[i]) XOR C[i-1] (za prvi blok C[-1] = IV).
# Međutim, servis za dekripciju koristi ECB režim, pa vraća samo AES_Decrypt(C[i]) — bez XOR koraka sa prethodnim blokom.
# Pošto je XOR involucija i javna operacija,
# taj nedostajući korak možemo ručno da vratimo:
# uzmemo izlaz servisa i XOR-ujemo ga sa prethodnim blokom šifrata (ili IV za prvi blok),
# čime rekonstruišemo originalni otvoreni tekst bez poznavanja ključa.
# Dakle, ranjivost ne leži u AES-u (koji je jak),
# već u nekonzistentnoj upotrebi režima rada — CBC i ECB nisu kompatibilni, pa se lančani mehanizam CBC-a gubi,
# a napadač ga može ručno obnoviti jer je XOR deterministički i javan.
#
# ecb_plaintext je dobijen slanjem CELOG šifrata (IV || C1 || C2) decrypt funkciji,
# pa sadrži 3 bloka: AES_Decrypt(IV) || AES_Decrypt(C1) || AES_Decrypt(C2).
# Prvi blok, AES_Decrypt(IV), nam ne treba, jer IV nikad nije bio šifrovan.


"""
Lets compare what different modes of operation are

https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation

So AES is a block cipher and on comparing ECB and CBC modes we find that

ECB mode simply returns the output of the block cipher, no funny tricks

CBC mode takes the output from the previous block and XORs it with the plaintext

before feeding it to the block cipher. 
This way current encryption is dependent upon all previous encryptions And repeated plaintext blocks dont get encrypted to the same stuff!

Cool! Now coming to the challenge, if we have a CBC mode encrypted ciphertext and ECB decrypter, what else do we need?

NOTHING just take the ciphertext from the previous block and xor it with the current block before feeding it the decrypter

flagBlock0=D(cipherBlock0)⊕IV

flagBlock1=D(cipherBlock1)⊕cipherBlock0

Ascii decode the flag for fun
"""
 
cbc_ciphertext = '39d125faab16bfa609c70cd48a525b41ba23a99e7c89ea588d5e3ad2450f988937648a74b39e19942b67d894d39a7ab8'
ecb_plaintext  = '7f48b117c059182ac3ae64d6251616f25aa35c8adf79c4956aa553e1ff313074e517dfae4dedb569ba011bf3642eb9f4'
 
 
def return_block_number_aes(text):
    if len(text) % 32 == 0:
        print("Formatting is correct.")                      
    else:
        print("Formatting for AES is incorrect.")            
        return None                                          
    num_blocks = len(text) // 32
    print(f"The number of blocks is: {num_blocks}.\n")       
    return num_blocks
 
 
def ecb_cbc_mismatch(cbc_ciphertext, ecb_plaintext):
    num_blocks_cbc_total = return_block_number_aes(text=cbc_ciphertext)  # IV + C1 + C2 = 3
    num_blocks_ecb       = return_block_number_aes(text=ecb_plaintext)   # D(IV) + D1 + D2 = 3
 
    if num_blocks_cbc_total is None or num_blocks_ecb is None:
        return None
 
    if num_blocks_cbc_total != num_blocks_ecb:
        print("Block number is not equal!")
        return None
 
    # IV je prvi blok, šifrat su ostali
    iv_hex     = cbc_ciphertext[:32]
    cipher_hex = cbc_ciphertext[32:]
 
    # deli na blokove od 32 hex cifre
    cbc_blocks = [cipher_hex[i:i+32] for i in range(0, len(cipher_hex), 32)]
    ecb_blocks = [ecb_plaintext[i:i+32] for i in range(0, len(ecb_plaintext), 32)]
 
    # preskačem prvi blok, AES_Decrypt(IV), da bi ecb_blocks[0] bio AES_Decrypt(C1)
    ecb_blocks = ecb_blocks[1:]
 
    cleartext_blocks = []
    for i in range(len(ecb_blocks)):                    # broj blokova posle preskakanja
        d_i = bytes.fromhex(ecb_blocks[i])              # AES_Decrypt(C[i])
        prev = bytes.fromhex(iv_hex) if i == 0 else bytes.fromhex(cbc_blocks[i-1])
        block = bytes(x ^ y for x, y in zip(d_i, prev))
        cleartext_blocks.append(block)
 
    return b"".join(cleartext_blocks)
 
 
result = ecb_cbc_mismatch(cbc_ciphertext=cbc_ciphertext, ecb_plaintext=ecb_plaintext)
if result is not None:
    print(result.decode())                              # .decode() za čist tekst