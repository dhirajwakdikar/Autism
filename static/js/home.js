document.addEventListener("DOMContentLoaded", function () {

    // Smooth scrolling for internal links
    document.querySelectorAll('a[href^="#"]').forEach(function (link) {

        link.addEventListener("click", function (event) {

            const targetId = this.getAttribute("href");

            if (!targetId || targetId === "#") {
                return;
            }

            const target = document.querySelector(targetId);

            if (target) {
                event.preventDefault();

                target.scrollIntoView({
                    behavior: "smooth",
                    block: "start"
                });
            }
        });

    });


    // Small protection against broken hero image
    const heroImage = document.querySelector(".hero-image");

    if (heroImage) {

        heroImage.addEventListener("error", function () {

            this.style.display = "none";

            const card = this.closest(".hero-image-card");

            if (card) {

                card.classList.add("image-error");

                card.innerHTML = `
                    <div style="
                        height: 430px;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        text-align: center;
                        color: #7187a8;
                        background: #f5f8fd;
                        border-radius: 17px;
                        padding: 30px;
                    ">
                        <div>
                            <i class="fa-solid fa-image"
                               style="
                                   font-size: 50px;
                                   color: #2864e8;
                                   margin-bottom: 15px;
                               ">
                            </i>

                            <p>
                                Hero image not found.
                            </p>

                            <small>
                                Make sure hero.png is inside
                                static/images/
                            </small>
                        </div>
                    </div>
                `;
            }
        });

    }

});