document.addEventListener("DOMContentLoaded", function () {

    // ============================================================
    // PRINT REPORT
    // ============================================================

    const printButton = document.getElementById("printReport");

    if (printButton) {

        printButton.addEventListener("click", function () {

            window.print();

        });

    }


    // ============================================================
    // BACK BUTTON
    // ============================================================

    const backButton = document.getElementById("backToReports");

    if (backButton) {

        backButton.addEventListener("click", function (event) {

            event.preventDefault();

            window.location.href = backButton.href;

        });

    }


    // ============================================================
    // DELETE REPORT CONFIRMATION
    // ============================================================

    const deleteButton = document.getElementById("deleteReport");

    if (deleteButton) {

        deleteButton.addEventListener("click", function (event) {

            const confirmed = confirm(
                "Are you sure you want to delete this patient report?"
            );

            if (!confirmed) {

                event.preventDefault();

            }

        });

    }


    // ============================================================
    // CONFIDENCE PROGRESS BAR
    // ============================================================

    const confidenceBar =
        document.getElementById("confidenceBar");

    const confidenceValue =
        document.getElementById("confidenceValue");


    if (confidenceBar && confidenceValue) {

        let confidence =
            parseFloat(confidenceValue.dataset.confidence);


        if (isNaN(confidence)) {

            confidence = 0;

        }


        // Keep value between 0 and 100

        confidence = Math.max(
            0,
            Math.min(100, confidence)
        );


        // Animate progress bar

        setTimeout(function () {

            confidenceBar.style.width =
                confidence + "%";

        }, 200);

    }


    // ============================================================
    // AUTO HIDE FLASH MESSAGES
    // ============================================================

    const flashMessages =
        document.querySelectorAll(".flash-message");


    flashMessages.forEach(function (message) {

        setTimeout(function () {

            message.style.transition =
                "opacity 0.5s ease";

            message.style.opacity = "0";


            setTimeout(function () {

                message.remove();

            }, 500);


        }, 4000);

    });


    // ============================================================
    // REPORT CARD ANIMATION
    // ============================================================

    const reportCards =
        document.querySelectorAll(".report-card");


    reportCards.forEach(function (card, index) {

        card.style.opacity = "0";

        card.style.transform =
            "translateY(15px)";


        setTimeout(function () {

            card.style.transition =
                "opacity 0.4s ease, transform 0.4s ease";

            card.style.opacity = "1";

            card.style.transform =
                "translateY(0)";

        }, 100 + (index * 100));

    });


    // ============================================================
    // KEYBOARD SHORTCUT
    // ============================================================

    document.addEventListener(
        "keydown",
        function (event) {

            // Ctrl + P
            if (
                event.ctrlKey &&
                event.key.toLowerCase() === "p"
            ) {

                // Browser handles printing automatically.
                // We don't need to do anything.

                return;

            }

            // Escape = return to reports

            if (event.key === "Escape") {

                const reportsUrl =
                    document.body.dataset.reportsUrl;


                if (reportsUrl) {

                    window.location.href =
                        reportsUrl;

                }

            }

        }
    );


});