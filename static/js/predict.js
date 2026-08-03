// ==========================================
// Autism Vision AI
// Prediction Page JavaScript
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    console.log("Prediction Page Loaded");

    // ==========================
    // Image Preview
    // ==========================

    const imageInput = document.getElementById("imageInput");
    const previewImage = document.getElementById("previewImage");

    if (imageInput) {

        imageInput.addEventListener("change", function () {

            const file = this.files[0];

            if (file) {

                const reader = new FileReader();

                reader.onload = function (e) {

                    previewImage.src = e.target.result;
                    previewImage.style.display = "block";

                };

                reader.readAsDataURL(file);

            }

        });

    }

    // ==========================
    // Webcam
    // ==========================

    const video = document.getElementById("video");
    const canvas = document.getElementById("canvas");

    const startCamera = document.getElementById("startCamera");
    const capture = document.getElementById("capture");

    let stream = null;

    if (startCamera) {

        startCamera.addEventListener("click", async function () {

            try {

                stream = await navigator.mediaDevices.getUserMedia({
                    video: true
                });

                video.srcObject = stream;

            }

            catch (err) {

                alert("Unable to access camera.");

            }

        });

    }

    // ==========================
    // Capture Image
    // ==========================

    if (capture) {

        capture.addEventListener("click", function () {

            const context = canvas.getContext("2d");

            canvas.width = video.videoWidth;
            canvas.height = video.videoHeight;

            context.drawImage(video, 0, 0);

            const image = canvas.toDataURL("image/png");

            previewImage.src = image;
            previewImage.style.display = "block";

            document.getElementById("predictionResult").innerHTML = `
                <div class="text-primary">
                    <h4>✅ Image Captured Successfully</h4>
                    <p>Ready for AI Prediction</p>
                </div>
            `;

        });

    }

    // ==========================
    // Form Submit
    // ==========================

    const form = document.querySelector("form");

    if (form) {

        form.addEventListener("submit", function () {

            document.getElementById("predictionResult").innerHTML = `

                <div class="text-center">

                    <div class="spinner-border text-primary"></div>

                    <h5 class="mt-3">

                        AI is analyzing the image...

                    </h5>

                </div>

            `;

        });

    }

});