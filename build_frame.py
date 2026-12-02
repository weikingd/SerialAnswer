import serial
import numpy
def build_frame(data:bytes,cmd:int,seq:int)->bytes:
    body=bytes([0x03,cmd,seq,len(data)])+data
    crc=crc16(body)
    frame=byte([0xA5,0x5A])+body+crc.to_bytes(2,"little")
    return frame
