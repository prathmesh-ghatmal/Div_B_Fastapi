async function calculate() {
    let a = document.getElementById("num1").value;
    let b = document.getElementById("num2").value;
    let op = document.getElementById("operation").value;

    let res = await fetch(`/calculate?a=${a}&b=${b}&op=${op}`, {
        method: "POST"
    });

    let data = await res.json();
    document.getElementById("result").innerText =
        "Result: " + (data.result ?? "Enter valid numbers");
}