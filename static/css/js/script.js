// Wait until page loads
document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");

    if (form) {

        form.addEventListener("submit", function () {

            document.getElementById("buttonText").style.display = "none";
            document.getElementById("loadingSpinner").style.display = "inline";

        });

    }

});