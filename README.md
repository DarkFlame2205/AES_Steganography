# AES Steganography

A full-stack project for **securely hiding encrypted messages inside images** using AES encryption and LSB steganography.  
This project includes a Python backend (Flask), a React frontend, and standalone Python scripts for encryption, embedding, extraction, and decryption.

---

## Features

- **AES-128 Encryption:** Messages are encrypted before hiding.
- **LSB Steganography:** Encrypted data is hidden in the least significant bits of image pixels.
- **Image Upload & Download:** Upload a cover image, download the stego image.
- **Message Extraction & Decryption:** Extract and decrypt hidden messages from images.
- **Cross-platform:** Works on Windows, Linux, and macOS.

---

## Folder Structure

```
AES_Steganography/
│
├── backend/
│   ├── sdt-back/
│   │   ├── encrypt_msg_aes.py      # Flask API for encryption & steganography
│   │   ├── stegano_lol.py          # Script for extraction & decryption
│   │   ├── stern_img_gen.py        # Script for embedding messages
│   │   └── ... (other backend files)
│   ├── aes_stegano_tool.py         # Standalone CLI tool for full workflow
│   └── ... (images, etc.)
│
├── frontend/
│   └── sdt-front/
│       ├── src/                    # React source code
│       ├── public/                 # Static files
│       ├── package.json
│       └── ... (other frontend files)
│
├── .gitignore
└── README.md
```

---

## How It Works

1. **User uploads an image and enters a message in the frontend.**
2. **Frontend sends the image and message to the backend.**
3. **Backend encrypts the message using AES-128, then hides it in the image using LSB steganography.**
4. **Backend returns the stego image for download.**
5. **To extract the message, use the extraction script and provide the key and IV.**

---

## Getting Started

### Prerequisites

- Python 3.8+
- Node.js & npm (for frontend)

---

### Backend Setup

1. **Install dependencies:**
   ```sh
   pip install flask flask-cors cryptography pillow
   ```

2. **Run the Flask server:**
   ```sh
   cd backend/sdt-back
   python encrypt_msg_aes.py
   ```
   The server will start at `http://127.0.0.1:5000`.

---

### Frontend Setup

1. **Install dependencies:**
   ```sh
   cd frontend/sdt-front
   npm install
   ```

2. **Start the React app:**
   ```sh
   npm start
   ```
   The app will run at `http://localhost:3000`.

---

### Standalone CLI Tool

You can use `aes_stegano_tool.py` for encryption, embedding, extraction, and decryption without the web interface:

```sh
cd backend
python aes_stegano_tool.py
```
Follow the prompts to hide or extract messages.

---

## Usage

### Hiding a Message

1. Open the frontend in your browser.
2. Upload a cover image.
3. Enter the message to hide.
4. Download the stego image.
5. Save the AES key and IV shown (needed for extraction).

### Extracting a Message

1. Use the CLI tool or `stegano_lol.py`.
2. Provide the stego image, AES key, and IV.
3. The original message will be displayed.

---

## Security Notes

- **AES-128 in CBC mode** is used for encryption.
- **LSB steganography** is not robust against image compression or resizing.
- Keep your AES key and IV safe; without them, the message cannot be decrypted.

---

## License

This project is for educational purposes.  
You may use, modify, and distribute it under the MIT License.

---

## Credits

- [cryptography](https://cryptography.io/) for encryption
- [Pillow](https://python-pillow.org/) for image processing
- [React](https://react.dev/) for the frontend
