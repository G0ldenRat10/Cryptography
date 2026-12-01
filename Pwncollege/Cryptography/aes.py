# Advanced Encryption Standard (ECB - Electronic Codebook)
# AES Key (hex): f8362491574d76872702712f157aa5bc
# Flag Ciphertext (hex): 9ad1c140367a70959391e7b13310ba9d0070bc94ab0828abafd3209b1e9677c457d1d6fdae1b902a7ead7be43dafb1a7b05cf4873d32602d1808e16489c5dad0

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

key = bytes.fromhex('f8362491574d76872702712f157aa5bc')
ciphertext = bytes.fromhex('9ad1c140367a70959391e7b13310ba9d0070bc94ab0828abafd3209b1e9677c457d1d6fdae1b902a7ead7be43dafb1a7b05cf4873d32602d1808e16489c5dad0')
n_blocks = int(len(ciphertext) / len(key))

plaintext = unpad(AES.new(key, AES.MODE_ECB).decrypt(ciphertext), n_blocks)
print(plaintext) # FLAG