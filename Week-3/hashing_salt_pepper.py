# Section 3 - Salt and Pepper

import hashlib
import bcrypt

pass1 = "HelloWorld!"
pass2 = "HelloWorld!"

# Without salt
hashed_pass1 = hashlib.sha256(pass1.encode()).hexdigest()
hashed_pass2 = hashlib.sha256(pass2.encode()).hexdigest()

if (hashed_pass1 == hashed_pass2):
    print(f"They're equal: [password-1 '{hashed_pass1}'] == [password-2 '{hashed_pass2}'] ")
else:
    print("They're not equal")


# With salt
password1 = "HelloWorld!"
password2 = "HelloWorld!"

print("Hashed Password 2", bcrypt.hashpw(password1, bcrypt.gensalt()))
print("Hashed Password 2", bcrypt.hashpw(password2, bcrypt.gensalt()))


# With pepper
pepper = "whale"

print("Hashed Password 2", bcrypt.hashpw(password1, bcrypt.gensalt(), pepper))
print("Hashed Password 2", bcrypt.hashpw(password2, bcrypt.gensalt(), pepper))