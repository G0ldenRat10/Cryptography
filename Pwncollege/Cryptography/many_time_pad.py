"""
XOR: it is a distributative, commutative, and associative operation

message1 ⊕ key = cipher1 
message2 ⊕ key = cipher2

cipher1 ⊕ cipher2 = message1 ⊕ key ⊕ message2 ⊕ key = message1 ⊕ message2 ⊕ (key ⊕ key) = message1 ⊕ message2 ⊕ (0) = message1 ⊕ message2

message1 = (message1 ⊕ message2) ⊕ message2 => OVO MENI TREBA, DA VIDIM FLAG

key = message ⊕ cipher  => OVO JE DRUGA RANJIVOST MTP-a DA SE NADJE KEY 
"""

cipher1 = bytes.fromhex('88e907bb7ab3b712ac15b7152df1dcf3764e0c6a099abaefa9105e05b01ce3b1fe42daf0dcd2d3e6ea8f6ae1ea1bcae8d7124f8b6d0e96b011441492')
message2 = bytes.fromhex("41" * len(cipher1))
print(f"Hex input: {message2}")
# Hex output put inside:
cipher2 = bytes.fromhex('b9df28d4589d9a3f8833932f2989a88b56790f783fb5abc690384e73a06bda83de61e8d3e4e7f589fa961ac3d117f1ded51d769f7801e2b42a5228d9')
message1_xor_message2 = bytes(f ^ s for f, s in zip(cipher1, cipher2))
message1 = bytes(fxs ^ s for fxs, s in zip(message1_xor_message2,message2))

print(message1.decode('ascii'))


