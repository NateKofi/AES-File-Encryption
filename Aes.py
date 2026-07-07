
import os
import hashlib
import getpass
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes


# -------------------------------
# Generate AES Key from Password
# -------------------------------
def generate_key(password):
    return hashlib.sha256(password.encode()).digest()


# -------------------------------
# Pad Data
# -------------------------------
def pad(data):
    padding_length = AES.block_size - len(data) % AES.block_size
    return data + bytes([padding_length]) * padding_length


# -------------------------------
# Unpad Data
# -------------------------------
def unpad(data):
    padding_length = data[-1]
    return data[:-padding_length]


# -------------------------------
# Log Activities
# -------------------------------
def log_activity(action, filename):
    with open("history.log", "a") as log:
        log.write(f"{action}: {filename}\n")


# -------------------------------
# Encrypt File
# -------------------------------
def encrypt_file(file_path, password):
    try:
        key = generate_key(password)

        with open(file_path, "rb") as file:
            data = file.read()

        data = pad(data)

        cipher = AES.new(key, AES.MODE_CBC)
        ciphertext = cipher.encrypt(data)

        encrypted_file = file_path + ".enc"

        with open(encrypted_file, "wb") as file:
            file.write(cipher.iv)
            file.write(ciphertext)

        print("File encrypted successfully.")
        log_activity("Encrypted", file_path)

    except Exception as e:
        print("Error:", e)


# -------------------------------
# Decrypt File
# -------------------------------
def decrypt_file(file_path, password):
    try:
        key = generate_key(password)

        with open(file_path, "rb") as file:
            iv = file.read(16)
            ciphertext = file.read()

        cipher = AES.new(key, AES.MODE_CBC, iv)

        plaintext = unpad(cipher.decrypt(ciphertext))

        output_file = file_path.replace(".enc", "")

        with open(output_file, "wb") as file:
            file.write(plaintext)

        print("File decrypted successfully.")
        log_activity("Decrypted", file_path)

    except Exception as e:
        print("Error:", e)


# -------------------------------
# Main Menu
# -------------------------------
while True:

    print("\n=== AES File Encryption System ===")
    print("1. Encrypt File")
    print("2. Decrypt File")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        file_path = input("Enter file path: ")

        if not os.path.exists(file_path):
            print("File not found.")
            continue

        password = getpass.getpass("Enter password: ")

        encrypt_file(file_path, password)

    elif choice == "2":

        file_path = input("Enter encrypted file path: ")

        if not os.path.exists(file_path):
            print("File not found.")
            continue

        password = getpass.getpass("Enter password: ")

        decrypt_file(file_path, password)

    elif choice == "3":

        print("Goodbye!")
        break

    else:
        print("Invalid option.")