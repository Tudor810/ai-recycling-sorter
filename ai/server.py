from flask import Flask, request, jsonify
from ai.camera import capture, save_image
import requests
import model

app = Flask(__name__)

SAVE_PATH = ""
@app.route('/')
def say_hello():
    return "Hello World"

@app.route('/classify', methods = ["POST"])
def handle_classify():
    data = request.get_json()
    weight = data.get("weight")
    print(f"Item on plate, weight = {weight} g")

    try: 
        image = capture()
    except requests.RequestException as e:
        print(f"Capture failed: {e}")
        return jsonify({"bin": "grey", "error": "camera unreachable"})

    # CLASSIFY 

    save_image(image_bytes=image, label="yellow", weight=weight)
    
    return jsonify({"bin": "yellow"})  # fixed answer for now

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)