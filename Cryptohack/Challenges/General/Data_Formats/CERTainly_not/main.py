import ssl
from Crypto.PublicKey import RSA 

with open("Cryptohack/Challenges/General/Data_Formats/CERTainly_not/2048b-rsa-example-cert.der", "rb") as file:
    der_data = file.read()

pem_text = ssl.DER_cert_to_PEM_cert(der_data)
key = RSA.import_key(pem_text)
print(key.n)