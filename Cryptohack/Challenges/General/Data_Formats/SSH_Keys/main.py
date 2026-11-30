from Crypto.PublicKey import RSA 

with open('Cryptohack/Challenges/General/Data_Formats/SSH_Keys/bruce_rsa.pub', 'r') as file:
    key = RSA.import_key(file.read())

print(key.n)