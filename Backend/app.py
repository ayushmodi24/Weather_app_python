# from flask import Flask, request, jsonify
# import requests
# from flask_cors import CORS

# app = Flask(__name__)
# CORS(app)

# API_KEY = "cabf38fc38036c77b26caa9fe46c7e6a"

# @app.route('/weather')
# def get_weather():
#     city = request.args.get('city')

#     if not city:
#         return jsonify({"error": "City is required"}), 400

#     url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

#     response = requests.get(url)
#     data = response.json()

#     if str(data.get("cod")) != "200":
#         return jsonify({"error": "City not found"}), 404

#     result = {
#         "city": data["name"],
#         "temp": data["main"]["temp"],
#         "humidity": data["main"]["humidity"],
#         "weather": data["weather"][0]["description"]
#     }

#     return jsonify(result)

# if __name__ == '__main__':
#     app.run(debug=True)

from flask import Flask, request, jsonify, render_template
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

API_KEY = "cabf38fc38036c77b26caa9fe46c7e6a"

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/about')
def about():
    return render_template("about.html")


@app.route('/forecast/<city>')
def forecast(city):
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"
    data = requests.get(url).json()

    if data.get("cod") != "200":
        return render_template("error.html")

    return render_template("forecast.html", data=data, city=city)

@app.route('/weather')
def get_weather():
    city = request.args.get('city')

    if not city:
        return jsonify({"error": "Please enter a city"}), 400

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    if str(data.get("cod")) != "200":
        return jsonify({"error": "City not found"}), 404

    return jsonify({
        "city": data["name"],
        "temp": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "weather": data["weather"][0]["description"]
    })

if __name__ == '__main__':
    app.run(debug=True)