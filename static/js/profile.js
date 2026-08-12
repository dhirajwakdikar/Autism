document.addEventListener("DOMContentLoaded", function () {

    // Animate information boxes when page loads
    const boxes = document.querySelectorAll(".info-box");

    boxes.forEach((box, index) => {

        box.style.opacity = "0";
        box.style.transform = "translateY(15px)";

        setTimeout(() => {

            box.style.transition =
                "opacity 0.5s ease, transform 0.5s ease";

            box.style.opacity = "1";
            box.style.transform = "translateY(0)";

        }, 100 + (index * 80));

    });


    // Add small hover effect to profile avatar
    const avatar = document.querySelector(".profile-avatar");

    if (avatar) {

        avatar.addEventListener("mouseenter", function () {

            avatar.style.transform = "scale(1.08)";
            avatar.style.transition = "0.3s";

        });

        avatar.addEventListener("mouseleave", function () {

            avatar.style.transform = "scale(1)";

        });

    }


    // Automatically hide flash messages
    const alerts = document.querySelectorAll(".alert");

    alerts.forEach((alert) => {

        setTimeout(() => {

            alert.style.transition =
                "opacity 0.5s ease";

            alert.style.opacity = "0";

            setTimeout(() => {
                alert.remove();
            }, 500);

        }, 4000);

    });

});