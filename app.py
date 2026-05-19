import os
import random
import string
import hashlib
from flask import Flask, render_template, request, jsonify, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'vrtx_future_secure_key_2026'

# بيانات مستخدم وهمية لتسجيل الدخول السريع
USER_CREDENTIALS = {
    "username": "otmane",
    "password": "123"
}

@app.route('/')
def index():
    # العربية هي اللغة الافتراضية
    lang = request.args.get('lang', 'ar')
    return render_template('index.html', lang=lang)

# 1. مسار تسجيل الدخول التفاعلي
@app.route('/api/login', methods=['POST'])
def login():
    data = request.json or {}
    username = data.get('username')
    password = data.get('password')
    
    if username == USER_CREDENTIALS['username'] and password == USER_CREDENTIALS['password']:
        session['logged_in'] = True
        return jsonify({"success": True, "message_ar": "تم الولوج بنجاح إلى السيرفر", "message_en": "Successfully connected to server"})
    return jsonify({"success": False, "message_ar": "بيانات الدخول غير صحيحة", "message_en": "Invalid credentials"})

# 2. أداة مولد كلمات المرور
@app.route('/api/tools/password', methods=['POST'])
def generate_password():
    length = 14
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(random.choice(chars) for _ in range(length))
    return jsonify({"result": password})

# 3. أداة حاسبة الكلمات والحروف
@app.route('/api/tools/counter', methods=['POST'])
def count_text():
    data = request.json or {}
    text = data.get('text', '')
    words = len(text.split())
    chars = len(text)
    return jsonify({"words": words, "chars": chars})

# 4. أداة مشفر النصوص (SHA256 النيون)
@app.route('/api/tools/encrypt', methods=['POST'])
def encrypt_text():
    data = request.json or {}
    text = data.get('text', '')
    if not text: return jsonify({"result": ""})
    encrypted = hashlib.sha256(text.encode()).hexdigest()
    return jsonify({"result": encrypted})

# 5. أداة مولد الـ QR Code
@app.route('/api/tools/qrcode', methods=['POST'])
def generate_qrcode():
    data = request.json or {}
    text = data.get('text', '')
    qr_url = f"https://api.qrserver.com/v1/create-qr-code/?size=150x150&data={text}"
    return jsonify({"result": qr_url})

# 6. أداة الحاسبة العلمية السريعة
@app.route('/api/tools/calc', methods=['POST'])
def calculate():
    data = request.json or {}
    expr = data.get('expression', '')
    try:
        allowed = "0123456789+-*/(). "
        if all(c in allowed for c in expr):
            return jsonify({"result": str(eval(expr))})
        return jsonify({"result": "Error"})
    except:
        return jsonify({"result": "Error"})

# 7. أداة جلب غلاف فيديوهات اليوتيوب
@app.route('/api/tools/thumbnail', methods=['POST'])
def get_thumbnail():
    data = request.json or {}
    url = data.get('url', '')
    
    # استخراج الـ ID من الرابط بذكاء وبساطة
    video_id = ""
    if "v=" in url:
        video_id = url.split("v=")[1].split("&")[0]
    elif "youtu.be/" in url:
        video_id = url.split("youtu.be/")[1].split("?")[0]
    elif "embed/" in url:
        video_id = url.split("embed/")[1].split("?")[0]
        
    if video_id:
        # رابط الغلاف بأعلى جودة ممكنة من سيرفرات جوجل
        img_url = f"https://img.youtube.com/vi/{video_id}/maxresdefault.jpg"
        return jsonify({"result": img_url})
    
    return jsonify({"result": "Error"})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)