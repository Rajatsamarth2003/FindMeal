
// SAMPLE FOOD DATA
let foodItems = [
    {
        id: 1,
        name: "Paneer Burger",
        category: "Fast Food",
        price: 120,
        type: "VEG",
        description: "Delicious paneer burger",
        image: "",
        available: true
    },
    {
        id: 2,
        name: "Veg Pizza",
        category: "Pizza",
        price: 250,
        type: "VEG",
        description: "Fresh vegetable pizza",
        image: "",
        available: true
    },
    {
        id: 3,
        name: "Paneer Sandwich",
        category: "Breakfast",
        price: 150,
        type: "VEG",
        description: "Grilled paneer sandwich",
        image: "",
        available: true
    },
    {
        id: 4,
        name: "Chicken Burger",
        category: "Fast Food",
        price: 180,
        type: "NON_VEG",
        description: "Chicken burger",
        image: "",
        available: false
    }
];

let nextFoodId = 5;
let selectedImage = "";

const menuModal = new bootstrap.Modal(
    document.getElementById("menuModal")
);

const foodForm = document.getElementById("foodForm");
const foodImageInput = document.getElementById("foodImage");
const foodImagePreview = document.getElementById("foodImagePreview");

const tbody = document.getElementById("foodTableBody");
const tableWrapper = document.querySelector(".table-responsive");

// Create mobile card container automatically
const mobileFoodList = document.createElement("div");
mobileFoodList.id = "mobileFoodList";
mobileFoodList.className = "mobile-food-list";

if (tableWrapper) {
    tableWrapper.insertAdjacentElement("afterend", mobileFoodList);
}


// IMAGE PREVIEW
foodImageInput.addEventListener("change", function () {
    const file = this.files[0];

    if (!file) return;

    const allowedTypes = [
        "image/jpeg",
        "image/png",
        "image/webp"
    ];

    if (!allowedTypes.includes(file.type)) {
        alert("Please select a JPG, PNG or WEBP image.");
        this.value = "";
        return;
    }

    if (file.size > 2 * 1024 * 1024) {
        alert("Image size must be less than 2 MB.");
        this.value = "";
        return;
    }

    const reader = new FileReader();

    reader.onload = function (event) {
        selectedImage = event.target.result;
        foodImagePreview.src = selectedImage;
        foodImagePreview.classList.remove("d-none");
    };

    reader.readAsDataURL(file);
});


// RESET FORM
function prepareAddFood() {
    foodForm.reset();

    document.getElementById("foodId").value = "";
    document.getElementById("menuModalTitle").innerText = "Add Food Item";

    selectedImage = "";

    foodImagePreview.src = "";
    foodImagePreview.classList.add("d-none");

    document.getElementById("foodAvailable").checked = true;
}


// CREATE FOOD IMAGE
function createFoodImage(item) {
    const image = document.createElement("img");

    image.className = "food-table-image";
    image.alt = item.name;
    image.src = item.image || "https://placehold.co/100x80?text=Food";

    return image;
}


// CREATE ACTION BUTTON
function createActionButton(icon, title, className, callback) {
    const button = document.createElement("button");

    button.type = "button";
    button.className = `food-action ${className || ""}`;
    button.innerHTML = `<i class="bi ${icon}"></i>`;
    button.title = title;
    button.setAttribute("aria-label", title);

    button.addEventListener("click", callback);

    return button;
}


// RENDER DESKTOP TABLE
function renderDesktopTable(items) {
    tbody.innerHTML = "";

    items.forEach(item => {
        const row = document.createElement("tr");

        const foodCell = document.createElement("td");
        foodCell.className = "food-name-cell";

        const image = createFoodImage(item);

        const name = document.createElement("span");
        name.className = "ms-2 fw-semibold";
        name.textContent = item.name;

        foodCell.append(image, name);

        const categoryCell = document.createElement("td");
        categoryCell.textContent = item.category;

        const priceCell = document.createElement("td");
        priceCell.textContent = "₹" + Number(item.price).toFixed(2);

        const typeCell = document.createElement("td");
        typeCell.textContent =
            item.type === "NON_VEG" ? "Non-Veg" :
            item.type === "VEG" ? "Veg" : "Other";

        const statusCell = document.createElement("td");

        const status = document.createElement("span");
        status.className = item.available
            ? "food-status available"
            : "food-status unavailable";

        status.textContent = item.available ? "Available" : "Unavailable";
        statusCell.appendChild(status);

        const actionCell = document.createElement("td");

        actionCell.append(
            createActionButton(
                "bi-pencil",
                "Edit food item",
                "edit",
                () => editFood(item.id)
            ),
            createActionButton(
                "bi-trash",
                "Delete food item",
                "delete",
                () => deleteFood(item.id)
            ),
            createActionButton(
                item.available ? "bi-eye-slash" : "bi-eye",
                "Change availability",
                "",
                () => toggleAvailability(item.id)
            )
        );

        row.append(
            foodCell,
            categoryCell,
            priceCell,
            typeCell,
            statusCell,
            actionCell
        );

        tbody.appendChild(row);
    });
}


