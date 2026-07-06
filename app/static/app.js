// ======================================================
// Python User App Frontend
// ======================================================

// CloudFront will forward /api/* to the EC2 backend
const API_URL = "/api/v1/users";

const form = document.getElementById("userForm");
const message = document.getElementById("message");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    message.textContent = "";
    message.style.color = "black";

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();

    if (!name || !email) {
        message.style.color = "red";
        message.textContent = "Please fill in all fields.";
        return;
    }

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                name,
                email
            })
        });

        const data = await response.json();

        if (!response.ok) {
            message.style.color = "red";
            message.textContent =
                data.detail ? JSON.stringify(data.detail) : "Failed to create user.";
            return;
        }

        message.style.color = "green";
        message.textContent = `✅ User "${data.name}" added successfully!`;

        form.reset();

    } catch (err) {
        console.error(err);

        message.style.color = "red";
        message.textContent =
            "Unable to connect to the backend server.";
    }
});
