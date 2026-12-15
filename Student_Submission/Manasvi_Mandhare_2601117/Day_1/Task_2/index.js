
async function calculate(op) {
    const num1 = Number(document.getElementById("num1").value);
    console.log(num1);

    const num2 = Number(document.getElementById("num2").value);
    console.log(num2);

    const response = await fetch(`http://127.0.0.1:8000/${op}`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            a: num1,
            b: num2
        })
    });

    if (!response.ok) {
        document.getElementById("result").innerHTML = `Error (${response.status})`;
        return;
    }

    const data = await response.json();
console.log(data);

document.getElementById("result").innerHTML =
    data.Addition ?? data.Subtraction ?? data.Multiplication ?? data.Division ?? data.error;
}