// RENDER MOBILE FOOD CARDS
function renderMobileCards(items) {
    mobileFoodList.innerHTML = "";

    items.forEach(item => {
        const card = document.createElement("div");
        card.className = "mobile-food-card";

        const top = document.createElement("div");
        top.className = "mobile-food-top";

        const image = createFoodImage(item);

        const details = document.createElement("div");
        details.className = "mobile-food-details";

        const name = document.createElement("h6");
        name.className = "mobile-food-name";
        name.textContent = item.name;

        const category = document.createElement("p");
        category.className = "mobile-food-category";
        category.textContent = item.category;

        details.append(name, category);
        top.append(image, details);

        const info = document.createElement("div");
        info.className = "mobile-food-info";

        const price = document.createElement("span");
        price.textContent = "₹" + Number(item.price).toFixed(2);

        const type = document.createElement("span");
        type.textContent =
            item.type === "NON_VEG" ? "Non-Veg" :
            item.type === "VEG" ? "Veg" : "Other";

        const status = document.createElement("span");
        status.className = item.available
            ? "food-status available"
            : "food-status unavailable";

        status.textContent = item.available ? "Available" : "Unavailable";

        info.append(price, type, status);

        const actions = document.createElement("div");
        actions.className = "mobile-food-actions";

        actions.append(
            createActionButton(
                "bi-pencil",
                "Edit",
                "edit",
                () => editFood(item.id)
            ),
            createActionButton(
                "bi-trash",
                "Delete",
                "delete",
                () => deleteFood(item.id)
            ),
            createActionButton(
                item.available ? "bi-eye-slash" : "bi-eye",
                "Change availability",
                "",
                () => toggleAvailability(item.id)
            )
        );

        card.append(top, info, actions);
        mobileFoodList.appendChild(card);
    });
}


// MAIN RENDER FUNCTION
function renderFoodItems() {
    const searchText = document
        .getElementById("foodSearch")
        .value.trim().toLowerCase();

    const selectedCategory =
        document.getElementById("categoryFilter").value;

    const filteredItems = foodItems.filter(item => {
        const matchesSearch =
            item.name.toLowerCase().includes(searchText);

        const matchesCategory =
            !selectedCategory || item.category === selectedCategory;

        return matchesSearch && matchesCategory;
    });

    renderDesktopTable(filteredItems);
    renderMobileCards(filteredItems);

    document.getElementById("noFoodMessage")
        .classList.toggle("d-none", filteredItems.length !== 0);

    mobileFoodList.classList.toggle(
        "d-none",
        filteredItems.length === 0
    );

    updateFoodCounts();
}


// UPDATE SUMMARY CARDS
function updateFoodCounts() {
    const available = foodItems.filter(item => item.available).length;
    const unavailable = foodItems.length - available;

    document.getElementById("totalFoodCount").innerText =
        foodItems.length;

    document.getElementById("availableFoodCount").innerText =
        available;

    document.getElementById("unavailableFoodCount").innerText =
        unavailable;
}


// EDIT FOOD
function editFood(id) {
    const item = foodItems.find(food => food.id === id);

    if (!item) return;

    document.getElementById("foodId").value = item.id;
    document.getElementById("foodName").value = item.name;
    document.getElementById("foodCategory").value = item.category;
    document.getElementById("foodPrice").value = item.price;
    document.getElementById("foodType").value = item.type;
    document.getElementById("foodDescription").value = item.description;
    document.getElementById("foodAvailable").checked = item.available;

    selectedImage = item.image;

    if (item.image) {
        foodImagePreview.src = item.image;
        foodImagePreview.classList.remove("d-none");
    } else {
        foodImagePreview.src = "";
        foodImagePreview.classList.add("d-none");
    }

    foodImageInput.value = "";

    document.getElementById("menuModalTitle").innerText =
        "Edit Food Item";

    menuModal.show();
}


// DELETE FOOD
function deleteFood(id) {
    const confirmed = confirm(
        "Are you sure you want to delete this food item?"
    );

    if (!confirmed) return;

    foodItems = foodItems.filter(item => item.id !== id);

    renderFoodItems();
}


// TOGGLE AVAILABILITY
function toggleAvailability(id) {
    const item = foodItems.find(food => food.id === id);

    if (!item) return;

    item.available = !item.available;

    renderFoodItems();
}


// ADD / UPDATE FOOD
foodForm.addEventListener("submit", function (event) {
    event.preventDefault();

    const id = document.getElementById("foodId").value;
    const name = document.getElementById("foodName").value.trim();
    const category = document.getElementById("foodCategory").value;
    const price = Number(document.getElementById("foodPrice").value);
    const type = document.getElementById("foodType").value;
    const description = document.getElementById("foodDescription").value.trim();
    const available = document.getElementById("foodAvailable").checked;

    if (
        !name ||
        !category ||
        !type ||
        !Number.isFinite(price) ||
        price <= 0
    ) {
        alert("Please enter valid food details and price.");
        return;
    }

    if (id) {
        const item = foodItems.find(food => food.id === Number(id));

        if (item) {
            item.name = name;
            item.category = category;
            item.price = price;
            item.type = type;
            item.description = description;
            item.available = available;

            if (selectedImage) {
                item.image = selectedImage;
            }
        }
    } else {
        foodItems.push({
            id: nextFoodId++,
            name,
            category,
            price,
            type,
            description,
            image: selectedImage,
            available
        });
    }

    renderFoodItems();
    menuModal.hide();
});


// SEARCH AND CATEGORY FILTER
document.getElementById("foodSearch")
    .addEventListener("input", renderFoodItems);

document.getElementById("categoryFilter")
    .addEventListener("change", renderFoodItems);


// INITIAL DISPLAY
renderFoodItems();
