from pwn import *
import string

p = process("/challenge/run")

lowercase  = string.ascii_lowercase
uppercase  = string.ascii_uppercase
digits     = string.digits
punctuation = string.punctuation

string_list = [lowercase, uppercase, digits, punctuation]


def option_1(symbol):
    p.sendlineafter(b"Choice? ", b"1")
    p.sendlineafter(b"Data? ", symbol.encode())
    red = p.recvline().decode().strip()
    return red.split("Result: ")[1]


def option_2(index, length):
    p.sendlineafter(b"Choice? ", b"2")          
    p.sendlineafter(b"Index? ", str(index).encode())
    p.sendlineafter(b"Length? ", str(length).encode())
    red = p.recvline().decode().strip()
    return red.split("Result: ")[1]


def main():
    dcm = {}
    for string_type in string_list:
        for symbol in string_type:
            dcm[symbol] = option_1(symbol)

    flag = 'pwn.college{'
    index = 0

    while not flag.endswith('}'):
        length = len(flag) + 1                       
        current_cipher_flag = option_2(index, length) 

        found = False
        for symbol in dcm:
            candidate = flag + symbol
            if option_1(candidate) == current_cipher_flag:
                flag = candidate
                print(flag)
                found = True
                break

        if not found:
            print("ERROR: Symbol not found, check the protocol")
            return


if __name__ == '__main__':
    main()
    p.close()