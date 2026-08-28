// Fetches trend data from the Flask JSON APIs and renders Chart.js charts.
// Designed so a real weather/ML data source can feed the same endpoints later.

const HEALTH_LABELS = { 3: "Good", 2: "Moderate", 1: "Poor" };

async function renderCropHealthChart(canvasId) {
    const canvas = document.getElementById(canvasId);
    if (!canvas) return;

    const res = await fetch("/api/crop-health-trend");
    const data = await res.json();

    if (!data.labels.length) {
        canvas.parentElement.innerHTML = '<p class="hint">No crop health records yet. Upload a leaf image to get started.</p>';
        return;
    }

    new Chart(canvas, {
        type: "line",
        data: {
            labels: data.labels,
            datasets: [{
                label: "Crop Health",
                data: data.scores,
                borderColor: "#2F7A4B",
                backgroundColor: "rgba(76,167,94,0.15)",
                fill: true,
                tension: 0.35,
                pointRadius: 5,
                pointBackgroundColor: "#1F5233",
            }],
        },
        options: {
            responsive: true,
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: (ctx) => "Status: " + (data.statuses[ctx.dataIndex] || HEALTH_LABELS[ctx.raw]),
                    },
                },
            },
            scales: {
                y: {
                    min: 0.5, max: 3.5,
                    ticks: {
                        stepSize: 1,
                        callback: (val) => HEALTH_LABELS[val] || "",
                    },
                },
            },
        },
    });
}

async function renderSoilTrendChart(canvasId) {
    const canvas = document.getElementById(canvasId);
    if (!canvas) return;

    const res = await fetch("/api/soil-trend");
    const data = await res.json();

    if (!data.labels.length) {
        canvas.parentElement.innerHTML = '<p class="hint">No soil records yet. Submit a soil analysis to get started.</p>';
        return;
    }

    new Chart(canvas, {
        type: "line",
        data: {
            labels: data.labels,
            datasets: [
                { label: "Moisture (%)", data: data.moisture, borderColor: "#4A7FA6", tension: 0.3 },
                { label: "pH", data: data.ph, borderColor: "#E0A93E", tension: 0.3 },
                { label: "Nitrogen (kg/ha)", data: data.nitrogen, borderColor: "#6B4A2E", tension: 0.3 },
            ],
        },
        options: { responsive: true, plugins: { legend: { position: "bottom" } } },
    });
}

document.addEventListener("DOMContentLoaded", () => {
    renderCropHealthChart("cropHealthChart");
    renderSoilTrendChart("soilTrendChart");
});
