async function add() {
    const a = Number(document.getElementById("num1").value);
    const b = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/add", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            a: a,
            b: b,
        }),
    });

    const data = await response.json();

    document.getElementById("result").innerHTML = data.result ?? data.error;
}

async function sub() {
    const a = Number(document.getElementById("num1").value);
    const b = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/sub", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            a: a,
            b: b,
        }),
    });

    const data = await response.json();

    document.getElementById("result").innerHTML = data.result ?? data.error;
}

async function mul() {
    const a = Number(document.getElementById("num1").value);
    const b = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/mul", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            a: a,
            b: b,
        }),
    });

    const data = await response.json();

    document.getElementById("result").innerHTML = data.result ?? data.error;
}

async function div() {
    const a = Number(document.getElementById("num1").value);
    const b = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/div", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            a: a,
            b: b,
        }),
    });

    const data = await response.json();

    document.getElementById("result").innerHTML = data.result ?? data.error;
}