import secrets

# Генерация случайного 32-байтного ключа в hex-формате
secret_key = secrets.token_hex(32)
print(secret_key)