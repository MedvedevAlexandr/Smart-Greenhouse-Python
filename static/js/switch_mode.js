function switch_mode() {
    $.ajax({
        type: 'GET',
        url: '/switch_mode',
        dataType: 'json',
        contentType: 'application/json',
        data: {
        "mode": "1",
        },
        success: function (response) {
        }
    });
}