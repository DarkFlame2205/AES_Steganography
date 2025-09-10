from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from steganography.steganography import Steganography
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
from PIL import Image

app = Flask(__name__)

# Allow CORS for all routes from http://localhost:3000
CORS(app, resources={r"/*": {"origins": "http://localhost:3000"}})

# Define the upload and storage directories using relative paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
ENCRYPTED_IMAGE_DIR = BASE_DIR
ENCRYPTED_IMAGE_NAME = "encrypted_pic.png"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Ensure directories exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(ENCRYPTED_IMAGE_DIR, exist_ok=True)

# Helper function to check file extensions
def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

# Endpoint to upload an image
@app.route('/uploadImage', methods=['POST'])
def upload_image():
    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(file_path)
        return jsonify({"imagePath": file_path, "message": "Image uploaded successfully!"})

    return jsonify({"error": "Invalid file type"}), 400

# Endpoint to encrypt and hide data in the uploaded image
@app.route('/encryptAndHide', methods=['POST'])
def encrypt_and_hide():
    try:
        data = request.get_json()
        text = data.get("text")
        file_path = data.get("imagePath")

        if not text or not file_path:
            return jsonify({"error": "Text and image path are required"}), 400

        # Convert text to 128-bit format
        text_128_bit = to_128_bit(text)

        # Encrypt the message
        key, iv, encrypted_message = encrypt_message(text_128_bit)

        # Save the encrypted message in the uploaded image
        output_image_path = os.path.join(ENCRYPTED_IMAGE_DIR, ENCRYPTED_IMAGE_NAME)
        hide_in_image(file_path, output_image_path, encrypted_message)

        return jsonify({"imagePath": ENCRYPTED_IMAGE_NAME, "message": "Successfully encrypted and hidden the message!"})

    except Exception as e:
        print(f"Error during encryption: {e}")
        return jsonify({"error": "Error during encryption"}), 500

# Endpoint to serve the encrypted image
@app.route('/encrypted_pic.png')
def serve_encrypted_image():
    return send_from_directory(ENCRYPTED_IMAGE_DIR, ENCRYPTED_IMAGE_NAME)

# Function to convert text to 128-bit (AES) format
def to_128_bit(text):
    text_bytes = text.encode("utf-8")
    while len(text_bytes) < 16:
        text_bytes += b"\x00"
    return text_bytes

# Function to encrypt the message using AES
def encrypt_message(message):
    key = os.urandom(16)  # 128-bit key
    iv = os.urandom(16)   # 16-byte IV

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()

    padder = padding.PKCS7(128).padder()
    padded_message = padder.update(message) + padder.finalize()

    encrypted_message = encryptor.update(padded_message) + encryptor.finalize()

    return key, iv, encrypted_message

# Function to decrypt the message using AES
def decrypt_message(encrypted_message, key, iv):
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()

    decrypted_padded_message = decryptor.update(encrypted_message) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    original_message = unpadder.update(decrypted_padded_message) + unpadder.finalize()
    return original_message.decode('utf-8').rstrip('\x00')

# Function to convert bytes to binary string
def bytes_to_bin(data):
    return ''.join(format(byte, '08b') for byte in data)

# Function to convert binary string to bytes
def bin_to_bytes(binary):
    return bytes(int(binary[i:i+8], 2) for i in range(0, len(binary), 8))

# Function to hide the encrypted message in the image
def hide_in_image(image_path, output_image_path, encrypted_message):
    encrypted_message_hex = encrypted_message.hex()
    Steganography.encode(image_path, output_image_path, encrypted_message_hex)

# Function to extract the hidden message from the image
def extract_from_image(image_path):
    image = Image.open(image_path)
    if image.mode != 'RGB':
        image = image.convert('RGB')
    pixels = image.load()
    width, height = image.size

    # First 32 bits = message length
    binary_len = ''
    idx = 0
    for y in range(height):
        for x in range(width):
            for color in range(3):
                if idx < 32:
                    pixel = pixels[x, y][color]
                    binary_len += str(pixel & 1)
                    idx += 1
                else:
                    break
            if idx >= 32:
                break
        if idx >= 32:
            break
    msg_len = int(binary_len, 2)

    # Now extract the message bits
    binary_message = ''
    idx = 0
    bit_count = 0
    for y in range(height):
        for x in range(width):
            for color in range(3):
                # Skip first 32 bits
                if idx < 32:
                    idx += 1
                    continue
                if bit_count < msg_len:
                    pixel = pixels[x, y][color]
                    binary_message += str(pixel & 1)
                    bit_count += 1
                else:
                    break
            if bit_count >= msg_len:
                break
        if bit_count >= msg_len:
            break
    return bin_to_bytes(binary_message)

def main():
    print("AES + LSB Steganography Tool")
    print("1. Encrypt and hide message in image")
    print("2. Extract and decrypt message from image")
    choice = input("Choose (1/2): ").strip()

    if choice == '1':
        image_path = input("Enter path to cover image: ").strip()
        output_image_path = input("Enter path to save stego image: ").strip()
        message = input("Enter the message to hide: ").strip()

        text_128_bit = to_128_bit(message)
        key, iv, encrypted_message = encrypt_message(text_128_bit)
        hide_in_image(image_path, output_image_path, encrypted_message)
        print("Message hidden and image saved!")
        print(f"Key (hex): {key.hex()}")
        print(f"IV  (hex): {iv.hex()}")

    elif choice == '2':
        image_path = input("Enter path to stego image: ").strip()
        key_hex = input("Enter the 128-bit key (hex): ").strip()
        iv_hex = input("Enter the IV (hex): ").strip()
        key = bytes.fromhex(key_hex)
        iv = bytes.fromhex(iv_hex)
        encrypted_message = extract_from_image(image_path)
        message = decrypt_message(encrypted_message, key, iv)
        print(f"Decrypted message: {message}")

    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()
