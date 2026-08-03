// ==========================================
// Autism Vision AI
// Register Page JavaScript
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");
    const password = document.getElementById("password");
    const confirmPassword = document.getElementById("confirmPassword");
    const mobile = document.querySelector("input[type='tel']");
    const registerButton = document.querySelector(".btn-primary");

    // ===============================
    // Form Validation
    // ===============================

    form.addEventListener("submit", function (e) {

        e.preventDefault();

        // Mobile Validation
        if (mobile.value.length !== 10 || isNaN(mobile.value)) {

            alert("Please enter a valid 10-digit mobile number.");
            mobile.focus();
            return;
        }

        // Password Match Validation
        if (password.value !== confirmPassword.value) {

            alert("Passwords do not match.");
            confirmPassword.focus();
            return;
        }

        // Password Length
        if (password.value.length < 6) {

            alert("Password must be at least 6 characters.");
            password.focus();
            return;
        }

        // Button Loading Animation
        registerButton.disabled = true;

        registerButton.innerHTML = `
            <span class="spinner-border spinner-border-sm"></span>
            Creating Account...
        `;

        setTimeout(function () {

            alert("Registration Successful!");

            registerButton.disabled = false;
            registerButton.innerHTML = "Create Account";

            form.reset();

        }, 2000);

    });

});