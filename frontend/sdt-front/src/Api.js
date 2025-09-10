const API_URL = "http://127.0.0.1:5000";

// Upload image
export const uploadImage = async (file) => {
    const formData = new FormData();
    formData.append("file", file);

    const response = await fetch(`${API_URL}/uploadImage`, {
        method: "POST",
        body: formData,
    });

    return response.json();
};

// Encrypt text and hide it in image
export const encryptAndHide = async (text, imagePath) => {
    const response = await fetch(`${API_URL}/encryptAndHide`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text, imagePath }),
    });

    return response.json();
};
