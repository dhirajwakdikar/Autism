/* =========================================================
   AUTISM VISION AI
   PATIENT SCREENING JAVASCRIPT
========================================================= */

document.addEventListener("DOMContentLoaded", function () {

    console.log("Patient Screening Form Loaded");


    /* =====================================================
       ELEMENTS
    ===================================================== */

    const form = document.getElementById("screeningForm");

    const predictButton = document.getElementById("predictBtn");

    const predictText = document.getElementById("predictText");

    const loadingSpinner = document.getElementById("loadingSpinner");

    const aqScoreElement = document.getElementById("aqScore");

    const resultField = document.getElementById("result");

    const stepItems = document.querySelectorAll(".step-item");
    const stepPanels = document.querySelectorAll(".step-panel");
    const nextBtn = document.getElementById("nextBtn");
    const backBtn = document.getElementById("backBtn");

    let currentStep = 1;

    function showStep(step) {
        currentStep = step;

        stepPanels.forEach(function (panel) {
            panel.classList.toggle(
                "hidden",
                Number(panel.dataset.step) !== step
            );
        });

        stepItems.forEach(function (item) {
            item.classList.toggle(
                "step-active",
                Number(item.dataset.step) === step
            );
        });

        if (step === 1) {
            if (backBtn) backBtn.classList.add("hidden");
            if (nextBtn) nextBtn.classList.remove("hidden");
            if (predictButton) predictButton.classList.add("hidden");
        } else {
            if (backBtn) backBtn.classList.remove("hidden");
            if (nextBtn) nextBtn.classList.add("hidden");
            if (predictButton) predictButton.classList.remove("hidden");
        }
    }


    /* =====================================================
       AQ-10 QUESTIONS
    ===================================================== */

    const questionNames = [
        "A1_Score",
        "A2_Score",
        "A3_Score",
        "A4_Score",
        "A5_Score",
        "A6_Score",
        "A7_Score",
        "A8_Score",
        "A9_Score",
        "A10_Score"
    ];


    /* =====================================================
       CALCULATE AQ SCORE
    ===================================================== */

    function calculateAQScore() {

        let score = 0;

        questionNames.forEach(function (questionName) {

            const selected = document.querySelector(
                'input[name="' + questionName + '"]:checked'
            );

            if (selected) {

                score += parseInt(
                    selected.value,
                    10
                ) || 0;

            }

        });


        aqScoreElement.textContent =
            score + " / 10";


        /*
         * This value is sent to Flask.
         *
         * It is not the prediction.
         * It is simply the calculated questionnaire score.
         */

        if (resultField) {

            resultField.value = score;

        }

    }


    /* =====================================================
       AQ RADIO LISTENERS
    ===================================================== */

    questionNames.forEach(function (questionName) {

        const radios = document.querySelectorAll(
            'input[name="' + questionName + '"]'
        );

        radios.forEach(function (radio) {

            radio.addEventListener(
                "change",
                calculateAQScore
            );

        });

    });


    /* Initial calculation */

    calculateAQScore();


    /* =====================================================
       CLEAR VALIDATION ERROR
    ===================================================== */

    function clearValidation(element) {

        const group = element.closest(".form-group");

        if (group) {

            group.classList.remove("invalid");

        }

    }


    /* =====================================================
       VALIDATE BASIC FIELDS
    ===================================================== */

    function validateBasicFields() {

        let valid = true;


        const requiredFields = [

            document.getElementById("patient_name"),

            document.getElementById("age"),

            document.getElementById("gender"),

            document.getElementById("ethnicity"),

            document.getElementById("country_of_res"),

            document.getElementById("relation")

        ];

        // Allowed relations (client-side mirror of server-side whitelist)
        const allowedRelations = [
            'Self', 'Parent', 'Guardian', 'Sibling',
            'Relative', 'Doctor', 'Teacher', 'Other'
        ];


        requiredFields.forEach(function (field) {

            if (!field) {
                return;
            }


            const value = field.value.trim();


            if (!value) {

                const group =
                    field.closest(".form-group");

                if (group) {

                    group.classList.add("invalid");

                }

                valid = false;

            } else {

                // If this is relation, ensure value is allowed
                if (field.id === 'relation') {
                    // For select element, value should already be one of allowed
                    const normalized = field.value.trim();
                    if (normalized && !allowedRelations.includes(normalized)) {
                        const group = field.closest('.form-group');
                        if (group) group.classList.add('invalid');
                        valid = false;
                        return;
                    }
                }

                clearValidation(field);

            }

        });


        /* Age validation */

        const ageField =
            document.getElementById("age");

        if (ageField && ageField.value) {

            const age =
                parseInt(ageField.value, 10);


            if (
                isNaN(age) ||
                age < 1 ||
                age > 120
            ) {

                const group =
                    ageField.closest(".form-group");

                if (group) {

                    group.classList.add("invalid");

                }

                valid = false;

            }

        }


        return valid;

    }


    /* =====================================================
       VALIDATE AQ QUESTIONS
    ===================================================== */

    function validateAQQuestions() {

        let valid = true;

        let firstMissing = null;


        questionNames.forEach(function (questionName) {

            const selected =
                document.querySelector(
                    'input[name="' +
                    questionName +
                    '"]:checked'
                );


            const question =
                document.querySelector(
                    'input[name="' +
                    questionName +
                    '"]'
                );


            if (!selected) {

                valid = false;

                if (!firstMissing) {

                    firstMissing = question;

                }

            }

        });


        if (!valid && firstMissing) {

            const questionRow =
                firstMissing.closest(".question");

            if (questionRow) {

                questionRow.scrollIntoView({
                    behavior: "smooth",
                    block: "center"
                });

                questionRow.style.background =
                    "#fff7f7";

                setTimeout(function () {

                    questionRow.style.background =
                        "";

                }, 1500);

            }

        }


        return valid;

    }


    /* =====================================================
       VALIDATE MEDICAL RADIO GROUPS
    ===================================================== */

    function validateMedicalFields() {

        const groups = [

            "jaundice",

            "autism",

            "used_app_before"

        ];


        let valid = true;


        groups.forEach(function (groupName) {

            const selected =
                document.querySelector(
                    'input[name="' +
                    groupName +
                    '"]:checked'
                );


            if (!selected) {

                valid = false;

                const firstInput =
                    document.querySelector(
                        'input[name="' +
                        groupName +
                        '"]'
                    );


                if (firstInput) {

                    const item =
                        firstInput.closest(".medical-item");

                    if (item) {

                        item.style.borderColor =
                            "#ef4444";

                        setTimeout(function () {

                            item.style.borderColor =
                                "";

                        }, 1800);

                    }

                }

            }

        });


        return valid;

    }


    /* =====================================================
       REMOVE ERRORS WHILE TYPING
    ===================================================== */

    const normalFields = document.querySelectorAll(
        ".form-group input, .form-group select"
    );


    normalFields.forEach(function (field) {

        field.addEventListener(
            "input",
            function () {

                if (field.value.trim()) {

                    clearValidation(field);

                }

            }
        );


        field.addEventListener(
            "change",
            function () {

                if (field.value.trim()) {

                    clearValidation(field);

                }

            }
        );

    });


    /* =====================================================
       FORM SUBMIT
    ===================================================== */

    if (form) {

        form.addEventListener(
            "submit",
            function (event) {

                console.log(
                    "Submitting questionnaire..."
                );

                const aqValid =
                    validateAQQuestions();

                if (!aqValid) {

                    event.preventDefault();

                    const firstInvalid =
                        document.querySelector(
                            ".question.invalid"
                        );

                    if (firstInvalid) {

                        firstInvalid.scrollIntoView({
                            behavior: "smooth",
                            block: "center"
                        });

                    }

                    alert("Please answer all 10 AQ-10 questions.");

                    return;

                }

                calculateAQScore();

                if (predictButton) {

                    predictButton.disabled = true;

                }

                if (predictText) {

                    predictText.textContent =
                        "Analyzing...";

                }


                if (loadingSpinner) {

                    loadingSpinner.classList.add(
                        "show"
                    );

                }


                /*
                 * IMPORTANT:
                 *
                 * Do NOT call:
                 *
                 * window.location.href
                 *
                 * Do NOT call:
                 *
                 * /predict
                 *
                 * Do NOT call:
                 *
                 * /face_scan
                 *
                 *
                 * Browser will naturally POST the form
                 * to questionnaire_predict.
                 */

            }
        );

    }


    /* =====================================================
       STEP NAVIGATION
    ===================================================== */

    function validateStep1() {
        const basicValid = validateBasicFields();
        const medicalValid = validateMedicalFields();
        return basicValid && medicalValid;
    }

    function goToNextStep() {
        if (!validateStep1()) {
            const firstInvalid = document.querySelector(
                ".form-group.invalid"
            );

            if (firstInvalid) {
                firstInvalid.scrollIntoView({
                    behavior: "smooth",
                    block: "center"
                });
            }
            return;
        }
        showStep(2);
    }

    if (nextBtn) {
        nextBtn.addEventListener("click", function () {
            goToNextStep();
        });
    }

    if (backBtn) {
        backBtn.addEventListener("click", function () {
            showStep(1);
        });
    }

    if (predictButton) {
        predictButton.addEventListener("click", function () {
            if (predictButton.disabled) {
                return;
            }
        });
    }

    showStep(1);

    /* =====================================================
       CONSOLE MESSAGE
    ===================================================== */

    console.log(
        "AQ-10 screening initialized successfully."
    );

});