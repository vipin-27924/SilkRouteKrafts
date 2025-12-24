const API_URL = "http://localhost:8000";

async function loginUser(username, password) {
    try {
        const response = await fetch(`${API_URL}/auth/login`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ username, password })
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || "Login failed");
        }

        const data = await response.json();
        
        // Save the JWT "passport" we created earlier
        localStorage.setItem("token", data.access_token);
        alert("Login Successful!");
        
    } catch (err) {
        console.error("Connection Error:", err.message);
    }
}

async function startPayment() {
    const token = localStorage.getItem("token");

    const response = await fetch(`${API_URL}/create-order?amount=500`, {
        method: "POST",
        headers: { 
            "Authorization": `Bearer ${token}` // This is the crucial part
        }
    });

    const orderData = await response.json();
    // Launch Razorpay modal with orderData.id...
}