import socket
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend

def decrypt_file(key, ciphertext):
    iv = ciphertext[:16]
    actual_ciphertext = ciphertext[16:]

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    padded_plaintext = decryptor.update(actual_ciphertext) + decryptor.finalize()

    unpadder = padding.PKCS7(128).unpadder()
    plaintext = unpadder.update(padded_plaintext) + unpadder.finalize()
    return plaintext

def receive_file(host='0.0.0.0', port=65432):
    ext = input("Enter the extension of file to be received (.txt,.csv,etc) : ")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, port))
        s.listen(1)
        print("Waiting to receive a text file...")
        conn, addr = s.accept()
        with conn:
            print(f"Connected by {addr}")
            key = conn.recv(32)
            encrypted_data = b''
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                encrypted_data += data
            decrypted_data = decrypt_file(key, encrypted_data)

            with open(f"received_decrypted_file{ext}", 'wb') as f:
                f.write(decrypted_data)
            print("File received and decrypted successfully.")

if __name__ == "__main__":
    receive_file()
