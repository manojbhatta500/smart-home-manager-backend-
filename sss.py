from data_type import Sensordata
import db 
import db_models
from alertsystem import AlertSystem
import state

class SmartSensorSystem():

    def __init__(self,limit):
        self.queue = []
        self.limit = limit
        self.asystem = None  # not created yet

    def get_asystem(self):
        # only create when mqtt_client is ready
        if self.asystem is None:
            if state.mqtt_client is not None:
                self.asystem = AlertSystem(60, mqtt_client=state.mqtt_client)
                print("AlertSystem initialised!")
        return self.asystem

    def process(self, sd: Sensordata):
        asystem = self.get_asystem()

        if sd.temp > 45 or sd.temp < 0:
            if asystem: asystem.analyzer(sd=sd)
        if sd.gas > 2000:
            if asystem: asystem.analyzer(sd=sd)
        if sd.humidity > 85 or sd.humidity < 20:
            if asystem: asystem.analyzer(sd=sd)

        self.addtoqueue(sd=sd)
        print("sss system smart sensor running")

    def clean(self):
        self.queue.clear()

        print(f"the length of {len(self.queue)}. after the clean function  ")    

    def addtoqueue(self, sd:Sensordata):
        # calculate the length 
        # if it is over 60 which is limit 
        # then we call     accountant
        #if it is not over the limit we add to queue
        self.queue.append(sd)

        if len(self.queue) >= self.limit:
            self.accountant()
        else:
            self.visualize()

    def visualize(self):
        print(f"total sensor reading in smart sensor system {len(self.queue)}")

    def accountant(self):
        t_temp = 0
        t_hum = 0
        t_g = 0

        for sdata in self.queue:
            t_temp = t_temp + sdata.temp
            t_hum = t_hum +  sdata.humidity
            t_g = t_g + sdata.gas

        a_temp = t_temp / len(self.queue)
        a_hum = t_hum / len(self.queue)
        a_g = t_g / len(self.queue)
        motion = any(s.motion == 1 for s in self.queue)


        current_entry = db_models.SensorData(
                    temp=round(a_temp, 2),
        humidity=round(a_hum, 2),
        gas=int(a_g),
        motion=1 if motion else 0

        )
        # Save to database
        saver = db.SessionLocal()
        saver.add(current_entry)
        saver.commit()
        saver.close()
        print("saved to database ")
    
        self.clean()






"""
i will build it like how i imagine like 
a railway track 
-----------s1----------->proc system
think of it like this 

MQTT message arrives
        ↓
   on_message()
        ↓
   sss.process(data)   ← one single entry point
        ↓
   is_dangerous?
   /          \
 YES           NO
  ↓             ↓
trigger       enqueue
alarm         (add to queue)
                ↓
           queue == 60?
           /         \
          YES          NO
           ↓           ↓
      calculate     wait for
      average       more data
           ↓
        store DB

"""        

        

"""
think of it like a box sensor data goes in and  first we put those in 
sensordata> we feed sensor data in processing system this is basically  it basically checks sensor data 
then decide to let pass or should send it to alarm system  based on like if what weveyr you know 
sudden gas rise whatevr 
and if it passes that processoring system and then we store  it on a queues and on every  1 second or queue 
length we build average and save it as this way it is easy 
after finishijng this we buld alarm system 

right just thing thinking like this interm of system is great it simplyfies things and maybe scale or what 
"""        




"""
Operation,SQL Command,Purpose
CREATE,"INSERT INTO sensordata (humidity, temp, gas, motion) VALUES (45, 22, 300, 0);",Manually add a test reading.
READ,SELECT * FROM sensordata ORDER BY created_at DESC LIMIT 10;,View the 10 most recent readings.
UPDATE,UPDATE sensordata SET motion = 1 WHERE id = 4;,Fix or change a specific entry.
DELETE,DELETE FROM sensordata WHERE id = 1;,Remove a specific row by its ID.
"""



"""
Operation,SQLAlchemy Python Code
CREATE,"python # Create a new row record = db_models.SensorData(temp=25.5, humidity=40, gas=300, motion=0) session = db.SessionLocal() session.add(record) session.commit() session.close() "
READ,
python # Get the last 10 records session = db.SessionLocal() logs = session.query(db_models.SensorData).order_by(db_models.SensorData.created_at.desc()).limit(10).all() session.close() ,
UPDATE,python # Update a specific record by ID session = db.SessionLocal() record = session.query(db_models.SensorData).filter_by(id=1).first() if record: record.motion = 1 session.commit() session.close() 
DELETE,python # Delete a specific record by ID session = db.SessionLocal() record = session.query(db_models.SensorData).filter_by(id=1).first() if record: session.delete(record) session.commit() session.close() 
"""


