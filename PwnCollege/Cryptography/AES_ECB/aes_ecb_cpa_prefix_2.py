from importlib import import_module

process = import_module("pwn").process
import string

p = process("/challenge/run")

symbols = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation


def option_1(data):
    p.sendlineafter(b"Choice? ", b"1")
    p.sendlineafter(b"Data? ", data.encode())
    red = p.recvline().decode().strip()
    return red.split("Result: ")[1]


def option_2(data):
    p.sendlineafter(b"Choice? ", b"2")
    p.sendlineafter(b"Data? ", data.encode())
    red = p.recvline().decode().strip()
    return red.split("Result: ")[1]


def split_into_blocks(ct_hex):
    """podeli hex šifrat na blokove od 32 hex cifre (16 bytes)"""
    return [ct_hex[i:i+32] for i in range(0, len(ct_hex), 32)]


def main():
    flag = ""

    while not flag.endswith("}"):
        n = len(flag)
        filler = "A" * (15 - (n % 16))
        block_index = n // 16

        target_block = split_into_blocks(option_2(filler))[block_index]

        found = False
        for symbol in symbols:
            candidate = filler + flag + symbol
            test_block = split_into_blocks(option_1(candidate))[block_index]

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