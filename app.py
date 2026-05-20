from flask import Flask, request, jsonify
import requests
import json
import os

app = Flask(__name__)

CHANNEL_ACCESS_TOKEN = os.environ.get("CHANNEL_ACCESS_TOKEN", "vTVEsI1KzFzk7FPBUSxoCcJcLVkloUeVW84lZSSjAAvVw7ZWw6G9OFRWrmBlF07ej8Izi+7Zj+sHw9Iasin6hH3dLXIt/ot7WYtOsQefShMREmmYP3mD3ePp2Zu3VE3X1wX1sxytz9liCyCVlx9JMwdB04t89/1O/w1cDnyilFU=")
YOUR_USER_ID = os.environ.get("YOUR_USER_ID", "U8ae0f20e272dba46ae1744d6027855e1")

def send_line_message(hook: str, script: str, topic: str = ""):
    url = "https://api.line.me/v2/bot/message/push"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {CHANNEL_ACCESS_TOKEN}"
    }
    divider = "─" * 30
    message_text = f"""🎬 คอนเทนต์ใหม่ — Medivisage
{divider}
📌 {topic}

🔴 HOOK
"{hook}"

{divider}

📝 สคริปต์
{script}

{divider}
✅ โดย ติ๊ก Content Creator"""

    payload = {
        "to": YOUR_USER_ID,
        "messages": [{"type": "text", "text": message_text}]
    }
    r = requests.post(url, headers=headers, data=json.dumps(payload))
    return r.status_code == 200

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "ok", "message": "Medivisage Bot running 24/7 ✅"})

@app.route("/send", methods=["POST"])
def send():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data"}), 400

    hook = data.get("hook", "")
    script = data.get("script", "")
    topic = data.get("topic", "")

    if not hook or not script:
        return jsonify({"error": "hook and script are required"}), 400

    success = send_line_message(hook=hook, script=script, topic=topic)

    if success:
        return jsonify({"status": "success", "message": "ส่ง Line สำเร็จแล้วครับ!"})
    else:
        return jsonify({"status": "error", "message": "ส่งไม่สำเร็จ"}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
