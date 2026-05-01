from ABS_classes import *
from Logger import *
import random

def generate_wave_with_noise():
    direction = random.choice([-1, 1])
    value = 100
    if direction == 1: value = 0
    while True:
    
        noisy_value = value + random.randint(-5, 5)
        noisy_value = max(0, min(100, noisy_value)) 
        yield noisy_value

        value += direction

        if value >= 100:
            direction = -1
        elif value <= 0:
            direction = 1

class TempSensor(Device, Sensor):
    def __init__(self, id, condition):
        Device.__init__(self, id, condition)
        Sensor.__init__(self)
        self.value_gen = generate_wave_with_noise()
        self.TempLogger = Logger("IOT_data")

    def emulate(self):
        self.indications = next(self.value_gen)
        self.TempLogger.insertto_collection("Temperature", self.indications)
    
    def connect(self):
        super().connect()
        self.emulate()
        # print(f"Temp senosor with {self.id} id connected. Current indications = {self.indications}")
        return [self.id, "temp", self.indications]

    def get_id(self):
        return self.id
    
    def get_condition(self):
        return self.condition
    
    def set_id(self, new_id):
        self.id = new_id
        print(f"Id setted as {new_id}")

    def set_condition(self, new_condition):
        self.condition = new_condition
        print(f"Condition setted as {new_condition}")

    def get_indications(self):
        return self.indications
    
class CO2Sensor(Device, Sensor):
    def __init__(self, id, condition):
        Device.__init__(self, id, condition)
        Sensor.__init__(self)
        self.value_gen = generate_wave_with_noise()
        self.CO2Logger = Logger("IOT_data")
    
    def emulate(self):
        self.indications = next(self.value_gen)
        self.CO2Logger.insertto_collection("CO2", self.indications)

    def connect(self):
        super().connect()
        self.emulate()
        # print(f"CO2 senosor with {self.id} id connected. Current indications = {self.indications}")
        return [self.id, "co2", self.indications]

    def get_id(self):
        return self.id
    
    def get_condition(self):
        return self.condition
    
    def set_id(self, new_id):
        self.id = new_id
        print(f"Id setted as {new_id}")

    def set_condition(self, new_condition):
        self.condition = new_condition
        print(f"Condition setted as {new_condition}")

    def get_indications(self):
        return self.indications

class HumiditiSensor(Device, Sensor):
    def __init__(self, id, condition):
        Device.__init__(self, id, condition)
        Sensor.__init__(self)
        self.value_gen = generate_wave_with_noise()
        self.HumLogger = Logger("IOT_data")
    
    def emulate(self):
        self.indications = next(self.value_gen)
        self.HumLogger.insertto_collection("Humiditi", self.indications)
    
    def connect(self):
        super().connect()
        self.emulate()
        # print(f"Humiditi senosor with {self.id} id connected. Current indications = {self.indications}")
        return [self.id, "hum", self.indications]

    def get_id(self):
        return self.id
    
    def get_condition(self):
        return self.condition
    
    def set_id(self, new_id):
        self.id = new_id
        print(f"Id setted as {new_id}")

    def set_condition(self, new_condition):
        self.condition = new_condition
        print(f"Condition setted as {new_condition}")

    def get_indications(self):
        return self.indications