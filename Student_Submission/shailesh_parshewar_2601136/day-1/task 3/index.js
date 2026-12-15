async function add() {
  const a = Number(document.getElementById("input-a").value);
  const b = Number(document.getElementById("input-b").value);

  const res = await fetch("http://localhost:8000/add", {
    method: "POST",
    headers: {
        "Content-Type" : "application/json"
    },
    body: JSON.stringify({ a, b })
  }) 
  const data = await res.json()

  console.log("addition : ", a + b);
  document.getElementById("result").innerHTML = data.result ?? "no result from api"
}
async function multiply() {
  const a = Number(document.getElementById("input-a").value);
  const b = Number(document.getElementById("input-b").value);
 const res = await fetch("http://localhost:8000/multiply", {
    method: "POST",
    headers: {
        "Content-Type" : "application/json"
    },
    body: JSON.stringify({ a, b })
  }) 
  const data = await res.json()

  console.log("multiplication : ", a * b);
  document.getElementById("result").innerHTML = data.result ?? "no result from api"
}
async function divide() {
    const a = Number(document.getElementById("input-a").value);
    const b = Number(document.getElementById("input-b").value);
    if (b == 0) {
        console.log("cannot divide by zero");
        return;
    }
     const res = await fetch("http://localhost:8000/divide", {
    method: "POST",
    headers: {
        "Content-Type" : "application/json"
    },
    body: JSON.stringify({ a, b })
  }) 
  const data = await res.json()
    console.log("division : ", a / b);
    document.getElementById("result").innerHTML = data.result ?? "no result from api"
}
async function subtract() {
    const a = Number(document.getElementById("input-a").value);
    const b = Number(document.getElementById("input-b").value);
     const res = await fetch("http://localhost:8000/multiply", {
    method: "POST",
    headers: {
        "Content-Type" : "application/json"
    },
    body: JSON.stringify({ a, b })
  }) 
  const data = await res.json()
    console.log("subtraction : ", a - b);
    document.getElementById("result").innerHTML = data.result ?? "no result from api"
}
