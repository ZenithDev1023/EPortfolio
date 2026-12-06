import pyotp
import bcrypt
import csv
import os

pepper = "dnoinsond777&&&"
csv_file = "users.csv"

if __name__ == "__main__":
    print("1. Register")
    print("2. Login")

    choice = input("Enter your choice (1 or 2): ")
    if choice == "1":
        username = input("Enter your username: ")

        if not os.path.exists(csv_file):
            with open(csv_file, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["username", "password_hash", "otp_secret"])

        with open(csv_file, "r") as file:
            reader = csv.reader(file)
            next(reader, None) # Skip the header row
            for row in reader:
                if row and row[0] == username:
                    print("Username already exists Please choose a different username.")
                    exit()

        password = input("Enter your password: ")
        user_otp = pyotp.random_base32()
        user_totp = pyotp.TOTP(user_otp)

        print("Add this secret to your authenticator app:")
        print("Secret: ", user_otp)
        print("URI: ", user_totp.provisioning_uri(username, issuer_name="MyApp"))

        otp_input = input("Enter the OTP from your authenticatior app: ")
        while not user_totp.verify(otp_input):
            print("Invalid OTP. Please try again.")
            otp_input = input("Enter your OTP from your authenticator app: ")

        password_hash = bcrypt.hashpw((password + pepper).encode(), bcrypt.gensalt())


        with open("users.csv", "a") as file:
            writer = csv.writer(file)
            writer.writerow([username, password_hash.decode(), user_otp])

        print("Registered successfully!")
        

    elif choice == "2":
        username = input("Enter your username: ")
        stored_password_hash = None
        stored_otp_secret = None

        with open("users.csv", "r") as file:
            reader = csv.reader(file)
            next(reader, None) # Skip the header row
            for row in reader:
                if row and row[0] == username:
                    stored_password_hash = row[1]
                    stored_otp_secret = row[2]
                    break

        password = input("Enter your password: ")
        if not bcrypt.checkpw((password + pepper).encode(), stored_password_hash.encode()):
            print("Incorrect password.")
            exit()

        otp_input = input("Enter the OTP from your authenticator app: ")
        while not pyotp.TOTP(stored_otp_secret).verify(otp_input):
            print("Invalid OTP. Please try again.")
            otp_input = input("Enter your OTP from your authenticator app")

        print("Login successful!")
    