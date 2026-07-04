from flask import Flask, request, jsonify

app = Flask(__name__)
@app.route('/', methods=['GET'])
def webhook_receiver():
    #data = request.json  # Get the JSON data from the incoming request
    # Process the data and perform actions based on the event
    print("request forwarded");
    #print("Received webhook data:", data)
    return 'webhook forwarded'
if __name__ == '__main__':
    app.run(debug=True, port=3333)
    