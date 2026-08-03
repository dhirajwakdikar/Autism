// ==========================================
// Autism Vision AI
// Home Page JavaScript
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    console.log("Home Page Loaded Successfully");

    // =====================================
    // Smooth Scroll
    // =====================================

    document.querySelectorAll('a[href^="#"]').forEach(anchor => {

        anchor.addEventListener("click", function (e) {

            e.preventDefault();

            const target = document.querySelector(this.getAttribute("href"));

            if (target) {

                target.scrollIntoView({

                    behavior: "smooth"

                });

            }

        });

    });

    // =====================================
    // Feature Card Hover Effect
    // =====================================

    const cards = document.querySelectorAll(".feature-card");

    cards.forEach(card => {

        card.addEventListener("mouseenter", function () {

            this.style.transform = "translateY(-10px)";

        });

        card.addEventListener("mouseleave", function () {

            this.style.transform = "translateY(0px)";

        });

    });

    // =====================================
    // Hero Button Animation
    // =====================================

    const buttons = document.querySelectorAll(".btn-primary");

    buttons.forEach(btn => {

        btn.addEventListener("mouseenter", function () {

            this.style.transform = "scale(1.05)";

        });

        btn.addEventListener("mouseleave", function () {

            this.style.transform = "scale(1)";

        });

    });

    // =====================================
    // Counter Animation
    // =====================================

    const counters = document.querySelectorAll(".counter");

    counters.forEach(counter => {

        const target = counter.innerText;

        if (target.includes("%") || target.includes("+") || target.includes("/")) {

            return;

        }

        let count = 0;

        const update = () => {

            const final = +target;

            count += Math.ceil(final / 100);

            if (count < final) {

                counter.innerText = count;

                requestAnimationFrame(update);

            } else {

                counter.innerText = final;

            }

        };

        update();

    });

});