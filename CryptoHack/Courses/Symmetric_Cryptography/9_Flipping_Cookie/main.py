"""
You can get a cookie for my website, but it won't help you read the flag... I think.
"""
from Crypto.Util.strxor import strxor

# {"cookie":"a1d814639faabc0f833435ce183272709acf3e833264fa4d7c76f772cfdc10de5e22bed1a021773356a79a6eb4c8a5c0"}

cookie = 'a1d814639faabc0f833435ce183272709acf3e833264fa4d7c76f772cfdc10de5e22bed1a021773356a79a6eb4c8a5c0'
cookie = bytes.fromhex(cookie)
iv = cookie[:16]
body = cookie[16:]

cleartext = b'admin=False;expiry=<timestamp>' 
old_ct_block = cleartext[:16]  # takes first 16 bytes of block (what i need)
print(f"Old cleartext block :{old_ct_block}")
new_ct_block = (old_ct_block[0:6] + b"True" + b";" + old_ct_block[11:16])
print(f"New cleartext block: {new_ct_block}")

# new_iv[i] = iv[i] XOR known_plaintext[i] XOR desired_plaintext[i]

new_iv = strxor(strxor(iv,old_ct_block),new_ct_block)

# result:
print(f"cookie: {body.hex()}")
print(f"iv: {new_iv.hex()}")