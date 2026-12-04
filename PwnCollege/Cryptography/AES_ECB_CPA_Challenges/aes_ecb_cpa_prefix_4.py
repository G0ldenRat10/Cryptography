from pwn import *          
import requests            # post, get
import base64             
import re                  # base64 from html
import string

URL = "http://challenge.localhost/"

symbols = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation


def encrypt(prefix):
    """
    Enc(prefix + '|' + flag)
    """
    requests.post(URL + "reset")

    # 2) plaintext: prefix + '|' + flag.
    requests.post(URL, data={"content": prefix})

    # 3) GET page; server returns HTML with base64 cipher inside <pre>...</pre>.
    html = requests.get(URL).text

    # take base64 text between <pre> and </pre> 
    b64 = re.search(r"<pre>(.*?)</pre>", html, re.S).group(1).strip()

    # decode base64 to raw bytes of cipher, return as hex
    # so that split_into_blocks works without aditional changes
    return base64.b64decode(b64).hex()


def split_into_blocks(ct_hex):
    """Podeli heks šifrat na blokove od 32 heks cifre (= 16 bajtova po bloku)."""
    return [ct_hex[i:i + 32] for i in range(0, len(ct_hex), 32)]


def main():
    recovered = ""

    while not recovered.endswith("}"):
        n = len(recovered)

        filler = "A" * (15 - (n % 16))

        block_index = n // 16

        target_block = split_into_blocks(encrypt(filler))[block_index]

        found = False
        for symbol in symbols:

            candidate = filler + recovered + symbol
            test_block = split_into_blocks(encrypt(candidate))[block_index]

            if test_block == target_block:
                recovered += symbol
                print(recovered)
                found = True
                break

        if not found:
            print("ERROR: znak nije nađen, proveri interfejs/skup znakova")
            return

    print("FLAG:", recovered.lstrip("|"))


if __name__ == "__main__":
    main()