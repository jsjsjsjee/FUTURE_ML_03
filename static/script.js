function send() {
    const q = document.getElementById("q").value;
  
    fetch("/ask", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({question: q})
    })
    .then(res => res.json())
    .then(data => {
      document.getElementById("chat").innerHTML +=
        `<p><b>You:</b> ${q}</p><p><b>AI:</b> ${data.answer}</p>`;
    });
  }
  