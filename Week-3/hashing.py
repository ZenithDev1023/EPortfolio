import hashlib
import bcrypt

password = "HelloThereWorld123!"

print("MD5: ", hashlib.md5(password.encode()).hexdigest())
print("SHA256: ", hashlib.sha256(password.encode()).hexdigest())

hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

attempt = input("Try to login: ")
print("Passwords match!" if bcrypt.checkpw(attempt.encode(), hashed) else "Wrong password")