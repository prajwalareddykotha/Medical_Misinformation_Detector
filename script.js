// Select DOM elements
const form = document.getElementById("predictForm");
const claimInput = document.getElementById("claimInput");
const resultSection = document.getElementById("resultSection");
const predictionText = document.getElementById("predictionText");
const confidenceText = document.getElementById("confidenceText");
const recommendationBox = document.getElementById("recommendationBox");
const sourcesSection = document.getElementById("sourcesSection");
const primarySource = document.getElementById("primarySource");
const supportingSources = document.getElementById("supportingSources");
const ctx = document.getElementById("confidenceChart");

let chartInstance = null;

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const claim = claimInput.value.trim();
  if (!claim) {
    alert("Please enter a medical statement!");
    return;
  }

  // Reset UI before analysis
  predictionText.textContent = "⏳ Analyzing...";
  resultSection.style.display = "block";
  confidenceText.textContent = "";
  recommendationBox.textContent = "";
  sourcesSection.style.display = "none";

  try {
    const response = await fetch("/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ claim }),
    });
    const data = await response.json();

    if (data.error) {
      predictionText.textContent = `⚠️ Error: ${data.error}`;
      return;
    }

    // 🟥 Show prediction with color (red for misinformation)
    if (data.prediction === "Misinformation") {
      predictionText.innerHTML = `🚫 The given statement is <strong style="color: #e74c3c;">${data.prediction}</strong>`;
    } else {
      predictionText.innerHTML = `✅ The given statement is <strong style="color: #009688;">${data.prediction}</strong>`;
    }

    // 🧮 Confidence
    confidenceText.innerHTML = `Confidence: <span>${(data.confidence * 100).toFixed(2)}%</span>`;

    // 💡 Recommendation
    recommendationBox.textContent = data.recommendation;

    // 📊 Render confidence chart
    renderConfidenceChart(data.confidence * 100, data.prediction);

    // 📚 Sources & References
    if (data.sources) {
      sourcesSection.style.display = "block";
      primarySource.href = data.sources.primary;
      primarySource.textContent = data.sources.primary;

      supportingSources.innerHTML = "";
      data.sources.supporting.forEach((src) => {
        const li = document.createElement("li");
        const a = document.createElement("a");
        a.href = src;
        a.target = "_blank";
        a.textContent = src;
        li.appendChild(a);
        supportingSources.appendChild(li);
      });
    }

  } catch (error) {
    predictionText.textContent = `❌ Failed to analyze: ${error}`;
  }
});

// 📊 Confidence Chart Function
function renderConfidenceChart(confidenceValue, prediction) {
  if (chartInstance) chartInstance.destroy();

  chartInstance = new Chart(ctx, {
    type: "doughnut",
    data: {
      labels: ["Confidence", "Remaining"],
      datasets: [{
        data: [confidenceValue, 100 - confidenceValue],
        backgroundColor: [
          prediction === "Misinformation"
            ? "rgba(231, 76, 60, 0.8)" // 🔴 Red for misinformation
            : "rgba(0, 150, 136, 0.8)", // 🟢 Green for correct info
          "rgba(220,220,220,0.2)"
        ],
        borderWidth: 1
      }]
    },
    options: {
      responsive: true,
      cutout: "80%",
      plugins: {
        legend: { display: false },
        tooltip: { enabled: false },
      },
      animation: {
        animateScale: true,
      },
    }
  });
}
