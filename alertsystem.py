from db import SessionLocal
from data_type import Sensordata
from db_models import Incidents
import paho.mqtt.client as mqtt
import os
from dotenv import load_dotenv
import ssl

from data_type import AlertCommand


class AlertSystem():

    def __init__(self,limit,mqtt_client):
        self.limit = limit
        self.mqtt_client = mqtt_client 
        load_dotenv()
        print("📡 AlertSystem ready!")



    def analyzer(self,sd : Sensordata):
        status = "safe"

        if sd.gas > 3000 or sd.temp > 50 or sd.humidity >85:
            status = "critical"
        elif sd.gas > 2000 or sd.temp > 40 or sd.humidity < 20:
            status = "warning"
            
        print(f"AlertSystem: Data analyzed as [{status.upper()}]")

        
        self.executor(sd=sd,status=status)

    
    def executor(self,sd:Sensordata,status:str):
        if status == "critical":
            self.alert(sd=sd,status=status,cmd="ALARM_ON")
            self.saveincident(sd=sd,status=status)
            
        elif status == "warning":
            self.saveincident(sd=sd,status=status)
            self.alert(sd=sd,status=status,cmd="BEEP_SHORT")
        else:
            self.saveincident(sd=sd,status=status)
            self.alert(sd=sd,status=status,cmd="Safe")

      

    def alert(self,sd:Sensordata,status:str,cmd:str):

        if not self.mqtt_client.is_connected():
            print("🔄 MQTT Client not connected. Attempting to reconnect...")
            try:
                self.mqtt_client.reconnect()
            except Exception as e:
                print(f"❌ Reconnection failed: {e}")
                return
       
        print(f"🚨 !!! ALERT !!! {status} | Temp: {sd.temp} Gas: {sd.gas} humidity : {sd.humidity}")
        #ALARM_ON
        #BEEP_SHORT
        topic = os.getenv("ALERT_TOPIC")
        alert_msg = AlertCommand(command=cmd,status=status)
        json_payload = alert_msg.model_dump_json()
        result = self.mqtt_client.publish(topic=topic,payload=json_payload)
        print(f"📡 Command Sent to MQTT: {json_payload}")


    def saveincident(self,sd:Sensordata, status:str):
        new_insident = Incidents(
              temp=round(sd.temp, 2),
        humidity=round(sd.humidity, 2),
        gas=int(sd.gas),
        motion=1 if sd.motion else 0,
        status = status
        )
        db = SessionLocal()
        db.add(new_insident)
        db.commit()
        db.close()
        print("incident saved to database")


        




