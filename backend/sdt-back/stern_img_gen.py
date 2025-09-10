from PIL import Image
import base64
from bitarray import bitarray
import os

def message_to_bin(message):
    """Convert message to binary."""
    message_bytes = base64.b64decode(message)  # Decode base64 to binary data
    return ''.join(format(byte, '08b') for byte in message_bytes)

def embed_message_in_image(image_path, message, output_image_path):
    """Embed the encrypted message into an image."""
    # Open image
    image = Image.open(image_path)
    binary_message = message_to_bin(message)

    # Ensure the image is large enough to hold the message
    if len(binary_message) > image.width * image.height * 3:
        raise ValueError("The image is too small to hold the message.")

    # Get pixel data
    pixels = image.load()

    # Embed message in the least significant bits of the image pixels
    message_index = 0
    for y in range(image.height):
        for x in range(image.width):
            if message_index < len(binary_message):
                r, g, b = pixels[x, y]
                
                # Modify the least significant bit of each color component
                r = (r & ~1) | int(binary_message[message_index])
                message_index += 1
                g = (g & ~1) | int(binary_message[message_index])
                message_index += 1
                b = (b & ~1) | int(binary_message[message_index])
                message_index += 1

                pixels[x, y] = (r, g, b)

    # Save the image with the hidden message
    image.save(output_image_path)

# Example usage:
if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    encrypted_message = "your_encrypted_base64_message_here"  # Replace with the encrypted message you want to hide
    image_path = os.path.join(BASE_DIR, "sadsa.jpg")  # Path to the input image
    output_image_path = os.path.join(BASE_DIR, "output_image_with_message.png")  # Path to save the output image
    embed_message_in_image(image_path, encrypted_message, output_image_path)
