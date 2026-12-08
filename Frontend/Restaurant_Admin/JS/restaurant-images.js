
const MAX_SIZE = 2 * 1024 * 1024;
const MAX_GALLERY_IMAGES = 5;

let restaurantLogo = "";
let galleryImages = [];
let mainImageId = null;

let nextImageId = 1;

const logoInput = document.getElementById("logoInput");
const galleryInput = document.getElementById("galleryInput");

const logoPreview = document.getElementById("logoPreview");
const noLogoText = document.getElementById("noLogoText");
const removeLogoBtn = document.getElementById("removeLogoBtn");

const galleryContainer = document.getElementById("galleryContainer");
const galleryCount = document.getElementById("galleryCount");
const emptyGalleryMessage = document.getElementById("emptyGalleryMessage");
const imageMessage = document.getElementById("imageMessage");


// SHOW MESSAGE
function showImageMessage(message, type = "success") {

    imageMessage.textContent = message;
    imageMessage.className = `alert alert-${type} mt-4`;

}


// VALIDATE IMAGE
function validateImage(file) {

    const allowedTypes = [
        "image/jpeg",
        "image/png",
        "image/webp"
    ];

    if (!allowedTypes.includes(file.type)) {
        showImageMessage(
            "Only JPG, PNG and WEBP images are allowed.",
            "danger"
        );
        return false;
    }

    if (file.size > MAX_SIZE) {
        showImageMessage(
            "Image size must not exceed 2 MB.",
            "danger"
        );
        return false;
    }

    return true;
}


// LOGO UPLOAD
logoInput.addEventListener("change", function () {

    const file = this.files[0];

    if (!file) return;

    if (!validateImage(file)) {
        this.value = "";
        return;
    }

    const reader = new FileReader();

    reader.onload = function (event) {

        restaurantLogo = event.target.result;

        logoPreview.src = restaurantLogo;
        logoPreview.classList.remove("d-none");

        noLogoText.classList.add("d-none");
        removeLogoBtn.classList.remove("d-none");

        showImageMessage("Restaurant logo preview updated.");
    };

    reader.readAsDataURL(file);

});


// REMOVE LOGO
removeLogoBtn.addEventListener("click", function () {

    restaurantLogo = "";

    logoPreview.src = "";
    logoPreview.classList.add("d-none");

    noLogoText.classList.remove("d-none");
    removeLogoBtn.classList.add("d-none");

    logoInput.value = "";

    showImageMessage("Logo removed from preview.", "warning");

});


// GALLERY UPLOAD
galleryInput.addEventListener("change", function () {

    const selectedFiles = Array.from(this.files);

    if (!selectedFiles.length) return;

    const remainingSlots = MAX_GALLERY_IMAGES - galleryImages.length;

    if (selectedFiles.length > remainingSlots) {
        showImageMessage(
            `You can upload only ${remainingSlots} more image(s).`,
            "warning"
        );
        this.value = "";
        return;
    }

    const validFiles = selectedFiles.filter(validateImage);

    let processed = 0;

    if (!validFiles.length) {
        this.value = "";
        return;
    }

    validFiles.forEach(file => {

        const reader = new FileReader();

        reader.onload = function (event) {

            const image = {
                id: nextImageId++,
                name: file.name,
                src: event.target.result
            };

            galleryImages.push(image);

            processed++;

            if (processed === validFiles.length) {
                renderGallery();
                showImageMessage("Gallery image previews updated.");
            }

        };

        reader.readAsDataURL(file);

    });

    this.value = "";

});


// DISPLAY GALLERY
function renderGallery() {

    galleryContainer.innerHTML = "";

    galleryImages.forEach(image => {

        const column = document.createElement("div");
        column.className = "col-sm-6 col-lg-4 col-xl-3";

        const card = document.createElement("div");
        card.className = "gallery-image-card";

        const preview = document.createElement("img");
        preview.src = image.src;
        preview.alt = image.name;

        const info = document.createElement("div");
        info.className = "gallery-image-info";

        if (image.id === mainImageId) {

            const label = document.createElement("span");
            label.className = "main-image-label";
            label.textContent = "MAIN IMAGE";

            info.appendChild(label);
        }

        const name = document.createElement("p");
        name.className = "fw-semibold";
        name.textContent = image.name;

        const actions = document.createElement("div");
        actions.className = "gallery-image-actions";

        const mainButton = document.createElement("button");
        mainButton.className = "btn btn-outline-primary btn-sm";
        mainButton.textContent = image.id === mainImageId
            ? "Main Image"
            : "Set Main";

        mainButton.disabled = image.id === mainImageId;

        mainButton.addEventListener("click", function () {
            setMainImage(image.id);
        });

        const deleteButton = document.createElement("button");
        deleteButton.className = "btn btn-outline-danger btn-sm";
        deleteButton.textContent = "Delete";

        deleteButton.addEventListener("click", function () {
            deleteGalleryImage(image.id);
        });

        actions.append(mainButton, deleteButton);

        info.append(name, actions);
        card.append(preview, info);
        column.appendChild(card);

        galleryContainer.appendChild(column);

    });

    galleryCount.textContent =
        `${galleryImages.length} / ${MAX_GALLERY_IMAGES} images`;

    emptyGalleryMessage.classList.toggle(
        "d-none",
        galleryImages.length > 0
    );

}


// SET MAIN IMAGE
function setMainImage(id) {

    mainImageId = id;

    renderGallery();

    showImageMessage("Main restaurant image selected.");

}


// DELETE GALLERY IMAGE
function deleteGalleryImage(id) {

    const confirmed = confirm(
        "Are you sure you want to delete this image?"
    );

    if (!confirmed) return;

    galleryImages = galleryImages.filter(
        image => image.id !== id
    );

    if (mainImageId === id) {
        mainImageId = null;
    }

    renderGallery();

    showImageMessage("Image removed from gallery.", "warning");

}


// INITIAL DISPLAY
renderGallery();
