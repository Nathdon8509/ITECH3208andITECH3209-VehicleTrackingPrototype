import hmac
import hashlib

def authenticate_webhook(secret_key, payload, signature):
    calculated_signature = hmac.new(secret_key.encode(), payload.encode(), hashlib.sha256).hexdigest()

    # Compare the calculated signature with the received signature
    return hmac.compare_digest(calculated_signature, signature)

secret_key = "my_secret_key"  # Dummy secret key

received_payload = '{"vehicle_id": "ABC123", "data": {"speed": 60, "location": {"latitude": 37.7749, "longitude": -122.4194}}}'  # Dummy received payload data

received_signature = "e0ae1fdd9cc8eef3a6004be5030b556a4028da6de9a51bb13e067e7472554c35"  # received signature


if authenticate_webhook(secret_key, received_payload, received_signature):
    print("Webhook authenticated. Proceed with processing the payload.")
else:
    print("Webhook authentication failed. Discard the payload.")