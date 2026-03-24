from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
import os
from dotenv import load_dotenv

# 1. 優先載入環境變數（讀取同層的 .env 檔案）
load_dotenv()

app = Flask(__name__)
CORS(app)

# 2. 從環境變數中取得金鑰
api_key = os.getenv("OPENAI_API_KEY")

# 3. 初始化 OpenAI Client
client = OpenAI(api_key=api_key)

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()

    product = data.get('productName', "未輸入產品")
    features = data.get('features', "無特色說明")
    style = data.get('style')

    # 👉 根據風格決定 prompt
    if style == "sales":
        prompt = f"請寫一段強烈銷售感的產品文案，產品是：{product}，特色是：{features}"
    elif style == "warm":
        prompt = f"請寫一段溫柔療癒風格的文案，產品是：{product}，特色是：{features}"
    else:
        prompt = f"請寫一段IG風格的貼文，產品是：{product}，特色是：{features}"

    # 👉 呼叫 AI（修正型號為 gpt-4o-mini）
    response = client.chat.completions.create(
        model="gpt-4o-mini", 
        messages=[
            {
                "role": "system",
                "content": "你是一位擅長療癒風格與睡眠內容的文案創作者，文字溫柔、流暢、有畫面感，能讓人放鬆與安心。避免商業感過重。"
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.8
    )

    result = response.choices[0].message.content
    return jsonify({"result": result})

# 修正後的啟動區塊：確保只有一層 if，且 app.run 有縮排
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)