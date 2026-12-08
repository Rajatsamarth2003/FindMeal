
// DEMO PAYMENT RECORDS
// Real payment records will come from Django backend later.

const payments = [

    {
        id: "FB-PAY-1001",
        date: "2026-11-01",
        purpose: "Restaurant Registration",
        amount: 999,
        method: "UPI",
        status: "SUCCESS",
        gatewayId: "pay_demo1001"
    },

    {
        id: "FB-PAY-1002",
        date: "2026-11-03",
        purpose: "Restaurant Registration",
        amount: 999,
        method: "Card",
        status: "PENDING",
        gatewayId: "pay_demo1002"
    },

    {
        id: "FB-PAY-1003",
        date: "2026-11-04",
        purpose: "Restaurant Registration",
        amount: 999,
        method: "UPI",
        status: "FAILED",
        gatewayId: "pay_demo1003"
    },

    {
        id: "FB-PAY-1004",
        date: "2026-11-06",
        purpose: "Restaurant Registration",
        amount: 999,
        method: "Net Banking",
        status: "SUCCESS",
        gatewayId: "pay_demo1004"
    }

];

const tableBody = document.getElementById("paymentTableBody");

const searchInput = document.getElementById("paymentSearch");

const statusFilter = document.getElementById("paymentStatusFilter");

const noPaymentsMessage = document.getElementById("noPaymentsMessage");


// FORMAT DATE
function formatPaymentDate(date) {

    return new Date(date + "T00:00:00").toLocaleDateString(
        "en-IN",
        {
            day: "2-digit",
            month: "short",
            year: "numeric"
        }
    );

}


// FORMAT CURRENCY
function formatAmount(amount) {

    return new Intl.NumberFormat("en-IN", {
        style: "currency",
        currency: "INR",
        maximumFractionDigits: 2
    }).format(amount);

}


// UPDATE SUMMARY CARDS
function updatePaymentSummary() {

    document.getElementById("totalPayments").textContent =
        payments.length;

    document.getElementById("successfulPayments").textContent =
        payments.filter(p => p.status === "SUCCESS").length;

    document.getElementById("pendingPayments").textContent =
        payments.filter(p => p.status === "PENDING").length;

    document.getElementById("failedPayments").textContent =
        payments.filter(p => p.status === "FAILED").length;

}


// DISPLAY PAYMENTS
function renderPayments() {

    const searchValue = searchInput.value.toLowerCase().trim();

    const selectedStatus = statusFilter.value;

    const filteredPayments = payments.filter(payment => {

        const matchesSearch =
            payment.id.toLowerCase().includes(searchValue) ||
            payment.purpose.toLowerCase().includes(searchValue) ||
            payment.method.toLowerCase().includes(searchValue);

        const matchesStatus =
            selectedStatus === "ALL" ||
            payment.status === selectedStatus;

        return matchesSearch && matchesStatus;

    });

    tableBody.innerHTML = "";

    filteredPayments.forEach(payment => {

        const row = document.createElement("tr");

        row.innerHTML = `
            <td>
                <span class="transaction-id">
                    ${payment.id}
                </span>
            </td>

            <td>${formatPaymentDate(payment.date)}</td>

            <td>${payment.purpose}</td>

            <td class="fw-semibold">
                ${formatAmount(payment.amount)}
            </td>

            <td>${payment.method}</td>

            <td>
                <span class="payment-status ${payment.status}">
                    ${payment.status}
                </span>
            </td>

            <td>
                <button class="payment-details-btn"
                        type="button"
                        data-payment-id="${payment.id}">
                    <i class="bi bi-eye"></i>
                </button>
            </td>
        `;

        tableBody.appendChild(row);

    });

    noPaymentsMessage.classList.toggle(
        "d-none",
        filteredPayments.length !== 0
    );

}


// VIEW PAYMENT DETAILS
function viewPaymentDetails(paymentId) {

    const payment = payments.find(p => p.id === paymentId);

    if (!payment) return;

    const detailsBody = document.getElementById("paymentDetailsBody");

    detailsBody.innerHTML = `
        <div class="text-center mb-3">
            <i class="bi bi-receipt text-warning"
               style="font-size: 40px;"></i>
            <h5 class="mt-2">Transaction Details</h5>
        </div>

        <div class="payment-detail-row">
            <span>Transaction ID</span>
            <strong>${payment.id}</strong>
        </div>

        <div class="payment-detail-row">
            <span>Payment Date</span>
            <strong>${formatPaymentDate(payment.date)}</strong>
        </div>

        <div class="payment-detail-row">
            <span>Payment For</span>
            <strong>${payment.purpose}</strong>
        </div>

        <div class="payment-detail-row">
            <span>Amount</span>
            <strong>${formatAmount(payment.amount)}</strong>
        </div>

        <div class="payment-detail-row">
            <span>Payment Method</span>
            <strong>${payment.method}</strong>
        </div>

        <div class="payment-detail-row">
            <span>Gateway Payment ID</span>
            <strong>${payment.gatewayId}</strong>
        </div>

        <div class="payment-detail-row">
            <span>Status</span>
            <strong class="payment-status ${payment.status}">
                ${payment.status}
            </strong>
        </div>
    `;

    const modalElement = document.getElementById(
        "paymentDetailsModal"
    );

    const modal = bootstrap.Modal.getOrCreateInstance(modalElement);

    modal.show();

}


// SEARCH AND FILTER EVENTS
searchInput.addEventListener("input", renderPayments);

statusFilter.addEventListener("change", renderPayments);


// PAYMENT DETAILS BUTTON EVENT
tableBody.addEventListener("click", function(event) {

    const button = event.target.closest("[data-payment-id]");

    if (!button) return;

    viewPaymentDetails(button.dataset.paymentId);

});


// INITIALIZE PAGE
updatePaymentSummary();

renderPayments();
