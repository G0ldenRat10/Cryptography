from importlib import import_module

process = import_module("pwn").process
import string

p = process("/challenge/run")

symbols = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation


def option_1(symbol):
    p.sendlineafter(b"Choice? ", b"1")
    p.sendlineafter(b"Data? ", symbol.encode())
    red = p.recvline().decode().strip()
    return red.split("Result: ")[1]


def option_2(length):
    p.sendlineafter(b"Choice? ", b"2")
    p.sendlineafter(b"Length? ", str(length).encode())
    red = p.recvline().decode().strip()
    return red.split("Result: ")[1]


def main():
    flag = "}"

    while not flag.startswith("pwn.college{"):
        length = len(flag) + 1
        current_cipher_flag = option_2(length)

        found = False
        for symbol in symbols:
            candidate = symbol + flag
            if option_1(candidate) == current_cipher_flag:
                flag = candidate
                print(flag)
                found = True
                break

        if not found:
            print("ERROR: Symbol not found, check the protocol")
            return


if __name__ == "__main__":
    main()
    p.close()