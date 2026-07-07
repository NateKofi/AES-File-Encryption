# What Does This Program Do?
## This program allows a user to:
 - Encrypt a file so nobody can read it without the correct password.
 - Decrypt the file back to its original form using the same password.
 - Protect files using AES-256, one of the strongest encryption algorithms available today.


# 🔐 AES File Encryption System

A simple Python-based file encryption and decryption tool that uses the **Advanced Encryption Standard (AES)** algorithm in **CBC (Cipher Block Chaining)** mode. The program allows users to securely encrypt and decrypt files using a password-derived encryption key.

---

## 📖 Features

- Encrypt any file using AES-256 encryption
- Decrypt encrypted files using the correct password
- Password-based key generation using SHA-256
- Automatic file padding and unpadding
- Activity logging for encryption and decryption operations
- Simple command-line interface (CLI)

---

## 🛠️ Technologies Used

- Python 3.x
- PyCryptodome
- hashlib
- os
- getpass

---

## 📂 Project Structure

```
AES-File-Encryption/
│
├── Aes.py             # Main application
├── history.log        # Encryption/Decryption logs (generated automatically)
├── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/AES-File-Encryption.git
```

### 2. Navigate into the project

```bash
cd AES-File-Encryption
```

### 3. Install the required package

```bash
pip install pycryptodome
```

---

## ▶️ Running the Program

Run the application using:

```bash
python Aes.py
```

You will see:

```
=== AES File Encryption System ===

1. Encrypt File
2. Decrypt File
3. Exit
```

---

## 🔒 Encrypting a File

1. Select **Option 1**.
2. Enter the path of the file.
3. Enter a password.
4. The program creates an encrypted file with the extension:



---

## 🔓 Decrypting a File

1. Select **Option 2**.
2. Enter the encrypted file path.
3. Enter the same password used during encryption.
4. The original file is restored.

---

## 📝 Activity Log

Every encryption and decryption operation is recorded in:

```
history.log
```



## 🔐 How It Works

The application performs the following steps:

1. Accepts a user password.
2. Generates a 256-bit AES key using SHA-256.
3. Applies PKCS-style padding to the file.
4. Encrypts the data using AES in CBC mode.
5. Stores the Initialization Vector (IV) together with the ciphertext.
6. During decryption, the IV is extracted and used to recover the original file.

---


Install dependencies:

```bash
pip install pycryptodome
```

---

## ⚠️ Notes

- The same password **must** be used for decryption.
- Losing the password means the encrypted file cannot be recovered.
- This project is intended for educational purposes and small-scale file encryption.

---

