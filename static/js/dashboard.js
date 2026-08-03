// ============================================
// Autism Vision AI Dashboard
// dashboard.js
// ============================================

document.addEventListener("DOMContentLoaded", function () {

    console.log("Dashboard Loaded Successfully");

    // ==========================
    // Card Hover Animation
    // ==========================

    const cards = document.querySelectorAll(".card");

    cards.forEach(card => {

        card.addEventListener("mouseenter", () => {

            card.style.transform = "translateY(-8px) scale(1.03)";
            card.style.transition = "0.3s";

        });

        card.addEventListener("mouseleave", () => {

            card.style.transform = "translateY(0px) scale(1)";

        });

    });

    // ==========================
    // Action Card Animation
    // ==========================

    const actionCards = document.querySelectorAll(".action-card");

    actionCards.forEach(card => {

        card.addEventListener("mouseenter", () => {

            card.style.transform = "translateY(-10px)";
            card.style.transition = "0.3s";

        });

        card.addEventListener("mouseleave", () => {

            card.style.transform = "translateY(0px)";

        });

    });

    // ==========================
    // Button Ripple Effect
    // ==========================

    const buttons = document.querySelectorAll(".btn");

    buttons.forEach(btn => {

        btn.addEventListener("click", function () {

            btn.style.opacity = "0.8";

            setTimeout(() => {

                btn.style.opacity = "1";

            }, 150);

        });

    });

    // ==========================
    // Sidebar Active Link
    // ==========================

    const currentPage = window.location.pathname;

    const links = document.querySelectorAll(".sidebar ul li a");

    links.forEach(link => {

        if (link.getAttribute("href") === currentPage) {

            link.parentElement.classList.add("active");

        }

    });

    // ==========================
    // Fade In Animation
    // ==========================

    const fadeItems = document.querySelectorAll(
        ".card, .action-card, .table-card"
    );

    fadeItems.forEach((item, index) => {

        item.style.opacity = "0";
        item.style.transform = "translateY(30px)";

        setTimeout(() => {

            item.style.transition = "0.6s ease";

            item.style.opacity = "1";

            item.style.transform = "translateY(0px)";

        }, index * 150);

    });

    // ==========================
    // Welcome Message
    // ==========================

    const hour = new Date().getHours();

    let greeting = "Welcome";

    if (hour < 12) {

        greeting = "Good Morning ☀️";

    }

    else if (hour < 17) {

        greeting = "Good Afternoon 🌤️";

    }

    else {

        greeting = "Good Evening 🌙";

    }

    const title = document.querySelector(".topbar h1");

    if (title) {

        title.innerHTML = greeting + " 👋";

    }

    // ==========================
    // Live Date & Time
    // ==========================

    function updateClock() {

        const now = new Date();

        const options = {
            weekday: "long",
            day: "numeric",
            month: "long",
            year: "numeric"
        };

        const date = now.toLocaleDateString("en-IN", options);

        const time = now.toLocaleTimeString();

        const profile = document.querySelector(".profile");

        if (profile) {

            profile.title = date + " | " + time;

        }

    }

    updateClock();

    setInterval(updateClock, 1000);

});