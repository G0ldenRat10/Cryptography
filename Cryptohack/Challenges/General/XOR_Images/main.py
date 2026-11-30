import numpy as np
from PIL import Image # pip install Pillow

def xor_images(path1, path2, out_path="xor.png"):

    a = Image.open(path1)
    b = Image.open(path2)

    # normalizuj na isti colour space (RGB) i istu veličinu (veća)

    a = a.convert("RGB")
    b = b.convert("RGB")

    w = max(a.width, b.width)
    h = max(a.height, b.height)

    if a.size != (w, h):
        a = a.resize((w, h))
    if b.size != (w, h):
        b = b.resize((w, h))

    # u NumPy
    arr_a = np.array(a, dtype=np.uint8)
    arr_b = np.array(b, dtype=np.uint8)

    # 3. Bitwise XOR po pikselima i kanalima
    result = np.bitwise_xor(arr_a, arr_b)

    # 4. Sačuvaj kao PNG (bez gubitaka)
    Image.fromarray(result).save(out_path)
    print(f"Saved: {out_path}  ({w}x{h})")

xor_images("Cryptohack/Challenges/General/XOR_Images/flag.png", "Cryptohack/Challenges/General/XOR_Images/lemur.png", "Cryptohack/Challenges/General/XOR_Images/xor.png")