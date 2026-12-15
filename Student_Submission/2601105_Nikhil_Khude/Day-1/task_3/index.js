async function calculate(operation) {

    const a = document.getElementById("num1").value;
    const b = document.getElementById("num2").value;

    if (a === "" || b === "") {
        alert("Please enter both numbers");
        return;
    }

    try {
        const response = await fetch(
            `http://127.0.0.1:8001/${operation}?a=${a}&b=${b}`,
            {
                method: "POST"
            }
        );

        const data = await response.json();

        if (!response.ok) {
            document.getElementById("result").innerHTML =
                "Error: " + JSON.stringify(data);
            return;
        }

        document.getElementById("result").innerHTML =
            data.result !== undefined ? "Result: " + data.result : data.error;

    } catch (error) {
        document.getElementById("result").innerHTML =
            "Server connection failed!";
        console.log(error);
    }
}