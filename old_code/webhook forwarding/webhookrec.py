from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
@app.route('/', methods=['GET'])
def webhook_receiver():
    #data = request.json  # Get the JSON data from the incoming request
    # Process the data and perform actions based on the event
    print("received");
    r = requests.get('http://localhost:3333')
    #print("Received webhook data:", data)
    print(r.content)
    return 'received the webhook'
if __name__ == '__main__':
    app.run(debug=True, port=8888)