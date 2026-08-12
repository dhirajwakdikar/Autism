// ======================================
// Autism Vision AI
// Global JavaScript
// ======================================

// Scroll To Top Button

const scrollBtn = document.getElementById("scrollTop");

window.addEventListener("scroll", function () {

    if (window.scrollY > 300) {

        scrollBtn.style.display = "block";

    } else {

        scrollBtn.style.display = "none";

    }

});

// Smooth Scroll

if (scrollBtn) {

    scrollBtn.addEventListener("click", function () {

        window.scrollTo({

            top: 0,

            behavior: "smooth"

        });

    });

}

// Navbar Shadow

window.addEventListener("scroll", function () {

    const navbar = document.querySelector(".navbar");

    if (!navbar) return;

    if (window.scrollY > 20) {

        navbar.style.boxShadow = "0 8px 25px rgba(0,0,0,.12)";

        navbar.style.padding = "10px 40px";

    } else {

        navbar.style.boxShadow = "none";

        navbar.style.padding = "15px 40px";

    }

});

// Counter Animation

const counters = document.querySelectorAll(".counter");

counters.forEach(counter => {

    const updateCounter = () => {

        const target = +counter.getAttribute("data-target");

        const count = +counter.innerText;

        const speed = 30;

        const increment = target / speed;

        if (count < target) {

            counter.innerText = Math.ceil(count + increment);

            setTimeout(updateCounter, 30);

        } else {

            counter.innerText = target;

        }

    };

    updateCounter();

});

// Fade In

window.addEventListener("load", () => {

    document.body.style.opacity = "1";

});

console.log("Autism Vision AI Loaded Successfully");