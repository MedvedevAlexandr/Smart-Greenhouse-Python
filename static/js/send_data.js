function send_data() {
    $.ajax({
        type: 'GET',
        url: '/send',
        dataType: 'json',
        contentType: 'application/json',
        data: {
        "lght": document.getElementById("lights-control").value,
        "windw": document.getElementById("windows-control").value,
        "sprs": document.getElementById("watering-control").value,
        "mode": document.getElementById("mode-toggle").textContent,
        },
        success: function (response) {
        }
    });
}