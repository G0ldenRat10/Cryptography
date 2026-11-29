#!/bin/bash
cd "$(dirname "$0")"
python3 /usr/share/john/ssh2john.py id_rsa_1593558668558.id_rsa > hash.txt
gzip -dc /usr/share/wordlists/rockyou.txt.gz | john --stdin hash.txt
john --show hash.txt