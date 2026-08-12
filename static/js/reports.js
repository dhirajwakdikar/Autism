/* =========================================================
   AUTISM VISION AI
   REPORTS PAGE JAVASCRIPT
   ========================================================= */

document.addEventListener("DOMContentLoaded", function () {

    /* =====================================================
       PATIENT SEARCH
       ===================================================== */

    const searchInput = document.getElementById("reportSearch");
    const table = document.getElementById("reportsTable");

    if (searchInput && table) {

        const rows = table.querySelectorAll(
            "tbody .report-row"
        );

        searchInput.addEventListener("input", function () {

            const searchValue =
                searchInput.value
                    .trim()
                    .toLowerCase();

            rows.forEach(function (row) {

                const patientCell =
                    row.querySelector(
                        ".patient-info"
                    );

                if (!patientCell) {
                    return;
                }

                const patientName =
                    patientCell.textContent
                        .trim()
                        .toLowerCase();

                if (
                    searchValue === "" ||
                    patientName.includes(searchValue)
                ) {

                    row.classList.remove("hidden");

                } else {

                    row.classList.add("hidden");

                }

            });

        });

    }


    /* =====================================================
       DELETE CONFIRMATION
       ===================================================== */

    const deleteForms =
        document.querySelectorAll(".delete-form");

    deleteForms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const confirmed = window.confirm(
                "Are you sure you want to delete this report?"
            );

            if (!confirmed) {

                event.preventDefault();

            }

        });

    });


    /* =====================================================
       CONFIDENCE BAR ANIMATION
       ===================================================== */

    const confidenceBars =
        document.querySelectorAll(
            ".confidence-fill"
        );

    confidenceBars.forEach(function (bar) {

        const targetWidth =
            bar.style.width;

        bar.style.width = "0%";

        setTimeout(function () {

            bar.style.width = targetWidth;

        }, 100);

    });


    /* =====================================================
       FLASH MESSAGE AUTO HIDE
       ===================================================== */

    const flashMessages =
        document.querySelectorAll(
            ".flash-message"
        );

    flashMessages.forEach(function (message) {

        setTimeout(function () {

            message.style.transition =
                "opacity 0.4s ease, transform 0.4s ease";

            message.style.opacity = "0";

            message.style.transform =
                "translateY(-5px)";

            setTimeout(function () {

                message.remove();

            }, 400);

        }, 4000);

    });

});