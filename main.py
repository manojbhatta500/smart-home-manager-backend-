from fastapi import FastAPI, HTTPException, Header,Depends
import data_type
import os
from dotenv import load_dotenv
import paho.mqtt.client as mqtt

import json
import threading
import ssl


from data_type import Sensordata
from sss import SmartSensorSystem

import db_models
from db import engine,get_db
from sqlalchemy.orm import Session

from db_models import SensorData


import state




db_models.Base.metadata.create_all(bind=engine)






sss = SmartSensorSystem(10)

load_dotenv()



def onmsg(client,userdata,message):
    try:
        pl_str = message.payload.decode("utf-8")
        data = json.loads(pl_str)
        print(f"Topic: {message.topic} | Data: {data}")
        last_reading = Sensordata(
            gas=int(data["gas"]),
            humidity=float(data["humidity"]),
            temp=float(data["temperature"]),
            motion=float(data["motion"])
        )
        sss.process(last_reading)

    except Exception as e:
        print(f"Error processing message: {e}")



def startmqtt():
    global mqtt_client
    client = mqtt.Client()
    client.username_pw_set(os.getenv("MQTT_USER"),os.getenv("MQTT_PASSWORD"))
    client.tls_set(cert_reqs=ssl.CERT_NONE)
    client.on_message=onmsg
    client.connect(os.getenv("MQTT_SERVER"),int(os.getenv("MQTT_PORT")))
    client.subscribe(os.getenv("TOPIC"))
    state.mqtt_client = client 
    client.loop_start()

app = FastAPI()

@app.on_event("startup")
def startup():
    thread = threading.Thread(target=startmqtt)
    thread.daemon = True
    thread.start()
    print("backend setup completed")


@app.get("/")
def home():
    return {"message": "Smart Home Manager is running!"}

@app.get("/history")
def history(db : Session = Depends(get_db)):
    readings = db.query(SensorData).all()
    print(f"reading from database {readings} ")
    return readings





@app.get("/getconfig")
def getconfig(x_api_key: str = Header(...)):
    # Check API key from request header
    if x_api_key != os.getenv("API_KEY"):
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    configs = data_type.Mqttconfig(
        server_url=os.getenv("MQTT_SERVER"),
        port=os.getenv("MQTT_PORT"),
        user=os.getenv("MQTT_USER"),
        password=os.getenv("MQTT_PASSWORD"),
    )
    return configs