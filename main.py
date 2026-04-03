from flask import Flask, request, jsonify
from flask_cors import CORS  # مكتبة السماح بالاتصال من المتصفح
import requests

app = Flask(__name__)
CORS(app)  # تفعيل المكتبة لكل الروابط

API_KEY = "ضع_هنا_مفتاح_API_الخاص_بك"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"

@app.route('/ask', methods=['POST'])
def ask():
    user_message = request.json.get("message")
    payload = {"contents": [{"parts": [{"text": user_message}]}]}
    
    try:
        response = requests.post(URL, json=payload)
        return jsonify({"reply": response.json()['candidates'][0]['content']['parts'][0]['text']})
    except Exception as e:
        return jsonify({"reply": "Error: " + str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
    
