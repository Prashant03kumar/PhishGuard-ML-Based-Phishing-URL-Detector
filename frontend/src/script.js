document.addEventListener("DOMContentLoaded", () => {
  const API_URL = "http://127.0.0.1:8000/predict";

  const analyzeBtn = document.getElementById("analyzeBtn");
  const urlInput = document.getElementById("urlInput");
  const resultBox = document.getElementById("result");

  analyzeBtn.addEventListener("click", async () => {
    const url = urlInput.value.trim();

    if (!url) {
      resultBox.innerHTML = `<p class="text-red-500">Please enter a URL.</p>`;
      return;
    }

    // Loading spinner
    resultBox.innerHTML = `
      <div class="flex justify-center">
        <div class="animate-spin rounded-full h-10 w-10 border-b-2 border-blue-600"></div>
      </div>
      <p class="text-gray-600 text-center mt-2">Analyzing...</p>
    `;

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url }),
      });

      if (!response.ok) throw new Error("Server Error");

      const data = await response.json();

      resultBox.innerHTML = `
        <div class="mt-4 p-4 text-center rounded-lg ${
          data.is_phishing
            ? "bg-red-100 text-red-600"
            : "bg-green-100 text-green-600"
        }">
          <p class="text-xl font-semibold">
            ${data.is_phishing ? "⚠️ Phishing Website" : "✔ Safe Website"}
          </p>
          <p class="text-gray-700 mt-2">Risk Score: <strong>${
            data.risk_score
          }</strong></p>
        </div>
      `;
    } catch (error) {
      resultBox.innerHTML = `
        <p class="mt-4 p-4 bg-red-100 text-red-600 rounded-lg text-center">
          Error connecting to server.
        </p>
      `;
    }
  });
});
