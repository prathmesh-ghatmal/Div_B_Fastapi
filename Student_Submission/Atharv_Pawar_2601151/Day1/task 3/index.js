async function calculate(operation) {
    let n1 = document.getElementById("n1").value;
    let n2 = document.getElementById("n2").value;

    let endpoint = "";

    if (operation == "add") endpoint = "add";
    if (operation == "subtract") endpoint = "sub";
    if (operation == "multiply") endpoint = "mul";
    if (operation == "divide") endpoint = "div";

    let response = await fetch(`http://localhost:8000/${endpoint}`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            a: Number(n1),
            b: Number(n2)
        })
    });
    let data = await response.json();

    document.getElementById("result").innerText =
        "Result: " + Object.values(data)[0];
}