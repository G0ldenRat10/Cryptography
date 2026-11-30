import urllib.request

url = "https://gist.githubusercontent.com/wchargin/8927565/raw/d9783627c731268fb2935a731a618aa8e95cf465/words"
output_file = "Cryptohack/Courses/SYMMETRIC_CRIPTOGRAPHY/Passwords_As_Keys/words.txt"

# Get request and download the data
with urllib.request.urlopen(url) as response:
    data = response.read()          # raw bytes read

# write whats downloaded (bits)
with open(output_file, "wb") as f:
    f.write(data)