from Crypto.PublicKey import RSA 

with open('Cryptohack/Challenges/General/Data_Formats/Privacy-Enchanced-Mail/privacy_enhanced_mail.pem', 'r') as file:
    key = RSA.import_key(file.read())
    
d = key.d
print(d)

# p & q - dva prosta broja, u praksi 1024 bita (oko 300 cifara) i biraju se nasumicno
# n = p * q - n je javan,sva racunanja idu mod n, pa poruka mora biti broj manji od n
# φ(n) = (p-1)(q-1) - je broj brojeva od 1 do n koji nemaju zajednicki delilac sa n , za n = p*q to je uvek (p-1)(q-1), φ je tajna, ko zna to lako izracuna d
# uslovi za e: 1 < e < φ i nzd(e,φ) = 1 (e i φ) ne smeju imati zajednicki delilac
# u praksi je skoro uvek e = 65537 
# uslovi za d: e · d ≡ 1 (mod φ)
# d = e⁻¹ mod φ (modularni inverz) (nalazi se prosirenim euklidovim algoritmom)
# Kljucevi:
# javni kljuc: k = (n,e)
# privatni kljuc: d