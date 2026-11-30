from pwn import * # pip install pwntools
import json
import base64
import codecs # za rot13
from Crypto.Util.number import long_to_bytes  # za bigint (paket pycryptodome)

r = remote('socket.cryptohack.org', 13377, level = 'debug')

def json_recv():
    line = r.recvline()
    return json.loads(line.decode())

def json_send(hsh):
    request = json.dumps(hsh).encode()
    r.sendline(request)

# DEFINE DECODE FUNCTIONS

def decode(type, encoded):
    if type == "base64":
        return base64.b64decode(encoded).decode()
    elif type == "hex":
        return bytes.fromhex(encoded).decode()
    elif type == "rot13":
        return codecs.decode(encoded, 'rot_13')
    elif type == "bigint":
        return long_to_bytes(int(encoded, 16)).decode()
    elif type == "utf-8":
        return "".join(chr(c) for c in encoded)

# MAIN PROGRAM

received = json_recv()

while "flag" not in received:
    if "error" in received:
        print(received)
        break
    to_send = {"decoded": decode(received["type"], received["encoded"])}
    json_send(to_send)
    received = json_recv()

print(received)