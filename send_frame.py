import serial
import numpy
def send_frame(port,frame:bytes)->bool:
    sent=port.write(frame)
    port.flush()
    return sent==len(frame)
