let account = JSON.parse(localStorage.getItem("account"));

const createSection = document.getElementById("createSection");
const accountSection = document.getElementById("accountSection");

const nameInput = document.getElementById("name");
const accInput = document.getElementById("accNo");
const balanceSpan = document.getElementById("balance");
const amountInput = document.getElementById("amount");

const displayName = document.getElementById("displayName");
const displayAcc = document.getElementById("displayAcc");

// Load existing account
if (account) {
    showAccount();
}

function createAccount() {
    const name = nameInput.value.trim();
    const accNo = accInput.value.trim();

    if (name === "" || accNo === "") {
        alert("Please fill all details");
        return;
    }

    account = {
        name: name,
        accNo: accNo,
        balance: 0
    };

    localStorage.setItem("account", JSON.stringify(account));
    showAccount();
}

function showAccount() {
    createSection.classList.add("hidden");
    accountSection.classList.remove("hidden");

    displayName.textContent = account.name;
    displayAcc.textContent = account.accNo;
    balanceSpan.textContent = account.balance.toFixed(2);
}

function deposit() {
    const amount = parseFloat(amountInput.value);

    if (!amount || amount <= 0) {
        alert("Invalid amount");
        return;
    }

    account.balance += amount;
    saveAndUpdate();
}

function withdraw() {
    const amount = parseFloat(amountInput.value);

    if (!amount || amount <= 0) {
        alert("Invalid amount");
        return;
    }

    if (amount > account.balance) {
        alert("Insufficient balance");
        return;
    }

    account.balance -= amount;
    saveAndUpdate();
}

function saveAndUpdate() {
    localStorage.setItem("account", JSON.stringify(account));
    balanceSpan.textContent = account.balance.toFixed(2);
    amountInput.value = "";
}
