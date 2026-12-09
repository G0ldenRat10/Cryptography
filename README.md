# Cryptography

Solutions and notes from my cryptography studies: CryptoHack, pwn.college, TryHackMe and Stanford's Cryptography I course.

> **Spoiler warning:** this repository contains working solutions. If you are solving these challenges yourself, try them first.

## Structure

```
.
├── CryptoHack/
│   ├── Courses/
│   │   ├── Introduction_To_Crypto/    Encodings and XOR basics
│   │   ├── Modular_Arithmetic/        GCD, inverses, quadratic residues, CRT
│   │   └── Symmetric_Cryptography/    AES internals and block cipher mode attacks
│   └── Challenges/
│       └── General/                   Data formats, encodings, networking, XOR
├── PwnCollege/
│   └── Cryptography/
│       ├── One_Time_Pad/              OTP, OTP tampering, many-time pad
│       ├── AES_ECB/                   AES-ECB and chosen-plaintext attacks
│       ├── AES_CBC/                   AES-CBC and bit-flipping attacks
│       └── AES_CBC_Padding_Oracle/    Padding oracle attacks
├── Stanford_Cryptography_1/
│   ├── Module_1_MTP_Assignment/       Many-time pad programming assignment
│   ├── Module_2_CBC_CTR_Assignment/   CBC mode implemented from scratch
│   └── Practice/                      Double DES, Feistel cipher
└── TryHackMe/                         RSA, GPG and SSH key cracking
```

## Quick reference

Find a solution by technique rather than by platform.

| Technique | Where |
|---|---|
| Single-byte / repeating-key XOR | [`favorite_byte.py`](CryptoHack/Courses/Introduction_To_Crypto/favorite_byte.py), [`xor_f_challenge.py`](CryptoHack/Courses/Introduction_To_Crypto/xor_f_challenge.py) |
| XOR-ing images | [`XOR_Images/`](CryptoHack/Challenges/General/XOR_Images/) |
| OTP malleability (forging ciphertext) | [`otp_tampering.py`](PwnCollege/Cryptography/One_Time_Pad/otp_tampering.py) |
| Many-time pad (key reuse) | [`many_time_pad.py`](PwnCollege/Cryptography/One_Time_Pad/many_time_pad.py), [`Module_1_MTP_Assignment/`](Stanford_Cryptography_1/Module_1_MTP_Assignment/) |
| AES internals (rounds, S-box, MixColumns) | [`Symmetric_Cryptography/`](CryptoHack/Courses/Symmetric_Cryptography/) (files 1–5) |
| Brute-forcing a password-derived key | [`6_Passwords_As_Keys/`](CryptoHack/Courses/Symmetric_Cryptography/6_Passwords_As_Keys/) |
| ECB byte-at-a-time (secret appended after input) | [`7_ECB_Oracle/`](CryptoHack/Courses/Symmetric_Cryptography/7_ECB_Oracle/), [`aes_ecb_cpa_prefix*.py`](PwnCollege/Cryptography/AES_ECB/) |
| ECB oracle over HTTP | [`aes_ecb_cpa_prefix_boss.py`](PwnCollege/Cryptography/AES_ECB/aes_ecb_cpa_prefix_boss.py) |
| ECB codebook matching (one byte at a time) | [`aes_ecb_cpa.py`](PwnCollege/Cryptography/AES_ECB/aes_ecb_cpa.py), [`aes_ecb_cpa_suffix.py`](PwnCollege/Cryptography/AES_ECB/aes_ecb_cpa_suffix.py) |
| CBC decryption through an ECB oracle | [`8_ECB_CBC_WTF/`](CryptoHack/Courses/Symmetric_Cryptography/8_ECB_CBC_WTF/) |
| CBC implemented by hand | [`Module_2_CBC_CTR_Assignment/`](Stanford_Cryptography_1/Module_2_CBC_CTR_Assignment/) |
| CBC bit-flipping via the IV | [`aes_cbc_tampering.py`](PwnCollege/Cryptography/AES_CBC/aes_cbc_tampering.py), [`aes_cbc_resizing.py`](PwnCollege/Cryptography/AES_CBC/aes_cbc_resizing.py) |
| CBC padding oracle | [`AES_CBC_Padding_Oracle/`](PwnCollege/Cryptography/AES_CBC_Padding_Oracle/) |
| Meet-in-the-middle | [`double_des.py`](Stanford_Cryptography_1/Practice/double_des.py) |
| Modular square roots, CRT, Legendre symbol | [`Modular_Arithmetic/`](CryptoHack/Courses/Modular_Arithmetic/) |
| Factoring N with GCD | [`Modular_Binomials/`](CryptoHack/Courses/Modular_Arithmetic/Modular_Binomials/) |
| Weak RSA modulus | [`Breaking_Crypto/`](TryHackMe/Breaking_Crypto/) |
| Parsing PEM / DER / SSH keys | [`Data_Formats/`](CryptoHack/Challenges/General/Data_Formats/) |
| Socket / JSON service automation | [`Encoding_Challenge/`](CryptoHack/Challenges/General/Encoding_Challenge/), [`Network_Attack/`](CryptoHack/Challenges/General/Network_Attack/) |

