
// DELETE CONFIRMATION

function confirmDelete() {

    let result = confirm(
        "Are you sure you want to delete this expense?"
    );

    return result;
}


// AMOUNT VALIDATION

function validateAmount(input) {

    if (input.value <= 0) {

        alert("Please enter an amount greater than zero.");

        input.value = "";

        return false;
    }

    return true;
}
