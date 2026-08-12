// =========================================================
// Autism Vision AI
// Prediction Result JavaScript
// =========================================================

document.addEventListener("DOMContentLoaded", function () {

    console.log("Prediction Result Page Loaded");

    // -----------------------------------------------------
    // Print Report
    // -----------------------------------------------------

    const printButton = document.querySelector(".print-btn");

    if (printButton) {

        printButton.addEventListener("click", function () {

            window.print();

        });

    }


    // -----------------------------------------------------
    // Animate confidence bar
    // -----------------------------------------------------

    const confidenceFill =
        document.querySelector(".confidence-fill");

    if (confidenceFill) {

        const targetWidth =
            confidenceFill.style.width;

        confidenceFill.style.width = "0%";

        setTimeout(function () {

            confidenceFill.style.width = targetWidth;

        }, 150);

    }

});