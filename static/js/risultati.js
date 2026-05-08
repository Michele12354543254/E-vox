document.addEventListener('DOMContentLoaded', () => {

    const dataElement = document.getElementById('chart-data');
    const chartData = JSON.parse(dataElement.textContent);

    const nomi = chartData.nomi;
    const voti = chartData.voti;

    const ctx = document.getElementById('graficoVincitori').getContext('2d');

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: nomi,
            datasets: [{
                data: voti,
                backgroundColor: '#a1c8ebff',
                borderColor: '#a1c8ebff',
                borderWidth: 1,
                barThickness: 60
            }]
        },
        options: {
            responsive: true,
            layout: { padding: { top: 0, bottom: 0, left: 0, right: 0 } },
            scales: {
                x: {
                    display: true,
                    grid: { display: false },
                    border: { display: false },
                    ticks: {
                        color: '#a1c8ebff',
                        font: { family: 'Satoshi, sans-serif', size: 20, weight: '400', lineHeight: 1.5 }
                    }
                },
                y: { display: false, grid: { display: false } }
            },
            plugins: { legend: { display: false } }
        }
    });

});
