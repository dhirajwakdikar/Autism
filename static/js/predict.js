/* ============================================================
   AUTISM VISION AI
   FACE SCREENING JAVASCRIPT
   ============================================================ */

document.addEventListener(
    "DOMContentLoaded",
    function () {

        console.log(
            "Autism Vision AI - Prediction JS Loaded"
        );


        // =====================================================
        // ELEMENTS
        // =====================================================

        const form =
            document.getElementById(
                "predictionForm"
            );

        const imageInput =
            document.getElementById(
                "imageInput"
            );

        const previewImage =
            document.getElementById(
                "previewImage"
            );

        const previewContainer =
            document.getElementById(
                "previewContainer"
            );

        const video =
            document.getElementById(
                "video"
            );

        const canvas =
            document.getElementById(
                "canvas"
            );

        const startCamera =
            document.getElementById(
                "startCamera"
            );

        const capture =
            document.getElementById(
                "capture"
            );

        const stopCamera =
            document.getElementById(
                "stopCamera"
            );

        const capturedImage =
            document.getElementById(
                "capturedImage"
            );

        const predictButton =
            document.getElementById(
                "predictButton"
            );


        let cameraStream = null;


        // =====================================================
        // IMAGE UPLOAD PREVIEW
        // =====================================================

        if (imageInput) {

            imageInput.addEventListener(
                "change",
                function () {

                    const file =
                        this.files[0];

                    if (!file) {

                        return;
                    }


                    // Check image
                    if (
                        !file.type.startsWith(
                            "image/"
                        )
                    ) {

                        alert(
                            "Please select a valid image."
                        );

                        this.value = "";

                        return;
                    }


                    const reader =
                        new FileReader();


                    reader.onload =
                        function (event) {

                            previewImage.src =
                                event.target.result;

                            previewContainer.style.display =
                                "block";


                            // If user selects upload,
                            // remove webcam image.
                            if (capturedImage) {

                                capturedImage.value =
                                    "";
                            }

                        };


                    reader.readAsDataURL(
                        file
                    );

                }
            );

        }


        // =====================================================
        // START CAMERA
        // =====================================================

        if (startCamera) {

            startCamera.addEventListener(
                "click",
                async function () {

                    try {

                        if (
                            !navigator.mediaDevices ||
                            !navigator.mediaDevices.getUserMedia
                        ) {

                            alert(
                                "Your browser does not support webcam access."
                            );

                            return;
                        }


                        cameraStream =
                            await navigator.mediaDevices.getUserMedia(
                                {
                                    video: {
                                        facingMode:
                                            "user"
                                    },

                                    audio: false
                                }
                            );


                        video.srcObject =
                            cameraStream;


                        await video.play();


                        capture.disabled =
                            false;

                        stopCamera.disabled =
                            false;

                        startCamera.disabled =
                            true;


                    } catch (error) {

                        console.error(
                            "Camera error:",
                            error
                        );

                        alert(
                            "Unable to access the camera. Please allow camera permission."
                        );

                    }

                }
            );

        }


        // =====================================================
        // CAPTURE IMAGE
        // =====================================================

        if (capture) {

            capture.addEventListener(
                "click",
                function () {

                    if (
                        !cameraStream
                    ) {

                        alert(
                            "Please start the camera first."
                        );

                        return;
                    }


                    if (
                        video.videoWidth === 0 ||
                        video.videoHeight === 0
                    ) {

                        alert(
                            "Camera image is not ready yet."
                        );

                        return;
                    }


                    canvas.width =
                        video.videoWidth;

                    canvas.height =
                        video.videoHeight;


                    const context =
                        canvas.getContext(
                            "2d"
                        );


                    context.drawImage(
                        video,
                        0,
                        0,
                        canvas.width,
                        canvas.height
                    );


                    const imageData =
                        canvas.toDataURL(
                            "image/png"
                        );


                    // Put webcam image
                    // into hidden form field.
                    capturedImage.value =
                        imageData;


                    // Show preview.
                    previewImage.src =
                        imageData;

                    previewContainer.style.display =
                        "block";


                    // Clear normal upload.
                    if (imageInput) {

                        imageInput.value =
                            "";
                    }


                    console.log(
                        "Webcam image captured."
                    );

                }
            );

        }


        // =====================================================
        // STOP CAMERA
        // =====================================================

        if (stopCamera) {

            stopCamera.addEventListener(
                "click",
                function () {

                    stopCameraFunction();

                }
            );

        }


        function stopCameraFunction() {

            if (cameraStream) {

                cameraStream
                    .getTracks()
                    .forEach(
                        function (track) {

                            track.stop();

                        }
                    );

                cameraStream =
                    null;
            }


            if (video) {

                video.srcObject =
                    null;
            }


            if (capture) {

                capture.disabled =
                    true;
            }


            if (stopCamera) {

                stopCamera.disabled =
                    true;
            }


            if (startCamera) {

                startCamera.disabled =
                    false;
            }

        }


        // =====================================================
        // FORM SUBMIT
        // =====================================================

        if (form) {

            form.addEventListener(
                "submit",
                function (event) {

                    const hasUploadedFile =
                        imageInput &&
                        imageInput.files &&
                        imageInput.files.length > 0;


                    const hasCapturedImage =
                        capturedImage &&
                        capturedImage.value.trim() !== "";


                    if (
                        !hasUploadedFile &&
                        !hasCapturedImage
                    ) {

                        event.preventDefault();

                        alert(
                            "Please upload an image or capture an image using the webcam."
                        );

                        return;
                    }


                    // Prevent multiple clicks.
                    if (predictButton) {

                        predictButton.classList.add(
                            "loading"
                        );

                        predictButton.disabled =
                            true;

                        predictButton.innerHTML =
                            `
                            <i class="fa-solid fa-spinner fa-spin"></i>
                            Analyzing Image...
                            `;

                    }


                    // Stop webcam before submit.
                    stopCameraFunction();

                }
            );

        }

    }
);