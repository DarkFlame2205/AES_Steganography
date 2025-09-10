import codecs
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
from steganography.steganography import Steganography


# Function to decrypt the message using AES (128-bit)
def decrypt_message(encrypted_message, key, iv):
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()

    # Decrypt the message
    decrypted_padded_message = decryptor.update(encrypted_message) + decryptor.finalize()

    # Unpad the decrypted message
    unpadder = padding.PKCS7(128).unpadder()
    original_message = unpadder.update(decrypted_padded_message) + unpadder.finalize()

    return original_message.decode('utf-8')


# Function to extract the encrypted message from the image
def extract_from_image(image_path):
    # Extract the encrypted message from the image
    extracted_message = Steganography.decode(image_path)

    # Decode the hex string manually
    encrypted_message_bytes = codecs.decode(extracted_message, 'hex')

    return encrypted_message_bytes


# Main decryption program
def main():
    image_path = input("Enter the path of the image containing the hidden message: ")

    # Extract the encrypted message from the image
    encrypted_message = extract_from_image(image_path)

    # Provide the key and IV used for encryption
    key_hex = input("Enter the 128-bit key (in hex): ")
    iv_hex = input("Enter the IV (in hex): ")

    # Convert the hex strings back to bytes
    key = bytes.fromhex(key_hex)
    iv = bytes.fromhex(iv_hex)

    # Decrypt the message
    original_message = decrypt_message(encrypted_message, key, iv)

    print(f"Decrypted Message: {original_message}")


if __name__ == "__main__":
    main()