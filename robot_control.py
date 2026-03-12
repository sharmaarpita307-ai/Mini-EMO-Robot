import serial
import time

# change COM port according to your system
# Windows example: COM3
# Linux example: /dev/ttyUSB0
arduino = serial.Serial('COM3', 9600)

time.sleep(2)  # wait for Arduino to reset

while True:
    emotion = input("Enter emotion (H = Happy, S = Sad): ")

    if emotion == 'H':
        arduino.write(b'H')
    elif emotion == 'S':
        arduino.write(b'S')