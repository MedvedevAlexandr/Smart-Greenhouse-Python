from ABS_classes import *

class Sprayers(Device):
    def __init__(self, id, condition, power):
        super().__init__(id, condition)
        self.pow = power

    def connect(self, *args):
        return [self.id, "sprs", self.pow]
    
    def update(self, req):
        if req.args.get("sprs"):
            try:
                self.pow = float(req.args.get("sprs"))
            except Exception as e:
                print(e)
    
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

    def on_off(self):
        return f"Spray with power {self.pow}"
    
class Windows(Device):
    def __init__(self, id, condition, angle):
        super().__init__(id, condition)
        self.angle = angle

    def connect(self, *args):
        return [self.id, "windw", self.angle]
    
    def update(self, req):
        if req.args.get("windw"):
            try:
                self.angle = float(req.args.get("windw"))
            except Exception as e:
                print(e)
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

    def open(self):
        self.angle += 90

    def close(self):
        self.angle -= 90

class Lights(Device):
    def __init__(self, id, condition, brightness):
        super().__init__(id, condition)
        self.brightness = brightness

    def connect(self, *args):
        return [self.id, "lght", self.brightness]
    
    def update(self, req):
        if req.args.get("lght"):
            try:
                self.brightness = float(req.args.get("lght"))
            except Exception as e:
                print(e)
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

    def on(self):
        self.brightness = 100
    
    def off(self):
        self.brightness = 0
    
    def on(self, new_value):
        self.brightness = new_value