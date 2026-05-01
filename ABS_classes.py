import abc
import random 

class Device(abc.ABC):
    def __init__(self, id, condition):
        self.id = id
        self.condition = condition
        print(f"Created new device with id = {id}")

    @abc.abstractmethod
    def connect(self, *args):
        # print(f"Connection started.")
        pass
    
    @abc.abstractmethod
    def get_id(self):
        return self.id
    
    @abc.abstractmethod
    def get_condition(self):
        return self.condition
    
    @abc.abstractmethod
    def set_id(self, new_id):
        self.id = new_id
        print(f"Id setted as {new_id}")

    @abc.abstractmethod
    def set_condition(self, new_condition):
        self.condition = new_condition
        print(f"Condition setted as {new_condition}")


class Sensor(abc.ABC):
    def __init__(self):
        self.indications = 0

    @abc.abstractmethod
    def get_indications(self):
        return self.indications
    
    @abc.abstractmethod
    def emulate(self):
        self.indications = random.randint(0, 50)
    
class MainControlUnit():
    def __init__(self, SensorsUnit, DeviceUnit):
        self.s_unit = SensorsUnit
        self.d_unit = DeviceUnit

class DeviceControlUnit():
    def __init__(self, *dvc):
        self.devices = []
        for device in dvc:
            self.devices.append(device)
    
    def get_devices(self):
        return self.devices
    
    def set_devices(self, new_d):
        self.devices = new_d

class SensorsDataUnit():
    def __init__(self, *sns):
        self.sensors = []
        for sensor in sns:
            self.sensors.append(sensor)
    
    def get_sensors(self):
        return self.sensors
    
    def set_sensors(self, new_s):
        self.sensors = new_s

    def ping_sensors(self):
        a = []
        for sensor in self.sensors:
            a.append(sensor.connect(12))
        return a

