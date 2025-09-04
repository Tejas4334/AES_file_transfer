import socket
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend
import os

def encrypt_file(key, plaintext):
    iv = os.urandom(16)
    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(plaintext)+padder.finalize()
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv),backend=default_backend())
    encrypter = cipher.encryptor()
    ciphertext = encrypter.update(padded_data) + encrypter.finalize()
    
    return iv + ciphertext

def send_file(filename, host='localhost', port=65432):
    key = os.urandom(32)

    with open(filename, 'rb') as f:
        plaintext = f.read()

    encrypted_data = encrypt_file(key, plaintext)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        s.sendall(key)
        s.sendall(encrypted_data)
        print(f"Sent encrypted file {filename}")

if __name__ == "__main__":
    file_to_send = input("Enter file name to send: (text to text)")
    host_ip = input("Enter the Ip Address of receiver: ")
    send_file(file_to_send,host=host_ip)