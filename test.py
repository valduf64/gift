import hashlib
print(hashlib.sha256("your secret code".strip().lower().encode()).hexdigest())