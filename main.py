from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

# ضع مفتاحك الحقيقي هنا بدل النص الموجود
API_KEY = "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"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"

@app.route('/ask', methods=['POST'])
def ask():
    data = request.json
    user_message = data.get("message")
    
    payload = {
        "contents": [{"parts": [{"text": user_message}]}]
    }
    
    try:
        response = requests.post(URL, json=payload)
        result = response.json()
        answer = result['candidates'][0]['content']['parts'][0]['text']
        return jsonify({"reply": answer})
    except Exception as e:
        return jsonify({"reply": "حدث خطأ: " + str(e)}), 500

# هذا هو السطر الذي يحتاج تصحيح دقيق
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
