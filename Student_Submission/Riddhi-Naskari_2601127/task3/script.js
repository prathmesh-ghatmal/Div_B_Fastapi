
async function calculate(operation) {
    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);

    try {
        const response = await fetch(
            `http://127.0.0.1:8000/${operation}`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    num1: num1,
                    num2: num2
                })
            }
        );

        const data = await response.json();

        if (response.ok) {
            document.getElementById("result").innerText =
                data.error || data.result;

            console.log(data);
        } else {
            document.getElementById("result").innerText =
                JSON.stringify(data.detail || data);
        }

    } catch (error) {
        document.getElementById("result").innerText =
            "Server is not connected";

        console.error(error);
    }
}