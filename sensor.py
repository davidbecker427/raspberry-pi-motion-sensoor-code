#moet well gpiozero gedownloud zijn
from gpiozero import MotionSensor, LED
from time import sleep

pir = MotionSensor(4)
led = LED(26)

led.off()
print ("waiting for PIR to settle.")
pir.wait_for_no_motion()
sleep(30)

while True:
    print("ready")
    pir.wait_for_motion()
    print("motion detected!")
    led.on
    sleep(3)
    led.off
