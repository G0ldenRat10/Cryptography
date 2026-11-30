#!/bin/bash
cd "$(dirname "$0")"
gpg --import tryhackme.key
gpg --list-secret-keys
gpg --output message.txt --decrypt message.gpg
