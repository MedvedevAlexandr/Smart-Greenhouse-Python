    setInterval(graph_upd, 1000)
    function graph_upd() {  
        $.ajax({
            type: 'GET',
            url: '/graph',
            dataType: 'json',
            contentType: 'application/json',
            data: {},
            success: function (response) {
                new Chart(document.getElementById('temp-chart'), {
                type: 'line', 
                data: {
                    labels: response["time_data"],
                    datasets: [{
                        label: 'Температура (°C)',
                        data: response["temp_data"],
                        borderColor: '#FF6384',
                        tension: 0.1
                    }]
                },
                    options: {
                        responsive: true,
                        plugins: {
                            legend: { display: false },
                            zoom: {
                                pan: { enabled: true, mode: 'x' },
                                zoom: { wheel: { enabled: true }, pinch: { enabled: true }, mode: 'x' }
                            }
                        },
                        scales: { x: { min: 0, max: 25 } } 
                    }
                });

                // График CO₂
                new Chart(document.getElementById('co2-chart'), {
                    type: 'line',
                    data: {
                        labels: response["time_data"],
                        datasets: [{
                            label: 'CO₂ (ppm)',
                            data: response["co2_data"],
                            borderColor: '#36A2EB',
                            tension: 0.1
                        }]
                    },
                    options: {
                        responsive: true,
                        plugins: {
                            legend: { display: false },
                            zoom: {
                                pan: { enabled: true, mode: 'x' },
                                zoom: { wheel: { enabled: true }, pinch: { enabled: true }, mode: 'x' }
                            }
                        },
                        scales: { x: { min: 0, max: 25 } } 
                    }
                });

                // График влажности
                new Chart(document.getElementById('humidity-chart'), {
                    type: 'line',
                    data: {
                        labels: response["time_data"],
                        datasets: [{
                            label: 'Влажность (%)',
                            data: response["hum_data"],
                            borderColor: '#4BC0C0',
                            tension: 0.1
                        }]
                    },
                    options: {
                        responsive: true,
                        plugins: {
                            legend: { display: false },
                            zoom: {
                                pan: { enabled: true, mode: 'x' },
                                zoom: { wheel: { enabled: true }, pinch: { enabled: true }, mode: 'x' }
                            }
                        },
                        scales: { x: { min: 0, max: 25 } } 
                    }
                    });
                },
            error: function (xhr, status, error) {
                console.error("Ошибка при запросе:", error);
            }
        });
    }
