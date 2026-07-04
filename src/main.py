from flask import Flask, request, jsonify
import requests
from gpiozero import LED
import random
import time

#light activate on/off function  


#led_status = {"led_status_json": False}
app = Flask(__name__)
red = LED(23)

@app.route("/turn_on", methods=["POST"])
def turn_on():
    red.on()
    #led_status.led_status_json == True
    return jsonify({"status": "LED turned on"})

@app.route("/turn_off", methods=["POST"])
def turn_off():
    red.off()
    #led_status.led_status_json == False
    return jsonify({"status": "LED turned off"})

@app.route("/request_status", methods=["POST"])
def led_status():
    return jsonify(led_status.led_status_json)

@app.route("/request_temper", methods=["POST"])
def room_temper():
    obj = {"room_temper": random.randrange(-2, 30)}
    x = requests.post('http://localhost/api/webhook/set_room_temper', json = obj)

@app.route("/someone_is_home", methods=["POST"])
def someone_is_home():
    for _ in range(5):
        red.on()
        time.sleep(0.5)
        red.off()
        time.sleep(0.5)
    
    return jsonify({"status": "LED turned on"})

if __name__ == '__main__':
    try:
        app.run(debug=True, host='0.0.0.0', port=8080)
    finally:
        red.off()  # Turn off LED before cleanup
        red.close()  # Release GPIO pin


















