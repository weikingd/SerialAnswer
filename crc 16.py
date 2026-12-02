import serial
import numpy
def mod2_div(data:byte;poly:byte)->byte:
    while data.bit_length()>=poly.bit_length():
        shift=data.bit_length()-poly.bit_length()
        data^=(poly<<shift)
    return data
def crc16(data:bytes)->int:
    poly=0x11021
    crc=0xFFFF
    for byte in data:
        crc=mod2_div((crc<<8)^byte,poly)
    return crc
