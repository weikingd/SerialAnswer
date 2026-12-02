import serial
import numpy
def parse_frame(frame:bytes):
    cmd=frame[3]
    seq=frame[4]
    length=frame[5]
    data=frame[6:6+length]
    return cmd,seq,data
