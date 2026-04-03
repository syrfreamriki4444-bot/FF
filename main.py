from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

# ضع مفتاحك الحقيقي هنا بدل النص الموجود
API_KEY = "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"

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
