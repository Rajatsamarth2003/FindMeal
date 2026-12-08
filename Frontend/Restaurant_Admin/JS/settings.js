
// =====================================
// FOOD BUDGET - SETTINGS PAGE
// =====================================

const messageBox = document.getElementById("settingsMessage");

// Show message on screen
function showMessage(message) {
    messageBox.textContent = message;
    messageBox.classList.add("show");

    window.scrollTo({
        top: document.body.scrollHeight,
        behavior: "smooth"
    });
}

// 1. Save Account Information
const accountForm = document.getElementById("accountForm");

accountForm.addEventListener("submit", function (event) {
    event.preventDefault();

    const name = document.getElementById("ownerName").value.trim();
    const email = document.getElementById("ownerEmail").value.trim();
    const phone = document.getElementById("ownerPhone").value.trim();

    if (!name || !email || !phone) {
        showMessage("Please fill in all required fields.");
        return;
    }

    showMessage("Account information saved successfully! (Demo only)");
});

// 2. Change Password
const passwordForm = document.getElementById("passwordForm");

passwordForm.addEventListener("submit", function (event) {
    event.preventDefault();

    const currentPassword =
        document.getElementById("currentPassword").value;

    const newPassword =
        document.getElementById("newPassword").value;

    const confirmPassword =
        document.getElementById("confirmPassword").value;

    if (!currentPassword || !newPassword || !confirmPassword) {
        showMessage("Please fill in all password fields.");
        return;
    }

    if (newPassword.length < 8) {
        showMessage("New password must contain at least 8 characters.");
        return;
    }

    if (newPassword !== confirmPassword) {
        showMessage("New password and confirm password do not match.");
        return;
    }

    if (currentPassword === newPassword) {
        showMessage("New password must be different from current password.");
        return;
    }

    passwordForm.reset();

    showMessage("Password validation successful! Backend integration is pending.");
});

// 3. Save Notification Preferences
const saveNotifications =
    document.getElementById("saveNotifications");

saveNotifications.addEventListener("click", function () {

    const emailEnabled =
        document.getElementById("emailNotifications").checked;

    const dashboardEnabled =
        document.getElementById("dashboardNotifications").checked;

    console.log("Email Notifications:", emailEnabled);
    console.log("Dashboard Notifications:", dashboardEnabled);

    showMessage("Notification preferences saved! (Demo only)");
});

// 4. Logout
const logoutButton = document.getElementById("logoutButton");

logoutButton.addEventListener("click", function () {

    const confirmLogout = confirm("Are you sure you want to logout?");

    if (confirmLogout) {
        window.location.href = "index.html";
    }
});
