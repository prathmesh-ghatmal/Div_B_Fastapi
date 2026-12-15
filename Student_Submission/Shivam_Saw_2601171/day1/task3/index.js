


const globurl = "http://127.0.0.1:8000/"
async function addition(){
    const in1 = Number(document.getElementById("in1").value)
    const in2 = Number(document.getElementById("in2").value)

    url = "http://127.0.0.1:8000/addition"

    const response = await fetch(url ,{
        method:"POST",
        headers:{
            "content-type":"application/json"
        },
        body:JSON.stringify({
            a:in1,
            b:in2,
        }),
    })

    const data = await response.json()
    document.getElementById("result").innerText = data.addition ?? data.error;
    // data = resposevarible and data.addition mera responase variable hain jo return kar raha hain backend funtion se 
    
    console.log(data)

}


async function substraction(){
    const in1 = Number(document.getElementById("in1").value)
    const in2 =Number( document.getElementById("in2").value)

    const url = globurl+"substraction"

    const response = await fetch(url,{
        method:"POST",
        headers:{
            "content-type" : "application/json"
        },
        body:JSON.stringify({
            a:in1, // bacendVAriable : frontEndVariable
            b:in2  // bacendVAriable : frontEndVariable
        })

    })

    const data = await response.json()

    document.getElementById("result").innerText = data.substraction

    console.log(data.substraction)

    console.log("substraction " , in1 - in2)
}

 async function multiplication(){
    const in1 = Number(document.getElementById("in1").value)
    const in2  = Number(document.getElementById("in2").value)

    //  first make respose with await fetch 

    const url = globurl+"multiplication"
    const response = await fetch(url , {
        method:"POST" ,
        headers:{
            "content-type" : "application/json"
        },
        body:JSON.stringify({
            a:in1,
            b:in2
        })
    })

    const responseData = await response.json()


    document.getElementById("result").innerText = responseData.multiplication;

    console.log(responseData.multiplication)



    console.log("Multipliacation : " , in1 * in2)
}

async function  division(){
    const in1 = Number(document.getElementById("in1").value)
    const in2 = Number(document.getElementById("in2").value)

    const url = globurl+"division"



    const response =  await fetch(url,{
        method:"POST",
        headers:{
            "content-type" : "application/json"
        },
        body:JSON.stringify({
            a:in1,
            b:in2
        })
    })

    const data = await response.json()

    document.getElementById("result").innerText = data.division

    console.log(data.division)






    console.log("division " , in1 / in2)

}