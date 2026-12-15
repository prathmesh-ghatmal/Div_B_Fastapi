// // function demo(){
// //     const num1 = Number(document.getElementById("num1").value)
// //     const num2 = Number(document.getElementById("num2").value)
// //     console.log(num1)
// //     console.log(num2)
// //     const result = num1+num2
// //     console.log(result)
// // }
// function add(){
//     const num1 = Number(document.getElementById("num1").value)
//     const num2 = Number(document.getElementById("num2").value)
//     const result = num1 + num2
//     console.log(result)
// }
// function sub(){
//     const num1 = Number(document.getElementById("num1").value)
//     const num2 = Number(document.getElementById("num2").value)
//     const result = num1 - num2
//     console.log(result)
// }
// function mul(){
//     const num1 = Number(document.getElementById("num1").value)
//     const num2 = Number(document.getElementById("num2").value)
//     const result = num1 * num2
//     console.log(result)
// }
// function divide(){
//     const num1 = Number(document.getElementById("num1").value)
//     const num2 = Number(document.getElementById("num2").value)
//     const result = num1 / num2
//     console.log(result)
// }

async function addnumber() {
    const num1 = Number(document.getElementById("num1").value)
    const num2 = Number(document.getElementById("num2").value)

    const response = await fetch("http://127.0.0.1:8000/addition",{
        method: "POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            a:num1,
            b:num2
        }),
    });
    const data = await response.json();

    document.getElementById("result").innerText = data.message ?? data.error;
}

async function subnumber() {
    const num1 = Number(document.getElementById("num1").value)
    const num2 = Number(document.getElementById("num2").value)

    const response = await fetch("http://127.0.0.1:8000/substract",{
        method: "POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            a:num1,
            b:num2
        }),
    });
    const data = await response.json();

    document.getElementById("result").innerText = data.message ?? data.error;
}

async function mulnumber() {
    const num1 = Number(document.getElementById("num1").value)
    const num2 = Number(document.getElementById("num2").value)

    const response = await fetch("http://127.0.0.1:8000/multiplication",{
        method: "POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            a:num1,
            b:num2
        }),
    });
    const data = await response.json();

    document.getElementById("result").innerText = data.message ?? data.error;
}

async function divnumber() {
    const num1 = Number(document.getElementById("num1").value)
    const num2 = Number(document.getElementById("num2").value)

    const response = await fetch("http://127.0.0.1:8000/division",{
        method: "POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            a:num1,
            b:num2
        }),
    });
    const data = await response.json();

    document.getElementById("result").innerText = data.message ?? data.error;
}