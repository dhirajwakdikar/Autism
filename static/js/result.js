// ==========================================
// Autism Vision AI
// Result Page
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    const progressBar = document.querySelector(".progress-bar");

    if(progressBar){

        let width = 0;

        const target = 96;

        const interval = setInterval(function(){

            if(width >= target){

                clearInterval(interval);

            }else{

                width++;

                progressBar.style.width = width + "%";
                progressBar.innerHTML = width + "%";

            }

        },20);

    }

});