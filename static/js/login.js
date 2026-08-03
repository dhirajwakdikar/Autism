// ==========================================
// Autism Vision AI
// Login & Register JavaScript
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    // ==========================
    // Password Toggle
    // ==========================

    const passwordField = document.getElementById("password");
    const toggleBtn = document.getElementById("togglePassword");

    if (passwordField && toggleBtn) {

        toggleBtn.addEventListener("click", function () {

            const icon = this.querySelector("i");

            if (passwordField.type === "password") {

                passwordField.type = "text";

                icon.classList.remove("fa-eye");
                icon.classList.add("fa-eye-slash");

            } else {

                passwordField.type = "password";

                icon.classList.remove("fa-eye-slash");
                icon.classList.add("fa-eye");

            }

        });

    }

    // ==========================
    // Loading Button
    // ==========================

    const form = document.querySelector("form");

    if (form) {

        form.addEventListener("submit", function () {

            const submitBtn = form.querySelector("button[type='submit']");

            if (submitBtn) {

                submitBtn.disabled = true;

                submitBtn.innerHTML = `
                    <span class="spinner-border spinner-border-sm"></span>
                    Please Wait...
                `;

            }

        });

    }

});