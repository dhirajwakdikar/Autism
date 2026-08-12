document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("screeningForm");
    const progress = document.getElementById("progress");
    const submitBtn = document.getElementById("submitBtn");

    const totalQuestions = 10;


    /* =====================================================
       SET TODAY'S DATE
    ===================================================== */

    const dateInput = document.getElementById("screening_date");

    if (dateInput && !dateInput.value) {

        const today = new Date();

        const year = today.getFullYear();

        const month = String(today.getMonth() + 1).padStart(2, "0");

        const day = String(today.getDate()).padStart(2, "0");

        dateInput.value = `${year}-${month}-${day}`;
    }


    /* =====================================================
       UPDATE PROGRESS
    ===================================================== */

    function updateProgress() {

        let answered = 0;

        for (let i = 1; i <= totalQuestions; i++) {

            const answer = document.querySelector(
                `input[name="q${i}"]:checked`
            );

            if (answer) {
                answered++;
            }
        }

        const percentage =
            Math.max(10, (answered / totalQuestions) * 100);

        if (progress) {
            progress.style.width = percentage + "%";
        }
    }


    /* =====================================================
       LISTEN FOR ANSWERS
    ===================================================== */

    for (let i = 1; i <= totalQuestions; i++) {

        const inputs = document.querySelectorAll(
            `input[name="q${i}"]`
        );

        inputs.forEach(function (input) {

            input.addEventListener("change", function () {

                const question =
                    input.closest(".question");

                if (question) {
                    question.classList.remove("invalid");
                }

                updateProgress();
            });

        });

    }


    /* =====================================================
       FORM SUBMISSION
    ===================================================== */

    if (form) {

        form.addEventListener("submit", function (event) {

            let allAnswered = true;

            for (let i = 1; i <= totalQuestions; i++) {

                const answer = document.querySelector(
                    `input[name="q${i}"]:checked`
                );

                const question =
                    document.querySelector(
                        `input[name="q${i}"]`
                    )?.closest(".question");

                if (!answer) {

                    allAnswered = false;

                    if (question) {
                        question.classList.add("invalid");
                    }

                } else {

                    if (question) {
                        question.classList.remove("invalid");
                    }
                }
            }


            if (!allAnswered) {

                event.preventDefault();

                const firstInvalid =
                    document.querySelector(".question.invalid");

                if (firstInvalid) {

                    firstInvalid.scrollIntoView({
                        behavior: "smooth",
                        block: "center"
                    });
                }

                alert("Please answer all 10 AQ-10 questions.");

                return;
            }


            /*
             * Do NOT prevent submission here.
             *
             * Flask receives the POST request,
             * saves the screening,
             * then redirects to dashboard.
             */

            if (submitBtn) {

                submitBtn.disabled = true;

                submitBtn.querySelector("span").textContent =
                    "Saving Screening...";

            }

        });

    }


    updateProgress();

});