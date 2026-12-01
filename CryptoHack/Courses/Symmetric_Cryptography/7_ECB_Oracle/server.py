# from Crypto.Cipher import AES
# from Crypto.Util.Padding import pad, unpad


# KEY = ?
# FLAG = ?


# @chal.route('/ecb_oracle/encrypt/<plaintext>/')
# def encrypt(plaintext):
#     plaintext = bytes.fromhex(plaintext)

#     padded = pad(plaintext + FLAG.encode(), 16)
#     cipher = AES.new(KEY, AES.MODE_ECB)
#     try:
#         encrypted = cipher.encrypt(padded)
#     except ValueError as e:
#         return {"error": str(e)}

#     return {"ciphertext": encrypted.hex()}]


print(len('7263af0af81d23ceccbcad9fdb5d24f5ac6c2a31ae9da93630b57d20c1984c89c6e06bc274a5b778283bcc82b4316e1c') / 2)
