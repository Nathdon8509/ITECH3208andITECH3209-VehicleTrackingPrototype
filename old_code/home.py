from flask import Flask, request, jsonify, abort
import hmac
import hashlib
from gpiozero import LED
import json

app = Flask(__name__)

# Set up the LED on GPIO pin 23
red = LED(23)

# Shared secret key between your Raspberry Pi and ProtektGPS
SECRET_KEY = b"9f2b9e8b9c7a5b3e9f4e2c6a3d1b8e5f0a4b7c8d5e2f3a6b9e7d4c1b9e8f7d2"

# Function to verify the HMAC signature
def verify_signature(request_data, received_signature):
    hmac_obj = hmac.new(SECRET_KEY, msg=request_data, digestmod=hashlib.sha256)
    calculated_signature = hmac_obj.hexdigest()
    return hmac.compare_digest(calculated_signature, received_signature)

# Route to turn on the LED
@app.route("/turn_on", methods=["POST"])
def turn_on():
    received_signature = request.headers.get('X-Signature')

    if received_signature is None:
        abort(400, 'No signature header provided')

    request_data = request.get_data()

    # Verify the signature
    if not verify_signature(request_data, received_signature):
        abort(403, 'Invalid signature')

    # Parse the JSON payload
    payload = request.get_json()

    if payload.get("event") == "turn_on":
        red.on()
        return jsonify({"status": "LED turned on"})
    else:
        return jsonify({"status": "Unknown event"}), 400

# Route to turn off the LED
@app.route("/turn_off", methods=["POST"])
def turn_off():
    received_signature = request.headers.get('X-Signature')

    if received_signature is None:
        abort(400, 'No signature header provided')

    request_data = request.get_data()

    # Verify the signature
    if not verify_signature(request_data, received_signature):
        abort(403, 'Invalid signature')

    payload = request.get_json()

    if payload.get("event") == "turn_off":
        red.off()
        return jsonify({"status": "LED turned off"})
    else:
        return jsonify({"status": "Unknown event"}), 400



if __name__ == '__main__':
    try:
        app.run(debug=True, host='0.0.0.0', port=8080)
    finally:
        red.off()  # Turn off LED before cleanup
        red.close()  # Release GPIO pin