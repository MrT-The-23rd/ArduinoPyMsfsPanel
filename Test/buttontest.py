import serial
import time

try:
    ser = serial.Serial('COM3', 9600, timeout=1) # Replace 'COM3' with your Arduino's serial port
    time.sleep(2) # Allow time for serial connection to establish

    while True:
        if ser.in_waiting > 0:
            line = ser.readline().decode('utf-8').strip()
            if line == "1":
                print("Button Pressed!")
            elif line == "0":
                print("Button Released.")

except serial.SerialException as e:
    print(f"Error: {e}")
finally:
    if 'ser' in locals() and ser.is_open:
        ser.close()
        print("Serial port closed.")

#thanks google ai