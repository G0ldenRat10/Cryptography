original_cipher = bytes.fromhex('5c0b40b739')
m_original = b'sleep'
m_target   = b'flag!'

# c1 - original cipher    c2 - new cipher
# m1 - original message   m2 - target message
# k = c1 ⊕ m1
# c2 = (c1 ⊕ m1) ⊕ m2 = k ⊕ m

new_cipher = bytes(c ^ a ^ b for c, a, b in zip(original_cipher, m_original, m_target))
print(new_cipher.hex())

# input:
# ./worker
# TASK: 490b44b568
