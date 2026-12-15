
async function demo() {
    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/add", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            a: num1,
            b: num2
        })
    });

    const data = await response.json();
    console.log(data.result);
}


async function demo_sub() {
    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/sub", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            a: num1,
            b: num2
        })
    });

    const data = await response.json();
    console.log(data.result);
}


async function demo_div() {
    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);

    if (num2 === 0) {
        console.log("Division by zero not allowed");
        return;
    }

    const response = await fetch("http://127.0.0.1:8000/div", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            a: num1,
            b: num2
        })
    });

    const data = await response.json();
    console.log(data.result);
}


async function demo_mul() {
    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/multi", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            a: num1,
            b: num2
        })
    });

    const data = await response.json();
    console.log(data.result);
}
