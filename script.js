const affirmations = [
  "You are stronger than you think.",
  "Small steps still move you forward.",
  "You deserve peace and progress.",
  "Your effort today matters.",
  "Breathe. You are doing your best."
];

document.getElementById("affirmation").innerText =
  affirmations[Math.floor(Math.random() * affirmations.length)];

function generateText(mood) {
  const output = document.getElementById("output");

  // Show loading text
  output.innerText = "Thinking... ✨";

  fetch("http://127.0.0.1:5000/generate", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ mood: mood })
  })
    .then(response => response.json())
    .then(data => {
      console.log("Backend response:", data);

      if (data && data.quote) {
        output.innerText = data.quote;
      } else {
        output.innerText = "No quote received 😕";
      }
    })
    .catch(error => {
      console.error("Error:", error);
      output.innerText = "Backend not running ❌";
    });
}