async function addition(){
    const a=Number(document.getElementById("n1").value);
    const b=Number(document.getElementById("n2").value);
    // console.log(n1);
    // console.log(n2);
    // console.log(n2+n1);
    const res = await fetch("http://localhost:8000/add", {
        method: "POST",
        headers : {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ a,b})
    })
    const data = await res.json();
    console.log("sds", data)
    document.getElementById("result").innerText="result : "+data.result??"no result for API"


}

async function subtraction() {
    const a=Number(document.getElementById('n1').value)
    const b=Number(document.getElementById('n2').value)

    const res=await fetch("http://localhost:8000/sub",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({a,b})
    })
    const data=await res.json();
    console.log("sds",data)
    document.getElementById('result').innerText="result : "+data.result??"no resulr for Api.."
    
    
}

async function div() {
    const a=Number(document.getElementById('n1').value)
    const b=Number(document.getElementById('n2').value)

    const res=await fetch("http://localhost:8000/div",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({a,b})
    })
    const data=await res.json();
    console.log("sds",data)
    document.getElementById('result').innerText="result : "+data.result??"no resulr for Api.."
    
    
}
async function mult() {
    const a=Number(document.getElementById('n1').value)
    const b=Number(document.getElementById('n2').value)

    const res=await fetch("http://localhost:8000/mul",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({a,b})
    })
    const data=await res.json();
    console.log("sds",data)
    document.getElementById('result').innerText="result : "+data.result??"no resulr for Api.."
    
    
}