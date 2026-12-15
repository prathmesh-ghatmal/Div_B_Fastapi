
async function addNumbers() {
    const a = Number(document.getElementById("num1").value);
    const b = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/add", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ a: a, b: b })
    });

    const data = await response.json();
    document.getElementById("result").innerText = data.result ?? data.error;
}


async function subNumbers() {
    const a = Number(document.getElementById("num1").value);
    const b = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/sub", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ a: a, b: b })
    });

    const data = await response.json();
    document.getElementById("result").innerText = data.result ?? data.error;
}


async function mulNumbers() {
    const a = Number(document.getElementById("num1").value);
    const b = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/mul", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ a: a, b: b })
    });

    const data = await response.json();
    document.getElementById("result").innerText = data.result ?? data.error;
}


async function divNumbers() {
    const a = Number(document.getElementById("num1").value);
    const b = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/divide", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ a: a, b: b })
    });

    const data = await response.json();
    document.getElementById("result").innerText = data.result ?? data.error;
}
