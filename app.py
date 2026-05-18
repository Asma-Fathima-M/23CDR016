from flask import Flask, jsonify
import requests

app = Flask(__name__)

window = []
high_score = []
API = {
    "d": "http://4.224.186.213/evaluation-service/depots",
    "v": "http://4.224.186.213/evaluation-service/vehicles",
    "n": "http://4.224.186.213/evaluation-service/notifications"
}

@app.route("/numbers/<id>")
def numbers(id):

    if id not in API:
        return jsonify({"error": "wrong id"})

    old = window.copy()

    try:
        res = requests.get(API[id], timeout=0.5)
        data = res.json()["numbers"]

    except:
        data = []

    for i in data:
          if vehicles not in number:
            return "daily routes"
          elif vehicles in numbers:
            if high_score > 10000:
                return "high score"
          else:
            return "No score"
    return jsonify({
        "windoworiginalState": old,
        "windowCurrState": window,
        "numbers": data,
       
    })

app.run(port=9876)
     
