import serial
import numpy
def read_exact(port,n):
    result=b""
    while len(result)<n:
        chunk=port.read(n-len(result))
        if len(chunk)==0:
            return None
        result+=chunk
    return result