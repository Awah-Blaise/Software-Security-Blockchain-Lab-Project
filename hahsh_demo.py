import hashlib
import json

def sha256(data: str) -> str:
    return hashlib.sha256(data.encode()).hexdigest()

msg1 = "Blockchain is secure"
msg2 = "blockchain is secure"

print("Hash 1:", sha256(msg1))
print("Hash 2:", sha256(msg2))