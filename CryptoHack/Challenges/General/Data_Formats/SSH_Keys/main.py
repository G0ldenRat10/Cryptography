from pathlib import Path
from Crypto.PublicKey import RSA 

with open(Path(__file__).parent / "bruce_rsa.pub", 'r') as file:
    key = RSA.import_key(file.read())

print(key.n)