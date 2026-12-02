import requests

URL = f"http://localhost:80"   

r = requests.get(URL, params={"query": "flag"})

print(r.status_code)   # 200-ok;500-error
print(r.text)          # String HTML