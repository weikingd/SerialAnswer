import serial
import numpy
def check_frame(frame:bytes)->bool:
    if len(frame)<8:
        return False
    if frame[:2]!=bytes([0xA5,0X5A]):
        return False
    if frame[2]!=0x03:
        return False
    length=frame[5]
    if length>64:
        return False
    if len(frame)!=length+8:
        return False
    body=frame[2:6+length]
    crc_bytes=frame[6+length:8+length]
    received_crc=int.from_bytes(crc_bytes,"little")
    calculated_crc=crc16(body)
    if received_crc!=calculated_crc:
        return False
    return True
    
    