
let categories = [
    { id: 1, name: "Breakfast", description: "Morning food items" },
    { id: 2, name: "Lunch", description: "Lunch meals" },
    { id: 3, name: "Dinner", description: "Dinner meals" },
    { id: 4, name: "Fast Food", description: "Quick food items" },
    { id: 5, name: "Pizza", description: "Different types of pizza" },
    { id: 6, name: "Beverages", description: "Drinks and beverages" }
];

let nextId = 7;

const categoryModal = new bootstrap.Modal(
    document.getElementById("categoryModal")
);

function renderCategories() {

    const tbody = document.getElementById("categoryTableBody");
    const emptyMessage = document.getElementById("emptyMessage");

    tbody.innerHTML = "";

    document.getElementById("categoryCount").innerText =
        categories.length;

    emptyMessage.classList.toggle("d-none", categories.length !== 0);

    categories.forEach(category => {

        const row = document.createElement("tr");

        const nameCell = document.createElement("td");
        nameCell.textContent = category.name;

        const descriptionCell = document.createElement("td");
        descriptionCell.textContent = category.description || "-";

        const statusCell = document.createElement("td");
        const statusBadge = document.createElement("span");
        statusBadge.className = "category-status";
        statusBadge.textContent = "Active";
        statusCell.appendChild(statusBadge);

        const actionCell = document.createElement("td");

        const editButton = document.createElement("button");
        editButton.className = "category-action edit";
        editButton.innerHTML = '<i class="bi bi-pencil"></i>';
        editButton.title = "Edit category";
        editButton.addEventListener("click", () => editCategory(category.id));

        const deleteButton = document.createElement("button");
        deleteButton.className = "category-action delete";
        deleteButton.innerHTML = '<i class="bi bi-trash"></i>';
        deleteButton.title = "Delete category";
        deleteButton.addEventListener("click", () => deleteCategory(category.id));

        actionCell.append(editButton, deleteButton);

        row.append(nameCell, descriptionCell, statusCell, actionCell);
        tbody.appendChild(row);
    });
}

function prepareAddCategory() {
    document.getElementById("categoryForm").reset();
    document.getElementById("categoryId").value = "";
    document.getElementById("modalTitle").innerText = "Add Category";
}

function editCategory(id) {

    const category = categories.find(item => item.id === id);

    if (!category) return;

    document.getElementById("categoryId").value = category.id;
    document.getElementById("categoryName").value = category.name;
    document.getElementById("categoryDescription").value =
        category.description;

    document.getElementById("modalTitle").innerText = "Edit Category";

    categoryModal.show();
}

function deleteCategory(id) {

    const confirmed = confirm("Are you sure you want to delete this category?");

    if (!confirmed) return;

    categories = categories.filter(item => item.id !== id);

    renderCategories();
}

document.getElementById("categoryForm").addEventListener("submit", function(event) {

    event.preventDefault();

    const id = document.getElementById("categoryId").value;
    const name = document.getElementById("categoryName").value.trim();
    const description = document.getElementById("categoryDescription").value.trim();

    if (!name) return;

    const duplicate = categories.some(item =>
        item.name.toLowerCase() === name.toLowerCase() &&
        String(item.id) !== id
    );

    if (duplicate) {
        alert("This category already exists.");
        return;
    }

    if (id) {

        const category = categories.find(item => item.id === Number(id));

        if (category) {
            category.name = name;
            category.description = description;
        }

    } else {

        categories.push({
            id: nextId++,
            name: name,
            description: description
        });

    }

    renderCategories();
    categoryModal.hide();
});

renderCategories();
