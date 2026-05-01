    setInterval(get_data, 1000)
    function get_data() {
        $.ajax({
            type: 'GET',
            url: '/connect',
            dataType: 'json',
            contentType: 'application/json',
            data: {},
            success: function (response) {
                document.getElementById("heat-sensor").value = response["connections"]["temp"]
                document.getElementById("co2-sensor").value = response["connections"]["co2"]
                document.getElementById("humidity-sensor").value = response["connections"]["hum"]

                document.getElementById("lights-status").value = response["connections"]["lght"]
                document.getElementById("watering-status").value = response["connections"]["sprs"]
                document.getElementById("windows-status").value = response["connections"]["windw"]

                document.getElementById("avg-temp").value = response["statistics"]["avg_temp"]
                document.getElementById("avg-co2").value = response["statistics"]["avg_co2"]
                document.getElementById("avg-humidity").value = response["statistics"]["avg_hum"]

                document.getElementById("max-temp").value = response["statistics"]["max_temp"]
                document.getElementById("max-co2").value = response["statistics"]["max_co2"]
                document.getElementById("max-humidity").value = response["statistics"]["max_hum"]

                document.getElementById("min-temp").value = response["statistics"]["min_temp"]
                document.getElementById("min-co2").value = response["statistics"]["min_co2"]
                document.getElementById("min-humidity").value = response["statistics"]["min_hum"]
            },
            error: function (xhr, status, error) {
                console.error("Ошибка при запросе:", error);
            }
        });
    }
