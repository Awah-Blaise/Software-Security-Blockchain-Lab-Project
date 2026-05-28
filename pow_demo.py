import hashlib
import time

def mine_block(data, difficulty):
    prefix = "0" * difficulty
    nonce = 0

    while True:
        text = f"{data}{nonce}"
        h = hashlib.sha256(text.encode()).hexdigest()

        if h.startswith(prefix):
            return nonce, h

        nonce += 1

result = mine_block("SSBlock#1", 4)
print(result)