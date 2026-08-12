/* =========================================================
   AUTISM VISION AI - LOGIN JAVASCRIPT
   ========================================================= */

document.addEventListener("DOMContentLoaded", function () {


    /* =====================================================
       PASSWORD SHOW / HIDE
       ===================================================== */

    const passwordInput =
        document.getElementById("password");

    const passwordToggle =
        document.getElementById("passwordToggle");


    if (passwordInput && passwordToggle) {

        passwordToggle.addEventListener("click", function () {

            const icon =
                passwordToggle.querySelector("i");


            if (passwordInput.type === "password") {

                // Show password
                passwordInput.type = "text";

                icon.classList.remove("fa-eye");

                icon.classList.add("fa-eye-slash");

                passwordToggle.setAttribute(
                    "aria-label",
                    "Hide password"
                );

                passwordToggle.setAttribute(
                    "title",
                    "Hide password"
                );

            } else {

                // Hide password
                passwordInput.type = "password";

                icon.classList.remove("fa-eye-slash");

                icon.classList.add("fa-eye");

                passwordToggle.setAttribute(
                    "aria-label",
                    "Show password"
                );

                passwordToggle.setAttribute(
                    "title",
                    "Show password"
                );
            }

        });

    }


    /* =====================================================
       LOGIN FORM
       ===================================================== */

    const loginForm =
        document.getElementById("loginForm");

    const loginBtn =
        document.getElementById("loginBtn");


    if (loginForm && loginBtn) {

        loginForm.addEventListener("submit", function () {

            /*
             * Do not disable the button permanently.
             * Flask needs to receive the form normally.
             */

            loginBtn.disabled = true;

            loginBtn.querySelector("i").className =
                "fa-solid fa-spinner fa-spin";

            loginBtn.querySelector("span").textContent =
                "Signing In...";

        });

    }


    /* =====================================================
       REMOVE FLASH MESSAGE AUTOMATICALLY
       ===================================================== */

    const flashMessages =
        document.querySelectorAll(".flash-message");


    flashMessages.forEach(function (message) {

        setTimeout(function () {

            message.style.opacity = "0";

            message.style.transform =
                "translateY(-5px)";

            message.style.transition =
                "opacity 0.3s ease, transform 0.3s ease";


            setTimeout(function () {

                message.remove();

            }, 300);

        }, 5000);

    });


});