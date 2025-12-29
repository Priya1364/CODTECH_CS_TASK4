from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import os

KEY_FILE = "secret.key"

# ------------------------------
# Generate or load AES key
# ------------------------------
def load_key():
    if not os.path.exists(KEY_FILE):
        key = get_random_bytes(32)  # AES-256
        with open(KEY_FILE, "wb") as f:
            f.write(key)
    else:
        with open(KEY_FILE, "rb") as f:
            key = f.read()
    return key


# ------------------------------
# Encrypt File
# ------------------------------
def encrypt_file(filename):
    key = load_key()

    with open(filename, "rb") as f:
        data = f.read()

    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(data)

    encrypted_file = filename + ".enc"
    with open(encrypted_file, "wb") as f:
        f.write(cipher.nonce)
        f.write(tag)
        f.write(ciphertext)

    print(f"\n✅ File encrypted successfully!")
    print(f"🔒 Encrypted file saved as: {encrypted_file}")


# ------------------------------
# Decrypt File
# ------------------------------
def decrypt_file(filename):
    key = load_key()

    with open(filename, "rb") as f:
        nonce = f.read(16)
        tag = f.read(16)
        ciphertext = f.read()

    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
    data = cipher.decrypt_and_verify(ciphertext, tag)

    decrypted_file = "decrypted_" + filename.replace(".enc", "")
    with open(decrypted_file, "wb") as f:
        f.write(data)

    print(f"\n✅ File decrypted successfully!")
    print(f"📂 Decrypted file saved as: {decrypted_file}")


# ------------------------------
# Main Menu
# ------------------------------
def main():
    print("\n===== ADVANCED AES-256 FILE ENCRYPTION TOOL =====")
    print("1. Encrypt File")
    print("2. Decrypt File")

    choice = input("\nEnter your choice (1/2): ").strip()

    if choice == "1":
        filename = input("Enter file name to encrypt: ").strip()
        encrypt_file(filename)

    elif choice == "2":
        filename = input("Enter encrypted file name (.enc): ").strip()
        decrypt_file(filename)

    else:
        print("❌ Invalid choice. Please select 1 or 2.")

if __name__ == "__main__":
    main()