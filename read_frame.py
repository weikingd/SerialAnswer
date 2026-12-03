import serial
import numpy

from read_exact import read_exact
def read_frame(port):
    window=b""
    while window!=b"\xA5\x5A":
        chunk=read_exact(port,1)
        if chunk is None:
            return None
        window=(window+chunk)[-2:]
    header=read_exact(port,4)
    if header is None:
        return None
    length=header[3]
    if length>64:
        return None
    data=read_exact(port,length)
    if data is None:
        return None
    crc=read_exact(port,2)
    if crc is None:
        return None
    frame=window+header+data+crc
    if check_frame(frame):
        return frame
    else:
        return None