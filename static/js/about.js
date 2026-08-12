document.addEventListener("DOMContentLoaded", function () {

    /* =====================================================
       SCROLL REVEAL ANIMATION
    ====================================================== */

    const animatedElements = document.querySelectorAll(
        ".feature-card, .stat-card, .step"
    );


    /* Immediately show elements if IntersectionObserver
       is not supported by the browser */

    if (!("IntersectionObserver" in window)) {

        animatedElements.forEach(function (element) {
            element.classList.add("show");
        });

        return;
    }


    const observer = new IntersectionObserver(
        function (entries, observerInstance) {

            entries.forEach(function (entry) {

                if (entry.isIntersecting) {

                    entry.target.classList.add("show");

                    observerInstance.unobserve(
                        entry.target
                    );

                }

            });

        },
        {
            threshold: 0.15
        }
    );


    animatedElements.forEach(function (element, index) {

        /* Small staggered animation */

        element.style.transitionDelay =
            `${Math.min(index * 70, 420)}ms`;

        observer.observe(element);

    });


    /* =====================================================
       BUTTON CLICK FEEDBACK
    ====================================================== */

    const buttons = document.querySelectorAll(
        ".primary-btn, .secondary-btn"
    );


    buttons.forEach(function (button) {

        button.addEventListener("click", function () {

            button.classList.add("clicked");

            setTimeout(function () {

                button.classList.remove("clicked");

            }, 250);

        });

    });


    /* =====================================================
       PREVENT BROKEN LINKS
       Only applies to "#" links.
    ====================================================== */

    const hashLinks = document.querySelectorAll(
        'a[href="#"]'
    );


    hashLinks.forEach(function (link) {

        link.addEventListener("click", function (event) {

            event.preventDefault();

        });

    });

});