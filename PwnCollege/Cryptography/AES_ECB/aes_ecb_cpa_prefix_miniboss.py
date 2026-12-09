from importlib import import_module

process = import_module("pwn").process
import string

p = process("/challenge/run")

symbols = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation

def encrypt(prefix):
    p.sendlineafter(b"Data? ", prefix.encode().hex().encode())  # hex input needed
    red = p.recvline().decode().strip()
    return red.split("Ciphertext: ")[1]

def split_into_blocks(ct_hex):
    """podeli hex ciper na blokove od 32 hex cifre (16 bytes)"""
    return [ct_hex[i:i+32] for i in range(0, len(ct_hex), 32)]


def main():
    flag = ""

    while not flag.endswith("}"):
        n = len(flag)
        filler = "A" * (15 - (n % 16))
        block_index = n // 16

        target_block = split_into_blocks(encrypt(filler))[block_index]

        found = False
        for symbol in symbols:
            candidate = filler + flag + symbol
            test_block = split_into_blocks(encrypt(candidate))[block_index]

            if test_block == target_block:
                flag += symbol
                print(flag)
                found = True
                break

        if not found:
            print("ERROR: Symbol not found, check the protocol")
            return


if __name__ == "__main__":
    main()
    p.close()