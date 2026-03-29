from flask import Flask, request, jsonify, render_template
import requests
import json
import base64
from io import BytesIO

app = Flask(__name__)

API_KEY = "UWa21YMn9AaoPDzdNeowhef7"
SECRET_KEY = "zui2GN6XGMlOaLGLAO6S4B4QyyLRvXZT"

def get_access_token():
    """
    使用 AK，SK 生成鉴权签名（Access Token）
    :return: access_token，或是None(如果错误)
    """
    url = "https://aip.baidubce.com/oauth/2.0/token"
    params = {"grant_type": "client_credentials", "client_id": API_KEY, "client_secret": SECRET_KEY}
    return str(requests.post(url, params=params).json().get("access_token"))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recognize', methods=['POST'])
def recognize():
    if 'image' not in request.files:
        return jsonify({"error": "No image file"})
    
    image_file = request.files['image']
    if image_file.filename == '':
        return jsonify({"error": "No selected file"})
    
    # 读取图片并编码为base64
    img_data = image_file.read()
    img_base64 = base64.b64encode(img_data).decode('utf-8')
    
    # 调用百度智能云物体识别API
    url = "https://aip.baidubce.com/stream/2.0/image-classify/v1/object_recognition?access_token=" + get_access_token()
    
    payload = json.dumps({
        "image": img_base64,
        "search_mode": "auto",
        "search_result": False,
        "baike_result": False
    }, ensure_ascii=False)
    headers = {
        'Content-Type': 'application/json'
    }
    
    response = requests.request("POST", url, headers=headers, data=payload.encode("utf-8"))
    response.encoding = "utf-8"
    
    return response.text

if __name__ == '__main__':
    app.run(debug=True, port=5000)