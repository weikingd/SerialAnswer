import serial
import numpy
def send_command(port,command:int,data:bytes,seq:int)->bool:
    frame=build_frame(data,command,seq)
    return send_frame(port,frame)