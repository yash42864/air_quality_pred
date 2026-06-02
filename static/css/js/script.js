// Global functions if needed
function getAqiColor(aqi) {
    const colors = ['#00ff00', '#ffff00', '#ff9900', '#ff0000', '#990000'];
    return colors[aqi - 1] || '#808080';
}
<script>
    // Pollutant values from backend
    const pollutants = {
        pm25: {{ current.components.pm2_5 }},
        pm10: {{ current.components.pm10 }},
        no2: {{ current.components.no2 }},
        o3: {{ current.components.o3 }},
        co: {{ current.components.co }},
        so2: {{ current.components.so2 }}
    };

    const labels = ['PM2.5', 'PM10', 'NO₂', 'O₃', 'CO', 'SO₂'];
    const values = Object.values(pollutants);

    /* ================= RADAR CHART ================= */
    new Chart(document.getElementById('radarChart'), {
        type: 'radar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Pollutant Levels',
                data: values,
                backgroundColor: 'rgba(139,92,246,0.25)',
                borderColor: '#8b5cf6',
                pointBackgroundColor: '#c4b5fd',
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            scales: {
                r: {
                    grid: { color: 'rgba(255,255,255,0.1)' },
                    angleLines: { color: 'rgba(255,255,255,0.2)' },
                    ticks: { display: false }
                }
            },
            plugins: {
                legend: { display: false }
            }
        }
    });

    /* ================= BAR CHART ================= */
    new Chart(document.getElementById('barChart'), {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                data: values,
                backgroundColor: [
                    '#f87171', '#fb923c', '#facc15',
                    '#34d399', '#60a5fa', '#a78bfa'
                ],
                borderRadius: 8
            }]
        },
        options: {
            plugins: { legend: { display: false } },
            scales: {
                y: { grid: { color: 'rgba(255,255,255,0.1)' } },
                x: { grid: { display: false } }
            },
            animation: {
                duration: 2000,
                easing: 'easeOutQuart'
            }
        }
    });

    /* ================= CORRELATION HEATMAP ================= */
    const correlationMatrix = values.map(a =>
        values.map(b => (a * b) / (Math.max(...values) ** 2))
    );

    new Chart(document.getElementById('heatmapChart'), {
        type: 'matrix',
        data: {
            datasets: [{
                data: correlationMatrix.flatMap((row, i) =>
                    row.map((value, j) => ({
                        x: labels[j],
                        y: labels[i],
                        v: value
                    }))
                ),
                backgroundColor(ctx) {
                    const v = ctx.raw.v;
                    return `rgba(99,102,241,${v})`;
                },
                width: ctx => 40,
                height: ctx => 40
            }]
        },
        options: {
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: ctx => `Correlation: ${ctx.raw.v.toFixed(2)}`
                    }
                }
            },
            scales: {
                x: { type: 'category', labels },
                y: { type: 'category', labels }
            }
        }
    });
</script>

// Page-specific scripts are in templates