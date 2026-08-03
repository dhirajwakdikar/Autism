// ==========================================
// Autism Vision AI
// Global JavaScript
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    console.log("Autism Vision AI Loaded Successfully.");

    // ==========================
    // Navbar Active Link
    // ==========================

    const links = document.querySelectorAll(".nav-link");

    links.forEach(link => {

        if (window.location.pathname === link.getAttribute("href")) {

            link.classList.add("active");

        }

    });

    // ==========================
    // Smooth Fade Animation
    // ==========================

    document.body.classList.add("fade-in");

});