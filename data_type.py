from pydantic import BaseModel

class Mqttconfig(BaseModel):
    server_url : str
    port : int 
    user:str
    password:str



class Sensordata(BaseModel):
    humidity : float
    temp : float
    gas : int
    motion : int


class AlertCommand(BaseModel):
    status: str
    command : str

    