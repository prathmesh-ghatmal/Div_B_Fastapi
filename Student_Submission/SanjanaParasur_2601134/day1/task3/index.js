async function calculate(operation) {

    // Get values from HTML input fields
    let a = Number(document.getElementById("num1").value);
    let b = Number(document.getElementById("num2").value);

    // Check empty inputs
    if (
        document.getElementById("num1").value === "" ||
        document.getElementById("num2").value === ""
    ) {
        document.getElementById("message").innerText =
            "Please enter both numbers!";
        return;
    }

    try {

        // Send request to FastAPI
        let response = await fetch(
            `http://127.0.0.1:8000/${operation}`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    a: a,
                    b: b
                })
            }
        );

        let data = await response.json();

        // Check API response
        if (!response.ok) {
            throw new Error(data.detail);
        }

        // Display result
        document.getElementById("result").innerText =
            "Result: " + data.result;

        document.getElementById("message").innerText =
            "Operation: " + operation;

    }
    catch (error) {

        document.getElementById("message").innerText =
            "Error: " + error.message;

    }
}