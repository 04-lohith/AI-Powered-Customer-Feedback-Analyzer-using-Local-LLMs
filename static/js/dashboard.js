/**
 * Dashboard — Fetch analytics, render Chart.js charts.
 * Minimal palette matching the black theme.
 */

(function () {
    "use strict";

    const sentimentCanvas = document.getElementById("sentimentChart");
    if (!sentimentCanvas) return;

    /* Chart.js defaults — match black theme */
    Chart.defaults.color = "#666666";
    Chart.defaults.font.family = "'Inter', sans-serif";
    Chart.defaults.font.size = 12;
    Chart.defaults.plugins.legend.labels.usePointStyle = true;
    Chart.defaults.plugins.legend.labels.padding = 14;
    Chart.defaults.plugins.legend.labels.pointStyleWidth = 8;

    const SENTIMENT_COLORS = {
        Positive: "#3dd68c",
        Neutral:  "#e2a336",
        Negative: "#f05252",
        Unknown:  "#444444",
    };

    const ISSUE_COLORS = [
        "#666666", "#888888", "#555555", "#777777",
        "#999999", "#aaaaaa", "#444444",
    ];

    const PRIORITY_COLORS = {
        Low:    "#3dd68c",
        Medium: "#e2a336",
        High:   "#f05252",
    };

    const GRID_COLOR = "rgba(255,255,255,0.04)";

    fetch("/api/analytics")
        .then((r) => r.json())
        .then((data) => {
            /* Stat cards */
            setText("stat-total-value", data.total);
            setText("stat-negative-value", data.negative_pct + "%");
            setText("stat-top-value", data.top_category);

            /* Sentiment doughnut */
            const sL = Object.keys(data.sentiment);
            const sV = Object.values(data.sentiment);
            const sC = sL.map((l) => SENTIMENT_COLORS[l] || "#444");

            new Chart(sentimentCanvas, {
                type: "doughnut",
                data: {
                    labels: sL,
                    datasets: [{
                        data: sV,
                        backgroundColor: sC,
                        borderColor: "#0a0a0a",
                        borderWidth: 2,
                        hoverOffset: 6,
                    }],
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    cutout: "70%",
                    plugins: { legend: { position: "bottom" } },
                    animation: { duration: 700 },
                },
            });

            /* Issues bar */
            const iL = Object.keys(data.issues);
            const iV = Object.values(data.issues);

            new Chart(document.getElementById("issuesChart"), {
                type: "bar",
                data: {
                    labels: iL,
                    datasets: [{
                        data: iV,
                        backgroundColor: ISSUE_COLORS.slice(0, iL.length),
                        borderRadius: 4,
                        maxBarThickness: 36,
                    }],
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: { legend: { display: false } },
                    scales: {
                        x: { grid: { display: false }, ticks: { font: { size: 10 } } },
                        y: { beginAtZero: true, grid: { color: GRID_COLOR }, ticks: { stepSize: 1 } },
                    },
                    animation: { duration: 600 },
                },
            });

            /* Priority horizontal bar */
            const pL = Object.keys(data.priorities);
            const pV = Object.values(data.priorities);
            const pC = pL.map((l) => PRIORITY_COLORS[l] || "#444");

            new Chart(document.getElementById("priorityChart"), {
                type: "bar",
                data: {
                    labels: pL,
                    datasets: [{
                        data: pV,
                        backgroundColor: pC,
                        borderRadius: 4,
                        maxBarThickness: 28,
                    }],
                },
                options: {
                    indexAxis: "y",
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: { legend: { display: false } },
                    scales: {
                        x: { beginAtZero: true, grid: { color: GRID_COLOR }, ticks: { stepSize: 1 } },
                        y: { grid: { display: false } },
                    },
                    animation: { duration: 600 },
                },
            });
        })
        .catch((err) => console.error("Analytics load failed:", err));

    function setText(id, val) {
        const el = document.getElementById(id);
        if (el) el.textContent = val;
    }
})();