## Contents

### CryptoHack: Courses

**[Introduction to Crypto](CryptoHack/Courses/Introduction_To_Crypto/)**

| File | Topic |
|---|---|
| `ascii_chr.py` | ASCII codes to text |
| `bytes_fromhex.py` | Hex decoding |
| `base64_encoding.py` | Hex to Base64 |
| `long_2_bytes.py` | Converting between integers and bytes |
| `great_snakes.py` | Running a provided Python script |
| `xor_starter.py` | XOR basics |
| `xor_properties.py` | Undoing a chain of XOR operations |
| `favorite_byte.py` | Brute-forcing a single-byte XOR key |
| `xor_f_challenge.py` | Recovering a repeating XOR key from the known flag format |

**[Modular Arithmetic](CryptoHack/Courses/Modular_Arithmetic/)**

| File | Topic |
|---|---|
| `euclid_algorithm.py` | Greatest common divisor |
| `extended_euclid_algorithm.py` | Extended Euclidean algorithm |
| `mod_arith_1.py`, `mod_arith_2.py` | Modular arithmetic and Fermat's little theorem |
| `modular_inverting.py` | Modular inverse |
| `quadratic_residues.py` | Quadratic residues |
| `legendre_symbol.py` | Legendre symbol and square roots for p ≡ 3 (mod 4) |
| `tonelli_shanks.py` | Modular square root (Tonelli–Shanks) |
| `chinese_remainder_theorem.py` | Chinese Remainder Theorem |
| `Adriens_Signs/` | Recovering flag bits with the Legendre symbol |
| `Modular_Binomials/` | Factoring N from two binomial ciphertexts using GCD |

**[Symmetric Cryptography](CryptoHack/Courses/Symmetric_Cryptography/)**

| File | Topic |
|---|---|
| `1_matrix_AES.py` | Bytes and the AES state matrix |
| `2_add_round_key.py` | AddRoundKey |
| `3_sbox_bytesub.py` | SubBytes and the S-box |
| `4_diffusion_shiftrows_mixcolumns.py` | ShiftRows and MixColumns |
| `5_AES_Bring_It_All_Together/` | Full AES-128 decryption |
| `6_Passwords_As_Keys/` | Dictionary attack on an AES key derived from MD5(password) |
| `7_ECB_Oracle/` | Byte-at-a-time attack on an AES-ECB encryption oracle |
| `8_ECB_CBC_WTF/` | Decrypting CBC ciphertext through an ECB decryption service |

### CryptoHack: Challenges

**[General](CryptoHack/Challenges/General/)**

| Folder | Topic |
|---|---|
| `Data_Formats/CERTainly_not/` | Extracting the RSA modulus from a DER certificate |
| `Data_Formats/Privacy_Enhanced_Mail/` | Reading the private exponent from a PEM key |
| `Data_Formats/SSH_Keys/` | Extracting the RSA modulus from an SSH public key |
| `Data_Formats/Transparency/` | Finding a subdomain through Certificate Transparency logs |
| `Data_Formats/RSA_E_D_Diagrams/` | Notes and diagrams on RSA key generation and encryption |
| `Encoding_Challenge/` | Solving 100 rounds of mixed encodings over a socket |
| `Network_Attack/` | Talking to a JSON socket service with pwntools |
| `XOR_Images/` | Lemur XOR: XOR-ing two images to reveal the flag |

