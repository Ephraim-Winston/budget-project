const form = document.querySelector(".form-column");
const deleteAllButton = document.getElementById("delete-all-button");
/* REMEMBER I AM NOW IN JAVASCRIPT 
    this means I delimit every statement with ";"
    this means the var and functions names that are more than one word are camelCase
*/

deleteAllButton.addEventListener("click", async () => {
    if(!confirm("Delete all transactions?")){
        return;
    }

    try{
        const response = await fetch("http://127.0.0.1:8000/transactions", {
            method: "DELETE"
        });
        
        if (!response.ok){
            throw new Error("The Backend could not delete the transactions.");
        }
        const result = await response.json();

        alert(result.message);
    } catch (error){
        alert(`Could not delete transactions: ${error.message}`);
    }
});


form.addEventListener("submit", async (event)=>{
    event.preventDefault();


    const dateText = document.getElementById("date-input").value.trim();
    const description = document.getElementById("description-input").value.trim();
    const amount = Number(document.getElementById("amount-input").value);

    //check that the date is written as MM/DD/YYYY 
    //Regex
    const dateParts = dateText.match(/^(\d{2})\/(\d{2})\/(\d{4})$/); //dateParts is the value of the date-input validated for formatting.
    //.match returns an array research this later

    if(!dateParts){
        alert("Enter the date as MM/DD/YYYY.");
        return;
    }
    const [, month, day, year] = dateParts; //Array destructuring the extra comma at the start skips the index0  so we start on index 1
    const dateToCheck = new Date(Number(year), Number(month) - 1, Number(day));


    //Reject impossible dates 
    // || is simply the logical OR operator. so in my if statements it's "if this or this or this etc."
    if (
        dateToCheck.getFullYear()!== Number(year) ||
        dateToCheck.getMonth()!== Number(month) - 1 ||
        dateToCheck.getDate()!== Number(day) 
    ){
        alert("Enter a real calendar date.");
        return;
    }

    if (!description){
        alert("Enter a description.");
        return;
    }

    if (
        document.getElementById("amount-input").value === "" ||
        !Number.isFinite(amount) 
    ){
        alert("Enter a valid amount.");
        return;
    }
    // Convert MM/DD/YYYY to YYYY-MM-DD before sending it to the backend.
    const date = `${year}-${month}-${day}`;

    try{
        const response = await fetch("http://127.0.0.1:8000/transactions", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                date: date,
                description: description,
                amount: amount
            })
        });
        if (!response.ok){
            throw new Error("The backend could not add the transaction.");
        }

        const result = await response.json();

        alert(result.message);
        form.reset();
    } catch (error){
        alert(`Could not add transaction: ${error.message}`);
    }


});