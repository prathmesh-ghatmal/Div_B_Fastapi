// function demo(){
//         const n1=Number(document.getElementById("n1").value)
//         console.log(n1)
//         const n2 = Number(document.getElementById("n2").value)
//         console.log(n2)
// }

async function addNumber(){
        const n1 = Number(document.getElementById("n1").value);
        const n2 = Number(document.getElementById("n2").value);

        const response=await fetch("http://127.0.0.1:8000/add",{
                method:"Post",
                headers:{
                        "Content-Type":"application/json",
                        
                },
                body:JSON.stringify({
                        a:n1,
                        b:n2,
                }),

        });

        const data=await response.json();

        document.getElementById("result").innerText="result="+data.result ?? data.console.error;
}

async function subNumber() {
        const n1 = Number(document.getElementById("n1").value);
        const n2 = Number(document.getElementById("n2").value);

        const response = await fetch("http://127.0.0.1:8000/sub", {
                method: "Post",
                headers: {
                        "Content-Type": "application/json",

                },
                body: JSON.stringify({
                        a: n1,
                        b: n2,
                }),

        });

        const data = await response.json();

        document.getElementById("result").innerText = "result="+data.result ?? data.console.error;
}

async function mulNumber() {
        const n1 = Number(document.getElementById("n1").value);
        const n2 = Number(document.getElementById("n2").value);

        const response = await fetch("http://127.0.0.1:8000/mul", {
                method: "Post",
                headers: {
                        "Content-Type": "application/json",

                },
                body: JSON.stringify({
                        a: n1,
                        b: n2,
                }),

        });

        const data = await response.json();

        document.getElementById("result").innerText = "result="+data.result ?? data.console.error;
}

async function divNumber() {
        const n1 = Number(document.getElementById("n1").value);
        const n2 = Number(document.getElementById("n2").value);

        const response = await fetch("http://127.0.0.1:8000/div", {
                method: "Post",
                headers: {
                        "Content-Type": "application/json",

                },
                body: JSON.stringify({
                        a: n1,
                        b: n2,
                }),

        });

        const data = await response.json();

        document.getElementById("result").innerText = "result="+data.result ?? data.console.error;
}