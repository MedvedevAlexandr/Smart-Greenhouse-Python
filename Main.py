from flask import *
import json
import numpy

from ABS_classes import *                   #импорт классов сенсоров и устройств для умной теплицы
from Devices import * 
from Sensors import *
from Logger import *

app = Flask(__name__)

temp_sensor = TempSensor(1, "normal")
co2_sensor = CO2Sensor(2, "normal")
hum_sensor = HumiditiSensor(3, "normal")    # инициалзация сенсоров

sprayers = Sprayers(4, "normal", 100)
lights = Lights(5, "normal", 55)
windows = Windows(6, "normal", 90)              # инициализация устройств

device_control_unit = DeviceControlUnit(sprayers, windows, lights)
sns_data_unit = SensorsDataUnit(temp_sensor, co2_sensor, hum_sensor)    # объединение в подсистемы

mode = "ручной"

@app.route('/connect')
def connect():

    ans = {"connections": {}, "statistics":{}}
    for sensor in sns_data_unit.get_sensors():
        result = sensor.connect()
        ans["connections"][result[1]] = result[-1]

    GlobalLogger = Logger("IOT_data")
    GlobalLogger.global_log(temp_sensor.indications, co2_sensor.indications, hum_sensor.indications)

    temp_data = []
    co2_data = []
    hum_data = []

    crs = GlobalLogger.db["General"].find()

    for elem in crs:
        temp_data.append(elem["Temperature"])
        co2_data.append(elem["CO2"])
        hum_data.append(elem["Humiditi"])

    ans["statistics"]["avg_temp"] = round(numpy.mean(temp_data), 1)
    ans["statistics"]["avg_co2"] = round(numpy.mean(co2_data), 1)
    ans["statistics"]["avg_hum"] = round(numpy.mean(hum_data), 1)

    ans["statistics"]["min_temp"] = min(temp_data)
    ans["statistics"]["min_co2"] = min(co2_data)
    ans["statistics"]["min_hum"] = min(hum_data)

    ans["statistics"]["max_temp"] = max(temp_data)
    ans["statistics"]["max_co2"] = max(co2_data)
    ans["statistics"]["max_hum"] = max(hum_data)

    for device in device_control_unit.get_devices():
        result = device.connect()
        if mode == "ручной":
            ans["connections"][result[1]] = result[-1]
        else:
            ans["connections"][result[1]] = random.randint(0, 100)

    return json.dumps(ans)

@app.route("/graph")
def parse_graph_data():


    client = pymongo.MongoClient('mongodb://localhost:27017/')
    db = client["IOT_data"]

    time_data = []
    temp_data = []
    co2_data = []
    hum_data = []

    crs = db["General"].find()

    for elem in crs:
        temp_data.append(elem["Temperature"])
        co2_data.append(elem["CO2"])
        hum_data.append(elem["Humiditi"])
        time_data.append(elem["Time"])


    return json.dumps({"time_data": time_data, "temp_data":temp_data, "co2_data":co2_data, "hum_data":hum_data})

@app.route("/send")
def send():
    if mode == "ручной":       
        for dev in device_control_unit.get_devices():
            dev.update(request)

    return json.dumps({"res":200})

@app.route("/switch_mode")
def switch_mode():
    global mode
    if mode == "ручной": mode = "авто"
    else: mode = "ручной"
    return json.dumps({"res":200})

@app.route('/')
def index():
     return render_template('index.html')


if __name__ == "__main__":
    app.run()   
