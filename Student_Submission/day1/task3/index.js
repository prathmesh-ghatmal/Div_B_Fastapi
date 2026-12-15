// function add() {
//     let num1 = Number(document.getElementById("num1").value);
//     let num2 = Number(document.getElementById("num2").value);

//     console.log(num1 + num2);
// }   

// function sub() {
//     let num1 = Number(document.getElementById("num1").value);
//     let num2 = Number(document.getElementById("num2").value);

//     console.log(num1 - num2);
// }   
// function mul() {
//     let num1 = Number(document.getElementById("num1").value);
//     let num2 = Number(document.getElementById("num2").value);

//     console.log(num1 * num2);
// }   
// function div() {
//     let num1 = Number(document.getElementById("num1").value);
//     let num2 = Number(document.getElementById("num2").value);

//     if(num2==0){
//         console.log("Cannot divide by 0")
//         return;
//     }

//     console.log(num1 / num2);
// }   


// async function addNumbers() {
//     const num1 = Number(document.getElementById("num1").value);
//     const num2 = Number(document.getElementById("num2").value);

//     const response = await fetch("http://127.0.0.1:8000/add", {
//         method: "POST",
//         headers: {
//             "Content-Type": "application/json",
//         },
//         body: JSON.stringify({
//             num1: num1,
//             num2: num2,
//         }),
//     });

//     const data = await response.json();

//     document.getElementById("result").textContent = data.result ?? "No result";
// }
async function addNumbers(){
    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/add", {
        method : "POST",
        headers : {
            "Content-Type" : "application/json",
        },
        body : JSON.stringify({
                a: num1,
                b: num2,
        }),
    });

    const data = await response.json();

    document.getElementById("result").innerText = "Result="+data.Result ?? data.error;
}

async function subNumbers(){
    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/sub", {
        method : "POST",
        headers : {
            "Content-Type" : "application/json",
        },
        body : JSON.stringify({
                a: num1,
                b: num2,
        }),
    });

    const data = await response.json();

    document.getElementById("result").innerText = "Result="+data.Result ?? data.error;
}

async function divNumbers(){
    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/div", {
        method : "POST",
        headers : {
            "Content-Type" : "application/json",
        },
        body : JSON.stringify({
                a: num1,
                b: num2,
        }),
    });

    const data = await response.json();

    document.getElementById("result").innerText = "Result="+data.Result ?? data.error;
}

async function mulNumbers(){
    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/mul", {
        method : "POST",
        headers : {
            "Content-Type" : "application/json",
        },
        body : JSON.stringify({
                a: num1,
                b: num2,
        }),
    });

    const data = await response.json();

    document.getElementById("result").innerText = "Result="+data.Result ?? data.error;
}