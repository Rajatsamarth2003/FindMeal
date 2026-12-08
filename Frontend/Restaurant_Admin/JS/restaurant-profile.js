
const restaurantForm = document.getElementById("restaurantForm");

const logoInput = document.getElementById("restaurantLogo");
const logoPreview = document.getElementById("logoPreview");

const galleryInput = document.getElementById("galleryImages");
const galleryPreview = document.getElementById("galleryPreview");

const formMessage = document.getElementById("formMessage");

const MAX_SIZE = 2 * 1024 * 1024;

function validateImage(file) {
    const allowedTypes = [
        "image/jpeg",
        "image/png",
        "image/webp"
    ];

    if (!allowedTypes.includes(file.type)) {
        alert("Please select a JPG, PNG or WEBP image.");
        return false;
    }

    if (file.size > MAX_SIZE) {
        alert("Each image must be smaller than 2 MB.");
        return false;
    }

    return true;
}


// LOGO PREVIEW
logoInput.addEventListener("change", function () {

    const file = this.files[0];

    logoPreview.classList.add("d-none");
    logoPreview.removeAttribute("src");

    if (!file) return;

    if (!validateImage(file)) {
        this.value = "";
        return;
    }

    const reader = new FileReader();

    reader.onload = function (event) {
        logoPreview.src = event.target.result;
        logoPreview.classList.remove("d-none");
    };

    reader.readAsDataURL(file);
});


// GALLERY PREVIEW
galleryInput.addEventListener("change", function () {

    galleryPreview.innerHTML = "";

    const files = Array.from(this.files);

    if (files.length > 5) {
        alert("You can select a maximum of 5 images.");
        this.value = "";
        return;
    }

    for (const file of files) {

        if (!validateImage(file)) {
            this.value = "";
            galleryPreview.innerHTML = "";
            return;
        }

    }

    files.forEach(function (file) {

        const reader = new FileReader();

        reader.onload = function (event) {

            const img = document.createElement("img");

            img.src = event.target.result;
            img.alt = "Restaurant gallery preview";

            galleryPreview.appendChild(img);
        };

        reader.readAsDataURL(file);
    });

});


// FORM SUBMISSION
restaurantForm.addEventListener("submit", function (event) {

    event.preventDefault();

    if (!restaurantForm.checkValidity()) {
        restaurantForm.reportValidity();
        return;
    }

    formMessage.className = "mt-3 alert alert-success";

    formMessage.innerText =
        "Form validation successful! Backend integration is pending.";
});
