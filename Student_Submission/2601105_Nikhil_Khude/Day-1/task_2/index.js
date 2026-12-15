async function calculate(operation) {

    let a = document.getElementById("num1").value;
    let b = document.getElementById("num2").value;

    if (a === "" || b === "") {
        alert("Please enter both numbers");
        return;
    }

    let url = `http://127.0.0.1:8001/${operation}`;

    try {
        let response = await fetch(url, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                a: parseInt(a),
                b: parseInt(b)
            })
        });

        let data = await response.json();

        if (data.error) {
            document.getElementById("result").innerHTML = data.error;
        } else {
            document.getElementById("result").innerHTML =
                "Result: " + data.result;
        }

    } catch (error) {
        document.getElementById("result").innerHTML =
            "Unable to connect to server";
    }
}