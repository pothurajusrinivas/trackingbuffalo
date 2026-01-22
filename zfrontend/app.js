// ================== CONFIG ==================
//const API_BASE_URL = "http://localhost:8000";
const API_BASE_URL = "http://127.0.0.1:8000";


// ================== NAVIGATION ==================
function showSection(id) {
    document.querySelectorAll(".section").forEach(sec =>
        sec.classList.remove("active")
    );
    document.getElementById(id).classList.add("active");
}

// ================== MESSAGE HELPER ==================
function showMessage(id, msg, type) {
    document.getElementById(id).innerHTML =
        `<div class="message ${type}">${msg}</div>`;
}

// ================== CREATE USER ==================
async function createUser() {
    try {
        const body = {
            userId: document.getElementById("userId").value,
            username: document.getElementById("username").value,
            phone: document.getElementById("phone").value,
            address: document.getElementById("address").value
        };

        const res = await fetch(`${API_BASE_URL}/buffalo/users`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(body)
        });

        const data = await res.json();

        if (!res.ok) {
            showMessage("userMsg", data.detail || "User creation failed", "error");
            return;
        }

        showMessage(
            "userMsg",
            `
            <b>User Created Successfully</b><br>
            User ID: ${data.userId}<br>
           Username: ${data.username}<br>
            Order ID: ${data.orderId}
            `,
            "success"
        );

    } catch (err) {
        showMessage("userMsg", err.message, "error");
    }
}

// ================== CREATE ORDER ==================
async function createOrder() {
    try {
        const body = {
            orderId: document.getElementById("orderId").value,
            userId: document.getElementById("orderUserId").value,
            units: Number(document.getElementById("units").value)
        };

        const res = await fetch(`${API_BASE_URL}/buffalo/orders`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(body)
        });

        const data = await res.json();

        if (!res.ok) {
            showMessage("orderMsg", data.detail || "Order creation failed", "error");
            return;
        }

        showMessage(
            "orderMsg",
            `
            <b>Order Created</b><br>
            Order ID: ${data.orderId}<br>
            Status: ${data.status}
            Units: ${data.units}<br>
            Buffalo Count: ${data.buffaloCount}<br>
            `,
            "success"
        );

    } catch (err) {
        showMessage("orderMsg", err.message, "error");
    }
}

// ================== PAYMENT ==================
async function makePayment() {
    try {
        const body = {
            orderId: document.getElementById("payOrderId").value,
            amount: Number(document.getElementById("amount").value)
        };

        const res = await fetch(`${API_BASE_URL}/buffalo/payments`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(body)
        });

        const data = await res.json();

        if (!res.ok) {
            showMessage("payMsg", data.detail || "Payment failed", "error");
            return;
        }

        showMessage(
            "payMsg",
            `
            <b>Payment Successful</b><br>
            Payment ID: ${data.paymentId}<br>
            Amount: ₹${data.amount}
            `,
            "success"
        );

    } catch (err) {
        showMessage("payMsg", err.message, "error");
    }
}



// ================== TRACK ORDER ==================
// Track Order dynamically based on backend response


async function trackOrder(event) {
    event.preventDefault(); // stop form submission

    const orderId = document.getElementById("trackOrderId").value.trim();

    if (!orderId) {
        showMessage("statusMsg", "Please enter Order ID", "error");
        return;
    }

    try {
        // Call backend
        const res = await fetch(`${API_BASE_URL}/buffalo/track-stage`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ orderId })  // send only orderId
        });

        // If server returns error status
        if (!res.ok) {
            const data = await res.json();
            showMessage("statusMsg", data.message || "Tracking failed", "error");
            return;
        }

        const data = await res.json();

        // Show response from backend
        showMessage(
            "statusMsg",
            `<b>Order ID:</b> ${orderId}<br>
             <b>Status:</b> ${data.message}`,
            "info"
        );

    } catch (err) {
        // ← Here is your catch block
        showMessage(
            "statusMsg",
            "Cannot connect to backend. Make sure backend is running on port 8000.",
            "error"
        );
    }
}