### pwn.college: Cryptography

File names match the challenge names on pwn.college.

**[One-Time Pad](PwnCollege/Cryptography/One_Time_Pad/)**

| File | Topic |
|---|---|
| `otp.py` | One-time pad decryption |
| `otp_tampering.py` | Forging an OTP ciphertext (malleability) |
| `many_time_pad.py` | Many-time pad: key reuse with a known plaintext |

**[AES-ECB](PwnCollege/Cryptography/AES_ECB/)**

| File | Topic |
|---|---|
| `aes.py` | AES-ECB decryption with a known key |
| `aes_ecb_cpa.py` | CPA: encrypting flag substrings and matching them against chosen plaintexts |
| `aes_ecb_cpa_suffix.py` | CPA: recovering the flag from its end, one byte at a time |
| `aes_ecb_cpa_prefix.py` | CPA: byte-at-a-time attack, user input prepended to the flag |
| `aes_ecb_cpa_prefix_2.py` | Same attack as `prefix`, against a variant of the service |
| `aes_ecb_cpa_prefix_miniboss.py` | Byte-at-a-time with a single hex-input encryption oracle |
| `aes_ecb_cpa_prefix_boss.py` | Byte-at-a-time against a web application (`requests`, Base64 in HTML) |
| `notes.txt` | AES / ECB / CPA terminology |

**[AES-CBC](PwnCollege/Cryptography/AES_CBC/)**

| File | Topic |
|---|---|
| `aes_cbc.py` | AES-CBC decryption with a known key (IV prepended to ciphertext) |
| `aes_cbc_tampering.py` | Bit-flipping the IV to change the first plaintext block |
| `aes_cbc_resizing.py` | Bit-flipping the IV, including the PKCS#7 padding bytes, to change message length |
| `cbc_bit_flipping.jpg`, `padding_makes_length.png` | Diagrams |

**[AES-CBC Padding Oracle](PwnCollege/Cryptography/AES_CBC_Padding_Oracle/)**

| File | Topic |
|---|---|
| `aes_cbc_poa_partial_block.py` | Padding oracle attack on a single, partially padded block |
| `aes_cbc_poa_full_block.py` | Padding oracle attack when the last block is pure padding |
| `aes_cbc_poa_multi_block.py` | Padding oracle attack decrypting every block of a multi-block ciphertext |

### [Stanford Cryptography I](Stanford_Cryptography_1/)

| File | Topic |
|---|---|
| `Module_1_MTP_Assignment/` | Recovering a message from 11 ciphertexts encrypted with the same key |
| `Module_2_CBC_CTR_Assignment/main.py` | AES-CBC encryption and decryption built on raw AES-ECB block operations |
| `Module_2_CBC_CTR_Assignment/exam.py` | Assignment questions solved with the implementation from `main.py` |
| `Module_2_CBC_CTR_Assignment/Photos/` | CBC encryption and decryption diagrams |
| `Practice/double_des.py` | Meet-in-the-middle attack on Double DES |
| `Practice/feistel_cipher.py` | Feistel network with an HMAC-SHA256 round function |

### [TryHackMe](TryHackMe/)

| Folder | Topic |
|---|---|
| `Breaking_Crypto/` | Factoring a weak RSA modulus and decrypting the ciphertext |
| `GPG_OR_PGP/` | Importing a GPG key and decrypting a message |
| `RSA_In_SSH/` | Cracking an encrypted SSH private key with John the Ripper |

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Scripts can be run from any directory:

```bash
python CryptoHack/Courses/Symmetric_Cryptography/6_Passwords_As_Keys/main.py
```

Notes:

- Files named `server.py` are the challenge source code provided by CryptoHack. The solution is in `main.py`.
- Some solutions connect to live CryptoHack services (`socket.cryptohack.org`, `aes.cryptohack.org`).
- Most pwn.college solutions talk to `/challenge/*` binaries or `challenge.localhost` and must be run inside the pwn.college environment. The offline ones (`otp.py`, `aes.py`, `aes_cbc.py` and the tampering scripts) decrypt or forge values copied from the challenge output.
- The TryHackMe scripts need `gpg`, `john` and the `rockyou.txt` wordlist (preinstalled on Kali Linux).
