#Imports
import time
import serial

#Serial port setup
SPort = serial.Serial('COM3', 115200, timeout=1)
time.sleep(2)

#Pins matrix default
pins = [
    [False]*12,      # 12 PWM-capable pins, 2-13, 0 would be 2
    [False]*16,   # 16 analog pins, 0-15
    [False]*31   # remaining digital pins, 22-53, 0 would be 22
]


#Parser and inserter
while True:
    if SPort.in_waiting > 0:
        line = SPort.readline().decode('utf-8').strip()
        ltable = line.split(": ")
        #Analog
        if ltable[0] == "A":
            ltable.pop(0)
            pin = int(ltable[0])
            if int(ltable[1]) == 0:
                pins[1][pin] = False
            if int(ltable[1]) == 1:
                pins[1][pin] = True
        #Digital normal
        elif int(ltable[0]) > 21:
            pin = int(ltable[0])
            if int(ltable[1]) == 0:
                pins[2][pin-22] = False
                print(pins)
            if int(ltable[1]) == 1:
                pins[2][pin-22] = True
                print(pins)
        #PWM
        elif int(ltable[0]) < 14:
            pin = int(ltable[0])
            if int(ltable[1]) == 0:
                pins[0][pin-2] = False
            if int(ltable[1]) == 1:
                pins[0][pin-2] = True

