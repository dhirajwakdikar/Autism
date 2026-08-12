document.addEventListener("DOMContentLoaded", function () {

    console.log("Autism Vision AI Dashboard loaded");

    // Highlight the current navigation item
    const currentPath = window.location.pathname;

    document.querySelectorAll(".nav-item").forEach(function (item) {

        const href = item.getAttribute("href");

        if (!href) return;

        if (href === currentPath) {
            item.classList.add("active");
        }

    });

    // Add small click feedback to dashboard buttons
    document.querySelectorAll(".action-btn").forEach(function (button) {

        button.addEventListener("click", function () {

            button.style.transform = "scale(0.97)";

            setTimeout(function () {
                button.style.transform = "";
            }, 120);

        });

    });

});