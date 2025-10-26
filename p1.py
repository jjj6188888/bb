import base64
def decrypt_timestamp(encrypted_timestamp):
    decoded = base64.b64decode(encrypted_timestamp)
    return print(int(decoded.decode()))

decrypt_timestamp('MTc0MTMzMzIyMjgzNg==')