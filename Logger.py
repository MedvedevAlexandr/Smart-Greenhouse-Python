import pymongo
import datetime

class Logger:
    def __init__(self, db_name):
        self.current_temperature = []
        self.client = pymongo.MongoClient('mongodb://localhost:27017/')
        self.db = self.client[db_name]

    def insertto_collection(self, collection_name, new_data):
        if new_data != self.current_temperature:
            self.current_temperature = new_data
            return self.db[collection_name].insert_one({
                'Time': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'Data': new_data
            })
        print('Value has not changed')

    def global_log(self, temp, co2, hum):
        return self.db["General"].insert_one({
                'Time': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'Temperature': temp,
                'CO2': co2,
                'Humiditi': hum
            })