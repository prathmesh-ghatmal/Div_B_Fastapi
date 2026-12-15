async function add(){
     const a =  Number(document.getElementById("number1").value);
     const b =  Number(document.getElementById("number2").value);
     const response = await fetch("http://localhost:8000/addition",{
        method:"POST",
        headers:{
            "Content-Type":"application/json",
        },
        body:JSON.stringify({
            a,
            b
        }),
     });
     const data = await response.json();
     document.getElementById("result").innerText = data.result ?? "No result from API"
 }

 async function subtract(){
     const a =  Number(document.getElementById("number1").value);
     const b =  Number(document.getElementById("number2").value);
     const response = await fetch("http://localhost:8000/subtraction",{
        method:"POST",
        headers:{
            "Content-Type":"application/json",
        },
        body:JSON.stringify({
            a,
            b
        }),
     });
     const data = await response.json();
     document.getElementById("result").innerText = data.result ?? "No result from API"
 }

  async function multiply(){
     const a =  Number(document.getElementById("number1").value);
     const b =  Number(document.getElementById("number2").value);
     const response = await fetch("http://localhost:8000/multiplication",{
        method:"POST",
        headers:{
            "Content-Type":"application/json",
        },
        body:JSON.stringify({
            a,
            b
        }),
     });
     const data = await response.json();
     document.getElementById("result").innerText = data.result ?? "No result from API"
 }

  async function division(){
     const a =  Number(document.getElementById("number1").value);
     const b =  Number(document.getElementById("number2").value);
     const response = await fetch("http://localhost:8000/division",{
        method:"POST",
        headers:{
            "Content-Type":"application/json",
        },
        body:JSON.stringify({
            a,
            b
        }),
     });
     const data = await response.json();
     document.getElementById("result").innerText = data.result ?? data.response ?? "No result from API"
 }