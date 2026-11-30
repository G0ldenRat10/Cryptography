import requests
import string

URL = "https://aes.cryptohack.org/ecb_oracle/encrypt/"

def encrypt(data):
    # server prima heks, a vraća JSON sa šifratom u heksu
    r = requests.get(URL + data.hex() + "/")
    return r.json()["ciphertext"]

known = b"crypto{"

# kandidati: prvo najverovatniji znakovi, da bude manje zahteva
candidates = (string.ascii_lowercase + string.digits + "_}" +
              string.ascii_uppercase + string.punctuation).encode()

while not known.endswith(b"}"):
    filler = b"A" * (31 - len(known))

    # korak A: meta = prva 2 bloka = 32 bajta = 64 heks znaka
    target = encrypt(filler)[:64]

    # korak B: probaj svaki kandidat
    for c in candidates:
        guess = filler + known + bytes([c])
        if encrypt(guess)[:64] == target:
            known += bytes([c])
            print(known)          # vidiš kako flag raste
            break
    else:
        print("Nijedan kandidat nije pogodio, proveri logiku koda")
        break

print("FLAG:", known.decode())