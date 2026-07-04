from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
webhooklist = []
@app.route('/', methods=['POST'])
def webhook_receiver():
    data = request.json  # Get the JSON data from the incoming request
    # Process the data and perform actions based on the event
    print("received");
    #r = requests.get('http://localhost:3333')
    #print("Received webhook data:", data)
    #print(r.content)
    webhooklist.append(data)
    return 'received the webhook'
@app.route('/webhooklist', methods=['GET'])
def webhook_list():
    #data = request.json  # Get the JSON data from the incoming request
    # Process the data and perform actions based on the event
    print("received");
    #r = requests.get('http://localhost:3333')
    #print("Received webhook data:", data)
    #print(r.content)
    return webhooklist

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)