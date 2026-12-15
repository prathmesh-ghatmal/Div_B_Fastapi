const API = "http://127.0.0.1:8000";

async function calc(op) {
  const a = Number(document.getElementById("a").value);
  const b = Number(document.getElementById("b").value);
  const out = document.getElementById("result");

  try {
    const res = await fetch(`${API}/${op}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ a: a, b: b }),
    });
    const data = await res.json();
    out.innerText = res.ok ? "Result: " + data.result : "Error: " + JSON.stringify(data.detail);
  } catch (e) {
    out.innerText = "Cannot reach API";
  }
}