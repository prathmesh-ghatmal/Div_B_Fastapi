async function calculate(operation) {

    let a = document.getElementById("a").value;
    let b = document.getElementById("b").value;

    if (a === "" || b === "") {
        document.getElementById("result").innerText =
            "Please enter both numbers";
        return;
    }

    if (operation === "divide" && Number(b) === 0) {
        document.getElementById("result").innerText =
            "Division by zero is not allowed";
        return;
    }

    try {
        let response = await fetch(
            `http://127.0.0.1:8000/${operation}?a=${a}&b=${b}`,
            {
                method: "POST"
            }
        );

        let data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Calculation failed");
        }

        document.getElementById("result").innerText =
            "Result: " + data.result;

    } catch (error) {
        document.getElementById("result").innerText =
            "Error: " + error.message;
    }
}