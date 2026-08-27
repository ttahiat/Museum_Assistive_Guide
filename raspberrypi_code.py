import cv2
import os
from pyzbar.pyzbar import decode
from gpiozero import DigitalInputDevice,DigitalOutputDevice
from time import sleep
import vlc
import time
import subprocess

sensor = DigitalInputDevice(23)
output_pin = DigitalOutputDevice(18)
print(sensor)
cap = cv2.VideoCapture(0)

PHOTO_FOLDER = "/home/glenrich/Desktop/Demo "


detector = cv2.QRCodeDetector()

if not cap.isOpened():
    print('Not found')
    exit()

while True:
    if sensor.value:
        print("No object")
        output_pin.off()
    else:
        print("Object detected")
        output_pin.on()
    sleep(0.5)
    
    ret, frame = cap.read()
    
    if not ret:
        print('failed')
        break
    
    qr_codes = decode(frame)
    
    if qr_codes:
        data = qr_codes[0].data.decode("utf-8")
        print("QR Content:", data)
        photo_path = os.path.join(PHOTO_FOLDER, data + ".mp4")
        print(photo_path) #/home/glenrich/Desktop/Demo /Photo_1.png
            
        #cap.release()
        #cv2.destroyAllWindows()
        
        if os.path.exists(photo_path):
            print("Opening:", photo_path)
            player = vlc.MediaPlayer(photo_path)
            player.play()
            print('hi')
            
            
        else:
            print('not found')
            
        break
    
    cv2.imshow('cam test', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    
cap.release()
cv2.destroyAllWindows()
