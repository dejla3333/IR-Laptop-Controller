import serial
import time
import os

PORT = "COM5"
BAUD_RATE = 9600

SHUTDOWN_BUTTON = "45"

try:
    arduino = serial.Serial(PORT, BAUD_RATE, timeout=1)

    time.sleep(2)

    print("IR Laptop Controller Started!")
    print("Press button 45 to shut down.")
    
    while True:
        if arduino.in_waiting:
            line = arduino.readline().decode(
                "utf-8", errors="ignore"
            ).strip()

            if line.startswith("Command:"):
                command = line.split(":")[1].strip()

                print("Received:", command)

                if command == SHUTDOWN_BUTTON:
                    print("Shutting down laptop NOW!")

                    arduino.close()

                    os.system("shutdown /s /t 0")
                    break

except serial.SerialException as e:
    print("Connection Error:", e)

except KeyboardInterrupt:
    print("Program stopped.")

finally:
    if 'arduino' in locals() and arduino.is_open:
        arduino.close()