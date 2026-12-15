function add() {
  const a = Number(document.getElementById("input-a").value);
  const b = Number(document.getElementById("input-b").value);

  console.log("addition : ", a + b);
}
function multiply() {
  const a = Number(document.getElementById("input-a").value);
  const b = Number(document.getElementById("input-b").value);

  console.log("multiplication : ", a * b);
}
function divide() {
  const a = Number(document.getElementById("input-a").value);
  const b = Number(document.getElementById("input-b").value);
  if (b == 0) {
    console.log("cannot divide by zero");
    return;
  }
  console.log("division : ", a / b);
}
function subtract() {
  const a = Number(document.getElementById("input-a").value);
  const b = Number(document.getElementById("input-b").value);

  console.log("subtraction : ", a - b);
}
