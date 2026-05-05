import hashlib

def hash_string(input_string):
    sha256_hash = hashlib.sha256()
    sha256_hash.update(input_string.encode('utf-8'))
    return sha256_hash.hexdigest()

message = input("Enter a message to hash: ")
hashed_message = hash_string(message)

print("Original message:", message)
print("Hashed message:", hashed_message)