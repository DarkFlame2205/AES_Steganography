import React, { useState } from "react";
import { uploadImage, encryptAndHide } from "./Api";

function App() {
    const [selectedFile, setSelectedFile] = useState(null);
    const [uploadedImagePath, setUploadedImagePath] = useState("");
    const [text, setText] = useState("");
    const [encryptedImagePath, setEncryptedImagePath] = useState("");
    const [refreshKey, setRefreshKey] = useState(0);  // To force image refresh

    // Handle file selection
    const handleFileChange = (event) => {
        setSelectedFile(event.target.files[0]);
    };

    // Upload image
    const handleUpload = async () => {
        if (!selectedFile) {
            alert("Please select an image first.");
            return;
        }
        const result = await uploadImage(selectedFile);
        if (result.imagePath) {
            setUploadedImagePath(result.imagePath);
            alert(result.message);
        } else {
            alert("Image upload failed.");
        }
    };

    // Encrypt text and hide it in image
    const handleEncrypt = async () => {
        if (!text || !uploadedImagePath) {
            alert("Please upload an image and enter text.");
            return;
        }
        const result = await encryptAndHide(text, uploadedImagePath);
        if (result.imagePath) {
            // Append a timestamp to the URL to force reload
            setEncryptedImagePath(`http://127.0.0.1:5000/${result.imagePath}?t=${new Date().getTime()}`);
            setRefreshKey((prevKey) => prevKey + 1); // Force re-render
            alert(result.message);
        } else {
            alert("Encryption failed.");
        }
    };

    return (
        <div style={{ textAlign: "center", padding: "20px", fontFamily: "Arial, sans-serif" }}>
            <h1 style={{ color: "#333", marginBottom: "20px" }}>Encrypt & Hide Text in Image</h1>

            <div style={{ marginBottom: "20px" }}>
                <label style={{ fontWeight: "bold", marginRight: "10px" }}>Select Image:</label>
                <input type="file" accept="image/*" onChange={handleFileChange} />
                <button 
                    onClick={handleUpload} 
                    style={{
                        marginLeft: "10px",
                        padding: "8px 15px",
                        backgroundColor: "#28a745",
                        color: "white",
                        border: "none",
                        cursor: "pointer",
                        borderRadius: "5px",
                    }}
                >
                    Upload
                </button>
            </div>

            <div style={{ marginBottom: "20px" }}>
                <label style={{ fontWeight: "bold", marginRight: "10px" }}>Enter Text:</label>
                <input
                    type="text"
                    placeholder="Enter text to encrypt"
                    value={text}
                    onChange={(e) => setText(e.target.value)}
                    style={{
                        padding: "8px",
                        width: "250px",
                        borderRadius: "5px",
                        border: "1px solid #ccc",
                    }}
                />
                <button 
                    onClick={handleEncrypt} 
                    style={{
                        marginLeft: "10px",
                        padding: "8px 15px",
                        backgroundColor: "#007bff",
                        color: "white",
                        border: "none",
                        cursor: "pointer",
                        borderRadius: "5px",
                    }}
                >
                    Encrypt & Hide
                </button>
            </div>

            {uploadedImagePath && (
                <div style={{ marginTop: "20px" }}>
                    <h3>Uploaded Image:</h3>
                    <img src={URL.createObjectURL(selectedFile)} alt="Uploaded" width="300px" style={{ borderRadius: "10px", border: "1px solid #ddd" }} />
                </div>
            )}

            {encryptedImagePath && (
                <div style={{ marginTop: "20px" }}>
                    <h3>Encrypted Image:</h3>
                    <img key={refreshKey} src={encryptedImagePath} alt="Encrypted Output" width="300px" style={{ borderRadius: "10px", border: "1px solid #ddd" }} />
                </div>
            )}
        </div>
    );
}

export default App;
